#!/usr/bin/env python3
"""Contratti incerti da 40.000 € in su, dal 2024, rimasti fuori dall'elenco unico dei mancanti: perché, e quali vanno
chiesti nella campagna D (#78, 7/12/2026).

Versione 0.1. Perché: il rendiconto del risultato parziale 1.0 (§ 6.3) ha trovato 1.730 CIG incerti da 40.000 € in su
(3,57 mld netti) né nell'elenco dei mancanti del 20/11 (ingresso della campagna D) né in una campagna. L'elenco prende
il residuo solo da lavoro/residuo-s6/ingresso.csv (G3 fuori dai lotti della via 6, G2, RX, campione G4) e dalla via 6
ferma a C1: restavano fuori i CIG letti dalla via 6 con proposta non controvalidata o senza esito, il marchio incerto
fuori dalle convenzioni (mai cercato CIG per CIG) e i CIG entrati nel residuo dopo l'ingresso.
Regola (config/accesso-civico/campagne/cmp-ict-d-contratti-incerti.yaml, criteri e costruzione.ingressi_aggiuntivi):
  entrano nella campagna D i CIG con stato incerto-s6 o incerto-marchio in lavoro/imbuto/stati-finali.csv.gz, anno
  dal 2024, importo lordo da 40.000 €, assenti dall'elenco unico (fonti B e C), non PNRR 1.1/1.2 (vanno nella E),
  TRANNE quelli per cui un documento che cita il CIG è già archiviato (si legge, non si chiede: motivo
  «atto-trovato-da-leggere»). Ambito soggettivo, PEC e soglie restano quelli della campagna D.
  Il 2020-2023 resta fuori: importi lordi dei massimali e licenze non verificate (rendiconto § 3.2).
Motivi (colonna «motivo», uno per CIG, nell'ordine):
  via6-proposta-cloud         via 6: cloud (asse A incluso-certo), proposta non controvalidata (revisione C1-C4);
  via6-proposta-ict-non-cloud via 6: ICT non cloud, proposta non controvalidata;
  via6-non-ict-non-applicato  via 6: non ICT, ma la regola di perimetro non si applica (CPV ICT o segnali cloud);
  via6-senza-esito            via 6 letta, asse A incerto;
  marchio-fuori-convenzioni   incerto-marchio: mai nell'ingresso del residuo (solo le adesioni alle convenzioni sono in B);
  atto-trovato-da-leggere     nell'ingresso del residuo, documento che cita il CIG già trovato (L0-L6): non si chiede;
  residuo-dopo-ingresso       residuo S6 non nell'ingresso L0-L6 (entrato con imbuto 0.3.4 o righe nuove).
Uscite: esiti/<data>/accesso-civico/incerti-fuori-elenco.csv.gz (stesse colonne dell'elenco unico + motivo, campagna_d)
        e incerti-fuori-elenco.json (conteggi, sha256 degli ingressi).
Uso: python3 tools/verifiche/incerti_fuori_elenco.py AAAA-MM-GG
"""
import collections
import csv
import glob
import gzip
import hashlib
import io
import json
import math
import os
import sys
from datetime import date

VERSIONE = "0.1"
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GIORNO = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
csv.field_size_limit(10**9)
SF = os.environ.get("IMBUTO_STATI_FINALI", os.path.join(R, "lavoro/imbuto/stati-finali.csv.gz"))
ICT = os.environ.get("IMBUTO_ICT", os.path.join(R, "lavoro/imbuto/ict.csv"))
ELENCO = os.path.join(R, "esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz")
FONTI_ELENCO = ("B-residuo-imbuto", "C-via6-c1")
PNRR = os.path.join(R, "report/metodo/pnrr-contratti-v3.csv")
V6 = os.path.join(R, "report/metodo/llm/imbuto-g1g3/verificati.jsonl")
ING = os.path.join(R, "lavoro/residuo-s6/ingresso.csv")
P66 = sorted(glob.glob(os.path.join(R, "esiti/*/imbuto/residuo-s6-per-66.csv")))[-1]
CF = os.path.join(R, "lavoro/inhouse/cig-cf.csv.gz")
PER = sorted(glob.glob(os.path.join(R, "esiti/*/imbuto/perimetro-via6/scartati.csv")))
SOGLIA, DAL = 40000.0, 2024
NON_D = {"atto-trovato-da-leggere"}
CRIT = {"via6-proposta-cloud": 3, "marchio-fuori-convenzioni": 3}
CAMPI = ["fonte", "id", "cig", "cf", "codice_ipa", "ente", "pec", "pec_fonte", "rpct", "oggetto", "documento_atteso",
         "importo", "anno", "criticita", "peso_valore", "priorita", "livelli_tentati", "esito_livelli", "note",
         "motivo", "campagna_d", "stato", "euro_netti"]


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for b in iter(lambda: x.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def peso(imp):  # come tools/accesso_civico/elenco_mancanti.py
    return round(min(5.0, 1 + math.log10(1 + max(imp, 0) / 1e5)), 3)


def main():
    el = {r["cig"] for r in csv.DictReader(gzip.open(ELENCO, "rt", encoding="utf-8")) if r["cig"] and r["fonte"] in FONTI_ELENCO}
    pn = {r["cig"] for r in csv.DictReader(open(PNRR, encoding="utf-8")) if r["misura"] in ("1.1", "1.2")}
    sel = {}
    for r in csv.DictReader(gzip.open(SF, "rt", encoding="utf-8")):
        if (r["stato"] in ("incerto-s6", "incerto-marchio") and int(r["anno"] or 0) >= DAL
                and float(r["euro_lordi"] or 0) >= SOGLIA and r["cig"] not in el and r["cig"] not in pn):
            sel[r["cig"]] = r
    v6 = {}
    for l in open(V6, encoding="utf-8"):
        if l.strip():
            x = json.loads(l)
            v6[x["cig"].strip().upper()] = x.get("asse_a") or {}
    per_scart = {}
    if PER:
        per_scart = {r["cig"]: r["condizione_mancante"] for r in csv.DictReader(open(PER[-1], encoding="utf-8"))}
    ing = {r["cig"]: r["priorita"] for r in csv.DictReader(open(ING, encoding="utf-8"))}
    mat = {r["cig"]: r.get("materiale", "") for r in csv.DictReader(open(P66, encoding="utf-8"))}
    cf = {r["cig"]: r["cf_sa"] for r in csv.DictReader(gzip.open(CF, "rt", encoding="utf-8")) if r["cig"] in sel}
    ict = {}
    with open(ICT, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            c = r["cig"]
            if c in sel and (c not in ict or (r["cpv_ict"] != "1", r["cod_cpv"]) < (ict[c]["cpv_ict"] != "1", ict[c]["cod_cpv"])):
                ict[c] = r

    def motivo(c, st):
        a = v6.get(c)
        if a is not None:
            if a.get("stato") == "incluso-certo":
                return "via6-proposta-cloud", "via 6 (proposta cloud non controvalidata)"
            if a.get("stato") == "escluso-certo" and a.get("ict") == "n":
                return "via6-non-ict-non-applicato", f"via 6 (non ICT; regola di perimetro non applicata: {per_scart.get(c, '?')})"
            if a.get("stato") == "escluso-certo":
                return "via6-proposta-ict-non-cloud", "via 6 (proposta ICT non cloud non controvalidata)"
            return "via6-senza-esito", "via 6 (asse A incerto)"
        if st == "incerto-marchio":
            return "marchio-fuori-convenzioni", "nessuno (marchio incerto fuori dalle convenzioni)"
        if c in ing and mat.get(c) == "documento-cita-cig":
            return "atto-trovato-da-leggere", f"L0-L6 ({ing[c]}): documento che cita il CIG trovato"
        if c in ing:
            return "residuo-dopo-ingresso", f"L0-L6 ({ing[c]}) senza voce nell'elenco"
        return "residuo-dopo-ingresso", "nessuno (entrato nel residuo dopo l'ingresso L0-L6)"

    righe = []
    conta = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for c in sorted(sel):
        r = sel[c]
        i = ict.get(c, {})
        m, liv = motivo(c, r["stato"])
        imp = float(r["euro_lordi"] or 0)
        cr = CRIT.get(m, 2)
        d = "no" if m in NON_D else "si"
        conta[(m, d)][0] += 1; conta[(m, d)][1] += imp; conta[(m, d)][2] += float(r["euro_netti"] or 0)
        righe.append({"fonte": "F-incerti-fuori-elenco", "id": f"F:{c}", "cig": c, "cf": cf.get(c, ""), "codice_ipa": "",
                      "ente": i.get("stazione_appaltante", ""), "pec": "", "pec_fonte": "", "rpct": "",
                      "oggetto": (i.get("testo") or "")[:300], "documento_atteso": "", "importo": imp, "anno": r["anno"],
                      "criticita": cr, "peso_valore": peso(imp), "priorita": round(cr * peso(imp), 3),
                      "livelli_tentati": liv, "esito_livelli": "", "note": f"strato {i.get('strato', '?')} {i.get('sottoclasse', '')}".strip(),
                      "motivo": m, "campagna_d": d, "stato": r["stato"], "euro_netti": r["euro_netti"]})
    out = os.path.join(R, "esiti", GIORNO, "accesso-civico")
    os.makedirs(out, exist_ok=True)
    with gzip.GzipFile(os.path.join(out, "incerti-fuori-elenco.csv.gz"), "wb", mtime=0) as g:
        t = io.TextIOWrapper(g, encoding="utf-8", newline="")
        w = csv.DictWriter(t, CAMPI)
        w.writeheader()
        w.writerows(righe)
        t.flush(); t.detach()
    ris = {"formato": "spesaict.incerti-fuori-elenco/1", "versione": VERSIONE, "data": GIORNO,
           "strumento": "tools/verifiche/incerti_fuori_elenco.py",
           "regola": f"incerti dal {DAL}, importo lordo >= {SOGLIA:.0f}, assenti dall'elenco (fonti {', '.join(FONTI_ELENCO)}), non PNRR 1.1/1.2",
           "ingressi": {os.path.relpath(p, R): sha(p) for p in (SF, ICT, ELENCO, PNRR, V6, ING, P66, CF) + tuple(PER[-1:])},
           "cig": len(righe),
           "per_motivo": [{"motivo": k[0], "campagna_d": k[1], "cig": v[0], "euro_lordi": round(v[1], 2), "euro_netti": round(v[2], 2)}
                          for k, v in sorted(conta.items(), key=lambda x: -x[1][2])]}
    with open(os.path.join(out, "incerti-fuori-elenco.json"), "w", encoding="utf-8") as f:
        json.dump(ris, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for x in ris["per_motivo"]:
        print(f"{x['motivo']:30s} D={x['campagna_d']:2s} {x['cig']:5d} {x['euro_netti'] / 1e9:6.3f} mld netti")


if __name__ == "__main__":
    main()
