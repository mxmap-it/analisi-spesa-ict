#!/usr/bin/env python3
"""Vincolo dei 4 mesi per le campagne di accesso civico ICT: situazione, scenari e criticità (#86; 0.1, 3/12/2026).
NESSUNA RICHIESTA, NESSUN INVIO: conta e pianifica.

Decisioni di Fabio del 3/12/2026 (DECISIONI.md): invio 7 giorni su 7 nelle 24 ore; 1 casella di sola ricezione + 3 caselle
di invio di gestori diversi con la taratura a ritmo costante; VINCOLO: entro 4 mesi dall'inizio deve essere inviato TUTTO
(`vincolo_mesi` in config/accesso-civico/campagne-ict.yaml; mese = `programmazione_mensile.mese_giorni` = 30 giorni).

Che cosa calcola, sulle stesse richieste di tools/verifiche/campagne_accesso_civico_ict.py e con il simulatore di
tools/verifiche/programmazione_mensile_aco.py (caselle, taratura, rampa, giorni di invio del programma):

A. la situazione con la regola attuale (prima richiesta singola, poi una aggregata ogni 30 giorni, 10 CIG e 5 tipi di
   documento per richiesta): quanti enti, richieste e documenti cadono oltre il mese 4;
B. scenari che rispettano (o provano a rispettare) i 4 mesi, applicati solo agli enti «oltre soglia», cioè quelli la cui
   sequenza ha più richieste di quante ne entrano in 4 mesi con l'intervallo di 30 giorni:
   (i)   aggregazione: più CIG per richiesta, fino a far entrare la sequenza nei 4 mesi (mescolando le campagne se serve);
   (ii)  intervallo più corto (15 o 7 giorni, il minimo della piattaforma) per gli enti oltre soglia;
   (iii) tetto: nei 4 mesi solo i contratti di importo maggiore che entrano nelle richieste disponibili, il resto in una
         fase successiva (che il vincolo non ammette: si conta come «rinviato»);
   (iv)  richiesta «elenco»: una richiesta di documenti GIÀ ESISTENTI che elencano i contratti e i servizi cloud dell'ente
         (piano triennale ICT o piano di migrazione al cloud, inventario dei servizi cloud, registro dei contratti o tabelle
         dell'art. 1 c. 32 l. 190/2012), al posto dei documenti dei singoli contratti oltre quelli di importo maggiore;
   e combinazioni. Per ciascuno: richieste, documenti, massimo per ente, carico massimo per richiesta e in 30 giorni,
   mese finale, enti e documenti che restano fuori dai 4 mesi, importo coperto in dettaglio.
C. criticità: Trenitalia, i primi 20 della coda lunga, le società «inclusa con rischio alto» dell'analisi giuridica
   (config/ambito_soggettivo.yaml, campo analisi_giuridica), gli esclusi (scarti.csv delle campagne) e gli enti senza PEC.

Carico per l'ente [S]: documenti per richiesta x 5-15 minuti (cercare l'atto nel fascicolo, valutare omissis e limiti
dell'art. 5-bis, inviare): ipotesi dichiarata, non misurata. Soglia di riferimento: 50 documenti per richiesta (10 CIG x 5
tipi), il massimo già deciso da Fabio il 2/12/2026; la Circolare FOIA n. 2/2017 (§ 7 lett. d) ammette il rifiuto solo
per le domande «manifestamente irragionevoli» per il carico di lavoro e chiede prima un dialogo con il richiedente.

0.2 (3/12/2026): negli esclusi l'importo si conta una volta per CIG anche se il CIG è scartato in più campagne (B e D).

Uscite in esiti/<DATA>/accesso-civico/vincolo-4-mesi/: riepilogo.json, scenari.csv (una riga per scenario),
enti-oltre-soglia.csv (una riga per ente oltre soglia, con l'esito in ogni scenario), senza-pec.csv, esclusi.csv.
Uso (server): nice .venv/bin/python tools/verifiche/vincolo_4_mesi_aco.py [DATA]
"""
import collections
import csv
import datetime as dt
import json
import math
import sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import campagne_accesso_civico_ict as cai  # noqa: E402
import programmazione_mensile_aco as pma  # noqa: E402

VERSIONE = "0.2"
SOGLIA_DOC = 50            # documenti per richiesta: 10 CIG x 5 tipi, massimo deciso da Fabio il 2/12/2026
MIN_DOC = (5, 15)          # [S] minuti per documento (ipotesi dichiarata)
DOC_ELENCO = 3             # documenti di una richiesta «elenco»: piano ICT/migrazione, inventario cloud, registro contratti
TRENITALIA = "05403151003"


def unita(richieste, prog):
    """-> ({cf: [unità]}, {cf: anagrafica}). Unità = un CIG con i suoi tipi di documento; per A la richiesta intera."""
    rango = {c: i for i, c in enumerate(prog["ordine_campagne"])}
    per, info = collections.defaultdict(list), {}
    for x in richieste:
        if not x["calendario"]:
            continue
        info.setdefault(x["cf"], {k: x[k] for k in ("cf", "codice_ipa", "ente", "categoria", "dominio", "pec_da_trovare")})
        base = {"campagna": x["campagna"], "lettera": x["lettera"], "sotto": x["sotto"], "rc": rango.get(x["campagna"], 99),
                "sp": x["sotto_priorita"], "giro": x["giro"]}
        if x["cig"]:
            for c, imp in zip(x["cig"], x["importi_cig"]):
                per[x["cf"]].append(dict(base, cig=c, importo=imp, doc=x["n_documenti"], atomica=False))
        else:
            per[x["cf"]].append(dict(base, cig="", importo=x["importo"], doc=x["n_doc_cig"], atomica=True))
    for us in per.values():
        us.sort(key=lambda u: (u["rc"], u["sp"], u["giro"], -u["importo"]))
    return per, info


def richiesta(us, tipo):
    camps = sorted({u["campagna"] for u in us})
    c = camps[0] if len(camps) == 1 else "mista"
    return {"tipo": tipo, "campagna": c if c != "mista" else us[0]["campagna"], "mista": len(camps) > 1,
            "lettere": "".join(sorted({u["lettera"] for u in us})), "documenti": sum(u["doc"] for u in us),
            "cig": sum(1 for u in us if u["cig"]), "importo": round(sum(u["importo"] for u in us), 2),
            "rampa": "mista" if len(camps) > 1 else c}


def impacchetta(us, K, mescola=False):
    """Richieste aggregate: per (campagna, sotto-campagna) blocchi di K CIG (A: richiesta intera); mescola=True ignora
    le campagne (una richiesta di Accesso Civico Online appartiene a una sola campagna: servirebbe una campagna «mista»)."""
    gruppi = collections.OrderedDict()
    for u in us:
        gruppi.setdefault(("tutte",) if mescola else (u["campagna"], u["sotto"]), []).append(u)
    out = []
    for g in gruppi.values():
        out += [richiesta([u], "aggregata") for u in g if u["atomica"]]
        cc = [u for u in g if not u["atomica"]]
        out += [richiesta(cc[i:i + K], "aggregata") for i in range(0, len(cc), K)]
    return out


def sequenza(us, K=10, mescola=False, posti=None, elenco=False):
    """Sequenza di un ente: singola (1 documento del primo contratto), [elenco], aggregate. posti: richieste di dettaglio
    disponibili dopo la singola (e l'elenco): si tengono i contratti di importo maggiore che ci entrano, gli altri sono
    rinviati (o coperti dall'elenco). -> (richieste, unità rinviate o coperte solo dall'elenco)."""
    s0 = us[0]
    singola = {"tipo": "singola", "campagna": s0["campagna"], "mista": False, "lettere": s0["lettera"], "documenti": 1,
               "cig": 1 if s0["cig"] else 0, "importo": s0["importo"], "rampa": f"{s0['campagna']}:singola"}
    resto = [dict(u, doc=u["doc"] - 1) if i == 0 else u for i, u in enumerate(us)]
    resto = [u for u in resto if u["doc"] > 0]
    fuori = []
    if posti is not None:
        scelte = []
        for u in sorted(resto, key=lambda u: -u["importo"]):
            prova = scelte + [u]
            if len(impacchetta(sorted(prova, key=lambda v: (v["rc"], v["sp"], v["giro"], -v["importo"])), K, mescola)) <= posti:
                scelte = prova
            else:
                fuori.append(u)
        resto = sorted(scelte, key=lambda v: (v["rc"], v["sp"], v["giro"], -v["importo"]))
    seq = [singola]
    if elenco:
        seq.append({"tipo": "elenco", "campagna": s0["campagna"], "mista": False, "lettere": "", "documenti": DOC_ELENCO,
                    "cig": 0, "cig_elencati": len(fuori), "importo": round(sum(u["importo"] for u in fuori), 2),
                    "rampa": "elenco"})
    return seq + impacchetta(resto, K, mescola), fuori


def k_minimo(us, posti, mescola):
    """Minimo numero di CIG per richiesta perché le aggregate stiano in `posti`; None se non basta nessun K."""
    n = sum(1 for u in us if not u["atomica"]) or 1
    for K in list(range(10, 101)) + [n]:
        s, _ = sequenza(us, K, mescola)
        if len(s) - 1 <= posti:
            return K
    return None


def posti_dopo(gap, d0, giorni):
    """Richieste che entrano nei `giorni` del vincolo dopo una prima inviata al giorno d0 (0 = primo giorno)."""
    return 1 + (giorni - 1 - d0) // gap


def it(x):
    return f"{x:,}".replace(",", ".")


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    prog = cai.programma()
    pm = prog["programmazione_mensile"]
    MG, NM = pm["mese_giorni"], prog.get("vincolo_mesi", 4)
    G = MG * NM
    gap0 = max(pm["intervallo_giorni_per_ente"], prog["limiti"]["giorni_fra_richieste_per_ente"])
    camps = cai.campagne(prog)
    richieste, scarti, conti, ingressi, _, _ = cai.costruisci(prog, camps)
    ini = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    mese = lambda d: (d - ini).days // MG + 1  # noqa: E731
    U, info = unita(richieste, prog)
    # importi solo dei CIG: per A l'importo è il valore delle iniziative (convenzioni intere), non confrontabile
    importo_tot = {cf: sum(u["importo"] for u in us if u["cig"]) for cf, us in U.items()}

    # ---- A. regola attuale (stessa sequenza di programmazione_mensile_aco.py) e controllo del ricostruttore
    seq_pm = pma.sequenze(richieste, prog)
    d_pm = pma.simula_mensile(seq_pm, prog)
    base = {cf: sequenza(us)[0] for cf, us in U.items()}
    controllo = {"richieste_programmazione_mensile": sum(len(s) for s in seq_pm.values()),
                 "richieste_ricostruite": sum(len(s) for s in base.values()),
                 "documenti_programmazione_mensile": sum(x["documenti"] for s in seq_pm.values() for x in s),
                 "documenti_ricostruiti": sum(x["documenti"] for s in base.values() for x in s)}
    d0max = max((d_pm[(cf, 0)] - ini).days for cf in seq_pm)
    margine = 3
    P = {g: posti_dopo(g, d0max + margine, G) for g in (30, 15, 7)}
    oltre = sorted(cf for cf, s in base.items() if len(s) > P[gap0])

    def simula(seqs, gap_ente=None, nome=""):
        d = pma.simula_mensile(seqs, prog, gap_ente=gap_ente)
        righe = []
        for cf, s in seqs.items():
            for j, x in enumerate(s):
                righe.append(dict(x, cf=cf, data=d[(cf, j)], mese=mese(d[(cf, j)])))
        return righe

    def misura(nome, descr, righe, rinviati, coperti, note=""):
        per_ente = collections.defaultdict(list)
        for x in righe:
            per_ente[x["cf"]].append(x)
        fuori = [x for x in righe if x["mese"] > NM]
        enti_fuori = {x["cf"] for x in fuori} | {cf for cf, uu in rinviati.items() if uu}
        max30 = 0
        for cf, xx in per_ente.items():
            xx.sort(key=lambda x: x["data"])
            for i, x in enumerate(xx):
                tot = sum(y["documenti"] for y in xx[i:] if (y["data"] - x["data"]).days < 30)
                max30 = max(max30, tot)
        heavy = max(righe, key=lambda x: x["documenti"])
        doc_rinv = sum(u["doc"] for uu in rinviati.values() for u in uu)
        cig_elencati = sum(x.get("cig_elencati", 0) for x in righe)
        imp_oltre = sum(importo_tot[cf] for cf in oltre) or 1
        imp_dett_oltre = imp_oltre - sum(u["importo"] for cf in oltre for u in rinviati.get(cf, []) + coperti.get(cf, []) if u["cig"])
        fine = max(x["data"] for x in righe)
        gg = collections.Counter(x["data"] for x in righe)
        return {
            "nome": nome, "descrizione": descr, "nota": note,
            "richieste": len(righe), "documenti": sum(x["documenti"] for x in righe),
            "singole": sum(1 for x in righe if x["tipo"] == "singola"),
            "elenco": sum(1 for x in righe if x["tipo"] == "elenco"),
            "miste": sum(1 for x in righe if x.get("mista")),
            "max_richieste_ente": max(len(v) for v in per_ente.values()),
            "max_documenti_richiesta": heavy["documenti"], "ente_richiesta_piu_pesante": info[heavy["cf"]]["ente"].strip(),
            "ore_richiesta_piu_pesante": [round(heavy["documenti"] * m / 60, 1) for m in MIN_DOC],
            "richieste_oltre_soglia_doc": sum(1 for x in righe if x["documenti"] > SOGLIA_DOC),
            "enti_con_richieste_oltre_soglia_doc": len({x["cf"] for x in righe if x["documenti"] > SOGLIA_DOC}),
            "max_documenti_30_giorni_ente": max30,
            "fine": str(fine), "mese_finale": mese(fine),
            "enti_fuori": len(enti_fuori), "richieste_fuori": len(fuori),
            "documenti_fuori": sum(x["documenti"] for x in fuori) + doc_rinv,
            "documenti_rinviati": doc_rinv,
            "cig_rinviati": sum(1 for uu in rinviati.values() for u in uu if u["cig"]),
            "richieste_fase_2": sum(len(impacchetta(uu, 10)) for uu in rinviati.values() if uu),
            "cig_coperti_solo_da_elenco": cig_elencati,
            "importo_oltre_soglia_coperto_in_dettaglio_pct": round(100 * imp_dett_oltre / imp_oltre, 1),
            "giorno_piu_carico": {"data": str(gg.most_common(1)[0][0]), "pec": gg.most_common(1)[0][1]},
            "pec_mese": {m: sum(1 for x in righe if x["mese"] == m) for m in range(1, min(mese(fine), 12) + 1)},
        }, per_ente

    scen, esiti_ente = [], collections.defaultdict(dict)

    def scenario(nome, descr, fn, gap_oltre=None, note="", elenco=False):
        """elenco=True: i contratti esclusi dal dettaglio sono coperti dalla richiesta «elenco» (inviata nei 4 mesi),
        altrimenti sono rinviati a una fase 2 (fuori dal vincolo)."""
        seqs, rinv, cop = {}, {}, {}
        for cf, us in U.items():
            seqs[cf], rinv[cf], cop[cf] = base[cf], [], []
            if cf in oltre:
                seqs[cf], f = fn(us)
                (cop if elenco else rinv)[cf] = f
        ge = {cf: gap_oltre for cf in oltre} if gap_oltre else None
        righe = simula(seqs, ge, nome)
        m, per_ente = misura(nome, descr, righe, rinv, cop, note)
        scen.append(m)
        for cf in oltre:
            xx = per_ente[cf]
            esiti_ente[cf][nome] = {"richieste": len(xx), "max_doc": max(x["documenti"] for x in xx),
                                    "mese_finale": max(x["mese"] for x in xx),
                                    "doc_rinviati": sum(u["doc"] for u in rinv[cf]),
                                    "cig_solo_elenco": sum(1 for u in cop[cf] if u["cig"]),
                                    "cig_rinviati": sum(1 for u in rinv[cf] if u["cig"]),
                                    "miste": sum(1 for x in xx if x.get("mista"))}
        return m

    nota_mista = "richieste che mescolano campagne: in Accesso Civico Online una richiesta appartiene a una sola campagna (CAM-R03), servirebbe una campagna «mista» per ente"
    scenario("S0 attuale", f"prima singola, poi una aggregata ogni {gap0} giorni, 10 CIG e 5 tipi per richiesta", lambda us: sequenza(us))

    def aggrega(us, posti):
        """(i): fra «per campagna» (K minimo) e «mista» (CIG divisi in parti uguali) la sequenza con il carico massimo per
        richiesta più basso; a parità, quella per campagna (Accesso Civico Online non ha campagne miste)."""
        cand = []
        K = k_minimo(us, posti, False)
        if K:
            cand.append(sequenza(us, K, False))
        n = sum(1 for u in us if not u["atomica"]) or 1
        cand.append(sequenza(us, math.ceil(n / max(1, posti - sum(1 for u in us if u["atomica"]))), True))
        return min(cand, key=lambda c: max(x["documenti"] for x in c[0]))

    def s1(us):
        return aggrega(us, P[gap0] - 1)
    scenario("S1 (i) aggregazione", f"enti oltre soglia: più CIG per richiesta per stare in {P[gap0]} richieste (per campagna o mescolando le campagne, la soluzione con la richiesta più leggera)", s1, note=nota_mista)
    scenario("S2 (ii) 15 giorni", "enti oltre soglia: una richiesta ogni 15 giorni, 10 CIG per richiesta", lambda us: sequenza(us), 15)
    scenario("S2b (ii) 7 giorni", "enti oltre soglia: una richiesta ogni 7 giorni (minimo della piattaforma), 10 CIG per richiesta", lambda us: sequenza(us), 7)

    def s3(us):
        return aggrega(us, P[15] - 1)
    scenario("S3 (i)+(ii)", f"enti oltre soglia: ogni 15 giorni e più CIG per richiesta per stare in {P[15]} richieste (come S1)", s3, 15, note=nota_mista)
    scenario("S4 (iii) tetto", f"enti oltre soglia: nei 4 mesi solo i contratti di importo maggiore che entrano in {P[gap0] - 1} richieste aggregate da 10 CIG; il resto in una fase 2 (fuori dal vincolo)",
             lambda us: sequenza(us, posti=P[gap0] - 1))
    scenario("S5 (iv) elenco", f"enti oltre soglia: singola, poi una richiesta «elenco» ({DOC_ELENCO} documenti già esistenti), poi i contratti di importo maggiore in {P[gap0] - 2} richieste da 10 CIG",
             lambda us: sequenza(us, posti=P[gap0] - 2, elenco=True), elenco=True)
    scenario("S6 (ii)+(iii) 15 giorni e tetto", f"enti oltre soglia: ogni 15 giorni, i contratti di importo maggiore in {P[15] - 1} richieste da 10 CIG; il resto in una fase 2",
             lambda us: sequenza(us, posti=P[15] - 1), 15)
    scenario("S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto", f"enti oltre soglia: ogni 15 giorni; singola, «elenco», poi i contratti di importo maggiore in {P[15] - 2} richieste da 10 CIG; gli altri CIG solo nell'elenco",
             lambda us: sequenza(us, posti=P[15] - 2, elenco=True), 15, elenco=True)

    # ---- situazione attuale in dettaglio (S0)
    s0 = scen[0]
    righe0 = simula(base)
    pe0 = collections.defaultdict(list)
    for x in righe0:
        pe0[x["cf"]].append(x)
    per_mese = []
    for m in range(1, max(x["mese"] for x in righe0) + 1):
        xx = [x for x in righe0 if x["mese"] == m]
        per_mese.append({"mese": m, "dal": str(ini + dt.timedelta(days=MG * (m - 1))), "al": str(ini + dt.timedelta(days=MG * m - 1)),
                         "enti": len({x["cf"] for x in xx}), "pec": len(xx), "documenti": sum(x["documenti"] for x in xx)})
    cat = {}
    for k in sorted({i["categoria"] for i in info.values()}):
        cc = [cf for cf in U if info[cf]["categoria"] == k]
        fu = [cf for cf in cc if max(x["mese"] for x in pe0[cf]) > NM]
        cat[pma.CATEGORIE.get(k, k)] = {
            "enti": len(cc), "richieste": sum(len(pe0[cf]) for cf in cc), "documenti": sum(x["documenti"] for cf in cc for x in pe0[cf]),
            "enti_fuori": len(fu), "richieste_fuori": sum(1 for cf in cc for x in pe0[cf] if x["mese"] > NM),
            "documenti_fuori": sum(x["documenti"] for cf in cc for x in pe0[cf] if x["mese"] > NM)}
    ist = dict(sorted(collections.Counter(len(s) for s in pe0.values()).items()))

    # ---- C. criticità
    amb = yaml.safe_load((R / "config/ambito_soggettivo.yaml").read_text(encoding="utf-8"))
    schede = amb.get("enti") or {}

    def scheda_ente(cf):
        s0e = pe0.get(cf, [])
        us = U.get(cf, [])
        return {"cf": cf, "ente": (info.get(cf) or {}).get("ente", "").strip(), "categoria": (info.get(cf) or {}).get("categoria", ""),
                "campagne": "".join(sorted({u["lettera"] for u in us})), "cig": sum(1 for u in us if u["cig"]),
                "importo": round(sum(u["importo"] for u in us if u["cig"])), "richieste": len(s0e), "documenti": sum(x["documenti"] for x in s0e),
                "mese_finale": max((x["mese"] for x in s0e), default=0), "oltre_soglia": cf in oltre,
                "esiti": esiti_ente.get(cf, {})}
    coda = sorted(U, key=lambda cf: (-len(pe0[cf]), -sum(x["documenti"] for x in pe0[cf]), cf))[:20]
    rischio = []
    for cf, sc in schede.items():
        ag = (sc or {}).get("analisi_giuridica") or {}
        if not ag:
            continue
        r = scheda_ente(cf) | {"denominazione": sc.get("denominazione", ""), "conclusione": ag.get("conclusione"),
                               "rischio_diniego": ag.get("rischio_diniego"), "nota": ag.get("nota", "")}
        if cf in U or ag.get("conclusione") == "esclusa":
            rischio.append(r)
    rischio_cf = {r["cf"]: r for r in rischio}
    # esclusi dalle campagne (scarti): per ente, con motivo
    esc = collections.defaultdict(lambda: {"unita": 0, "importo": 0.0, "motivo": "", "ente": "", "campagne": set()})
    lacune = ("cf non in IndicePA", "senza codice fiscale")
    visti = set()   # per A una voce per tipo di documento della stessa iniziativa, e lo stesso CIG in B e D: l'importo si conta una volta
    for s in scarti:
        if s["motivo"].startswith(lacune):
            continue
        e = esc[s["cf"]]
        e["unita"] += 1
        k = (s["cf"], str(s.get("unita", "")).split(":")[0])   # 0.2: un CIG scartato in più campagne (B e D) conta una volta
        if k not in visti:
            visti.add(k)
            e["importo"] += float(s.get("importo") or 0)
        e["motivo"] = s["motivo"].split(":")[0]
        e["ente"] = s["ente"].strip()
        e["campagne"].add(s["campagna"].split("-")[2])
    esclusi = sorted(({"cf": cf, "ente": v["ente"], "motivo": v["motivo"], "voci": v["unita"], "importo": round(v["importo"]),
                       "campagne": "".join(sorted(x.upper() for x in v["campagne"]))} for cf, v in esc.items()),
                     key=lambda r: -r["importo"])
    for r in esclusi:   # voci scartate delle società escluse dall'analisi giuridica
        if r["cf"] in rischio_cf:
            rischio_cf[r["cf"]] |= {"voci_escluse": r["voci"], "importo_escluso": r["importo"], "motivo_escluso": r["motivo"]}
    per_motivo = collections.defaultdict(lambda: {"enti": 0, "voci": 0, "importo": 0})
    for r in esclusi:
        per_motivo[r["motivo"]]["enti"] += 1
        per_motivo[r["motivo"]]["voci"] += r["voci"]
        per_motivo[r["motivo"]]["importo"] += r["importo"]
    senza_pec = sorted(({"cf": cf, "ente": i["ente"].strip(), "categoria": i["categoria"], "richieste": len(pe0[cf]),
                         "documenti": sum(x["documenti"] for x in pe0[cf]), "cig": sum(1 for u in U[cf] if u["cig"]),
                         "importo": round(importo_tot[cf])} for cf, i in info.items() if i["pec_da_trovare"]),
                       key=lambda r: -r["importo"])

    rie = {
        "formato": "spesaict.accesso-civico-vincolo-mesi/1", "versione": VERSIONE, "data": data,
        "parametri": {"vincolo_mesi": NM, "giorni_vincolo": G, "mese_giorni": MG, "intervallo_giorni_per_ente": gap0,
                      "giorni_invio": prog["limiti"]["giorni_invio"], "escludi_festivi": prog["limiti"].get("escludi_festivi", True),
                      "niente_vigilia_festivi": prog["limiti"].get("niente_vigilia_festivi"), "pausa_agosto": prog["limiti"].get("pausa_agosto"),
                      "casella": prog["casella"], "inizio_ipotetico": str(ini), "fine_vincolo": str(ini + dt.timedelta(days=G - 1)),
                      "ultima_singola_giorno": d0max, "margine_giorni": margine,
                      "richieste_nei_4_mesi_per_intervallo": P, "soglia_documenti_richiesta": SOGLIA_DOC,
                      "minuti_per_documento_S": MIN_DOC, "documenti_richiesta_elenco": DOC_ELENCO,
                      "definizione_oltre_soglia": f"enti con più di {P[gap0]} richieste nella sequenza attuale (non entrano nei {NM} mesi con {gap0} giorni)"},
        "controllo_ricostruzione": controllo,
        "attuale": {"enti": len(U), "richieste": s0["richieste"], "documenti": s0["documenti"], "cig": sum(1 for us in U.values() for u in us if u["cig"]),
                    "importo": round(sum(importo_tot.values())), "fine": s0["fine"], "mese_finale": s0["mese_finale"],
                    "enti_fuori": s0["enti_fuori"], "richieste_fuori": s0["richieste_fuori"], "documenti_fuori": s0["documenti_fuori"],
                    "enti_oltre_soglia": len(oltre), "richieste_enti_oltre_soglia": sum(len(base[cf]) for cf in oltre),
                    "documenti_enti_oltre_soglia": sum(x["documenti"] for cf in oltre for x in base[cf]),
                    "importo_enti_oltre_soglia": round(sum(importo_tot[cf] for cf in oltre)),
                    "istogramma_richieste_per_ente": ist, "per_mese": per_mese, "per_categoria": cat,
                    "oltre_soglia_per_categoria": dict(collections.Counter(pma.CATEGORIE.get(info[cf]["categoria"], info[cf]["categoria"]) for cf in oltre))},
        "scenari": scen,
        "criticita": {"trenitalia": scheda_ente(TRENITALIA) | {"unita_per_campagna": dict(collections.Counter(u["lettera"] for u in U.get(TRENITALIA, [])))},
                      "coda_lunga": [scheda_ente(cf) for cf in coda], "analisi_giuridica": rischio,
                      "esclusi_per_motivo": dict(per_motivo), "esclusi": esclusi[:40], "esclusi_totale": len(esclusi),
                      "senza_pec": senza_pec},
        "ingressi": ingressi,
    }
    out = R / f"esiti/{data}/accesso-civico/vincolo-4-mesi"
    out.mkdir(parents=True, exist_ok=True)
    (out / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
    campi = ["nome", "richieste", "documenti", "singole", "elenco", "miste", "max_richieste_ente", "max_documenti_richiesta",
             "richieste_oltre_soglia_doc", "max_documenti_30_giorni_ente", "fine", "mese_finale", "enti_fuori", "richieste_fuori",
             "documenti_fuori", "cig_rinviati", "cig_coperti_solo_da_elenco", "importo_oltre_soglia_coperto_in_dettaglio_pct", "descrizione"]
    with open(out / "scenari.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, campi, extrasaction="ignore")
        w.writeheader()
        w.writerows(scen)
    nomi = [s["nome"] for s in scen]
    with open(out / "enti-oltre-soglia.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cf", "ente", "categoria", "campagne", "cig", "importo", "richieste_attuali", "documenti", "mese_finale_attuale"]
                   + [f"{n.split()[0]}_{k}" for n in nomi[1:] for k in ("richieste", "max_doc", "mese_finale", "doc_rinviati")])
        for cf in sorted(oltre, key=lambda c: -len(base[c])):
            s = scheda_ente(cf)
            w.writerow([cf, s["ente"], s["categoria"], s["campagne"], s["cig"], s["importo"], s["richieste"], s["documenti"], s["mese_finale"]]
                       + [esiti_ente[cf][n][k] for n in nomi[1:] for k in ("richieste", "max_doc", "mese_finale", "doc_rinviati")])
    for nome, rr in (("senza-pec.csv", senza_pec), ("esclusi.csv", esclusi)):
        with open(out / nome, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, list(rr[0]))
            w.writeheader()
            w.writerows(rr)
    print(f"controllo {controllo}")
    print(f"attuale: {len(U)} enti, {s0['richieste']} richieste, {s0['documenti']} documenti, fine {s0['fine']} (mese {s0['mese_finale']}); "
          f"fuori dai {NM} mesi: {s0['enti_fuori']} enti, {s0['richieste_fuori']} richieste, {s0['documenti_fuori']} documenti; "
          f"oltre soglia {len(oltre)} enti; posti {P}; ultima singola giorno {d0max}")
    for s in scen:
        print(f"  {s['nome']}: {s['richieste']} rich., {s['documenti']} doc., max/ente {s['max_richieste_ente']}, max doc/rich {s['max_documenti_richiesta']} "
              f"(>{SOGLIA_DOC}: {s['richieste_oltre_soglia_doc']}), max doc 30gg {s['max_documenti_30_giorni_ente']}, mese finale {s['mese_finale']}, "
              f"fuori {s['enti_fuori']} enti/{s['documenti_fuori']} doc, miste {s['miste']}, importo dett. {s['importo_oltre_soglia_coperto_in_dettaglio_pct']} %")
    print("uscite in", out.relative_to(R))


if __name__ == "__main__":
    main()
