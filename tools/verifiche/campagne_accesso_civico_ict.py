#!/usr/bin/env python3
"""Campagne di accesso civico sulla spesa ICT: richieste, enti, code per ente e calendario (#86, #58; 0.2, 2/12/2026).
NESSUNA RICHIESTA, NESSUN INVIO: conta e pianifica.

Legge il programma (config/accesso-civico/campagne-ict.yaml: limiti di Accesso Civico Online, casella, scenari, ordine)
e le campagne config/accesso-civico/campagne/cmp-ict-*.yaml (formato spesaict.accesso-civico-campagna/1 esteso con
`costruzione`, `sotto_campagne`, `modello_richiesta`, `aco`). Per ogni campagna costruisce le richieste:

  A  elenco-mancanti-A   voci A dell'elenco unico dei mancanti (convenzioni), per centrale di committenza;
  B  bdncp-derivati      CIG derivati (cig_accordo_quadro) dei lotti indicati, per ente aderente;
  C  bdncp-derivati      CIG derivati della convenzione PSN + CIG che l'imbuto o il PNRR attribuiscono al PSN;
  D  imbuto-incerti      voci B/C dell'elenco unico (già passate per L0-L6) ancora incerte in stati-finali.csv.gz;
  E  pnrr-residuo        CIG PNRR (Misure 1.1 e 1.2) incerti mai passati per L0-L6: tutti finché la ricerca in rete
                         (tools/acquisizione/pnrr12.sh) non lascia lavoro/pnrr12/residuo.csv, poi solo il residuo.

0.2 (decisioni di Fabio del 2/12/2026, DECISIONI.md):
- una richiesta = un ente, fino a 10 CIG (`limiti.max_cig_per_richiesta`) e al massimo 5 TIPI di documento
  (`limiti.max_tipi_documento_per_richiesta`): ogni tipo di documento si chiede per ciascun CIG della lista;
- tutti i CIG da 5.000 € (`importo_min_cig`), niente campione sotto 140.000 €;
- perimetro dell'accesso civico (art. 2-bis d.lgs. 33/2013, `perimetro_foia` del programma): restano tutte le
  pubbliche amministrazioni e tutte le società in controllo pubblico, anche fuori da IndicePA (analisi indicepa-expand,
  censimento MEF delle partecipazioni 2023 con quota pubblica a catena, società ICT pubbliche di dati/inhouse);
  articolazioni e enti soppressi si riconducono all'ente di appartenenza o al successore; escono, con il motivo,
  quotate, partecipate di minoranza, gestori e «stazioni appaltanti» di IndicePA senza prova di controllo pubblico,
  enti di diritto privato, cessati, natura non determinabile. Ogni esclusione è uno scarto con motivo (R-voce in
  report/metodo/richieste-e-raccomandazioni.yaml).

0.3 (decisioni di Fabio del 2/12/2026, sera):
- il limite di invio vale per ENTE destinatario: nessun limite per dominio PEC (`limiti.invii_giorno_dominio_pec: null`,
  come la politica di invio di Accesso Civico Online); restano 1 richiesta ogni 7 giorni per ente e la casella;
- (tolte nella 0.4) inclusioni manuali motivate di ANCI, Infratel Italia, Autostrade dello Stato;
- PEC degli enti che ne sono privi dalla tabella di tools/accesso_civico/pec_enti.py (`pec_enti.tabella`, [V]/[R]) e dai
  recapiti di tools/verifiche/recapiti_pec.py (`pec_enti.recapiti`, default config/accesso-civico/recapiti-pec.csv: unità
  IndicePA, ente padre, successore, controllo MX); `pec_fonte` = «recapito <tipo> [V|R]» indica l'instradamento;
- analisi dell'ambito soggettivo (config/ambito_soggettivo.yaml 0.1, dati/ambito-soggettivo/enti.csv): entrano gli enti
  scartati che l'analisi classifica «includere»; gli altri esiti restano scarti con l'esito annotato nel motivo.

0.4 (correzioni di Fabio del 2/12/2026):
- niente inclusioni o esclusioni «a mano»: tolti `perimetro_foia.inclusioni_manuali` e `cf_esclusi`; ANCI, Infratel
  Italia e Autostrade dello Stato entrano o escono solo per la loro scheda verificata in config/ambito_soggettivo.yaml 0.3
  (Infratel e Autostrade dello Stato: c. 2 lett. b con fonti primarie; ANCI: non c. 2 lett. c, quindi c. 3 e scarto);
- limite per dominio PEC: decisione aperta. Il calendario si calcola per ogni scenario di `limiti.scenari_dominio_pec`
  (con_limite = 3 al giorno, senza_limite = nessun limite) incrociato con gli scenari dei giri (minimo, prudente); le
  chiavi senza suffisso (`ultimo_minimo`, `ultimo_prudente`, `data_*`) sono quelle dello scenario di default
  (`scenario_dominio_pec_default`, prudente: con limite); le altre hanno il suffisso `__<scenario PEC>`.

0.5 (decisione di Fabio del 2/12/2026): nessun limite per gestore o dominio PEC (`limiti.invii_giorno_dominio_pec: null`,
come Accesso Civico Online 0.7 con `invii_giorno_dominio` = 0). Scenario unico: tolti `scenari_dominio_pec` e i suffissi
`__<scenario PEC>`; restano gli scenari dei giri (minimo, prudente). Se il programma imposta un valore positivo, vale.

0.6 (analisi giuridica del progetto, rendiconto /rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/, 2/12/2026):
gli uffici con esito «includere-ente-di-appartenenza» (articolazioni di una PA con codice fiscale proprio, art. 2-bis
c. 1) entrano: la richiesta è intestata all'ente di appartenenza e va all'ufficio che detiene gli atti di gara (art. 5
c. 3 lett. a d.lgs. 33/2013), al recapito di tools/verifiche/recapiti_pec.py (AOO IndicePA dell'ufficio o successore).

0.7 (decisione di Fabio del 3/12/2026): giorni di invio 7 su 7 (`giorno_valido`: festivi, vigilie e pausa d'agosto
diventano opzioni del programma, spente di default); `importi_cig` in ogni richiesta per gli scenari del vincolo dei 4 mesi.

0.8 (3/12/2026): nel perimetro (esclusioni e lacune dei dati) l'importo si conta una volta per CIG e, per A, una volta
per iniziativa: prima si sommava una volta per voce (Hera: 8 voci della stessa iniziativa A; 33 CIG scartati sia in B
sia in D); `cig` = CIG distinti (A: iniziative), `unita` = voci scartate. Anche in enti.csv e
enti-fuori-indicepa-o-societa.csv l'importo per ente conta una volta ogni iniziativa A (Consip: 3 richieste A).

0.9 (7/12/2026): indicepa-expand run 2026-12r2 (metodo 0.5.2, lo stesso del rilascio «IndicePA arricchito 2026-12»;
nuovo motivo `individual_enterprise`); campagna E definitiva (ricerca L3-L4 di pnrr12.sh finita il 4/12/2026); l'esito
«escludere» dell'ambito soggettivo prevale anche quando IndicePA, indicepa-expand o MEF includerebbero (conflitti in
tools/verifiche/conflitti_indicepa_expand.py).

Più richieste allo stesso ente nella stessa campagna (oltre i 10 CIG) sono «giri» successivi (in Accesso Civico Online
un ente compare una volta per campagna, CAM-R03). Un CIG chiesto da una campagna non torna nelle successive
(precedenza_cig). Gli enti si risolvono per codice fiscale (IndicePA del mirror, poi indicepa-expand e censimento MEF);
gli enti fuori da IndicePA senza PEC nota restano in calendario con la PEC «da trovare» (contati a parte).

Calendario stimato (simulazione giorno per giorno dalla data ipotetica del programma), con i limiti della politica di
invio di Accesso Civico Online: 1 richiesta ogni 7 giorni per ente su tutte le campagne, giri successivi dello stesso
ente dopo 7 (scenario «minimo») o 37 giorni («prudente»: si aspetta la risposta), limite per dominio PEC solo se impostato,
rampa 50/200/500 al giorno per campagna, tetto giornaliero della casella, giorni di invio del programma (dal 3/12/2026
7 giorni su 7; festivi, vigilie e agosto solo come opzioni).

I CIG derivati da BDNCP si estraggono in una passata in streaming (file annuali 2020-2025 + aggiornamenti mensili, vince
l'ultima versione; esclusi i CIG cancellati) e si tengono in lavoro/campagne-ict/bdncp.csv.gz (rigenerato se cambiano i
lotti o i file del mirror; --rifai-bdncp per forzarlo). Memoria: solo le righe dei lotti cercati.

Uscite in esiti/<DATA>/accesso-civico/campagne/: riepilogo.json (numeri per campagna e sotto-campagna, durate, code,
sha256 degli ingressi), richieste.csv.gz (una riga per richiesta, con documenti e date stimate), enti.csv (coda per
ente), scarti.csv. Uso (server): nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py [DATA] [--rifai-bdncp]
Le funzioni `programma`, `campagne`, `costruisci` sono riusate da tools/accesso_civico/campagna_aco.py.
"""
import collections
import csv
import datetime as dt
import glob
import gzip
import hashlib
import io
import json
import math
import re
import sys
import zipfile
from pathlib import Path

import yaml

VERSIONE = "0.9"
R = Path(__file__).resolve().parents[2]
csv.field_size_limit(10 ** 9)
PROG = R / "config/accesso-civico/campagne-ict.yaml"
DIRC = R / "config/accesso-civico/campagne"
IPA = R / ("archivio/mirror/indicepa.gov.it/ipa-dati/dataset/502ff370-1b2c-4310-94c7-f39ceb7500e3/resource/"
           "3ed63523-ff9c-41f6-a6fe-980f3d9e501f/download/amministrazioni.txt")
BD = R / "archivio/mirror/dati.anticorruzione.it/opendata/download/dataset"
CACHE = R / "lavoro/campagne-ict"
STATI = R / "lavoro/imbuto/stati-finali.csv.gz"
ICT = R / "lavoro/imbuto/ict.csv"
MAXDOC = 5      # tipi di documento per richiesta (sovrascritto da limiti.max_tipi_documento_per_richiesta)
MAXCIG = 10     # CIG per richiesta (limiti.max_cig_per_richiesta)
MEF = R / ("archivio/mirror/www.de.mef.gov.it/modules/documenti_it/attivo_patrimonio/partecipazioni_2023/"
           "dati_partecipazioni_anno_2023.csv")


# ---------------------------------------------------------------- ingressi
def programma():
    return yaml.safe_load(PROG.read_text(encoding="utf-8"))


def campagne(prog=None):
    prog = prog or programma()
    cc = {}
    for p in sorted(DIRC.glob("cmp-ict-*.yaml")):
        c = yaml.safe_load(p.read_text(encoding="utf-8"))
        c["_file"] = str(p.relative_to(R))
        cc[c["id"]] = c
    ordine = [i for i in prog["ordine_campagne"] if i in cc] + sorted(set(cc) - set(prog["ordine_campagne"]))
    return [cc[i] for i in ordine]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def indicepa():
    per_cf, per_cod = {}, {}
    for r in csv.DictReader(open(IPA, encoding="utf-8-sig"), delimiter="\t"):
        pec = next((r[f"mail{i}"] for i in range(1, 6) if (r.get(f"tipo_mail{i}") or "").lower() == "pec"
                    and r.get(f"mail{i}") not in (None, "", "null")), "")
        cf = (r.get("cf") or "").strip()
        if cf and (cf not in per_cf or (pec and not per_cf[cf]["pec"])):
            per_cf[cf] = {"codice_ipa": r["cod_amm"], "ente": r["des_amm"], "pec": pec.strip().lower(),
                          "tipologia_amm": r["tipologia_amm"], "tipologia_istat": r["tipologia_istat"]}
            per_cod[r["cod_amm"]] = cf
    return per_cf, per_cod


def _cf11(v):
    v = re.sub(r"[^0-9A-Z]", "", (v or "").upper())
    return v.zfill(11) if v.isdigit() else v


def mef_controllo(ingressi):
    """Censimento MEF delle partecipazioni 2023: per società, quota pubblica a catena (stessa regola di
    tools/verifiche/inhouse_censimento.py 0.4, decisione di Fabio per #82), controllo dichiarato, quotata."""
    ingressi[str(MEF.relative_to(R))] = sha(MEF)
    dich, segni, ctrl, quot, cqu, stato, nome = (collections.defaultdict(list), set(), collections.defaultdict(set),
                                                  set(), set(), {}, {})
    for x in csv.DictReader(open(MEF, encoding="latin1", newline=""), delimiter=";"):
        p = _cf11(x["Partecipata Codice Fiscale"])
        if not p:
            continue
        q = num((x["Quota partecipazione diretta (%)"] or "").replace(",", "."))
        dich[p].append((_cf11(x["Amministrazione Codice Fiscale"]), x["Amministrazione Settore Istituzionale"] == "S13", q))
        tc = (x["Tipo controllo"] or "").lower()
        if tc.startswith("controllo"):
            ctrl[p].add(tc)
        if tc.startswith("controllo") or any(x[f"Modalità affidamento servizio {i}"] == "Diretto" for i in range(1, 6)):
            segni.add(p)
        if x["Emittente Azioni Quotate"] == "SI" or x["Emittente Strumenti Quotati"] == "SI":
            quot.add(p)
        if x["Società controllata da una quotata"] == "SI":
            cqu.add(p)
        stato[p], nome[p] = x["Partecipata Stato Giuridico"], x["Partecipata Denominazione"].strip()
    pub = {}
    for _ in range(6):
        nuova = {p: min(100.0, sum(q for d, s13, q in L if s13 or d in segni or pub.get(d, 0) >= 50)) for p, L in dich.items()}
        if nuova == pub:
            break
        pub = nuova
    return {p: {"quota": round(pub.get(p, 0), 2), "controllo_dichiarato": sorted(ctrl[p]), "quotata": p in quot,
                "controllata_da_quotata": p in cqu, "stato": stato[p], "nome": nome[p]} for p in dich}


def perimetro(prog, ingressi):
    """Tutto ciò che serve a decidere se l'accesso civico si applica a un codice fiscale (art. 2-bis d.lgs. 33/2013)."""
    pf = prog["perimetro_foia"]
    per_cf, per_cod = indicepa()
    exp = {}
    for chiave in ("extension", "non_incluse"):
        f = R / pf["indicepa_expand"][chiave]
        ingressi[pf["indicepa_expand"][chiave]] = sha(f)
        for r in csv.DictReader(gzip.open(f, "rt", encoding="utf-8")):
            exp[_cf11(r["cf"])] = r
    inh = {}
    f = R / pf["societa_ict_pubbliche"]
    ingressi[pf["societa_ict_pubbliche"]] = sha(f)
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["classe"] in pf["classi_controllo_pubblico"]:
            inh[_cf11(r["cf"])] = r["classe"]
    pec = {}
    pe = prog.get("pec_enti") or {}
    if pe.get("tabella") and (R / pe["tabella"]).exists():
        ingressi[pe["tabella"]] = sha(R / pe["tabella"])
        for r in csv.DictReader(open(R / pe["tabella"], encoding="utf-8")):
            if r["pec"] and r["attendibilita"] in pe.get("attendibilita_ammesse", ["V"]):
                pec[_cf11(r["cf"])] = r
    rec, rc = {}, pe.get("recapiti", "config/accesso-civico/recapiti-pec.csv")   # tools/verifiche/recapiti_pec.py (#86)
    if rc and (R / rc).exists():
        ingressi[rc] = sha(R / rc)
        for r in csv.DictReader(open(R / rc, encoding="utf-8")):
            if r["pec"] and r["livello"] in pe.get("attendibilita_ammesse", ["V"]):
                rec[_cf11(r["cf"])] = r
    amb, ambito = prog.get("ambito_soggettivo"), {}
    if amb and (R / amb).exists():   # analisi giuridica 0.1 (tools/verifiche/ambito_soggettivo.py): si applica solo «includere»
        ingressi[amb] = sha(R / amb)
        t = R / "dati/ambito-soggettivo/enti.csv"
        if t.exists():
            ingressi[str(t.relative_to(R))] = sha(t)
            ambito = {_cf11(r["cf"]): r for r in csv.DictReader(open(t, encoding="utf-8"))}
    return {"ipa": per_cf, "ipa_cod": per_cod, "expand": exp, "mef": mef_controllo(ingressi), "inhouse": inh, "pec": pec, "recapiti": rec, "ambito": ambito,
            "risolti": collections.Counter(), "visti": set()}


def con_pec(P, e):
    """Ente senza PEC: la cerca nella tabella delle PEC trovate (pec_enti.py), poi nei recapiti (recapiti_pec.py).
    -> ente con pec e dominio, o None."""
    t, x = P["pec"].get(_cf11(e["cf"])), P.get("recapiti", {}).get(_cf11(e["cf"]))
    # recapiti (recapiti_pec.py, con controllo MX e gestore): unità IndicePA, ente padre, successore, o una PEC migliore di
    # quella della tabella; il tipo è il motivo di instradamento
    if x and (not t or x["pec"] != t["pec"]):
        return dict(e, pec=x["pec"], dominio=x["pec"].split("@")[-1], pec_da_trovare=False,
                    pec_fonte=f"recapito {x['tipo']} [{x['livello']}]")   # destinatario e fonte in recapiti-pec.csv
    if not t:
        return None
    return dict(e, pec=t["pec"], dominio=t["pec"].split("@")[-1], pec_da_trovare=False,
                pec_fonte=f"{t['livello']} [{t['attendibilita']}]")


def controllo_pubblico(P, prog, cf):
    """-> base del controllo pubblico (testo) o None. Prima le società ICT pubbliche verificate con le fonti (#82), poi MEF."""
    c = _cf11(cf)
    if c in P["inhouse"]:
        return f"società ICT pubblica ({P['inhouse'][c]}, dati/inhouse #82)"
    m = P["mef"].get(c)
    if m and not m["quotata"]:
        soglia = prog["perimetro_foia"].get("quota_pubblica_min", 50)
        if m["quota"] >= soglia:
            return f"controllo pubblico MEF 2023 (quota pubblica a catena {m['quota']:g} %)"
        if m["controllo_dichiarato"]:
            return f"controllo pubblico MEF 2023 (dichiarato: {m['controllo_dichiarato'][0]})"
    return None


MOTIVI_EXPAND = {  # reason di indicepa-expand -> motivo di scarto (chiave prima dei due punti)
    "listed_company": "società quotata: art. 2-bis c. 2 lett. b (indicepa-expand)",
    "minority_stake": "partecipazione pubblica di minoranza: art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand)",
    "private_law_body": "ente di diritto privato senza controllo pubblico: art. 2-bis c. 3 (indicepa-expand)",
    "no_public_control_evidence": "nessuna prova di controllo pubblico: fuori da IndicePA (indicepa-expand)",
    "undetermined_category": "natura giuridica non determinabile: fuori da IndicePA (indicepa-expand)",
    "ceased": "ente cessato senza successore: indicepa-expand",
    "individual_enterprise": "impresa individuale, non è un'amministrazione (indicepa-expand)",
}
RICONDUCI = {"office_of_ipa_entity", "office_of_autonomous_entity", "merged_into_ipa_entity", "already_in_ipa"}


def categoria(prog, tip_istat):
    for c in prog["categorie_enti"]:
        if re.search(c["regex"], tip_istat or "", re.I):
            return c["categoria"]
    return "altre"


def fascia(prog, x):
    f = prog["fasce_importo"]
    for i in range(len(f) - 1, -1, -1):
        if x >= f[i]:
            return f"{f[i]:.0f}+" if i == len(f) - 1 else f"{f[i]:.0f}-{f[i + 1]:.0f}"
    return "?"


def num(s):
    try:
        return float(s or 0)
    except ValueError:
        return 0.0


# ---------------------------------------------------------------- BDNCP (passata unica in streaming)
def _zip_bdncp(anni):
    zz = []
    for a in anni:
        if a <= 2025:
            zz += sorted(glob.glob(str(BD / f"cig-{a}/filesystem/cig_csv_*.zip")))
    zz += sorted(glob.glob(str(BD / "cig/filesystem/*-cig_csv.zip")))  # aggiornamenti mensili (vincono)
    return zz


def _righe_zip(z):
    zf = zipfile.ZipFile(z)
    m = next(i for i in zf.namelist() if i.endswith(".csv"))
    yield from csv.DictReader(io.TextIOWrapper(zf.open(m), encoding="utf-8-sig", errors="replace"), delimiter=";")


def bdncp(padri, extra, rifai=False):
    """Righe BDNCP (ultima versione) dei CIG con cig_accordo_quadro in `padri` o con cig in `extra`."""
    zz = _zip_bdncp(range(2020, 2026))
    chiave = hashlib.sha256(json.dumps([sorted(padri), sorted(extra),
                                        [(Path(z).name, Path(z).stat().st_size) for z in zz]]).encode()).hexdigest()
    CACHE.mkdir(parents=True, exist_ok=True)
    cf, meta = CACHE / "bdncp.csv.gz", CACHE / "bdncp.json"
    if not rifai and cf.exists() and meta.exists() and json.loads(meta.read_text())["chiave"] == chiave:
        return list(csv.DictReader(gzip.open(cf, "rt", encoding="utf-8"))), json.loads(meta.read_text())
    campi = ["cig", "cig_accordo_quadro", "cf_amministrazione_appaltante", "denominazione_amministrazione_appaltante",
             "anno_pubblicazione", "importo_lotto", "cod_cpv", "oggetto_lotto", "oggetto_gara", "cancellato", "file"]
    ult = {}
    for z in zz:
        print("BDNCP", Path(z).name, len(ult), file=sys.stderr, flush=True)
        for r in _righe_zip(z):
            c = r.get("cig", "")
            if r.get("cig_accordo_quadro") in padri or c in extra:
                ult[c] = {k: (r.get(k) or "").strip() for k in campi[:-2]} | {
                    "cancellato": "1" if (r.get("COD_MOTIVO_CANCELLAZIONE") or "").strip() else "",
                    "file": Path(z).name}
    righe = sorted(ult.values(), key=lambda x: x["cig"])
    with gzip.GzipFile(cf, "wb", mtime=0) as g:
        t = io.TextIOWrapper(g, encoding="utf-8", newline="")
        w = csv.DictWriter(t, campi)
        w.writeheader()
        w.writerows(righe)
        t.flush()
        t.detach()
    m = {"chiave": chiave, "creato": dt.datetime.now().isoformat(timespec="seconds"), "righe": len(righe),
         "zip": [{"file": str(Path(z).relative_to(R)), "byte": Path(z).stat().st_size, "sha256": sha(z)} for z in zz]}
    meta.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    return righe, m


# ---------------------------------------------------------------- costruzione delle richieste
def _ente(P, prog, cf, nome="", _liv=0):
    """Come _ente_regole, poi l'analisi dell'ambito soggettivo (config/ambito_soggettivo.yaml 0.1): un ente scartato dalle
    regole automatiche che l'analisi classifica «includere» (art. 2-bis c. 1 o c. 2) entra; gli altri esiti
    («includere-pubblico-interesse», «incerto») restano scarti, col motivo annotato; dalla 0.6 entra anche
    «includere-ente-di-appartenenza» (ufficio di una PA: richiesta all'ufficio che detiene gli atti, art. 5 c. 3 lett. a)."""
    e, mot = _ente_regole(P, prog, cf, nome, _liv)
    a = P.get("ambito", {}).get(_cf11(cf))
    if not mot and a and a["esito"] == "escludere":   # 0.9: l'analisi giuridica prevale anche quando le regole includono
        P["risolti"].update(["ambito soggettivo: escludere prevale sulle regole (indicepa-expand o MEF)"])
        return e, f"ambito soggettivo: escludere ({a['tipo']}, {a['base_giuridica']})"
    a = a if mot else None
    if not a:
        return e, mot
    if a["esito"] not in ("includere", "includere-ente-di-appartenenza"):   # 0.6: uffici verso l'ufficio che detiene
        return e, f"{mot} [ambito soggettivo: {a['esito']}]" if ":" in mot else f"{mot}: [ambito soggettivo: {a['esito']}]"
    if (cf, "ambito") not in P["visti"]:
        P["visti"].add((cf, "ambito"))
        P["risolti"].update([f"ambito soggettivo: {a['esito']} ({a['tipo']})"])
    e = dict(e or {}, cf=cf)
    base = (f"ambito soggettivo: {a['tipo']} ({a['base_giuridica']}; criterio: {a['decisione']})"
            if a.get("decisione") else f"ambito soggettivo: {a['tipo']} ({a['base_giuridica']})")
    if e.get("pec"):
        return dict(e, base=base, categoria=categoria(prog, e.get("tipologia_istat", "")), dominio=e["pec"].split("@")[-1]), None
    e = {"cf": cf, "codice_ipa": e.get("codice_ipa", ""), "ente": e.get("ente") or a["denominazione"], "pec": "",
         "dominio": f"pec-da-trovare:{cf}", "tipologia_amm": e.get("tipologia_amm", "fuori IndicePA"),
         "tipologia_istat": e.get("tipologia_istat", ""), "categoria": "altre", "base": base, "pec_da_trovare": True}
    return con_pec(P, e) or e, None


def _ente_regole(P, prog, cf, nome="", _liv=0):
    """-> (ente, None) se la richiesta si può fare, (ente o None, motivo) se no. Annota in P["risolti"] la via."""
    cf = (cf or "").strip()
    if not cf:
        return None, "senza codice fiscale"
    pf = prog["perimetro_foia"]
    c = _cf11(cf)
    nota = (lambda k: P["risolti"].update([k]) if (cf, k) not in P["visti"] and not P["visti"].add((cf, k)) else None)
    m = P["mef"].get(c)
    base = controllo_pubblico(P, prog, cf)
    if m and m["quotata"] and not base:
        return {"cf": cf, "ente": m["nome"]}, "società quotata: art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati)"
    e = P["ipa"].get(cf) or P["ipa"].get(c)
    if e:
        e = dict(e, cf=e and (cf if cf in P["ipa"] else c), base="IndicePA")
        if e["tipologia_amm"] in pf["tipologie_solo_con_controllo_pubblico"]:
            if not base:
                k = ("gestore di pubblici servizi senza prova di controllo pubblico" if "Gestori" in e["tipologia_amm"]
                     else "stazione appaltante di IndicePA senza prova di controllo pubblico")
                return e, f"{k}: {e['tipologia_amm']} (art. 2-bis c. 3, solo attività di pubblico interesse)"
            e["base"] = f"IndicePA ({e['tipologia_amm']}) + {base}"
            e["tipologia_istat"] = "Societa' in Conto Economico Consolidato"  # categoria societa-pubbliche
            nota("IndicePA, gestore o stazione appaltante in controllo pubblico")
        else:
            nota("IndicePA")
        cat = categoria(prog, e["tipologia_istat"])
        if not e["pec"]:
            e2 = con_pec(P, dict(e, categoria=cat))
            if e2:
                nota("PEC dalla tabella pec_enti (IndicePA senza PEC)")
                return e2, None
            return e, "senza PEC in IndicePA"
        return dict(e, categoria=cat, dominio=e["pec"].split("@")[-1]), None
    x = P["expand"].get(c)
    if x:
        if x["included"] == "true":
            nota(f"indicepa-expand incluso: {x['reason']}")
            cat = "societa-pubbliche" if x["reason"] == "public_control_mef" else "altre"
            e = {"cf": cf, "codice_ipa": "", "ente": x["name"] or nome, "pec": "", "dominio": f"pec-da-trovare:{cf}",
                 "tipologia_amm": "fuori IndicePA", "tipologia_istat": x["category_source"], "categoria": cat,
                 "base": f"indicepa-expand {pf['indicepa_expand']['metodo'].rsplit('-', 1)[-1]}: {x['reason']}", "pec_da_trovare": True}
            return con_pec(P, e) or e, None
        if x["reason"] in RICONDUCI and _liv < 3:
            pcf = x["parent_cf"] or P["ipa_cod"].get(x["parent_ipa_code"], "")
            if pcf and _cf11(pcf) != c:
                e2, mot2 = _ente(P, prog, pcf, x["parent_name"], _liv + 1)
                if e2 is not None and not mot2:
                    nota(f"ricondotto all'ente di appartenenza o successore: {x['reason']}")
                    e2 = dict(e2, base=f"{e2.get('base')}; ricondotto da {cf} ({x['reason']})")
                return e2, mot2
        mot = MOTIVI_EXPAND.get(x["reason"])
        if mot:
            return {"cf": cf, "ente": x["name"] or nome}, mot
    if base:
        nota("controllo pubblico MEF, fuori da IndicePA e da indicepa-expand")
        e = {"cf": cf, "codice_ipa": "", "ente": (m or {}).get("nome") or nome, "pec": "", "dominio": f"pec-da-trovare:{cf}",
             "tipologia_amm": "fuori IndicePA", "tipologia_istat": "", "categoria": "societa-pubbliche", "base": base,
             "pec_da_trovare": True}
        return con_pec(P, e) or e, None
    return None, "cf non in IndicePA né in indicepa-expand"


def _richieste(camp, sotto, e, docs_unita, per_richiesta, comporre):
    """docs_unita: unità ordinate (voci o CIG); per_richiesta: quante unità per giro; comporre(unità)->documenti."""
    out = []
    for g, i in enumerate(range(0, len(docs_unita), per_richiesta), start=1):
        blocco = docs_unita[i:i + per_richiesta]
        docs = comporre(blocco)
        assert 0 < len(docs) <= MAXDOC, (camp["id"], len(docs))
        assert len([u for u in blocco if u.get("cig")]) <= MAXCIG, (camp["id"], len(blocco))
        out.append({"campagna": camp["id"], "lettera": camp.get("lettera", ""), "sotto": sotto["id"],
                    "sotto_priorita": sotto.get("priorita", 9), "calendario": sotto.get("calendario", True), "giro": g, "cf": e["cf"], "codice_ipa": e["codice_ipa"],
                    "ente": e["ente"], "pec": e["pec"], "dominio": e["dominio"], "categoria": e["categoria"],
                    "tipologia_istat": e["tipologia_istat"], "base": e.get("base", ""), "pec_da_trovare": bool(e.get("pec_da_trovare")), "pec_fonte": e.get("pec_fonte", ""),
                    "n_documenti": len(docs), "documenti": docs,
                    "cig": [u["cig"] for u in blocco if u.get("cig")], "unita": len(blocco),
                    "importo": round(sum(u.get("importo", 0) for u in blocco), 2),
                    "anni": sorted({str(u.get("anno")) for u in blocco if u.get("anno")})})
        # programmazione mensile (tools/verifiche/programmazione_mensile_aco.py): documenti = tipo x CIG; candidato alla
        # richiesta singola = il CIG di importo maggiore del giro con il primo documento del modello (per A: sotto)
        um = max(blocco, key=lambda u: u.get("importo", 0))
        out[-1]["n_doc_cig"] = len(docs) * max(1, len(out[-1]["cig"]))
        out[-1]["singola"] = {"documento": comporre([um])[0], "cig": um.get("cig", ""), "importo": um.get("importo", 0)}
        # scenari del vincolo dei 4 mesi (tools/verifiche/vincolo_4_mesi_aco.py): importo di ciascun CIG del giro
        out[-1]["importi_cig"] = [round(u.get("importo", 0) or 0, 2) for u in blocco if u.get("cig")]
        # resto del giro dopo la singola: il primo documento senza quel CIG (se ne restano), gli altri per tutti i CIG
        altri = [u for u in blocco if u is not um]
        out[-1]["resto_documenti"] = ([comporre(altri)[0]] if altri else []) + docs[1:]
    return out


def costruisci_a(camp, prog, ipa, ingressi):
    cs = camp["costruzione"]
    crit = {str(x) for x in cs["criticita"]}
    p = R / cs["ingresso"]
    ingressi[cs["ingresso"]] = sha(p)
    voci, scarti = [], []
    for r in csv.DictReader(gzip.open(p, "rt", encoding="utf-8")):
        if not r["fonte"].startswith("A") or r["criticita"] not in crit:
            continue
        ini = r["id"].split(":")[0]
        cf = r["cf"] or cs.get("cf_per_iniziativa", {}).get(ini, "")
        voci.append(dict(r, iniziativa=ini, cf=cf, importo=num(r["importo"]), crit=int(r["criticita"])))
    per = collections.defaultdict(list)
    for v in voci:
        sotto = next((s for s in camp["sotto_campagne"] if _match_a(s.get("filtro") or {}, v)), None)
        e, mot = _ente(ipa, prog, v["cf"])
        if mot:
            scarti.append({"campagna": camp["id"], "sotto": sotto["id"] if sotto else "", "cf": v["cf"],
                           "ente": (e or {}).get("ente") or v["ente"], "unita": v["id"], "importo": v["importo"], "motivo": mot})
            continue
        per[(sotto["id"], v["cf"])].append((v, e))
    cat_doc = cs["categorie_documenti"]
    testi = camp["modello_richiesta"]["documenti_richiesti"]  # le 4 categorie, n = 1..4
    nmax = cs.get("max_iniziative_per_documento", 15)
    esclusi_tec = collections.Counter()
    richieste = []
    for s in camp["sotto_campagne"]:
        for (sid, cf), ve in sorted(per.items()):
            if sid != s["id"]:
                continue
            e = ve[0][1]
            unita = []
            acc = collections.defaultdict(dict)  # categoria -> iniziativa -> voci
            for v, _ in ve:
                k = next(c for c in cat_doc if re.search(c["regex"], v["documento_atteso"]))
                if k["n"] == 0:
                    esclusi_tec[k["escluso"]] += 1
                    continue
                acc[k["n"]].setdefault(v["iniziativa"], []).append(v)

            def testo_unita(n, b):
                el = "; ".join(f"{vv[0]['oggetto'][:90]}" + (f" ({', '.join(sorted({re.sub(r' *[(].*', '', x['documento_atteso'])[:60] for x in vv}))})" if n == 2 else "")
                               for vv in b)
                return f"{testi[n - 1][0].upper()}{testi[n - 1][1:]}, per le iniziative: {el}"
            for n, per_ini in sorted(acc.items()):
                ini = sorted(per_ini.values(), key=lambda vv: -vv[0]["importo"])
                for i in range(0, len(ini), nmax):
                    b = ini[i:i + nmax]
                    unita.append({"testo": testo_unita(n, b),
                                  "ini": {vv[0]["iniziativa"]: vv[0]["importo"] for vv in b},
                                  "crit": max(x["crit"] for vv in b for x in vv), "importo": max(vv[0]["importo"] for vv in b),
                                  "voci": sum(len(vv) for vv in b),
                                  # programmazione mensile: testo per la sola iniziativa e testo senza di essa
                                  "singoli": {vv[0]["iniziativa"]: testo_unita(n, [vv]).replace(", per le iniziative: ", ", per l'iniziativa: ")
                                              for vv in b},
                                  "senza": {vv[0]["iniziativa"]: testo_unita(n, [w for w in b if w is not vv]) if len(b) > 1 else None
                                            for vv in b}})
            unita.sort(key=lambda u: (-u["crit"], -u["importo"]))
            rr = _richieste(camp, s, e, unita, MAXDOC, lambda bl: [u["testo"] for u in bl])
            for x, i in zip(rr, range(0, len(unita), MAXDOC)):
                x["voci"] = sum(u["voci"] for u in unita[i:i + MAXDOC])
                x["ini_importi"] = {k: v for u in unita[i:i + MAXDOC] for k, v in u["ini"].items()}
                x["importo"] = round(sum(x["ini_importi"].values()), 2)  # valore delle iniziative toccate (una volta sola)
                # documenti = tipo x iniziativa (A non chiede per CIG); singola: l'iniziativa di importo maggiore del
                # giro, col documento di criticità più alta fra quelli chiesti per essa (unità già ordinate per criticità)
                bl = unita[i:i + MAXDOC]
                x["n_doc_cig"] = sum(len(u["ini"]) for u in bl)
                im = max(x["ini_importi"], key=x["ini_importi"].get)
                u1 = next(u for u in bl if im in u["ini"])
                x["singola"] = {"documento": u1["singoli"][im], "cig": "", "iniziativa": im, "importo": x["ini_importi"][im]}
                x["resto_documenti"] = [t for u in bl for t in ([u["senza"][im]] if u is u1 else [u["testo"]]) if t]
            richieste += rr
    return richieste, scarti, {"voci": len(voci), **{f"voci escluse: {k}": n for k, n in esclusi_tec.items()}}


def _match_a(f, v):
    if "cf" in f and v["cf"] not in f["cf"]:
        return False
    if "iniziative" in f and v["iniziativa"] not in f["iniziative"]:
        return False
    if "escludi_cf" in f and v["cf"] in f["escludi_cf"]:
        return False
    return True


def _cig_psn_extra(ingressi):
    """CIG che l'imbuto (provider PSN) o la tabella PNRR (servizio psn) attribuiscono al PSN."""
    s = set()
    ingressi[str(ICT.relative_to(R))] = sha(ICT)
    for r in csv.DictReader(open(ICT, encoding="utf-8")):
        if "Polo Strategico" in r["provider"]:
            s.add(r["cig"])
    p = R / "report/metodo/pnrr-contratti-v3.csv"
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["servizio"] == "psn":
            s.add(r["cig"])
    return s


def costruisci_bc(camp, prog, ipa, righe_bd, extra_psn, gia, ingressi):
    cs = camp["costruzione"]
    anni = {str(a) for a in cs["anni"]}
    ogni_padre = {}
    if camp.get("padri"):
        ogni_padre.update({str(k): v for k, v in camp["padri"].items()})
    for s in camp["sotto_campagne"]:
        ogni_padre.update({str(k): v for k, v in (s.get("padri") or {}).items()})
    usa_extra = bool(cs.get("cig_extra"))
    escl = set()
    if cs.get("escludi_cig_da"):
        p = R / cs["escludi_cig_da"]
        ingressi[cs["escludi_cig_da"]] = sha(p)
        for r in csv.DictReader(open(p, encoding="utf-8")):
            for k in ("cig_derivato_nel_documento", "cig_anac_2024_2025"):
                escl |= set(re.findall(r"\b[0-9A-Z]{10}\b", r.get(k) or ""))
    scarti, unita = [], collections.defaultdict(list)
    conta = collections.Counter()
    for r in righe_bd:
        c = r["cig"]
        dalpadre = r["cig_accordo_quadro"] in ogni_padre
        if not (dalpadre or (usa_extra and c in extra_psn)):
            continue
        if c in ogni_padre:  # il padre stesso (es. CIG PSN con cig_accordo_quadro vuoto è un extra, non un padre)
            continue
        if r["cancellato"]:
            conta["cancellati"] += 1
            continue
        if r["anno_pubblicazione"] not in anni or num(r["importo_lotto"]) <= 0:
            conta["fuori anni o importo 0"] += 1
            continue
        if num(r["importo_lotto"]) < prog.get("importo_min_cig", 0):
            conta[SOTTO] += 1
            continue
        if c in escl:
            conta["documenti già acquisiti"] += 1
            continue
        if c in gia:
            conta[f"già chiesto in {gia[c]}"] += 1
            continue
        imp = num(r["importo_lotto"])
        e, mot = _ente(ipa, prog, r["cf_amministrazione_appaltante"])
        if mot:
            scarti.append({"campagna": camp["id"], "sotto": "", "cf": r["cf_amministrazione_appaltante"],
                           "ente": (e or {}).get("ente") or r["denominazione_amministrazione_appaltante"],
                           "unita": c, "importo": imp, "motivo": mot})
            continue
        u = {"cig": c, "importo": imp, "anno": r["anno_pubblicazione"], "padre": r["cig_accordo_quadro"] or "(extra PSN)",
             "oggetto": r["oggetto_lotto"] or r["oggetto_gara"]}
        sotto = next(s for s in camp["sotto_campagne"] if _match_bc(s, u, e))
        unita[(sotto["id"], e["cf"])].append((u, e))
    modelli = camp["modello_richiesta"]["documenti_richiesti"]
    richieste = []
    for s in camp["sotto_campagne"]:
        docs_tpl = [d for d in modelli if s.get("piano_fabbisogni", True) or "fabbisogni" not in d]
        for (sid, cf), ue in sorted(unita.items()):
            if sid != s["id"]:
                continue
            uu = sorted((u for u, _ in ue), key=lambda u: -u["importo"])

            def comporre(bl, docs_tpl=docs_tpl):
                el = ", ".join(f"{u['cig']} ({u['anno']})" for u in bl)
                return [d.format(cig=el) for d in docs_tpl]
            richieste += _richieste(camp, s, ue[0][1], uu, cs["cig_per_richiesta"], comporre)
    return richieste, scarti, dict(conta)


def _match_bc(s, u, e):
    if s.get("padri"):
        return u["padre"] in {str(k) for k in s["padri"]}
    f = s.get("filtro") or {}
    if "categorie" in f and e["categoria"] not in f["categorie"]:
        return False
    return True


def costruisci_d(camp, prog, ipa, gia, ingressi):
    cs = camp["costruzione"]
    p = R / cs["ingresso"]
    ingressi[cs["ingresso"]] = sha(p)
    ingressi[str(STATI.relative_to(R))] = sha(STATI)
    incerti = {r["cig"]: r["stato"] for r in csv.DictReader(gzip.open(STATI, "rt", encoding="utf-8"))
               if r["stato"] in cs["stati_incerti"]}
    pp = R / cs["pnrr"]
    ingressi[cs["pnrr"]] = sha(pp)
    pnrr = {r["cig"]: r["misura"] for r in csv.DictReader(open(pp, encoding="utf-8")) if r["misura"] in ("1.1", "1.2")}
    conta, scarti, unita, visti = collections.Counter(), [], collections.defaultdict(list), set()

    def righe_d():
        """Elenco unico (fonti B/C) e, dal 7/12/2026 (#78), gli ingressi aggiuntivi: incerti da 40.000 € dal 2024 fuori
        dall'elenco (tools/verifiche/incerti_fuori_elenco.py), solo le righe con campagna_d = si."""
        yield from csv.DictReader(gzip.open(p, "rt", encoding="utf-8"))
        for ag in cs.get("ingressi_aggiuntivi") or []:
            pa = R / ag
            ingressi[ag] = sha(pa)
            for r in csv.DictReader(gzip.open(pa, "rt", encoding="utf-8")):
                if r.get("campagna_d", "si") == "si":
                    yield r

    for r in righe_d():
        if r["fonte"] not in cs["fonti_elenco"] or not r["cig"]:
            continue
        c = r["cig"]
        if c in visti:
            continue
        visti.add(c)
        if c not in incerti:
            conta["non più incerto in stati-finali"] += 1
            continue
        if c in gia:
            conta[f"già chiesto in {gia[c]}"] += 1
            continue
        imp = num(r["importo"])
        if imp < prog.get("importo_min_cig", 0):
            conta[SOTTO] += 1
            continue
        e, mot = _ente(ipa, prog, r["cf"])
        if mot:
            scarti.append({"campagna": camp["id"], "sotto": "", "cf": r["cf"], "ente": (e or {}).get("ente") or r["ente"],
                           "unita": c, "importo": imp, "motivo": mot})
            continue
        u = {"cig": c, "importo": imp, "anno": r["anno"], "oggetto": r["oggetto"], "prio": num(r["priorita"]),
             "pnrr": c in pnrr, "stato": incerti[c]}
        sotto = next(s for s in camp["sotto_campagne"] if _match_d(s.get("filtro") or {}, u))
        unita[(sotto["id"], e["cf"])].append((u, e))
    # PNRR incerti mai passati per L0-L6: non si chiedono qui, ma nella campagna E dopo la ricerca in rete
    conta["pnrr incerti senza L0-L6 (campagna E)"] = len([c for c in pnrr if c in incerti and c not in visti and c not in gia])
    tpl = camp["modello_richiesta"]["documenti_richiesti"]
    richieste = []
    for s in camp["sotto_campagne"]:
        for (sid, cf), ue in sorted(unita.items()):
            if sid != s["id"]:
                continue
            uu = sorted((u for u, _ in ue), key=lambda u: (-u["prio"], -u["importo"]))

            def comporre(bl):  # i 3 documenti elencano i CIG del giro, ciascuno con anno e oggetto breve
                el = "; ".join(f"{u['cig']} ({u['anno'] or 'anno n.d.'}, «{(u['oggetto'] or '').split(' | ')[0][:80].strip()}»)"
                               for u in bl)
                return [d.format(cig=el) for d in tpl]
            richieste += _richieste(camp, s, ue[0][1], uu, cs["cig_per_richiesta"], comporre)
    return richieste, scarti, dict(conta)


SOTTO = "CIG sotto la soglia minima di importo"


def pnrr_candidati(cs, ingressi):
    """CIG PNRR (Misure 1.1 e 1.2) incerti in stati-finali che non sono nell'elenco unico (fonti B/C): mai cercati con
    L0-L6. -> {cig: (misura, stato)}"""
    p, pp = R / cs["ingresso"], R / cs["pnrr"]
    ingressi[cs["ingresso"]], ingressi[cs["pnrr"]] = sha(p), sha(pp)
    ingressi[str(STATI.relative_to(R))] = sha(STATI)
    incerti = {r["cig"]: r["stato"] for r in csv.DictReader(gzip.open(STATI, "rt", encoding="utf-8"))
               if r["stato"] in cs["stati_incerti"]}
    nel = {r["cig"] for r in csv.DictReader(gzip.open(p, "rt", encoding="utf-8")) if r["fonte"] in cs["fonti_elenco"]}
    pnrr = {r["cig"]: r["misura"] for r in csv.DictReader(open(pp, encoding="utf-8")) if r["misura"] in cs["misure"]}
    return {c: (m, incerti[c]) for c, m in pnrr.items() if c in incerti and c not in nel}


def costruisci_e(camp, prog, ipa, righe_bd, cand, gia, ingressi):
    """Residuo PNRR dopo la ricerca in rete. Finché la ricerca non ha lasciato il residuo, numeri PROVVISORI su tutti i
    candidati (nessun CIG ancora trovato)."""
    cs = camp["costruzione"]
    res, fin = R / cs["residuo"], R / cs["residuo_finito"]
    conta = collections.Counter()
    if res.exists() and fin.exists():  # residuo definitivo solo a ricerca L3-L4 finita (pnrr12_avanzamento.py)
        ingressi[cs["residuo"]] = sha(res)
        # 0.9: anche i CIG con gia_chiesto (B/C) restano qui e li toglie precedenza_cig, così «trovati» conta solo
        # i CIG con un documento che cita il CIG (prima i 18 già chiesti in B finivano fra i trovati)
        tieni = {r["cig"] for r in csv.DictReader(open(res, encoding="utf-8"))}
        conta["provvisorio"] = 0
    else:
        tieni = set(cand)
        conta["provvisorio"] = 1
    conta["candidati PNRR incerti senza L0-L6"] = len(cand)
    conta["trovati dalla ricerca in rete (non chiesti)"] = len(set(cand) - tieni)
    bd = {r["cig"]: r for r in righe_bd}
    scarti, unita = [], collections.defaultdict(list)
    for c in sorted(tieni & set(cand)):
        if c in gia:
            conta[f"già chiesto in {gia[c]}"] += 1
            continue
        r = bd.get(c)
        if r is None or r["cancellato"]:
            conta["non in BDNCP 2020-2026 o cancellato"] += 1
            continue
        imp = num(r["importo_lotto"])
        if imp < prog.get("importo_min_cig", 0):
            conta[SOTTO] += 1
            continue
        e, mot = _ente(ipa, prog, r["cf_amministrazione_appaltante"], r["denominazione_amministrazione_appaltante"])
        if mot:
            scarti.append({"campagna": camp["id"], "sotto": "", "cf": r["cf_amministrazione_appaltante"],
                           "ente": (e or {}).get("ente") or r["denominazione_amministrazione_appaltante"],
                           "unita": c, "importo": imp, "motivo": mot})
            continue
        u = {"cig": c, "importo": imp, "anno": r["anno_pubblicazione"], "oggetto": r["oggetto_lotto"] or r["oggetto_gara"],
             "misura": cand[c][0], "stato": cand[c][1]}
        sotto = next(s for s in camp["sotto_campagne"] if _match_e(s.get("filtro") or {}, u))
        unita[(sotto["id"], e["cf"])].append((u, e))
    tpl = camp["modello_richiesta"]["documenti_richiesti"]
    richieste = []
    for s in camp["sotto_campagne"]:
        for (sid, cf), ue in sorted(unita.items()):
            if sid != s["id"]:
                continue
            uu = sorted((u for u, _ in ue), key=lambda u: -u["importo"])

            def comporre(bl):
                el = "; ".join(f"{u['cig']} ({u['anno'] or 'anno n.d.'}, «{(u['oggetto'] or '')[:80].strip()}»)" for u in bl)
                return [d.format(cig=el) for d in tpl]
            richieste += _richieste(camp, s, ue[0][1], uu, cs["cig_per_richiesta"], comporre)
    return richieste, scarti, dict(conta)


def _match_e(f, u):
    if "misura" in f and u["misura"] != str(f["misura"]):
        return False
    if "importo_min" in f and u["importo"] < f["importo_min"]:
        return False
    return True


def _match_d(f, u):
    if f.get("pnrr") and not u["pnrr"]:
        return False
    if "importo_min" in f and u["importo"] < f["importo_min"]:
        return False
    return True


def costruisci(prog=None, camps=None, rifai_bdncp=False):
    """-> (richieste, scarti, conteggi per campagna, ingressi con sha256, meta BDNCP)."""
    prog = prog or programma()
    camps = camps or campagne(prog)
    ingressi = {str(PROG.relative_to(R)): sha(PROG), str(IPA.relative_to(R)): sha(IPA)}
    for c in camps:
        ingressi[c["_file"]] = sha(R / c["_file"])
    global MAXDOC, MAXCIG
    MAXDOC = prog["limiti"].get("max_tipi_documento_per_richiesta", MAXDOC)
    MAXCIG = prog["limiti"].get("max_cig_per_richiesta", MAXCIG)
    ipa = perimetro(prog, ingressi)
    padri, extra = set(), set()
    cand_e = {}
    for c in camps:
        if c["costruzione"]["sorgente"] == "pnrr-residuo":
            cand_e = pnrr_candidati(c["costruzione"], ingressi)
            extra |= set(cand_e)
    usa_bd = [c for c in camps if c["costruzione"]["sorgente"] == "bdncp-derivati"]
    extra_psn = set()
    for c in usa_bd:
        padri |= {str(k) for k in (c.get("padri") or {})}
        for s in c["sotto_campagne"]:
            padri |= {str(k) for k in (s.get("padri") or {})}
        if c["costruzione"].get("cig_extra"):
            extra_psn = _cig_psn_extra(ingressi)
            extra |= extra_psn
    righe_bd, meta_bd = (bdncp(padri, extra, rifai_bdncp) if usa_bd or cand_e else ([], {}))
    gia = {}  # cig -> campagna che lo chiede (precedenza_cig)
    tutte, scarti, conti = [], [], {}
    risultati = {}
    for cid in prog.get("precedenza_cig", []) + [c["id"] for c in camps]:
        c = next((x for x in camps if x["id"] == cid), None)
        if c is None or cid in risultati:
            continue
        s = c["costruzione"]["sorgente"]
        if s == "elenco-mancanti-A":
            rr, sc, cn = costruisci_a(c, prog, ipa, ingressi)
        elif s == "bdncp-derivati":
            rr, sc, cn = costruisci_bc(c, prog, ipa, righe_bd, extra_psn, gia, ingressi)
        elif s == "imbuto-incerti":
            rr, sc, cn = costruisci_d(c, prog, ipa, gia, ingressi)
        elif s == "pnrr-residuo":
            rr, sc, cn = costruisci_e(c, prog, ipa, [r for r in righe_bd if r["cig"] in cand_e], cand_e, gia, ingressi)
        else:
            raise SystemExit(f"{cid}: sorgente sconosciuta {s}")
        for x in rr:
            for g in x["cig"]:
                gia.setdefault(g, cid)
        risultati[cid] = (rr, sc, cn)
    for c in camps:
        rr, sc, cn = risultati[c["id"]]
        tutte += rr
        scarti += sc
        conti[c["id"]] = cn
    return tutte, scarti, conti, ingressi, meta_bd, ipa["risolti"]


# ---------------------------------------------------------------- calendario
def pasqua(a):
    b, c = divmod(a, 100)
    d = (19 * (a % 19) + b - b // 4 - (b - (8 * b + 13) // 25) + 15) % 30
    e = (32 + 2 * (b % 4) + 2 * (c // 4) - d - (c % 4)) % 7
    f = d + e - 7 * ((a % 19 + 11 * d + 22 * e) // 451) + 114
    return dt.date(a, f // 31, f % 31 + 1)


def festivi(a):
    f = {dt.date(a, m, g) for m, g in [(1, 1), (1, 6), (4, 25), (5, 1), (6, 2), (8, 15), (11, 1), (12, 8), (12, 25), (12, 26)]}
    p = pasqua(a)
    return f | {p, p + dt.timedelta(days=1)}


def giorno_valido(d, lim):
    """Giorno di invio. Dal 3/12/2026 (decisione di Fabio) il default è 7 giorni su 7 senza esclusioni: festivi
    (`escludi_festivi`), vigilie (`niente_vigilia_festivi`) e agosto (`pausa_agosto`) sono opzioni. Un programma senza
    queste chiavi mantiene il comportamento precedente (festivi esclusi; pausa d'agosto solo se indicata)."""
    if d.weekday() not in lim.get("giorni_invio", range(7)):
        return False
    fe = festivi(d.year) | festivi(d.year + 1)
    if lim.get("escludi_festivi", True) and d in fe:
        return False
    if lim.get("niente_vigilia_festivi") and d + dt.timedelta(days=1) in fe:
        return False
    pa = lim.get("pausa_agosto")
    if pa:
        a, b = pa
        if a <= f"{d.month:02d}-{d.day:02d}" <= b:
            return False
    return True


def tetto_casella(cas):
    """Invii al giorno di UNA casella nella finestra di invio, come SCH-R42 di Accesso Civico Online:
    min(max_per_giorno, max_per_ora x ore, max_per_minuto x minuti); i limiti assenti o nulli non contano.
    Finestra: `finestra_ore` della casella (24 dal 2/12/2026, decisione di Fabio D-27 di ACO; prima 9-12, cioè 3)."""
    h = cas.get("finestra_ore", 3)
    v = [x for x in (cas.get("max_per_giorno"), cas.get("max_per_ora") and cas["max_per_ora"] * h,
                     cas.get("max_per_minuto") and cas["max_per_minuto"] * h * 60) if x]
    return min(v)


def simula(richieste, prog, attesa_giri, lim_dominio=None):
    """Assegna una data stimata a ogni richiesta. Ordine: campagna, priorità della sotto-campagna, giro, importo.
    lim_dominio: invii al giorno per dominio PEC (None = nessun limite)."""
    lim, cas = prog["limiti"], prog["casella"]
    gap = lim["giorni_fra_richieste_per_ente"]
    cap = cas["caselle"] * tetto_casella(cas)
    rampa = lim["rampa_campagna"]
    rango = {c: i for i, c in enumerate(prog["ordine_campagne"])}
    coda = sorted((i for i in range(len(richieste)) if richieste[i]["calendario"]), key=lambda i: (rango.get(richieste[i]["campagna"], 99), richieste[i]["sotto_priorita"],
                                                         richieste[i]["giro"], -richieste[i]["importo"], richieste[i]["cf"]))
    ultimo_ente, ultimo_giro, inizio_camp = {}, {}, {}
    data = [None] * len(richieste)
    giorno = dt.date.fromisoformat(str(prog["inizio_ipotetico"]))
    restanti = coda
    while restanti:
        if not giorno_valido(giorno, lim):
            giorno += dt.timedelta(days=1)
            continue
        usati, per_dom, per_camp = 0, collections.Counter(), collections.Counter()
        rimasti = []
        for i in restanti:
            x = richieste[i]
            if usati >= cap:
                rimasti.append(i)
                continue
            k = x["campagna"]
            sett = (giorno - inizio_camp.get(k, giorno)).days // 7
            if per_camp[k] >= rampa[min(sett, len(rampa) - 1)]:
                rimasti.append(i)
                continue
            if lim_dominio and per_dom[x["dominio"]] >= lim_dominio:
                rimasti.append(i)
                continue
            le = ultimo_ente.get(x["cf"])
            if le and (giorno - le).days < gap:
                rimasti.append(i)
                continue
            kg = (k, x["sotto"], x["cf"])
            if x["giro"] > 1:
                pg = ultimo_giro.get(kg)
                if pg is None or pg[1] != x["giro"] - 1 or (giorno - pg[0]).days < attesa_giri:
                    rimasti.append(i)
                    continue
            data[i] = giorno
            usati += 1
            per_dom[x["dominio"]] += 1
            per_camp[k] += 1
            inizio_camp.setdefault(k, giorno)
            ultimo_ente[x["cf"]] = giorno
            ultimo_giro[kg] = (giorno, x["giro"])
        restanti = rimasti
        giorno += dt.timedelta(days=1)
        if giorno.year > 2040:
            raise SystemExit("calendario oltre il 2040: parametri incoerenti")
    return data


def giorni_lavorativi(a, b, lim):
    n, d = 0, a
    while d <= b:
        n += giorno_valido(d, lim)
        d += dt.timedelta(days=1)
    return n


def _base_breve(b):
    if b == "IndicePA":
        return "IndicePA"
    if b.startswith("ambito soggettivo"):
        return "ambito soggettivo: includere"
    if b.startswith("IndicePA (") and "ricondotto" not in b:
        return "IndicePA, gestore o stazione appaltante in controllo pubblico"
    if "ricondotto" in b:
        return "ricondotto all'ente di appartenenza o al successore"
    if b.startswith("indicepa-expand"):
        return "fuori IndicePA, " + re.sub(r"indicepa-expand [0-9.]+: ", "indicepa-expand ", b)
    return "fuori IndicePA e indicepa-expand, " + re.sub(r" \(.*", "", b)


# ---------------------------------------------------------------- uscite
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    data = args[0] if args else dt.date.today().isoformat()
    prog = programma()
    camps = campagne(prog)
    richieste, scarti, conti, ingressi, meta_bd, risolti = costruisci(prog, camps, "--rifai-bdncp" in sys.argv)
    lim = prog["limiti"]
    lim_dom = lim.get("invii_giorno_dominio_pec") or None   # 0.5: nessun limite per dominio PEC (decisione di Fabio)
    date = {sc: simula(richieste, prog, g, lim_dom) for sc, g in prog["scenari"].items()}
    out = R / f"esiti/{data}/accesso-civico/campagne"
    out.mkdir(parents=True, exist_ok=True)

    def imp_unico(rr):
        """0.8: importo di un gruppo di richieste con ogni iniziativa A contata una volta (B-E: CIG già unici)."""
        ini = {k: v for x in rr for k, v in (x.get("ini_importi") or {}).items()}
        return round(sum(ini.values()) + sum(x["importo"] for x in rr if not x.get("ini_importi")))

    def riass(idx):
        rr = [richieste[i] for i in idx]
        ini = {k: v for x in rr for k, v in (x.get("ini_importi") or {}).items()}
        d = {"richieste": len(rr), "enti": len({x["cf"] for x in rr}), "documenti": sum(x["n_documenti"] for x in rr),
             "cig": sum(len(x["cig"]) for x in rr), "voci_o_cig": sum(x.get("voci", x["unita"]) for x in rr),
             "iniziative": len(ini),
             # per A: valore ICT dei contratti derivati delle iniziative, contato una volta; per B-D: importo dei CIG
             "importo": round(sum(ini.values()) + sum(x["importo"] for x in rr if not x.get("ini_importi"))),
             "giri_max": max((x["giro"] for x in rr), default=0)}
        for sc in date:
            dd = [date[sc][i] for i in idx if date[sc][i]]
            d["fuori_calendario"] = sum(1 for i in idx if not richieste[i]["calendario"])
            if dd:
                d[f"primo_{sc}"], d[f"ultimo_{sc}"] = str(min(dd)), str(max(dd))
                d[f"settimane_{sc}"] = math.ceil(((max(dd) - min(dd)).days + 1) / 7)
                d[f"giorni_invio_{sc}"] = len(set(dd))
        return d

    rie = {"formato": "spesaict.accesso-civico-campagne-ict/1", "versione": VERSIONE, "data": data,
           "programma": {k: prog[k] for k in ("limiti", "casella", "inizio_ipotetico", "scenari", "ordine_campagne")},
           "limite_dominio_pec": {"invii_giorno": lim_dom,
                                  "nota": "nessun limite per gestore o dominio PEC: decisione di Fabio del 2/12/2026"},
           "campagne": {}, "totale": riass(range(len(richieste))), "ingressi": ingressi,
           "bdncp": {k: meta_bd.get(k) for k in ("righe", "zip")} if meta_bd else None}
    rie["programma"]["inizio_ipotetico"] = str(prog["inizio_ipotetico"])
    for c in camps:
        idx = [i for i, x in enumerate(richieste) if x["campagna"] == c["id"]]
        sc = [s for s in scarti if s["campagna"] == c["id"]]
        cc = riass(idx) | {"titolo": c["titolo"], "lettera": c.get("lettera"), "priorita": c.get("priorita"),
                           "conteggi": conti[c["id"]],
                           "scarti": {"unita": len(sc), "enti": len({s["cf"] for s in sc}),
                                      "importo": round(sum({str(s["unita"]).split(":")[0]: s["importo"] for s in sc}.values())),  # 0.8: A una volta per iniziativa
                                      "per_motivo": dict(collections.Counter(re.sub(r":.*", "", s["motivo"]) for s in sc)),
                                      "per_tipologia_esclusa": dict(collections.Counter(s["motivo"].split(": ", 1)[1] for s in sc if ": " in s["motivo"]))},
                           "sotto_campagne": {}}
        for s in c["sotto_campagne"]:
            si = [i for i in idx if richieste[i]["sotto"] == s["id"]]
            d = riass(si) | {"titolo": s["titolo"], "priorita": s.get("priorita")}
            d["per_categoria"] = {k: riass([i for i in si if richieste[i]["categoria"] == k])
                                  for k in sorted({richieste[i]["categoria"] for i in si})}
            d["per_categoria"] = {k: {kk: v[kk] for kk in ("richieste", "enti", "cig", "importo")} for k, v in d["per_categoria"].items()}
            d["per_fascia"] = dict(collections.Counter(fascia(prog, richieste[i]["importo"]) for i in si))
            d["per_anno_cig"] = dict(sorted(collections.Counter(a for i in si for a in richieste[i]["anni"]).items()))
            cc["sotto_campagne"][s["id"]] = d
        rie["campagne"][c["id"]] = cc

    # code per ente (enti toccati da più campagne o da più giri)
    per_ente = collections.defaultdict(list)
    for i, x in enumerate(richieste):
        per_ente[x["cf"]].append(i)
    enti = []
    for cf, idx in per_ente.items():
        x0 = richieste[idx[0]]
        n = collections.Counter(richieste[i]["lettera"] for i in idx)
        r = {"cf": cf, "codice_ipa": x0["codice_ipa"], "ente": x0["ente"], "categoria": x0["categoria"], "dominio_pec": x0["dominio"],
             "richieste": len(idx), "campagne": "".join(sorted(n)), **{f"richieste_{k}": n.get(k, 0) for k in "ABCDE"},
             "importo": imp_unico([richieste[i] for i in idx])}
        r["fuori_calendario"] = sum(1 for i in idx if not richieste[i]["calendario"])
        for sc in date:
            dd = sorted(date[sc][i] for i in idx if date[sc][i])
            r[f"primo_{sc}"], r[f"ultimo_{sc}"] = (str(dd[0]), str(dd[-1])) if dd else ("", "")
        enti.append(r)
    enti.sort(key=lambda r: (-r["richieste"], -r["importo"]))
    multi = [r for r in enti if len(r["campagne"]) > 1]
    rie["code_per_ente"] = {
        "enti": len(enti), "enti_in_piu_campagne": len(multi),
        "per_combinazione": dict(collections.Counter(r["campagne"] for r in multi)),
        "distribuzione_richieste_per_ente": dict(collections.Counter(
            "1" if r["richieste"] == 1 else "2-3" if r["richieste"] <= 3 else "4-10" if r["richieste"] <= 10 else ">10" for r in enti)),
        "primi_15": [{k: r[k] for k in ("ente", "campagne", "richieste", "richieste_A", "richieste_B", "richieste_C", "richieste_D", "richieste_E",
                                         "ultimo_minimo", "ultimo_prudente")} for r in enti[:15]],
    }
    dom = collections.Counter(x["dominio"] for x in richieste)
    rie["domini_pec_piu_carichi"] = dom.most_common(10)
    for sc in date:
        dd = [d for d in date[sc] if d]
        rie["totale"][f"giorni_lavorativi_{sc}"] = giorni_lavorativi(min(dd), max(dd), lim) if dd else 0
    rie["scarti_totali"] = {"unita": len(scarti), "per_motivo": dict(collections.Counter(re.sub(r":.*", "", s["motivo"]) for s in scarti))}
    # perimetro dell'accesso civico: esclusioni per motivo (unità, enti, euro) e vie con cui gli enti sono stati risolti
    # 0.8: l'importo si conta una volta per CIG (lo stesso CIG scartato in B e in D) e, per A, una volta per iniziativa
    # (una voce per tipo di documento della stessa iniziativa); «unita» resta il numero di voci scartate
    pm = collections.defaultdict(lambda: {"unita": 0, "enti": set(), "importo": 0.0, "chiavi": set()})
    for x in scarti:
        k = re.sub(r":.*", "", x["motivo"])
        pm[k]["unita"] += 1
        pm[k]["enti"].add(x["cf"])
        ch = str(x["unita"]).split(":")[0]
        if ch not in pm[k]["chiavi"]:
            pm[k]["chiavi"].add(ch)
            pm[k]["importo"] += x["importo"]
    dati = {"senza codice fiscale", "cf non in IndicePA né in indicepa-expand", "senza PEC in IndicePA"}
    rie["perimetro"] = {
        "esclusioni_foia": {k: {"unita": v["unita"], "cig": len(v["chiavi"]), "enti": len(v["enti"]), "importo": round(v["importo"])}
                            for k, v in sorted(pm.items(), key=lambda kv: -kv[1]["unita"]) if k not in dati},
        "lacune_dei_dati": {k: {"unita": v["unita"], "cig": len(v["chiavi"]), "enti": len(v["enti"]), "importo": round(v["importo"])}
                            for k, v in sorted(pm.items(), key=lambda kv: -kv[1]["unita"]) if k in dati},
        "enti_per_via": dict(risolti.most_common()),
        "enti_in_richiesta_per_base": dict(collections.Counter(_base_breve(x["base"]) for x in {r["cf"]: r for r in richieste}.values()).most_common()),
        "enti_con_pec_da_trovare": len({x["cf"] for x in richieste if x["pec_da_trovare"]}),
        "richieste_con_pec_da_trovare": sum(1 for x in richieste if x["pec_da_trovare"]),
        "enti_con_pec_da_tabella": dict(collections.Counter(x["pec_fonte"] for x in {r["cf"]: r for r in richieste}.values() if x["pec_fonte"]).most_common()),
        "richieste_con_pec_da_tabella": sum(1 for x in richieste if x["pec_fonte"]),
    }
    fuori = {}
    rr_cf = collections.defaultdict(list)
    for x in richieste:
        rr_cf[x["cf"]].append(x)
    for x in richieste:
        if x["base"] != "IndicePA":
            fuori.setdefault(x["cf"], {"cf": x["cf"], "ente": x["ente"].strip(), "base": x["base"], "richieste": 0, "importo": 0.0,
                                       "pec_da_trovare": x["pec_da_trovare"], "pec_fonte": x["pec_fonte"], "campagne": set()})
            fuori[x["cf"]]["richieste"] += 1
            fuori[x["cf"]]["importo"] = imp_unico(rr_cf[x["cf"]])
            fuori[x["cf"]]["campagne"].add(x["lettera"])
    with open(out / "enti-fuori-indicepa-o-societa.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["cf", "ente", "base", "campagne", "richieste", "importo", "pec_da_trovare", "pec_fonte"])
        w.writeheader()
        for r in sorted(fuori.values(), key=lambda r: -r["importo"]):
            w.writerow(r | {"campagne": "".join(sorted(r["campagne"])), "importo": round(r["importo"])})
    rie["perimetro"]["enti_societa_o_fuori_indicepa"] = len(fuori)

    (out / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    campi = ["campagna", "sotto", "giro", "cf", "codice_ipa", "ente", "categoria", "dominio", "base", "pec_fonte", "n_documenti", "cig", "importo",
             "anni", *[f"data_{sc}" for sc in date], "documenti"]
    with gzip.GzipFile(out / "richieste.csv.gz", "wb", mtime=0) as g:
        t = io.TextIOWrapper(g, encoding="utf-8", newline="")
        w = csv.DictWriter(t, campi)
        w.writeheader()
        for i, x in enumerate(richieste):
            w.writerow({k: x.get(k) for k in campi[:11]} | {"cig": " ".join(x["cig"]), "importo": x["importo"],
                       "anni": " ".join(x["anni"]), **{f"data_{sc}": str(date[sc][i] or "") for sc in date},
                       "documenti": json.dumps(x["documenti"], ensure_ascii=False)})
        t.flush()
        t.detach()
    with open(out / "enti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(enti[0]) if enti else ["cf"])
        w.writeheader()
        w.writerows(enti)
    with open(out / "scarti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["campagna", "sotto", "cf", "ente", "unita", "importo", "motivo"])
        w.writeheader()
        w.writerows(sorted(scarti, key=lambda s: (s["campagna"], s["motivo"], -s["importo"])))
    t = rie["totale"]
    print(f"{t['richieste']} richieste a {t['enti']} enti; fine minimo {t.get('ultimo_minimo')}, prudente {t.get('ultimo_prudente')} "
          f"(limite per dominio PEC: {lim_dom or 'nessuno'})")
    for cid, c in rie["campagne"].items():
        print(f"  {c['lettera']} {cid}: {c['richieste']} richieste, {c['enti']} enti, {c['cig']} CIG, {c['importo'] / 1e6:.1f} M€, "
              f"fine {c.get('ultimo_minimo')} / {c.get('ultimo_prudente')}; scarti {c['scarti']['unita']}")
        for sid, s in c["sotto_campagne"].items():
            print(f"     {sid}: {s['richieste']} rich., {s['enti']} enti, {s['cig']} CIG, {s['importo'] / 1e6:.1f} M€, giri max {s['giri_max']}")
    print("uscite in", out.relative_to(R))


if __name__ == "__main__":
    main()
