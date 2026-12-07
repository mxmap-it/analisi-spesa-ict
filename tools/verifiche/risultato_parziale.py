#!/usr/bin/env python3
"""Risultato parziale per giurisdizione: certo, incerto, intervalli, cosa sblocca l'accesso civico (#78).

Versione 0.1 (7/12/2026). 0.2 (7/12/2026, rendiconto 1.1): motivi per cui un incerto è fuori dalle campagne presi
dagli esiti (scarti delle campagne, incerti fuori elenco di tools/verifiche/incerti_fuori_elenco.py, PNRR, periodo);
spiegazione dei 1.730 CIG del rendiconto 1.0 (§ 6.3) rifatta dallo stato finale attuale e dalle campagne della 1.0
(lette da git, commit d9160921); stato finale ufficiale lavoro/imbuto/stati-finali.csv.gz come ingresso predefinito.
0.3 (7/12/2026, rendiconto 1.2): sette grafici SVG statici con i loro dati in CSV (sezione 5): forbice, composizione
del certo e dell'incerto, primi produttori cloud, anni, tipo di ente (IndicePA), classi di importo, copertura delle
campagne; enti con almeno un contratto cloud certo per giurisdizione. Nuovi ingressi: lavoro/inhouse/cig-cf.csv.gz
(codice fiscale della stazione appaltante), IndicePA del mirror (tipologia ISTAT) e le categorie di ente di
config/accesso-civico/campagne-ict.yaml (le stesse delle campagne).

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
        sito/static/img/risultato-parziale/*.svg (grafici, dal 2024)
        sito/static/dati/risultato-parziale/grafici/*.csv (dati di ciascun grafico)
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

VERSIONE = "0.3"
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GIORNO = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
SF = os.environ.get("IMBUTO_STATI_FINALI", os.path.join(R, "lavoro/imbuto/stati-finali.csv.gz"))
ICT = os.environ.get("IMBUTO_ICT", os.path.join(R, "lavoro/imbuto/ict.csv"))
OUT = os.path.join(R, "esiti", GIORNO, "risultato-parziale")
CF = os.environ.get("CIG_CF", os.path.join(R, "lavoro/inhouse/cig-cf.csv.gz"))
IPA = os.path.join(R, "archivio/mirror/indicepa.gov.it/ipa-dati/dataset/502ff370-1b2c-4310-94c7-f39ceb7500e3/resource/"
                   "3ed63523-ff9c-41f6-a6fe-980f3d9e501f/download/amministrazioni.txt")
PROG_CAMP = os.path.join(R, "config/accesso-civico/campagne-ict.yaml")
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
marchio, psn, gruppo_s6, produttore = {}, set(), {}, {}
with open(ICT, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["provider"]:
            produttore[r["cig"]] = r["provider"]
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


import yaml  # noqa: E402

PROG = yaml.safe_load(open(PROG_CAMP, encoding="utf-8"))
FASCE = PROG["fasce_importo"]  # le stesse delle campagne


def fascia(x):
    return max(j for j, f in enumerate(FASCE) if x >= f or j == 0)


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
# Per i grafici (dal 2024): G[chiave] = [CIG, euro netti]; enti (codice fiscale) per giurisdizione del cloud certo.
G = collections.defaultdict(lambda: [0, 0.0])
ENTI = collections.defaultdict(set)
cf_sa = {}
with gzip.open(CF, "rt", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        cf_sa[r["cig"]] = (r["cf_sa"] or "").strip()


def g_add(*k, e):
    G[k][0] += 1
    G[k][1] += e


def add(*k, e):
    T[k][0] += 1
    T[k][1] += e


with gzip.open(SF, "rt", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        st, per, e = r["stato"], periodo(r["anno"]), float(r["euro_netti"] or 0)
        add(per, "stato", st, e=e)
        if per == "dal-2024" and st not in ("fuori-misura", "escluso-non-ict"):
            c = cf_sa.get(r["cig"], "")
            if c:
                ENTI["ict"].add(c)
                if st == "cloud-certo":
                    ENTI["cloud-" + (giur(r["giurisdizione"]) or "non determinata")].add(c)
            if st == "cloud-certo":
                gg = giur(r["giurisdizione"]) or "non determinata"
                g_add("produttore", produttore.get(r["cig"], ""), gg, e=e)
                g_add("anno", r["anno"], gg, e=e)
                g_add("ente", c, gg, e=e)
                g_add("fascia", fascia(float(r["euro_netti"] or 0)), gg, e=e)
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

# 4. Dati dei grafici (dal 2024). Tipo di ente: tipologia ISTAT di IndicePA (mirror) con le categorie delle campagne;
#    chi non è in IndicePA (società, gestori, enti privati) è «fuori IndicePA»; gestori di pubblici servizi e
#    stazioni appaltanti di IndicePA (nelle campagne: «altre») sono una categoria a sé.
import re  # noqa: E402

tip_istat = {}
with open(IPA, encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        c = (r.get("cf") or "").strip()
        if c and c not in tip_istat:
            tip_istat[c] = r["tipologia_istat"]


def cat_ente(c):
    if c not in tip_istat and not (c.isdigit() and c.zfill(11) in tip_istat):
        return "fuori IndicePA"
    t = tip_istat.get(c) or tip_istat.get(c.zfill(11), "")
    if re.search("Gestori di Pubblici Servizi|^Stazioni Appaltanti", t or ""):  # nelle campagne sono «altre»
        return "gestori"
    return next(x["categoria"] for x in PROG["categorie_enti"] if re.search(x["regex"], t or "", re.I))


NOME_CAT = {"comuni": "enti locali", "sanita": "sanità", "centrali": "amministrazioni centrali", "regioni": "regioni",
            "istruzione-ricerca": "università, scuole, ricerca", "societa-pubbliche": "società pubbliche (IndicePA)",
            "gestori": "gestori di servizi pubblici", "altre": "altri enti", "fuori IndicePA": "non in IndicePA"}
GG = GIUR + ("non determinata",)
P24 = ris["periodi"]["dal-2024"]
GR = {}
# a. composizione del certo e dell'incerto
GR["composizione"] = (
    [("certo", f"cloud esterno {g}", g, P24["certo_cloud_esterno"][g]) for g in ("EXTRA-UE", "UE", "IT")]
    + [("certo", "datacenter dell'ente", "IT", v("dal-2024", "certo", "dc-proprio", "IT")),
       ("certo", "società ICT pubbliche", "IT", v("dal-2024", "certo", "inhouse-certo", "IT")),
       ("incerto", "marchio noto, cloud da accertare", "", tot(("dal-2024", "incerto", "incerto-marchio"))),
       ("incerto", "Polo Strategico Nazionale, servizio non noto", "", tot(("dal-2024", "incerto", "psn"))),
       ("incerto", "residuo senza prodotto noto", "", tot(("dal-2024", "incerto", "incerto-s6")))])
# b. produttori del cloud esterno certo
prod = collections.defaultdict(lambda: {"cig": 0, "euro": 0.0, "giur": collections.Counter()})
for k, (n, e) in G.items():
    if k[0] == "produttore":
        x = prod[k[1] or "(non indicato)"]
        x["cig"] += n
        x["euro"] += e
        x["giur"][k[2]] += e
GR["produttori"] = sorted(([p, x["cig"], x["euro"], x["giur"].most_common(1)[0][0]] for p, x in prod.items()),
                          key=lambda r: (-r[2], r[0]))
# c. anni
anni = sorted({k[1] for k in G if k[0] == "anno"})
GR["anni"] = [[a, g] + G.get(("anno", a, g), [0, 0.0]) for a in anni for g in GG]
# d. tipo di ente
te = collections.defaultdict(lambda: {"enti": set(), "enti_extra": set(), **{g: [0, 0.0] for g in GG}})
for k, (n, e) in G.items():
    if k[0] == "ente":
        x = te[cat_ente(k[1]) if k[1] else "fuori IndicePA"]
        x[k[2]][0] += n
        x[k[2]][1] += e
        if k[1]:
            x["enti"].add(k[1])
            if k[2] == "EXTRA-UE":
                x["enti_extra"].add(k[1])
ict_per_cat = collections.Counter(cat_ente(c) for c in ENTI["ict"])
GR["enti"] = sorted(([NOME_CAT.get(c, c), ict_per_cat[c], len(x["enti"]), len(x["enti_extra"])]
                     + [x[g][1] for g in GG] for c, x in te.items()), key=lambda r: -sum(r[4:]))
# e. classi di importo


def soglia(x):
    return f"{x / 1e6:g} M" if x >= 1e6 else f"{x / 1e3:g} mila"


def nome_fascia(i):
    lo, hi = FASCE[i], (FASCE[i + 1] if i + 1 < len(FASCE) else None)
    if hi is None:
        return f"da {soglia(lo)} €"
    if lo == 0:
        return f"sotto {soglia(hi)} €"
    a, b = soglia(lo), soglia(hi)
    return f"{a.split()[0]}-{b} €" if a.split()[1] == b.split()[1] else f"{a}-{b} €"


NOME_F = [nome_fascia(i) for i in range(len(FASCE))]
GR["fasce"] = [[NOME_F[i]] + [sum(G.get(("fascia", i, g), [0, 0.0])[j] for g in GG) for j in (0, 1)]
               + [G.get(("fascia", i, "EXTRA-UE"), [0, 0.0])[1]] for i in range(len(FASCE))]
# f. copertura delle campagne
GR["campagne"] = [[nome, grp, sum(P24["campagne_su_incerti"][grp][c]["euro_netti"] for c in "ABCDE"),
                   P24["campagne_su_incerti"][grp]["nessuna"]["euro_netti"]]
                  for grp, nome in (("incerto-marchio", "marchio noto"), ("psn", "Polo Strategico Nazionale"),
                                    ("incerto-s6", "residuo senza prodotto"))]
ris["enti_dal_2024"] = {"con_contratti_ict": len(ENTI["ict"]),
                        "con_cloud_certo": len(set().union(*(ENTI["cloud-" + g] for g in GG))),
                        **{f"con_cloud_certo_{g}": len(ENTI["cloud-" + g]) for g in GG}}
for k, f_ in (("cig_cf", CF), ("indicepa", IPA), ("categorie_enti_e_fasce", PROG_CAMP)):
    ris["ingressi"][k] = {"file": rel(f_), "sha256": sha(f_)}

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


# 5. Grafici SVG statici (dal 2024) e i loro dati in CSV. Stessi colori della mappa dell'imbuto; testo nero o grigio,
#    mai del colore della serie; ogni grafico ha <title>, <desc> con i numeri, e il CSV accanto ai dati aperti.
def it(x, d=2):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def n_(x):
    return f"{x:,}".replace(",", ".")


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


FONT = "'Titillium Web', 'Segoe UI', Arial, sans-serif"
INK, MUTO, GRIGLIA = "#1a1a1a", "#5b6770", "#e3e6e8"
COL = {"IT": "#2e7d32", "UE": "#1f5fa8", "EXTRA-UE": "#b3261e", "non determinata": "#9aa5ad"}
CHIARO = {"IT": "#a5d0a7", "UE": "#a3bfe3", "EXTRA-UE": "#e9a7a2"}
NOME_G = {"IT": "Italia", "UE": "UE", "EXTRA-UE": "extra-UE", "non determinata": "non determinata"}
W = 1000


def testo(x, y, t, size=13, fill=INK, anchor="start", bold=False):
    b = ' font-weight="600"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}>{esc(t)}</text>'


def rett(x, y, w, h, fill, stroke="none", dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0.5):.1f}" height="{h:.1f}" rx="2" fill="{fill}" stroke="{stroke}"{d}/>'


def legenda(x, y, voci):
    o = []
    for fill, stroke, t in voci:
        o.append(rett(x, y, 13, 13, fill, stroke) + testo(x + 19, y + 11, t, 13))
        x += 19 + 6.6 * len(t) + 22
    return "".join(o)


def assi(x0, larg, mx, y0, y1, passo, fmt):
    o, t = [], 0.0
    while t <= mx * 1.0001:
        x = x0 + larg * t / mx
        o.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y1}" stroke="{GRIGLIA}" stroke-width="1"/>')
        o.append(testo(x, y1 + 16, fmt(t), 12, MUTO, "middle"))
        t += passo
    return "".join(o)


def svg(nome, titolo, sottotitolo, desc, H, corpo):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" '
           f'aria-labelledby="t-{nome} d-{nome}" font-family="{FONT}"><title id="t-{nome}">{esc(titolo)}</title>'
           f'<desc id="d-{nome}">{esc(desc)}</desc><rect width="{W}" height="{H}" fill="#ffffff"/>'
           + testo(20, 28, titolo, 17, INK, bold=True) + testo(20, 50, sottotitolo, 13, MUTO) + "".join(corpo) + "</svg>\n")
    with open(os.path.join(IMG, nome + ".svg"), "w", encoding="utf-8") as f:
        f.write(out)


def scrivi_csv(nome, intest, righe):
    with open(os.path.join(DATI_G, nome + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(intest)
        for r in righe:
            w.writerow([round(x, 2) if isinstance(x, float) else x for x in r])


IMG = os.path.join(R, "sito/static/img/risultato-parziale")
DATI_G = os.path.join(R, "sito/static/dati/risultato-parziale/grafici")
os.makedirs(IMG, exist_ok=True)
os.makedirs(DATI_G, exist_ok=True)
MLD = 1e9

# 5.1 forbice per giurisdizione
F = P24["forbice"]
mx = max(F[g]["massimo"] for g in GIUR) / MLD
X0, LW = 130, 800
o = [legenda(20, 66, [(MUTO, "none", "certo (minimo)"), ("#b8c0c6", "none", "incerto con il marchio di quella giurisdizione"),
                      ("#eef0f2", "#9aa5ad", "incerto di giurisdizione ignota (lo stesso in ogni riga)")])]
y = 100
o.append(assi(X0, LW, 12, y - 6, y + 3 * 74 - 14, 2, lambda t: f"{t:.0f}"))
for g in ("EXTRA-UE", "UE", "IT"):
    f = F[g]
    a, b = f["minimo"] / MLD, f["incerto_con_marchio"] / MLD
    c = f["massimo"] / MLD - a - b
    o.append(testo(X0 - 12, y + 22, NOME_G[g], 15, INK, "end", True))
    x = X0
    for val, fill, st, dash in ((a, COL[g], "none", False), (b, CHIARO[g], "none", False), (c, "#eef0f2", "#9aa5ad", True)):
        w = LW * val / 12
        if w > 0.4:
            o.append(rett(x, y, w - 2, 32, fill, st, dash))
        x += w
    o.append(testo(X0, y + 50, f"certo {it(a)} · con marchio {it(b)} · massimo {it(f['massimo'] / MLD)} miliardi", 13, MUTO))
    y += 74
o.append(testo(X0 + LW, y + 22, "miliardi di euro", 12, MUTO, "end"))
svg("forbice", "Quanto potrebbe valere ciascuna giurisdizione",
    "Contratti cloud e infrastruttura dal 2024, miliardi di euro al netto dei massimali: il minimo è provato, il massimo è un limite logico",
    "; ".join(f"{NOME_G[g]}: certo {it(F[g]['minimo'] / MLD)}, incerto con marchio {it(F[g]['incerto_con_marchio'] / MLD)}, "
              f"massimo {it(F[g]['massimo'] / MLD)} miliardi" for g in ("EXTRA-UE", "UE", "IT")), y + 34, o)
scrivi_csv("forbice", ["giurisdizione", "minimo_certo_euro", "incerto_con_marchio_euro", "incerto_ignoto_euro", "massimo_euro"],
           [[g, F[g]["minimo"], F[g]["incerto_con_marchio"], P24["incerto_giurisdizione_ignota_euro"], F[g]["massimo"]] for g in GIUR])

# 5.2 composizione del certo e dell'incerto
C = GR["composizione"]
mx = max(x[3]["euro_netti"] for x in C) / MLD
X0, LW = 330, 470
o, y = [], 76
for blocco in ("certo", "incerto"):
    tot_b = sum(x[3]["euro_netti"] for x in C if x[0] == blocco) / MLD
    o.append(testo(20, y + 4, f"{blocco}: {it(tot_b)} miliardi", 14, INK, bold=True))
    y += 16
    for _, nome, g, val in (x for x in C if x[0] == blocco):
        e = val["euro_netti"] / MLD
        fill = COL[g] if blocco == "certo" else "#9aa5ad"
        etich = nome.replace("cloud esterno ", "cloud esterno, ").replace("EXTRA-UE", "extra-UE").replace(", IT", ", Italia")
        o.append(testo(X0 - 12, y + 16, etich, 13, INK, "end"))
        o.append(rett(X0, y + 3, LW * e / mx, 18, fill))
        o.append(testo(X0 + LW * e / mx + 8, y + 16, f"{it(e)} mld · {n_(val['cig'])} CIG", 13, MUTO))
        y += 27
    y += 14
svg("composizione", "Che cosa è certo e che cosa no",
    "Contratti cloud e infrastruttura dal 2024, miliardi di euro al netto dei massimali; il certo è colorato per giurisdizione del prodotto",
    "; ".join(f"{x[0]}, {x[1]}: {it(x[3]['euro_netti'] / MLD)} miliardi, {x[3]['cig']} CIG" for x in C), y + 6, o)
scrivi_csv("composizione", ["blocco", "voce", "giurisdizione", "cig", "euro_netti"],
           [[x[0], x[1], x[2], x[3]["cig"], x[3]["euro_netti"]] for x in C])

# 5.3 primi 10 produttori del cloud esterno certo
PR = GR["produttori"]
top = [r for r in PR if r[0] != "(non indicato)"][:10]
tot_cloud = sum(r[2] for r in PR)
quota_top = sum(r[2] for r in top) / tot_cloud
mx = top[0][2] / 1e6
X0, LW = 230, 540
o = [legenda(20, 66, [(COL[g], "none", NOME_G[g]) for g in ("EXTRA-UE", "UE", "IT")])]
y = 92
NOME_P = {"In-house pubblico": "società in-house"}
for p_, ncig, e, g in top:
    o.append(testo(X0 - 12, y + 15, NOME_P.get(p_, p_), 14, INK, "end"))
    o.append(rett(X0, y + 2, LW * e / 1e6 / mx, 18, COL.get(g, "#9aa5ad")))
    o.append(testo(X0 + LW * e / 1e6 / mx + 8, y + 15, f"{it(e / 1e6, 0)} M€ · {n_(ncig)} CIG", 13, MUTO))
    y += 28
svg("produttori", "I primi dieci produttori del cloud esterno certo",
    f"Dal 2024, milioni di euro al netto dei massimali; i dieci fanno il {it(100 * quota_top, 0)} % dei "
    f"{it(tot_cloud / MLD)} miliardi; colore = giurisdizione del prodotto",
    "; ".join(f"{p_}: {it(e / 1e6, 1)} milioni, {ncig} CIG, {NOME_G.get(g, g)}" for p_, ncig, e, g in top), y + 14, o)
scrivi_csv("produttori", ["produttore", "cig", "euro_netti", "giurisdizione_prevalente"], PR)

# 5.4 anni
A = collections.defaultdict(dict)
for a, g, ncig, e in GR["anni"]:
    A[a][g] = (ncig, e)
mx = max(sum(e for _, e in d.values()) for d in A.values()) / 1e6
Y0, AH, BW = 380, 270, 120
o = [legenda(20, 66, [(COL[g], "none", NOME_G[g]) for g in GG])]
passo = 100
t = 0
while t <= mx + passo:
    yy = Y0 - AH * t / (mx * 1.1)
    if yy < 90:
        break
    o.append(f'<line x1="110" y1="{yy:.1f}" x2="{W - 40}" y2="{yy:.1f}" stroke="{GRIGLIA}"/>' + testo(100, yy + 4, f"{t:.0f}", 12, MUTO, "end"))
    t += passo
for k, (a, d) in enumerate(sorted(A.items())):
    x = 190 + k * 260
    yy = Y0
    totale = sum(e for _, e in d.values())
    for g in GG:
        e = d.get(g, (0, 0.0))[1]
        h = AH * e / 1e6 / (mx * 1.1)
        if h > 0.4:
            o.append(rett(x, yy - h, BW, max(h - 2, 0.5), COL[g]))
        yy -= h
    quota = d.get("EXTRA-UE", (0, 0))[1] / totale
    o.append(testo(x + BW / 2, yy - 24, f"{it(totale / 1e6, 0)} M€", 15, INK, "middle", True))
    o.append(testo(x + BW / 2, yy - 8, f"extra-UE {it(100 * quota, 0)} %", 13, MUTO, "middle"))
    o.append(testo(x + BW / 2, Y0 + 20, a if a != "2026" else "2026 (gen-set)", 14, INK, "middle", True))
svg("anni", "Cloud esterno certo per anno del contratto",
    "Milioni di euro al netto dei massimali, per anno di pubblicazione del CIG; il 2026 arriva al delta ANAC del 1/10/2026",
    "; ".join(f"{a}: {it(sum(e for _, e in d.values()) / 1e6, 1)} milioni, extra-UE {it(d.get('EXTRA-UE', (0, 0))[1] / 1e6, 1)}"
              for a, d in sorted(A.items())), Y0 + 40, o)
scrivi_csv("anni", ["anno", "giurisdizione", "cig", "euro_netti"], GR["anni"])

# 5.5 tipo di ente
EN = GR["enti"]
mx = max(sum(r[4:]) for r in EN) / 1e6
X0, LW = 230, 430
o = [legenda(20, 66, [(COL[g], "none", NOME_G[g]) for g in GG])]
y = 92
for nome, n_ict, n_cloud, n_extra, *ee in EN:
    tt = sum(ee)
    o.append(testo(X0 - 12, y + 15, nome, 14, INK, "end"))
    x = X0
    for g, e in zip(GG, ee):
        w = LW * e / 1e6 / mx
        if w > 0.4:
            o.append(rett(x, y + 2, max(w - 2, 0.5), 18, COL[g]))
        x += w
    o.append(testo(x + 8, y + 15, f"{it(tt / 1e6, 0)} M€ · extra-UE {it(100 * ee[2] / tt, 0)} % · {n_(n_extra)} enti su {n_(n_ict)}", 13, MUTO))
    y += 30
svg("enti", "Chi compra cloud esterno, e di quale giurisdizione",
    "Dal 2024, milioni di euro netti, per tipo di stazione appaltante (IndicePA); enti con un contratto extra-UE certo, su quelli con contratti ICT",
    "; ".join(f"{r[0]}: {it(sum(r[4:]) / 1e6, 1)} milioni, extra-UE {it(r[6] / 1e6, 1)}, {r[3]} enti su {r[1]}" for r in EN), y + 14, o)
scrivi_csv("enti", ["tipo_di_ente", "enti_con_contratti_ict", "enti_con_cloud_certo", "enti_con_cloud_certo_extra_ue"]
           + [f"euro_netti_{g.replace(' ', '_')}" for g in GG], EN)

# 5.6 classi di importo
FA = GR["fasce"]
tc, te_ = sum(r[1] for r in FA), sum(r[2] for r in FA)
X0, LW = 170, 640
o = [legenda(20, 66, [("#b8c0c6", "none", "quota dei contratti (CIG)"), ("#44525c", "none", "quota del valore")])]
y = 94
for nome, ncig, e, ex in FA:
    o.append(testo(X0 - 12, y + 22, nome, 14, INK, "end"))
    for k, (q, fill) in enumerate(((ncig / tc, "#b8c0c6"), (e / te_, "#44525c"))):
        o.append(rett(X0, y + k * 17, LW * q, 14, fill))
        o.append(testo(X0 + LW * q + 8, y + k * 17 + 12, f"{it(100 * q, 1)} %" + (f" ({n_(ncig)} CIG)" if k == 0 else f" ({it(e / 1e6, 0)} M€)"), 12, MUTO))
    y += 48
svg("importi", "Pochi contratti grandi fanno quasi tutto il valore",
    f"Cloud esterno certo dal 2024 per classe di importo del CIG (al netto dei massimali): {n_(tc)} contratti, {it(te_ / MLD)} miliardi",
    "; ".join(f"{r[0]}: {r[1]} CIG ({it(100 * r[1] / tc, 1)} %), {it(r[2] / 1e6, 1)} milioni ({it(100 * r[2] / te_, 1)} %)" for r in FA), y + 10, o)
scrivi_csv("importi", ["classe_di_importo", "cig", "euro_netti", "euro_netti_extra_ue"], FA)

# 5.7 copertura delle campagne
CA = GR["campagne"]
mx = max(r[2] + r[3] for r in CA) / MLD
X0, LW = 230, 520
o = [legenda(20, 66, [("#44525c", "none", "chiesto da una campagna (A-E)"), ("#d5dade", "#9aa5ad", "fuori dalle campagne, con motivo")])]
y = 92
for nome, _, dentro, fuori_ in CA:
    o.append(testo(X0 - 12, y + 17, nome, 14, INK, "end"))
    w1, w2 = LW * dentro / MLD / mx, LW * fuori_ / MLD / mx
    o.append(rett(X0, y + 2, w1 - 2, 22, "#44525c"))
    o.append(rett(X0 + w1, y + 2, w2, 22, "#d5dade", "#9aa5ad"))
    o.append(testo(X0 + w1 + w2 + 8, y + 18, f"{it(dentro / MLD)} su {it((dentro + fuori_) / MLD)} mld · {it(100 * dentro / (dentro + fuori_), 1)} %", 13, MUTO))
    y += 34
din, fu = sum(r[2] for r in CA), sum(r[3] for r in CA)
o.append(testo(20, y + 16, f"Totale: le campagne chiedono gli atti di {it(din / MLD)} miliardi su {it((din + fu) / MLD)} ({it(100 * din / (din + fu), 1)} %).", 14, INK, bold=True))
svg("campagne", "Quanto dell'incerto chiedono le campagne di accesso civico",
    "Incerto dal 2024, miliardi di euro al netto dei massimali; nessuna richiesta è stata ancora inviata",
    "; ".join(f"{r[0]}: chiesti {it(r[2] / MLD)} miliardi, fuori {it(r[3] / MLD)}" for r in CA), y + 34, o)
scrivi_csv("campagne", ["incerto", "gruppo", "euro_netti_in_campagna", "euro_netti_fuori"], CA)
