#!/usr/bin/env python3
"""Campagne di accesso civico sulla spesa ICT: richieste, enti, code per ente e calendario (#86, #58; 0.1, 2/12/2026).
NESSUNA RICHIESTA, NESSUN INVIO: conta e pianifica.

Legge il programma (config/accesso-civico/campagne-ict.yaml: limiti di Accesso Civico Online, casella, scenari, ordine)
e le campagne config/accesso-civico/campagne/cmp-ict-*.yaml (formato spesaict.accesso-civico-campagna/1 esteso con
`costruzione`, `sotto_campagne`, `modello_richiesta`, `aco`). Per ogni campagna costruisce le richieste:

  A  elenco-mancanti-A   voci A dell'elenco unico dei mancanti (convenzioni), per centrale di committenza;
  B  bdncp-derivati      CIG derivati (cig_accordo_quadro) dei lotti indicati, per ente aderente;
  C  bdncp-derivati      CIG derivati della convenzione PSN + CIG che l'imbuto o il PNRR attribuiscono al PSN;
  D  imbuto-incerti      voci B/C dell'elenco unico (già passate per L0-L6) ancora incerte in stati-finali.csv.gz.

Una richiesta = un ente, al massimo 5 documenti (CAM-R04). Più richieste allo stesso ente nella stessa campagna sono
«giri» successivi (in Accesso Civico Online un ente compare una volta per campagna, CAM-R03). Un CIG chiesto da una
campagna non torna nelle successive (precedenza_cig). Gli enti si risolvono per codice fiscale su IndicePA (mirror):
senza codice IPA, senza PEC o con tipologia esclusa (società, gestori, stazioni appaltanti) si contano negli scarti.

Calendario stimato (simulazione giorno per giorno dalla data ipotetica del programma), con i limiti della politica di
invio di Accesso Civico Online: 1 richiesta ogni 7 giorni per ente su tutte le campagne, giri successivi dello stesso
ente dopo 7 (scenario «minimo») o 37 giorni («prudente»: si aspetta la risposta), ≤ 3 invii al giorno per dominio PEC,
rampa 50/200/500 al giorno per campagna, tetto giornaliero della casella, lun-ven, niente vigilie di festivi né 5-25 agosto.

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

VERSIONE = "0.1"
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
MAXDOC = 5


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
    per_cf = {}
    for r in csv.DictReader(open(IPA, encoding="utf-8-sig"), delimiter="\t"):
        pec = next((r[f"mail{i}"] for i in range(1, 6) if (r.get(f"tipo_mail{i}") or "").lower() == "pec"
                    and r.get(f"mail{i}") not in (None, "", "null")), "")
        cf = (r.get("cf") or "").strip()
        if cf and (cf not in per_cf or (pec and not per_cf[cf]["pec"])):
            per_cf[cf] = {"codice_ipa": r["cod_amm"], "ente": r["des_amm"], "pec": pec.strip().lower(),
                          "tipologia_amm": r["tipologia_amm"], "tipologia_istat": r["tipologia_istat"]}
    return per_cf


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
def _ente(ipa, prog, cf, nome=""):
    e = ipa.get((cf or "").strip())
    if not cf:
        return None, "senza codice fiscale"
    if e is None:
        return None, "cf non in IndicePA"
    if cf in (prog.get("cf_esclusi") or {}):
        return dict(e, cf=cf), f"cf escluso: {prog['cf_esclusi'][cf]}"
    if e["tipologia_amm"] in prog.get("tipologie_amm_escluse", []):
        return dict(e, cf=cf), f"tipologia esclusa: {e['tipologia_amm']}"
    if not e["pec"]:
        return dict(e, cf=cf), "senza PEC in IndicePA"
    return dict(e, cf=cf, categoria=categoria(prog, e["tipologia_istat"]), dominio=e["pec"].split("@")[-1]), None


def _richieste(camp, sotto, e, docs_unita, per_richiesta, comporre):
    """docs_unita: unità ordinate (voci o CIG); per_richiesta: quante unità per giro; comporre(unità)->documenti."""
    out = []
    for g, i in enumerate(range(0, len(docs_unita), per_richiesta), start=1):
        blocco = docs_unita[i:i + per_richiesta]
        docs = comporre(blocco)
        assert 0 < len(docs) <= MAXDOC, (camp["id"], len(docs))
        out.append({"campagna": camp["id"], "lettera": camp.get("lettera", ""), "sotto": sotto["id"],
                    "sotto_priorita": sotto.get("priorita", 9), "calendario": sotto.get("calendario", True), "giro": g, "cf": e["cf"], "codice_ipa": e["codice_ipa"],
                    "ente": e["ente"], "pec": e["pec"], "dominio": e["dominio"], "categoria": e["categoria"],
                    "tipologia_istat": e["tipologia_istat"], "n_documenti": len(docs), "documenti": docs,
                    "cig": [u["cig"] for u in blocco if u.get("cig")], "unita": len(blocco),
                    "importo": round(sum(u.get("importo", 0) for u in blocco), 2),
                    "anni": sorted({str(u.get("anno")) for u in blocco if u.get("anno")})})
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
            for n, per_ini in sorted(acc.items()):
                ini = sorted(per_ini.values(), key=lambda vv: -vv[0]["importo"])
                for i in range(0, len(ini), nmax):
                    b = ini[i:i + nmax]
                    el = "; ".join(f"{vv[0]['oggetto'][:90]}" + (f" ({', '.join(sorted({re.sub(r' *[(].*', '', x['documento_atteso'])[:60] for x in vv}))})" if n == 2 else "")
                                   for vv in b)
                    unita.append({"testo": f"{testi[n - 1][0].upper()}{testi[n - 1][1:]}, per le iniziative: {el}",
                                  "ini": {vv[0]["iniziativa"]: vv[0]["importo"] for vv in b},
                                  "crit": max(x["crit"] for vv in b for x in vv), "importo": max(vv[0]["importo"] for vv in b),
                                  "voci": sum(len(vv) for vv in b)})
            unita.sort(key=lambda u: (-u["crit"], -u["importo"]))
            rr = _richieste(camp, s, e, unita, MAXDOC, lambda bl: [u["testo"] for u in bl])
            for x, i in zip(rr, range(0, len(unita), MAXDOC)):
                x["voci"] = sum(u["voci"] for u in unita[i:i + MAXDOC])
                x["ini_importi"] = {k: v for u in unita[i:i + MAXDOC] for k, v in u["ini"].items()}
                x["importo"] = round(sum(x["ini_importi"].values()), 2)  # valore delle iniziative toccate (una volta sola)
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
    for r in csv.DictReader(gzip.open(p, "rt", encoding="utf-8")):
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
        e, mot = _ente(ipa, prog, r["cf"])
        if mot:
            scarti.append({"campagna": camp["id"], "sotto": "", "cf": r["cf"], "ente": (e or {}).get("ente") or r["ente"],
                           "unita": c, "importo": imp, "motivo": mot})
            continue
        u = {"cig": c, "importo": imp, "anno": r["anno"], "oggetto": r["oggetto"], "prio": num(r["priorita"]),
             "pnrr": c in pnrr, "stato": incerti[c]}
        sotto = next(s for s in camp["sotto_campagne"] if _match_d(s.get("filtro") or {}, u))
        unita[(sotto["id"], e["cf"])].append((u, e))
    # PNRR incerti mai passati per L0-L6: contati, non chiesti
    nel = visti
    pnrr_fuori = [c for c in pnrr if c in incerti and c not in nel and c not in gia]
    conta["pnrr incerti senza L0-L6 (non chiesti)"] = len(pnrr_fuori)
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
    ipa = indicepa()
    padri, extra = set(), set()
    usa_bd = [c for c in camps if c["costruzione"]["sorgente"] == "bdncp-derivati"]
    extra_psn = set()
    for c in usa_bd:
        padri |= {str(k) for k in (c.get("padri") or {})}
        for s in c["sotto_campagne"]:
            padri |= {str(k) for k in (s.get("padri") or {})}
        if c["costruzione"].get("cig_extra"):
            extra_psn = _cig_psn_extra(ingressi)
            extra |= extra_psn
    righe_bd, meta_bd = (bdncp(padri, extra, rifai_bdncp) if usa_bd else ([], {}))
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
    return tutte, scarti, conti, ingressi, meta_bd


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
    if d.weekday() not in lim["giorni_invio"]:
        return False
    fe = festivi(d.year) | festivi(d.year + 1)
    if d in fe or (lim.get("niente_vigilia_festivi") and d + dt.timedelta(days=1) in fe):
        return False
    a, b = lim.get("pausa_agosto", ["08-05", "08-25"])
    if f"{d.month:02d}-{d.day:02d}" >= a and f"{d.month:02d}-{d.day:02d}" <= b:
        return False
    return True


def simula(richieste, prog, attesa_giri):
    """Assegna una data stimata a ogni richiesta. Ordine: campagna, priorità della sotto-campagna, giro, importo."""
    lim, cas = prog["limiti"], prog["casella"]
    gap = lim["giorni_fra_richieste_per_ente"]
    cap = cas["caselle"] * cas["max_per_giorno"]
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
            if per_dom[x["dominio"]] >= lim["invii_giorno_dominio_pec"]:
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


# ---------------------------------------------------------------- uscite
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    data = args[0] if args else dt.date.today().isoformat()
    prog = programma()
    camps = campagne(prog)
    richieste, scarti, conti, ingressi, meta_bd = costruisci(prog, camps, "--rifai-bdncp" in sys.argv)
    date = {sc: simula(richieste, prog, g) for sc, g in prog["scenari"].items()}
    lim = prog["limiti"]
    out = R / f"esiti/{data}/accesso-civico/campagne"
    out.mkdir(parents=True, exist_ok=True)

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
           "campagne": {}, "totale": riass(range(len(richieste))), "ingressi": ingressi,
           "bdncp": {k: meta_bd.get(k) for k in ("righe", "zip")} if meta_bd else None}
    rie["programma"]["inizio_ipotetico"] = str(prog["inizio_ipotetico"])
    for c in camps:
        idx = [i for i, x in enumerate(richieste) if x["campagna"] == c["id"]]
        sc = [s for s in scarti if s["campagna"] == c["id"]]
        cc = riass(idx) | {"titolo": c["titolo"], "lettera": c.get("lettera"), "priorita": c.get("priorita"),
                           "conteggi": conti[c["id"]],
                           "scarti": {"unita": len(sc), "enti": len({s["cf"] for s in sc}),
                                      "importo": round(sum(s["importo"] for s in sc)),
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
             "richieste": len(idx), "campagne": "".join(sorted(n)), **{f"richieste_{k}": n.get(k, 0) for k in "ABCD"},
             "importo": round(sum(richieste[i]["importo"] for i in idx))}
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
        "primi_15": [{k: r[k] for k in ("ente", "campagne", "richieste", "richieste_A", "richieste_B", "richieste_C", "richieste_D",
                                         "ultimo_minimo", "ultimo_prudente")} for r in enti[:15]],
    }
    dom = collections.Counter(x["dominio"] for x in richieste)
    rie["domini_pec_piu_carichi"] = dom.most_common(10)
    for sc in date:
        dd = [d for d in date[sc] if d]
        rie["totale"][f"giorni_lavorativi_{sc}"] = giorni_lavorativi(min(dd), max(dd), lim) if dd else 0
    rie["scarti_totali"] = {"unita": len(scarti), "per_motivo": dict(collections.Counter(re.sub(r":.*", "", s["motivo"]) for s in scarti))}

    (out / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    campi = ["campagna", "sotto", "giro", "cf", "codice_ipa", "ente", "categoria", "dominio", "n_documenti", "cig", "importo",
             "anni", *[f"data_{sc}" for sc in date], "documenti"]
    with gzip.GzipFile(out / "richieste.csv.gz", "wb", mtime=0) as g:
        t = io.TextIOWrapper(g, encoding="utf-8", newline="")
        w = csv.DictWriter(t, campi)
        w.writeheader()
        for i, x in enumerate(richieste):
            w.writerow({k: x.get(k) for k in campi[:9]} | {"cig": " ".join(x["cig"]), "importo": x["importo"],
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
    print(f"{t['richieste']} richieste a {t['enti']} enti; fine minimo {t.get('ultimo_minimo')}, prudente {t.get('ultimo_prudente')}")
    for cid, c in rie["campagne"].items():
        print(f"  {c['lettera']} {cid}: {c['richieste']} richieste, {c['enti']} enti, {c['cig']} CIG, {c['importo'] / 1e6:.1f} M€, "
              f"fine {c.get('ultimo_minimo')} / {c.get('ultimo_prudente')}; scarti {c['scarti']['unita']}")
        for sid, s in c["sotto_campagne"].items():
            print(f"     {sid}: {s['richieste']} rich., {s['enti']} enti, {s['cig']} CIG, {s['importo'] / 1e6:.1f} M€, giri max {s['giri_max']}")
    print("uscite in", out.relative_to(R))


if __name__ == "__main__":
    main()
