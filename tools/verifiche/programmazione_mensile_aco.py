#!/usr/bin/env python3
"""Programmazione mensile delle richieste di accesso civico ICT: prima richiesta singola, poi una al mese (#86; 0.1, 2/12/2026).
NESSUNA RICHIESTA, NESSUN INVIO: conta e pianifica.

Decisione di Fabio del 2/12/2026 (DECISIONI.md), parametri in `programmazione_mensile` di config/accesso-civico/campagne-ict.yaml:
- per ogni ente la PRIMA richiesta riguarda UN SOLO documento (un tipo di documento di un solo contratto), scelto con la
  regola `regola_primo_documento` (campagna più prioritaria in `ordine_campagne` -> sotto-campagna più prioritaria e suo primo
  giro -> contratto di importo maggiore del giro -> documento con criticità più alta);
- dopo `intervallo_giorni_per_ente` (30) giorni di calendario dall'INVIO parte la seconda richiesta con il resto aggregato
  (limiti attuali: fino a 10 CIG e 5 tipi di documento per richiesta), poi una al mese finché l'ente ha richieste;
- tutte le campagne di uno stesso ente confluiscono in un'unica sequenza (al massimo una richiesta ogni 30 giorni per ente).
  Una richiesta appartiene a una sola campagna di Accesso Civico Online (CAM-R03): le aggregate non mescolano campagne e
  sono le richieste di tools/verifiche/campagne_accesso_civico_ict.py (stessi giri); il primo giro perde il documento già
  chiesto nella singola e sparisce se conteneva solo quello.

Documento = un tipo di documento per un contratto (CIG); per la campagna A, che non chiede per CIG, un tipo di documento per
un'iniziativa (convenzione o accordo quadro). Una richiesta con 3 tipi e 10 CIG conta 30 documenti.

Calendario: simulazione giorno per giorno da `inizio_ipotetico`, nei giorni di invio del programma (dal 3/12/2026 7 su 7), tetto
della casella (`casella.caselle` x tetto di una casella; tetto = min(max_per_giorno, max_per_ora x 3, max_per_minuto x 180) nella
finestra 9-12, come SCH-R42 di Accesso Civico Online), rampa 50/200/500 per campagna (le singole di una campagna sono una campagna a sé, `ict-<lettera>-singola`).
Ogni giorno passa prima l'ente con più richieste ancora da inviare (la coda lunga non slitta). «Mese k» = giorni
[30(k-1), 30k) dall'inizio. Calcola anche quante caselle servirebbero perché tutte le prime richieste partano nel mese 1.
0.2 (2/12/2026): limiti della casella dal gestore consigliato (analisi dei limiti dei gestori PEC di Accesso Civico Online,
docs/analisi/limiti-gestori-pec.md) al posto del default 100 al giorno; scenari `scenari_casella` (numero di caselle e limiti)
con mese in cui partono tutte le prime richieste e fine.
0.3 (2/12/2026): decisione di Fabio D-27 di Accesso Civico Online (niente Legalmail Massiva, più caselle economiche con
limiti misurati, invii nelle 24 ore): tetto nella finestra della casella (`finestra_ore`, 24) e TARATURA simulata come la spec
02 PEC-R05d di ACO: ogni casella parte da `taratura.inizio` invii al giorno e cresce del `passo` dopo ogni giorno in cui il pool
ha usato almeno `soglia_giorno_provato` della sua capacità, fino al tetto a regime; scenari con 2, 3 e 5 caselle di invio.
0.4 (decisioni di Fabio del 3/12/2026): invio 7 giorni su 7 (festivi, vigilie e agosto solo come opzioni del programma);
`simula_mensile` accetta un intervallo per ente (`gap_ente`) per gli scenari del vincolo dei 4 mesi
(tools/verifiche/vincolo_4_mesi_aco.py).
Confronto con la programmazione precedente: gli scenari `minimo` e `prudente` di campagne_accesso_civico_ict.simula.

Uscite in esiti/<DATA>/accesso-civico/programmazione-mensile/: riepilogo.json, enti.csv (una riga per ente),
richieste.csv.gz (una riga per richiesta nella sequenza, con mese e data), enti-per-richieste.svg, pec-per-mese.svg;
copie per il sito in sito/static/dati/accesso-civico/ e sito/static/img/programmazione-mensile/.
Uso (server): nice .venv/bin/python tools/verifiche/programmazione_mensile_aco.py [DATA]
"""
import collections
import csv
import datetime as dt
import gzip
import io
import json
import math
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import campagne_accesso_civico_ict as cai  # noqa: E402

VERSIONE = "0.4"
FASCE_RICH = [("1", 1, 1), ("2", 2, 2), ("3", 3, 3), ("4", 4, 4), ("5", 5, 5), ("6-10", 6, 10), ("11-20", 11, 20), (">20", 21, 10**9)]
FASCE_DOC = [("1", 1, 1), ("2-5", 2, 5), ("6-10", 6, 10), ("11-20", 11, 20), ("21-50", 21, 50), ("51-100", 51, 100), (">100", 101, 10**9)]
CATEGORIE = {"comuni": "comuni", "sanita": "sanità", "regioni": "regioni", "centrali": "centrali",
             "istruzione-ricerca": "università e ricerca", "societa-pubbliche": "società", "altre": "altro"}


def it(x):
    return f"{x:,}".replace(",", ".")


def pct(x):
    return f"{x:.1f}".replace(".", ",")


def fascia(f, v):
    return next(k for k, a, b in f if a <= v <= b)


def percentili(vals, ps=(50, 75, 90, 95, 99)):
    v = sorted(vals)
    out = {f"p{p}": v[max(0, math.ceil(p / 100 * len(v)) - 1)] for p in ps} if v else {}
    return out | ({"media": round(sum(v) / len(v), 2), "max": v[-1]} if v else {})


def sequenze(richieste, prog):
    """-> {cf: [richiesta della sequenza]}: la singola, il resto del primo giro (se resta), le altre in ordine."""
    rango = {c: i for i, c in enumerate(prog["ordine_campagne"])}
    per = collections.defaultdict(list)
    for x in richieste:
        if x["calendario"]:
            per[x["cf"]].append(x)
    seq = {}
    for cf, rr in per.items():
        rr.sort(key=lambda x: (rango.get(x["campagna"], 99), x["sotto_priorita"], x["giro"], -x["importo"]))
        p = rr[0]
        s1 = p["singola"]
        base = {k: p[k] for k in ("cf", "codice_ipa", "ente", "categoria", "dominio", "pec_da_trovare")}
        out = [dict(base, campagna=p["campagna"], lettera=p["lettera"], sotto=p["sotto"], giro_origine=p["giro"],
                    tipo="singola", documenti=1, cig=s1["cig"], iniziativa=s1.get("iniziativa", ""), importo=s1["importo"],
                    testo=s1["documento"], rampa=f"{p['campagna']}:singola")]
        for j, x in enumerate(rr):
            d = x["n_doc_cig"] - (1 if j == 0 else 0)
            if d <= 0:
                continue
            out.append(dict(base, campagna=x["campagna"], lettera=x["lettera"], sotto=x["sotto"], giro_origine=x["giro"],
                            tipo="aggregata" + (" (resto del primo giro)" if j == 0 else ""), documenti=d,
                            cig=" ".join(x["cig"]), iniziativa="", importo=x["importo"],
                            testo=json.dumps(x["resto_documenti"] if j == 0 else x["documenti"], ensure_ascii=False),
                            rampa=x["campagna"]))
        for k, y in enumerate(out, 1):
            y["n"] = k
        seq[cf] = out
    return seq


def simula_mensile(seq, prog, caselle=None, fino_a=None, gap_ente=None):
    """Assegna la data a ogni richiesta della sequenza. fino_a: ferma la simulazione a quella data (per la ricerca delle caselle).
    gap_ente: {cf: giorni} intervallo per ente diverso da quello del programma (mai sotto il minimo della piattaforma)."""
    lim, cas, pm = prog["limiti"], prog["casella"], prog["programmazione_mensile"]
    gap = max(pm["intervallo_giorni_per_ente"], lim["giorni_fra_richieste_per_ente"])
    n_cas = caselle or cas["caselle"]
    regime = cai.tetto_casella(cas)
    tar = cas.get("taratura")
    per_casella = min(regime, tar["inizio"]) if tar else regime  # ACO 02 PEC-R05d: si parte bassi
    rampa = lim["rampa_campagna"]
    rango = {c: i for i, c in enumerate(prog["ordine_campagne"])}
    pos = {cf: 0 for cf in seq}
    ultimo = {}
    inizio_r = {}
    date = {}
    giorno = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    attivi = set(seq)
    while attivi:
        if fino_a and giorno > fino_a:
            break
        if not cai.giorno_valido(giorno, lim):
            giorno += dt.timedelta(days=1)
            continue
        gx = gap_ente or {}
        pronti = [cf for cf in attivi if cf not in ultimo
                  or (giorno - ultimo[cf]).days >= max(gx.get(cf, gap), lim["giorni_fra_richieste_per_ente"])]
        pronti.sort(key=lambda cf: (-(len(seq[cf]) - pos[cf]), rango.get(seq[cf][pos[cf]]["campagna"], 99),
                                    -seq[cf][pos[cf]]["importo"], cf))
        cap = n_cas * per_casella
        usati, per_r = 0, collections.Counter()
        for cf in pronti:
            if usati >= cap:
                break
            x = seq[cf][pos[cf]]
            k = x["rampa"]
            sett = (giorno - inizio_r.get(k, giorno)).days // 7
            if per_r[k] >= rampa[min(sett, len(rampa) - 1)]:
                continue
            date[(cf, pos[cf])] = giorno
            inizio_r.setdefault(k, giorno)
            per_r[k] += 1
            usati += 1
            ultimo[cf] = giorno
            pos[cf] += 1
            if pos[cf] >= len(seq[cf]):
                attivi.discard(cf)
        if tar and usati >= tar.get("soglia_giorno_provato", 0.8) * cap:  # giorno provato: +passo, fino al regime
            per_casella = min(regime, max(per_casella + 1, math.ceil(per_casella * (1 + tar["passo"]))))
        giorno += dt.timedelta(days=1)
        if giorno.year > 2045:
            raise SystemExit("calendario oltre il 2045: parametri incoerenti")
    return date


def caselle_per_mese_1(seq, prog):
    """Minimo numero di caselle perché tutte le prime richieste partano nel mese 1 (con la rampa), e senza rampa."""
    ini = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    fine = ini + dt.timedelta(days=prog["programmazione_mensile"]["mese_giorni"] - 1)
    lim = prog["limiti"]
    utili = sum(cai.giorno_valido(ini + dt.timedelta(days=i), lim) for i in range((fine - ini).days + 1))
    n1 = len(seq)
    senza_rampa = math.ceil(n1 / (utili * cai.tetto_casella(prog["casella"])))
    solo_prime = {cf: s[:1] for cf, s in seq.items()}
    con_rampa = None
    for k in range(1, 60):
        d = simula_mensile(solo_prime, prog, caselle=k, fino_a=fine)
        if len(d) == n1:
            con_rampa = k
            break
    # massimo di prime richieste nel mese 1 con la sola rampa (caselle illimitate)
    d = simula_mensile(solo_prime, prog, caselle=10**6 // cai.tetto_casella(prog["casella"]), fino_a=fine)
    return {"giorni_di_invio_mese_1": utili, "prime_richieste": n1, "caselle_senza_rampa": senza_rampa,
            "caselle_con_rampa": con_rampa, "max_prime_nel_mese_1_con_rampa": len(d),
            "nota": ("con la rampa 50/200/500 per campagna di Accesso Civico Online" if con_rampa else
                     "la rampa per campagna non lo consente con nessun numero di caselle: servono più campagne di "
                     "richieste singole (per esempio una per sotto-campagna) o una rampa più ripida")}


def scenari_casella(seq, prog):
    """Per ogni scenario di `scenari_casella` (caselle e limiti che sostituiscono quelli di `casella`): tetto giornaliero,
    PEC nel mese 1, mese in cui partono tutte le prime richieste, fine."""
    ini = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    MG = prog["programmazione_mensile"]["mese_giorni"]
    mese = lambda d: (d - ini).days // MG + 1  # noqa: E731
    out = []
    for sc in prog.get("scenari_casella") or []:
        cas = {**prog["casella"], **{k: v for k, v in sc.items()
                                     if k in ("caselle", "max_per_minuto", "max_per_ora", "max_per_giorno", "finestra_ore",
                                              "taratura")}}
        d = simula_mensile(seq, dict(prog, casella=cas))
        prime = max(d[(cf, 0)] for cf in seq)
        fine = max(d.values())
        pg = collections.Counter(d.values()).most_common(1)[0]
        out.append({"nome": sc["nome"], "caselle": cas["caselle"],
                    "giorno_piu_carico": {"data": str(pg[0]), "pec": pg[1]},
                    "limiti_casella": {k: cas.get(k) for k in ("max_per_minuto", "max_per_ora", "max_per_giorno")},
                    "tetto_giorno_casella": cai.tetto_casella(cas), "tetto_giorno_totale": cas["caselle"] * cai.tetto_casella(cas),
                    "finestra_ore": cas.get("finestra_ore", 3),
                    "taratura": cas.get("taratura"),
                    "capacita_iniziale_totale": cas["caselle"] * (min(cai.tetto_casella(cas), cas["taratura"]["inizio"])
                                                                  if cas.get("taratura") else cai.tetto_casella(cas)),
                    "pec_prima_settimana": sum(1 for x in d.values() if (x - ini).days < 7),
                    "pec_mese_1": sum(1 for x in d.values() if mese(x) == 1),
                    "prime_nel_mese_1": sum(1 for cf in seq if mese(d[(cf, 0)]) == 1),
                    "mese_in_cui_partono_tutte_le_prime": mese(prime), "ultima_prima": str(prime),
                    "fine": str(fine), "mesi": mese(fine), "nota": sc.get("nota", "")})
    return out


def svg_barre(titolo, sottotitolo, etichette, valori, nota_valori=None, colore="#0066cc"):
    """Grafico a barre verticali statico (una serie: niente legenda, il titolo la nomina); tooltip nativo con <title>."""
    W, H, ml, mr, mt, mb = 760, 340, 56, 16, 64, 48
    pw, ph = W - ml - mr, H - mt - mb
    vmax = max(valori) or 1
    passo = 10 ** int(math.log10(vmax))
    for m in (1, 2, 2.5, 5, 10):
        if vmax / (passo * m) <= 5:
            passo *= m
            break
    top = math.ceil(vmax / passo) * passo
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{escape(titolo)}" '
         f'font-family="Titillium Web, Geneva, Tahoma, sans-serif"><title>{escape(titolo)}</title>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{ml}" y="24" font-size="17" font-weight="bold" fill="#1a1a1a">{escape(titolo)}</text>',
         f'<text x="{ml}" y="44" font-size="13" fill="#5b6770">{escape(sottotitolo)}</text>']
    t = 0
    while t <= top + 1e-9:
        y = mt + ph - ph * t / top
        o.append(f'<line x1="{ml}" x2="{W - mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e3e6e8" stroke-width="1"/>')
        o.append(f'<text x="{ml - 6}" y="{y + 4:.1f}" font-size="11" fill="#5b6770" text-anchor="end">{it(int(t))}</text>')
        t += passo
    n = len(valori)
    slot = pw / n
    bw = max(2.0, min(48.0, slot * 0.7))
    passo_et = max(1, math.ceil(n / 24))
    for i, (e, v) in enumerate(zip(etichette, valori)):
        x = ml + slot * i + (slot - bw) / 2
        h = ph * v / top
        y = mt + ph - h
        r = min(4, bw / 2, h)
        lbl = nota_valori[i] if nota_valori else it(v)
        o.append(f'<g><title>{escape(str(e))}: {escape(lbl)}</title>'
                 f'<rect x="{x:.1f}" y="{mt}" width="{bw:.1f}" height="{ph}" fill="transparent"/>'
                 + (f'<path d="M{x:.1f} {mt + ph} V{y + r:.1f} Q{x:.1f} {y:.1f} {x + r:.1f} {y:.1f} H{x + bw - r:.1f} '
                    f'Q{x + bw:.1f} {y:.1f} {x + bw:.1f} {y + r:.1f} V{mt + ph} Z" fill="{colore}"/>' if v else "") + '</g>')
        if n <= 12 and v:
            o.append(f'<text x="{x + bw / 2:.1f}" y="{y - 5:.1f}" font-size="11" fill="#1a1a1a" text-anchor="middle">{escape(lbl)}</text>')
        if i % passo_et == 0:
            o.append(f'<text x="{x + bw / 2:.1f}" y="{mt + ph + 16}" font-size="11" fill="#5b6770" text-anchor="middle">{escape(str(e))}</text>')
    o.append(f'<line x1="{ml}" x2="{W - mr}" y1="{mt + ph}" y2="{mt + ph}" stroke="#5b6770" stroke-width="1"/>')
    o.append("</svg>\n")
    return "".join(o)


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    prog = cai.programma()
    pm = prog["programmazione_mensile"]
    camps = cai.campagne(prog)
    richieste, scarti, conti, ingressi, _, _ = cai.costruisci(prog, camps)
    seq = sequenze(richieste, prog)
    date = simula_mensile(seq, prog)
    ini = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    MG = pm["mese_giorni"]
    mese = lambda d: (d - ini).days // MG + 1  # noqa: E731
    righe = []
    for cf, s in seq.items():
        for j, x in enumerate(s):
            d = date[(cf, j)]
            righe.append(dict(x, data=d, mese=mese(d)))
    # confronto con la programmazione precedente (stesse richieste, giri allo stesso ente dopo 7 o 37 giorni)
    prec = {sc: cai.simula(richieste, prog, g, prog["limiti"].get("invii_giorno_dominio_pec") or None)
            for sc, g in prog["scenari"].items()}

    # ---- per ente
    enti = []
    for cf, s in seq.items():
        dd = [date[(cf, j)] for j in range(len(s))]
        enti.append({"cf": cf, "codice_ipa": s[0]["codice_ipa"], "ente": s[0]["ente"].strip(), "categoria": s[0]["categoria"],
                     "richieste": len(s), "documenti": sum(x["documenti"] for x in s),
                     "mesi": mese(dd[-1]) - mese(dd[0]) + 1, "prima": str(dd[0]), "ultima": str(dd[-1]),
                     "campagne": "".join(sorted({x["lettera"] for x in s})),
                     "campagna_singola": s[0]["lettera"], "documento_singolo": s[0]["testo"],
                     "cig_singolo": s[0]["cig"] or s[0]["iniziativa"]})
    enti.sort(key=lambda r: (-r["richieste"], -r["documenti"], r["cf"]))

    def distrib(rr):
        nr = collections.Counter(fascia(FASCE_RICH, r["richieste"]) for r in rr)
        nd = collections.Counter(fascia(FASCE_DOC, r["documenti"]) for r in rr)
        rq = collections.Counter()
        dq = collections.Counter()
        for r in rr:
            rq[fascia(FASCE_RICH, r["richieste"])] += r["richieste"]
            dq[fascia(FASCE_DOC, r["documenti"])] += r["documenti"]
        tot = len(rr) or 1
        return {"enti": len(rr), "richieste": sum(r["richieste"] for r in rr), "documenti": sum(r["documenti"] for r in rr),
                "per_richieste": {k: {"enti": nr.get(k, 0), "pct": round(100 * nr.get(k, 0) / tot, 1), "richieste": rq.get(k, 0)}
                                  for k, _, _ in FASCE_RICH},
                "per_documenti": {k: {"enti": nd.get(k, 0), "pct": round(100 * nd.get(k, 0) / tot, 1), "documenti": dq.get(k, 0)}
                                  for k, _, _ in FASCE_DOC},
                "percentili_richieste": percentili([r["richieste"] for r in rr]),
                "percentili_documenti": percentili([r["documenti"] for r in rr])}

    istogramma = dict(sorted(collections.Counter(r["richieste"] for r in enti).items()))
    per_cat = {CATEGORIE.get(k, k): distrib([r for r in enti if r["categoria"] == k])
               for k in CATEGORIE if any(r["categoria"] == k for r in enti)}
    # per campagna: enti toccati, richieste e documenti di QUELLA campagna nella sequenza (singola compresa)
    per_camp = {}
    for c in camps:
        rr = [x for x in righe if x["campagna"] == c["id"]]
        pe = collections.defaultdict(lambda: {"richieste": 0, "documenti": 0})
        for x in rr:
            pe[x["cf"]]["richieste"] += 1
            pe[x["cf"]]["documenti"] += x["documenti"]
        d = distrib(list(pe.values()))
        dd = [x["data"] for x in rr]
        old = {sc: [prec[sc][i] for i, y in enumerate(richieste) if y["campagna"] == c["id"] and prec[sc][i]] for sc in prec}
        d |= {"lettera": c.get("lettera"), "singole": sum(1 for x in rr if x["tipo"] == "singola"),
              "aggregate": sum(1 for x in rr if x["tipo"] != "singola"),
              "prima": str(min(dd)) if dd else "", "ultima": str(max(dd)) if dd else "",
              "ultima_mese": mese(max(dd)) if dd else 0,
              "precedente": {sc: str(max(v)) if v else "" for sc, v in old.items()},
              "richieste_precedenti": sum(1 for y in richieste if y["campagna"] == c["id"] and y["calendario"])}
        per_camp[c["id"]] = d

    # ---- per mese
    pm_ = collections.defaultdict(lambda: {"enti": set(), "pec": 0, "documenti": 0, "singole": 0, "aggregate": 0})
    for x in righe:
        m = pm_[x["mese"]]
        m["enti"].add(x["cf"])
        m["pec"] += 1
        m["documenti"] += x["documenti"]
        m["singole" if x["tipo"] == "singola" else "aggregate"] += 1
    nmesi = max(pm_)
    per_mese = [{"mese": k, "dal": str(ini + dt.timedelta(days=MG * (k - 1))), "al": str(ini + dt.timedelta(days=MG * k - 1)),
                 "enti": len(pm_[k]["enti"]), "pec": pm_[k]["pec"], "documenti": pm_[k]["documenti"],
                 "singole": pm_[k]["singole"], "aggregate": pm_[k]["aggregate"]} for k in range(1, nmesi + 1)]
    cumul = 0
    for m in per_mese:
        cumul += m["singole"]
        m["prime_richieste_cumulate"] = cumul
    mese_tutte_prime = next(m["mese"] for m in per_mese if m["prime_richieste_cumulate"] == len(seq))
    casel = caselle_per_mese_1(seq, prog)
    scen_cas = scenari_casella(seq, prog)

    tot_pec = len(righe)
    fine = max(x["data"] for x in righe)
    fine_prec = {sc: str(max(d for d in v if d)) for sc, v in prec.items()}
    rie = {
        "formato": "spesaict.accesso-civico-programmazione-mensile/1", "versione": VERSIONE, "data": data,
        "parametri": {**pm, "casella": prog["casella"], "inizio_ipotetico": str(prog["inizio_ipotetico"]),
                      "limiti": {k: prog["limiti"][k] for k in ("max_cig_per_richiesta", "max_tipi_documento_per_richiesta",
                                                                 "rampa_campagna", "giorni_fra_richieste_per_ente")},
                      "ordine_campagne": prog["ordine_campagne"],
                      "definizione_documento": "un tipo di documento per un contratto (CIG); per A, per un'iniziativa"},
        "totale": {"enti": len(seq), "richieste": tot_pec, "documenti": sum(x["documenti"] for x in righe),
                   "singole": len(seq), "aggregate": tot_pec - len(seq),
                   "richieste_programmazione_precedente": sum(1 for y in richieste if y["calendario"]),
                   "documenti_programmazione_precedente": sum(y["n_doc_cig"] for y in richieste if y["calendario"]),
                   "enti_con_primo_giro_singolo_gia_prima": sum(1 for s in seq.values() if len(s) == 1 or s[1]["tipo"] == "aggregata"),
                   "fuori_calendario": sum(1 for y in richieste if not y["calendario"]),
                   "primo": str(ini), "fine": str(fine), "mesi": mese(fine),
                   "mese_in_cui_partono_tutte_le_prime": mese_tutte_prime,
                   "fine_precedente": fine_prec},
        "istogramma_richieste_per_ente": istogramma,
        "distribuzione": distrib(enti),
        "per_categoria": per_cat,
        "per_campagna": per_camp,
        "singola_per_campagna": dict(collections.Counter(r["campagna_singola"] for r in enti)),
        "per_mese": per_mese,
        "caselle": casel,
        "tetto_giorno_casella": cai.tetto_casella(prog["casella"]),
        "giorno_piu_carico": (lambda g: {"data": str(g[0]), "pec": g[1]})(collections.Counter(date.values()).most_common(1)[0]),
        "scenari_casella": scen_cas,
        "coda_lunga": [{k: r[k] for k in ("ente", "categoria", "campagne", "richieste", "documenti", "mesi", "prima", "ultima")}
                       for r in enti[:20]],
        "ingressi": ingressi,
    }
    out = R / f"esiti/{data}/accesso-civico/programmazione-mensile"
    out.mkdir(parents=True, exist_ok=True)
    (out / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    campi_e = ["cf", "codice_ipa", "ente", "categoria", "richieste", "documenti", "mesi", "prima", "ultima", "campagne",
               "campagna_singola", "cig_singolo", "documento_singolo"]
    with open(out / "enti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, campi_e)
        w.writeheader()
        w.writerows(enti)
    campi = ["cf", "ente", "n", "tipo", "mese", "data", "campagna", "sotto", "giro_origine", "documenti", "cig", "iniziativa",
             "importo", "dominio", "testo"]
    with gzip.GzipFile(out / "richieste.csv.gz", "wb", mtime=0) as g:
        t = io.TextIOWrapper(g, encoding="utf-8", newline="")
        w = csv.DictWriter(t, campi, extrasaction="ignore")
        w.writeheader()
        for x in sorted(righe, key=lambda x: (x["data"], x["cf"], x["n"])):
            w.writerow(x | {"data": str(x["data"]), "ente": x["ente"].strip()})
        t.flush()
        t.detach()
    # grafici
    dr = rie["distribuzione"]["per_richieste"]
    s1 = svg_barre("Enti per numero di richieste", f"{it(len(seq))} enti; la prima richiesta è singola, poi una al mese",
                   list(dr), [v["enti"] for v in dr.values()], [f"{it(v['enti'])} ({pct(v['pct'])} %)" for v in dr.values()])
    dd_ = rie["distribuzione"]["per_documenti"]
    s2 = svg_barre("Enti per numero di documenti richiesti", "documento = un tipo di documento per un CIG (per A: per un'iniziativa)",
                   list(dd_), [v["enti"] for v in dd_.values()], [f"{it(v['enti'])} ({pct(v['pct'])} %)" for v in dd_.values()],
                   colore="#0b5394")
    s3 = svg_barre("PEC inviate per mese", f"mese = 30 giorni dal {ini:%-d/%-m/%Y} (data ipotetica); {it(tot_pec)} PEC in {mese(fine)} mesi; dopo il mese 12 restano pochi enti con molti contratti",
                   [m["mese"] for m in per_mese], [m["pec"] for m in per_mese],
                   [f"{it(m['pec'])} PEC a {it(m['enti'])} enti, {it(m['documenti'])} documenti" for m in per_mese])
    img = R / "sito/static/img/programmazione-mensile"
    img.mkdir(parents=True, exist_ok=True)
    for nome, s in (("enti-per-richieste.svg", s1), ("enti-per-documenti.svg", s2), ("pec-per-mese.svg", s3)):
        (out / nome).write_text(s, encoding="utf-8")
        (img / nome).write_text(s, encoding="utf-8")
    dati = R / "sito/static/dati/accesso-civico"
    dati.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(out / "enti.csv", dati / "programmazione-mensile-enti.csv")
    t = rie["totale"]
    print(f"{t['enti']} enti, {t['richieste']} PEC ({t['singole']} singole), {t['documenti']} documenti; fine {t['fine']} "
          f"(mese {t['mesi']}); precedente {fine_prec}; prime tutte entro il mese {mese_tutte_prime}; caselle {casel}")
    for x in scen_cas:
        print(f"  scenario {x['nome']}: {x['tetto_giorno_totale']}/giorno, PEC mese 1 {x['pec_mese_1']}, "
              f"prime tutte entro il mese {x['mese_in_cui_partono_tutte_le_prime']} ({x['ultima_prima']}), fine {x['fine']} (mese {x['mesi']})")
    print("uscite in", out.relative_to(R))


if __name__ == "__main__":
    main()
