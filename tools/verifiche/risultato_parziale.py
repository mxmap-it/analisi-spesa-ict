#!/usr/bin/env python3
"""Risultato parziale per giurisdizione: certo, incerto, intervalli, cosa sblocca l'accesso civico (#78).

Versione 0.1 (7/12/2026). 0.2 (7/12/2026, rendiconto 1.1): motivi per cui un incerto è fuori dalle campagne presi
dagli esiti (scarti delle campagne, incerti fuori elenco di tools/verifiche/incerti_fuori_elenco.py, PNRR, periodo);
spiegazione dei 1.730 CIG del rendiconto 1.0 (§ 6.3) rifatta dallo stato finale attuale e dalle campagne della 1.0
(lette da git, commit d9160921); stato finale ufficiale lavoro/imbuto/stati-finali.csv.gz come ingresso predefinito.

Perché: il rendiconto del risultato parziale (#78) deve dire quanta spesa ICT/cloud è attribuita con certezza
a IT / UE / extra-UE, quanta resta incerta e con quale forbice, e quanto dell'incerto è coperto dalle campagne
di accesso civico A-E. Questo strumento non classifica nulla: rilegge lo stato finale per CIG prodotto da
`tools/verifiche/imbuto_spostamenti.py` (tabella unica dei livelli) e lo incrocia con:
  - `lavoro/imbuto/ict.csv` (imbuto 0.3.4): giurisdizione del marchio riconosciuto e sotto-gruppo PSN del residuo;
  - le richieste delle campagne di accesso civico (`esiti/*/accesso-civico/campagne/richieste.csv.gz`, ultimo).

Definizioni (euro al netto dei massimali, come nella tabella unica):
  certo    = cloud-certo (giurisdizione del prodotto), dc-proprio e inhouse-certo (IT per decisione di Fabio 20/11/2026);
  incerto  = incerto-marchio (marchio noto: la giurisdizione è quella del marchio SE il contratto è cloud)
             + incerto-s6 (residuo: prodotto ignoto; il sotto-gruppo PSN è M2);
  forbice  = per ogni giurisdizione, minimo = certo; massimo = certo + incerto con quel marchio + incerto di
             giurisdizione ignota (tutto l'ignoto attribuito a quella giurisdizione): è un limite, non una stima.

Uso:
  IMBUTO_STATI_FINALI=<stati-finali.csv.gz> python3 tools/verifiche/risultato_parziale.py AAAA-MM-GG
Uscite: esiti/<data>/risultato-parziale/{riepilogo.json, riepilogo.md}
        sito/static/img/risultato-parziale/forbice.svg (grafico della forbice dal 2024)
"""
import collections
import csv
import glob
import gzip
import hashlib
import io
import json
import os
import sys
from datetime import date

VERSIONE = "0.2"
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GIORNO = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
SF = os.environ.get("IMBUTO_STATI_FINALI", os.path.join(R, "lavoro/imbuto/stati-finali.csv.gz"))
ICT = os.environ.get("IMBUTO_ICT", os.path.join(R, "lavoro/imbuto/ict.csv"))
OUT = os.path.join(R, "esiti", GIORNO, "risultato-parziale")
csv.field_size_limit(10**9)


def ultimo(pattern):
    fs = sorted(glob.glob(os.path.join(R, pattern)))
    return fs[-1] if fs else None


SPOST = ultimo("esiti/*/imbuto/spostamenti/riepilogo.json")
CAMP = os.environ.get("CAMPAGNE_RICHIESTE") or ultimo("esiti/*/accesso-civico/campagne/richieste.csv.gz")
# Elenco unico dei documenti mancanti dopo L0-L6 (ingresso della campagna D): serve a dire perché un incerto non è in campagna.
ELENCO = os.environ.get("ELENCO_MANCANTI") or ultimo("esiti/*/accesso-civico/elenco-mancanti.csv.gz")
SOGLIA_CAMPAGNE = 5000  # importo minimo dei CIG nelle campagne (decisione di Fabio del 2/12/2026)
FUORI = os.environ.get("INCERTI_FUORI_ELENCO") or ultimo("esiti/*/accesso-civico/incerti-fuori-elenco.csv.gz")
SCARTI = os.path.join(os.path.dirname(CAMP), "scarti.csv") if CAMP else None
PNRR = os.path.join(R, "report/metodo/pnrr-contratti-v3.csv")
# Rendiconto 1.0: le campagne di allora (stesso percorso, commit d9160921) per spiegare i 1.730 CIG del § 6.3.
COMMIT_10 = "d9160921"
CAMP_10 = "esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz"
NOME_MOTIVO = {
    "via6-senza-esito": "letti dalla via 6 senza esito sull'asse cloud, atto non trovato",
    "marchio-fuori-convenzioni": "marchio noto comprato fuori dalle convenzioni, mai cercato contratto per contratto",
    "via6-proposta-ict-non-cloud": "via 6 «ICT non cloud» non controvalidata (revisione C1-C4)",
    "via6-non-ict-non-applicato": "via 6 «non ICT» con CPV ICT o segnali cloud nel testo (la regola non si applica)",
    "via6-proposta-cloud": "via 6 «cloud» non controvalidata",
    "residuo-dopo-ingresso": "entrati nel residuo dopo l'ingresso L0-L6 (imbuto 0.3.4)",
    "atto-trovato-da-leggere": "documento che cita il CIG già trovato (L0-L6): si legge, non si chiede",
}
LETTERA = {"cmp-ict-a-convenzioni-documenti": "A", "cmp-ict-b-convenzioni-acquisti": "B",
           "cmp-ict-c-psn-progetti": "C", "cmp-ict-d-contratti-incerti": "D", "cmp-ict-e-pnrr-residuo": "E"}
CERTI = ("cloud-certo", "dc-proprio", "inhouse-certo")
INCERTI = ("incerto-marchio", "incerto-s6")
GIUR = ("IT", "UE", "EXTRA-UE")


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for b in iter(lambda: x.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rel(f):
    return os.path.relpath(f, R)


def periodo(anno):
    return "2020-2023" if int(anno or 0) <= 2023 else "dal-2024"


def giur(g):
    g = (g or "").strip().upper().replace("EXTRA UE", "EXTRA-UE")
    return g if g in GIUR else ""


# 1. Dall'imbuto: giurisdizione del marchio e sotto-gruppo PSN (solo per i CIG che li hanno).
marchio, psn, gruppo_s6 = {}, set(), {}
with open(ICT, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        g = giur(r["giurisdizione"])
        if g:
            marchio[r["cig"]] = g
        if r["giurisdizione"] == "incerto-servizio-psn":
            psn.add(r["cig"])
        if r["strato"].startswith("S6"):
            gruppo_s6[r["cig"]] = (r["gruppo"] or "").split("-")[0]

# 2. Campagne: CIG -> lettera della campagna (un CIG sta in una sola campagna).
camp = {}
if CAMP:
    with gzip.open(CAMP, "rt", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for c in (r["cig"] or "").split():
                camp.setdefault(c, LETTERA.get(r["campagna"], r["campagna"]))

elenco = set()
if ELENCO:
    with gzip.open(ELENCO, "rt", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["cig"]:
                elenco.add(r["cig"])


fuori_elenco = {}
if FUORI:
    with gzip.open(FUORI, "rt", encoding="utf-8", newline="") as f:
        fuori_elenco = {r["cig"]: r["motivo"] for r in csv.DictReader(f)}
scarti = {}
if SCARTI and os.path.exists(SCARTI):
    with open(SCARTI, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if len(r["unita"]) == 10 and r["unita"].isalnum():
                scarti.setdefault(r["unita"], r["motivo"].split(":")[0].split("[")[0].strip())
pnrr = set()
if os.path.exists(PNRR):
    with open(PNRR, encoding="utf-8", newline="") as f:
        pnrr = {r["cig"] for r in csv.DictReader(f) if r["misura"] in ("1.1", "1.2")}


def perche_fuori(cig, lordi, anno):
    """Perché un incerto non è in nessuna campagna (dagli esiti, nell'ordine)."""
    if lordi < SOGLIA_CAMPAGNE:
        return "sotto 5.000 euro (soglia delle campagne)"
    if cig in scarti:
        return "escluso dalle campagne per ambito soggettivo o recapito (scarti.csv)"
    if cig in elenco:
        return "in elenco mancanti, non in campagna (regola della campagna)"
    if cig in fuori_elenco:
        m = fuori_elenco[cig]
        return "atto già trovato, da leggere (L4)" if m == "atto-trovato-da-leggere" else f"fuori elenco ({m}), non in campagna"
    if cig in pnrr:
        return "PNRR 1.1/1.2 non nella campagna E"
    if lordi < 40000:
        return "da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG)"
    if int(anno or 0) < 2024:
        return "2020-2023 da 40.000 euro: non chiesti (massimali e licenze non verificati)"
    return "da 40.000 euro, dal 2024, non in elenco e non nella fonte F"


def campagne_10():
    """CIG nelle campagne del rendiconto 1.0 (git show COMMIT_10:CAMP_10); None se git non le ha."""
    import subprocess
    try:
        b = subprocess.run(["git", "-C", R, "show", f"{COMMIT_10}:{CAMP_10}"], capture_output=True, check=True).stdout
    except Exception:
        return None
    out = set()
    for r in csv.DictReader(io.StringIO(gzip.decompress(b).decode("utf-8"))):
        out |= set((r["cig"] or "").split())
    return out


C10 = campagne_10()
SPIEGA = collections.defaultdict(lambda: [0, 0.0])


# 3. Stato finale per CIG.
T = collections.defaultdict(lambda: [0, 0.0])


def add(*k, e):
    T[k][0] += 1
    T[k][1] += e


with gzip.open(SF, "rt", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        st, per, e = r["stato"], periodo(r["anno"]), float(r["euro_netti"] or 0)
        add(per, "stato", st, e=e)
        # I 1.730 del rendiconto 1.0: incerti allora (oggi incerti o tolti dalla regola PER), dal 2024, da 40.000 euro,
        # fuori dall'elenco e dalle campagne della 1.0.
        if (C10 is not None and per == "dal-2024" and (st in INCERTI or r["livello"] == "PER")
                and float(r["euro_lordi"] or 0) >= 40000 and r["cig"] not in elenco and r["cig"] not in C10):
            if r["livello"] == "PER":
                k = "non ICT: tolti dalla regola di perimetro via 6 + CPV (config/perimetro_via6.yaml)"
            elif r["cig"] in fuori_elenco:
                k = NOME_MOTIVO.get(fuori_elenco[r["cig"]], fuori_elenco[r["cig"]])
            elif r["cig"] in pnrr:
                k = "PNRR 1.1/1.2: residuo della campagna E (ricerca in rete prima)"
            else:
                k = "altro"
            ora = camp.get(r["cig"], "nessuna") if st in INCERTI else "-"
            SPIEGA[(k, ora)][0] += 1
            SPIEGA[(k, ora)][1] += e
        if st in CERTI:
            # datacenter dell'ente e in-house: IT per decisione di Fabio del 20/11/2026 (anche se la riga non lo scrive)
            g = giur(r["giurisdizione"]) or ("IT" if st in ("dc-proprio", "inhouse-certo") else "non determinata")
            add(per, "certo", st, g, e=e)
        elif st in INCERTI:
            gruppo = "psn" if (st == "incerto-s6" and r["cig"] in psn) else st
            g = marchio.get(r["cig"], "ignota")
            add(per, "incerto", gruppo, g, e=e)
            c = camp.get(r["cig"], "nessuna")
            add(per, "campagna", gruppo, c, e=e)
            if c == "nessuna":
                motivo = perche_fuori(r["cig"], float(r["euro_lordi"] or 0), r["anno"])
                add(per, "fuori-campagna", gruppo, motivo, e=e)
                if gruppo == "incerto-s6":
                    add(per, "fuori-campagna-s6-gruppo", motivo, gruppo_s6.get(r["cig"], "?"), e=e)
        elif r["cig"] in camp:
            add(per, "campagna-altri-stati", st, camp[r["cig"]], e=e)


def v(*k):
    n, e = T.get(k, (0, 0.0))
    return {"cig": n, "euro_netti": round(e, 2)}


def tot(prefix, filtro=lambda k: True):
    n = e = 0
    for k, (a, b) in T.items():
        if k[:len(prefix)] == prefix and filtro(k):
            n += a
            e += b
    return {"cig": n, "euro_netti": round(e, 2)}


ris = {"formato": "spesaict.risultato-parziale/1", "versione": VERSIONE, "data": GIORNO,
       "strumento": "tools/verifiche/risultato_parziale.py",
       "ingressi": {"stati_finali": {"file": rel(SF), "sha256": sha(SF)},
                    "ict": {"file": rel(ICT), "sha256": sha(ICT)},
                    "spostamenti": {"file": rel(SPOST), "sha256": sha(SPOST)} if SPOST else None,
                    "campagne_richieste": {"file": rel(CAMP), "sha256": sha(CAMP)} if CAMP else None,
                    "elenco_mancanti": {"file": rel(ELENCO), "sha256": sha(ELENCO)} if ELENCO else None,
                    "incerti_fuori_elenco": {"file": rel(FUORI), "sha256": sha(FUORI)} if FUORI else None,
                    "scarti_campagne": {"file": rel(SCARTI), "sha256": sha(SCARTI)} if SCARTI and os.path.exists(SCARTI) else None,
                    "campagne_rendiconto_1_0": {"file": f"{COMMIT_10}:{CAMP_10}"} if C10 is not None else None},
       "spiegazione_1730_rendiconto_1_0": [{"motivo": k[0], "campagna_oggi": k[1], "cig": v[0], "euro_netti": round(v[1], 2)}
                                           for k, v in sorted(SPIEGA.items(), key=lambda x: -x[1][1])],
       "periodi": {}}
for per in ("dal-2024", "2020-2023"):
    stati = {st: v(per, "stato", st) for st in sorted({k[2] for k in T if k[0] == per and k[1] == "stato"})}
    ict_tot = tot((per, "stato"), lambda k: k[2] not in ("fuori-misura", "escluso-non-ict"))
    certo = {g: tot((per, "certo"), lambda k, g=g: k[3] == g) for g in GIUR + ("non determinata",)}
    certo_cloud_esterno = {g: v(per, "certo", "cloud-certo", g) for g in GIUR + ("non determinata",)}
    incerto = {grp: {g: v(per, "incerto", grp, g) for g in GIUR + ("ignota",)}
               for grp in ("incerto-marchio", "psn", "incerto-s6")}
    ignota = tot((per, "incerto"), lambda k: k[3] == "ignota")["euro_netti"]
    forbice = {}
    for g in GIUR:
        mn = certo[g]["euro_netti"]
        con_marchio = tot((per, "incerto"), lambda k, g=g: k[3] == g)["euro_netti"]
        forbice[g] = {"minimo": round(mn, 2), "massimo": round(mn + con_marchio + ignota, 2),
                      "incerto_con_marchio": round(con_marchio, 2)}
    campagne = {grp: {c: v(per, "campagna", grp, c) for c in ("A", "B", "C", "D", "E", "nessuna")}
                for grp in ("incerto-marchio", "psn", "incerto-s6")}
    altri = {st: {c: v(per, "campagna-altri-stati", st, c) for c in ("B", "C", "D", "E")}
             for st in sorted({k[2] for k in T if k[0] == per and k[1] == "campagna-altri-stati"})}
    fuori = {grp: {k[3]: v(*k) for k in sorted(T) if k[:3] == (per, "fuori-campagna", grp)}
             for grp in ("incerto-marchio", "psn", "incerto-s6")}
    fuori_s6 = collections.defaultdict(dict)
    for k in sorted(T):
        if k[:2] == (per, "fuori-campagna-s6-gruppo"):
            fuori_s6[k[2]][k[3]] = v(*k)
    ris["periodi"][per] = {"incerti_fuori_campagna_perche": fuori, "residuo_s6_fuori_campagna_per_gruppo": fuori_s6, "stati": stati, "ict_s3_s6_dopo_i_livelli": ict_tot, "certo": certo,
                           "certo_cloud_esterno": certo_cloud_esterno, "incerto": incerto,
                           "incerto_giurisdizione_ignota_euro": round(ignota, 2), "forbice": forbice,
                           "campagne_su_incerti": campagne, "campagne_su_altri_stati": altri}

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "riepilogo.json"), "w", encoding="utf-8") as f:
    json.dump(ris, f, ensure_ascii=False, indent=1, sort_keys=True)
    f.write("\n")


def m(x):
    return f"{x / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


L = [f"# Risultato parziale per giurisdizione — {GIORNO}", "",
     f"Strumento `tools/verifiche/risultato_parziale.py` {VERSIONE}. Euro al netto dei massimali, milioni.", "",
     "| ingresso | file | sha256 |", "|---|---|---|"]
for k, x in ris["ingressi"].items():
    if x:
        L.append(f"| {k} | `{x['file']}` | `{x.get('sha256', '(git)')}` |")
for per, P in ris["periodi"].items():
    L += ["", f"## {per}", "", "| giurisdizione | certo (cloud esterno + datacenter dell'ente + in-house) | di cui cloud esterno | incerto con marchio di questa giurisdizione | massimo (tutto l'ignoto qui) |",
          "|---|---:|---:|---:|---:|"]
    for g in GIUR:
        L.append(f"| {g} | {m(P['certo'][g]['euro_netti'])} | {m(P['certo_cloud_esterno'][g]['euro_netti'])} | "
                 f"{m(P['forbice'][g]['incerto_con_marchio'])} | {m(P['forbice'][g]['massimo'])} |")
    L.append(f"| non determinata | {m(P['certo']['non determinata']['euro_netti'])} | {m(P['certo_cloud_esterno']['non determinata']['euro_netti'])} | | |")
    L += [f"", f"Incerto di giurisdizione ignota: {m(P['incerto_giurisdizione_ignota_euro'])}. ICT S3-S6 dopo i livelli: "
          f"{P['ict_s3_s6_dopo_i_livelli']['cig']} CIG, {m(P['ict_s3_s6_dopo_i_livelli']['euro_netti'])}.", "",
          "| incerto | IT | UE | EXTRA-UE | ignota |", "|---|---:|---:|---:|---:|"]
    for grp, d in P["incerto"].items():
        L.append(f"| {grp} | " + " | ".join(f"{m(d[g]['euro_netti'])} ({d[g]['cig']})" for g in GIUR + ("ignota",)) + " |")
    L += ["", "| incerto coperto dalle campagne | A | B | C | D | E | nessuna |", "|---|---:|---:|---:|---:|---:|---:|"]
    for grp, d in P["campagne_su_incerti"].items():
        L.append(f"| {grp} | " + " | ".join(f"{m(d[c]['euro_netti'])} ({d[c]['cig']})" for c in ("A", "B", "C", "D", "E", "nessuna")) + " |")
    L += ["", "| incerto fuori dalle campagne | perché | CIG | M€ |", "|---|---|---:|---:|"]
    for grp, d in P["incerti_fuori_campagna_perche"].items():
        for motivo, x in d.items():
            L.append(f"| {grp} | {motivo} | {x['cig']} | {m(x['euro_netti'])} |")
    L += ["", "| residuo S6 fuori dalle campagne | gruppo | CIG | M€ |", "|---|---|---:|---:|"]
    for motivo, d in P["residuo_s6_fuori_campagna_per_gruppo"].items():
        for gr, x in d.items():
            L.append(f"| {motivo} | {gr} | {x['cig']} | {m(x['euro_netti'])} |")
L += ["", "## I 1.730 CIG del rendiconto 1.0 (§ 6.3): perché erano fuori e dove sono oggi", "",
      "| motivo | campagna oggi | CIG | M€ |", "|---|---|---:|---:|"]
for x in ris["spiegazione_1730_rendiconto_1_0"]:
    L.append(f"| {x['motivo']} | {x['campagna_oggi']} | {x['cig']} | {m(x['euro_netti'])} |")
with open(os.path.join(OUT, "riepilogo.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))


# 4. Grafico della forbice dal 2024 (stessi colori della mappa dell'imbuto).
def it(x, d=2):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def svg_forbice(P):
    W, X0, LW = 1000, 150, 800
    mx = max(P["forbice"][g]["massimo"] for g in GIUR)
    col = {"IT": "#2e7d32", "UE": "#1f5fa8", "EXTRA-UE": "#b3261e"}
    chiaro = {"IT": "#a5d0a7", "UE": "#a3bfe3", "EXTRA-UE": "#e9a7a2"}  # stessa tinta, più chiara (niente trasparenze)
    nome = {"IT": "Italia", "UE": "UE", "EXTRA-UE": "extra-UE"}
    F = "'Titillium Web', 'Segoe UI', Arial, sans-serif"
    o = [f'<text x="20" y="26" font-size="15" font-weight="bold" fill="#1a1a1a">Forbice per giurisdizione dal 2024, miliardi di euro al netto dei massimali</text>']
    y = 50
    for g in ("EXTRA-UE", "UE", "IT"):
        f = P["forbice"][g]
        a, b, c = f["minimo"], f["incerto_con_marchio"], f["massimo"] - f["minimo"] - f["incerto_con_marchio"]
        x = X0
        o.append(f'<text x="{X0 - 12}" y="{y + 23}" font-size="14" font-weight="bold" fill="#1a1a1a" text-anchor="end">{nome[g]}</text>')
        for val, fill, bordo in ((a, col[g], "none"), (b, chiaro[g], "none"), (c, "#eef0f2", "#9aa5ad")):
            w = LW * val / mx
            if w > 0.5:
                o.append(f'<rect x="{x:.1f}" y="{y}" width="{max(w - 2, 0.5):.1f}" height="34" rx="3" fill="{fill}" stroke="{bordo}" stroke-dasharray="4 3"/>')
            x += w
        o.append(f'<text x="{X0}" y="{y + 52}" font-size="13" fill="#1a1a1a">certo {it(a / 1e9)} · con marchio {nome[g]}, cloud da accertare {it(b / 1e9)} · massimo {it(f["massimo"] / 1e9)}</text>')
        y += 78
    lg = [("#5b6770", "none", "certo (minimo)"), ("#b8c0c6", "none", "incerto con marchio di quella giurisdizione"),
          ("#eef0f2", "#9aa5ad", "incerto di giurisdizione ignota (lo stesso per le tre righe)")]
    x = 20
    for fill, bordo, t in lg:
        o.append(f'<rect x="{x}" y="{y + 4}" width="14" height="14" fill="{fill}" stroke="{bordo}"/><text x="{x + 20}" y="{y + 16}" font-size="13" fill="#1a1a1a">{t}</text>')
        x += 20 + 7.2 * len(t) + 24
    H = y + 30
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" '
            f'aria-label="Forbice per giurisdizione dal 2024" font-family="{F}"><title>Forbice per giurisdizione dal 2024</title>'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + "".join(o) + "</svg>\n")


IMG = os.path.join(R, "sito/static/img/risultato-parziale")
os.makedirs(IMG, exist_ok=True)
with open(os.path.join(IMG, "forbice.svg"), "w", encoding="utf-8") as f:
    f.write(svg_forbice(ris["periodi"]["dal-2024"]))
