#!/usr/bin/env python3
"""Ingresso dell'acquisizione L2-L4 per i CIG PNRR cloud (Misure 1.1 e 1.2) ancora incerti e mai passati per L0-L6
(#86, decisione di Fabio del 2/12/2026). È l'insieme che la campagna D conta a parte e non chiede
(tools/verifiche/campagne_accesso_civico_ict.py, costruisci_d: «pnrr incerti senza L0-L6 (non chiesti)»).

Insieme (stessa definizione di costruisci_d):
  pnrr     righe di report/metodo/pnrr-contratti-v3.csv con misura 1.1 o 1.2;
  incerti  CIG con stato incerto-s6 o incerto-marchio in lavoro/imbuto/stati-finali.csv.gz;
  esclusi  CIG con fonte B-residuo-imbuto o C-via6-c1 in esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz
           (già passati per L0-L6).
  I CIG già chiesti dalle campagne B e C (esiti/<ultima>/accesso-civico/campagne/richieste.csv.gz) NON si tolgono:
  cercarli in rete costa poco e il documento trovato evita la richiesta. Sono marcati nella colonna `gia_chiesto` e
  contati a parte (con e senza il filtro).

L0-L1 (testo BDNCP, collegamento all'accordo quadro, CUP e dati PNRR) sono deterministici e li ha già applicati
l'imbuto (tools/analisi/imbuto.py, pnrr_cloud.py): questi CIG sono incerti DOPO L0-L1, quindi non si rifanno. L2 (link
TED) e il link PVL (documenti_di_gara_link) entrano qui come colonne `link_ted` e `link`; L3-L4 li usa pnrr12.sh.

Colonne (compatibili con piattaforme_cig.py e at_cig.py): cig, priorita (M1.1/M1.2), importo, anno,
stazione_appaltante, link, link_ted, oggetto, cf, misura, cup, stato_imbuto, gia_chiesto. Ordine: importo decrescente.
CF della stazione appaltante: link PVL (cf_sa) e, per gli altri, CIG ANAC (at_cig.cf_dei_cig: duckdb 6 GB, 2 thread);
si salvano in <dir>/cf.json, che at_cig.py riusa (CF_JSON) senza rifare la passata.

Modalità --l4: dopo L3 (e MePA) scrive <dir>/l4-ingresso.csv con i CIG che L3 non ha chiuso (nessun documento che cita
il CIG), con `link` vuoto (at_cig.py lavora solo sulle righe senza link) e il link PVL spostato in `link_pvl`.
Uso (server): SPESAICT_BASE=$PWD nice .venv/bin/python tools/acquisizione/pnrr12_ingresso.py lavoro/pnrr12
              SPESAICT_BASE=$PWD nice .venv/bin/python tools/acquisizione/pnrr12_ingresso.py lavoro/pnrr12 --l4
"""
import collections, csv, glob, gzip, json, os, sys
from pathlib import Path
from urllib.parse import urlsplit

R = Path(__file__).resolve().parents[2]
BASE = Path(os.environ.get("SPESAICT_BASE", R))
csv.field_size_limit(10**9)
PNRR = R / "report/metodo/pnrr-contratti-v3.csv"
STATI = BASE / "lavoro/imbuto/stati-finali.csv.gz"
ELENCO = R / "esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz"
FONTI_L0L6 = ("B-residuo-imbuto", "C-via6-c1")
STATI_INCERTI = ("incerto-s6", "incerto-marchio")
CAMPI = ["cig", "priorita", "importo", "anno", "stazione_appaltante", "link", "link_ted", "oggetto", "cf", "misura",
         "cup", "stato_imbuto", "gia_chiesto"]


def num(x):
    try: return float(x or 0)
    except ValueError: return 0.0


def specificita(u):
    p = urlsplit(u if "://" in u else "http://" + u)
    return len(p.path.strip("/")) + len(p.query)


def gia_chiesti():
    """CIG nelle richieste delle campagne B e C (ultima costruzione delle campagne)."""
    ff = sorted(glob.glob(str(R / "esiti/*/accesso-civico/campagne/richieste.csv.gz")))
    if not ff: return {}, None
    g = {}
    for r in csv.DictReader(gzip.open(ff[-1], "rt", encoding="utf-8")):
        if r["campagna"].startswith(("cmp-ict-b", "cmp-ict-c")):
            for c in r["cig"].split():
                g.setdefault(c, r["campagna"])
    return g, str(Path(ff[-1]).relative_to(R))


def insieme():
    incerti = {r["cig"]: r["stato"] for r in csv.DictReader(gzip.open(STATI, "rt", encoding="utf-8"))
               if r["stato"] in STATI_INCERTI}
    pnrr = {}
    for r in csv.DictReader(open(PNRR, encoding="utf-8")):
        if r["misura"] in ("1.1", "1.2"): pnrr.setdefault(r["cig"], r)
    l0l6 = {r["cig"] for r in csv.DictReader(gzip.open(ELENCO, "rt", encoding="utf-8"))
            if r["fonte"] in FONTI_L0L6 and r["cig"]}
    sel = {c: r for c, r in pnrr.items() if c in incerti and c not in l0l6}
    return sel, incerti


def main_ingresso(d):
    sel, incerti = insieme()
    gia, f_gia = gia_chiesti()
    link = collections.defaultdict(set); ted, cf = {}, {}
    for r in csv.DictReader(open(BASE / "lavoro/pvl/link_cig.csv", encoding="utf-8")):
        if r["cig"] in sel:
            u = (r["documenti_di_gara_link"] or "").strip().strip('"')
            if u: link[r["cig"]].add(u)
            if r["link_eform_ted"]: ted[r["cig"]] = r["link_eform_ted"]
            if r["cf_sa"]: cf.setdefault(r["cig"], r["cf_sa"].strip())
    manca = [c for c in sel if c not in cf]
    if manca:
        sys.path.insert(0, str(R / "tools/acquisizione"))
        os.environ.pop("CF_JSON", None)
        import at_cig
        for c, v in at_cig.cf_dei_cig(manca).items():
            if v: cf[c] = v.strip()
    (d / "cf.json").write_text(json.dumps(cf, sort_keys=True), encoding="utf-8")
    righe = sorted(sel.items(), key=lambda kv: (-num(kv[1]["importo_lotto"]), kv[0]))
    with open(d / "ingresso.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(CAMPI)
        for c, r in righe:
            ls = sorted(link.get(c, ()), key=lambda u: -specificita(u))
            w.writerow([c, "M" + r["misura"], r["importo_lotto"], r["anno"], r["stazione_appaltante"], ls[0] if ls else "",
                        ted.get(c, ""), (r["testo"] or "")[:200], cf.get(c, ""), r["misura"], r["cup"], incerti[c],
                        gia.get(c, "")])
    per = collections.defaultdict(collections.Counter)
    for c, r in sel.items():
        for k in (r["misura"], "totale"):
            per[k]["cig"] += 1; per[k]["euro"] += num(r["importo_lotto"])
            if c not in gia: per[k]["cig_senza_gia_chiesti"] += 1; per[k]["euro_senza_gia_chiesti"] += num(r["importo_lotto"])
            if link.get(c): per[k]["con_link_pvl"] += 1
            if c in ted: per[k]["con_link_ted"] += 1
            if c in cf: per[k]["con_cf"] += 1
    rias = {"insieme": {k: {a: round(b, 2) for a, b in v.items()} for k, v in sorted(per.items())},
            "gia_chiesti_per_campagna": dict(collections.Counter(gia[c] for c in sel if c in gia)),
            "richieste_campagne": f_gia,
            "per_stato_imbuto": dict(collections.Counter(incerti[c] for c in sel)),
            "per_anno": dict(sorted(collections.Counter(r["anno"] for r in sel.values()).items())),
            "l0_l1": "applicati dall'imbuto (tools/analisi/imbuto.py, pnrr_cloud.py): CIG incerti dopo L0-L1, non si rifanno"}
    (d / "ingresso.json").write_text(json.dumps(rias, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rias, ensure_ascii=False, indent=1))


def main_l4(d):
    """Residuo dopo L3/MePA: CIG senza un documento che cita il CIG (ultima riga di out/esiti.jsonl per CIG)."""
    l3 = {}
    if (d / "out/esiti.jsonl").exists():
        for l in open(d / "out/esiti.jsonl", encoding="utf-8"):
            x = json.loads(l); l3[x["cig"]] = x
    cita = lambda c: any(dd.get("cig_presente") for dd in (l3.get(c) or {}).get("documenti") or [])
    ing = list(csv.DictReader(open(d / "ingresso.csv", encoding="utf-8")))
    n = 0
    with open(d / "l4-ingresso.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPI + ["link_pvl", "esito_l3"]); w.writeheader()
        for r in ing:
            if cita(r["cig"]): continue
            w.writerow({**r, "link": "", "link_pvl": r["link"], "esito_l3": (l3.get(r["cig"]) or {}).get("esito", "")}); n += 1
    print(len(ing), "CIG nell'ingresso,", len(ing) - n, "chiusi da L3 (documento che cita il CIG),", n, "a L4", flush=True)


if __name__ == "__main__":
    d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
    main_l4(d) if "--l4" in sys.argv else main_ingresso(d)
