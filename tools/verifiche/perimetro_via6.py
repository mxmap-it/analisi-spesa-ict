#!/usr/bin/env python3
"""Regola di perimetro «via 6 + CPV»: contratti non ICT da togliere dal residuo incerto (#78).

Versione 0.1 (7/12/2026). Regola, fonti e perché in config/perimetro_via6.yaml.

Ingressi: report/metodo/llm/imbuto-g1g3/verificati.jsonl (via 6), lavoro/imbuto/ict.csv (CPV e testo di ogni riga).
Uscite in esiti/<data>/imbuto/perimetro-via6/:
  perimetro-cig.csv   una riga per CIG che la regola toglie (cig, a, motivo, fonte): la legge imbuto_spostamenti.py (livello PER);
  scartati.csv        proposte «non ICT» della via 6 che la regola NON applica, con la condizione mancante;
  riepilogo.json/.md  conteggi, sha256 degli ingressi.
La concordanza con i livelli più forti (L4, verifiche manuali) si misura in imbuto_spostamenti.py, che li vede tutti.

Uso: python3 tools/verifiche/perimetro_via6.py AAAA-MM-GG
"""
import collections
import csv
import hashlib
import json
import os
import re
import sys
from datetime import date

import yaml

VERSIONE = "0.1"
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GIORNO = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
ICT = os.environ.get("IMBUTO_ICT", os.path.join(R, "lavoro/imbuto/ict.csv"))
CFG_P = os.path.join(R, "config/perimetro_via6.yaml")
CFG = yaml.safe_load(open(CFG_P, encoding="utf-8"))
V6 = os.path.join(R, CFG["fonte_via6"])
OUT = os.path.join(R, "esiti", GIORNO, "imbuto", "perimetro-via6")
VIETA = re.compile(CFG["testo_vieta"])
csv.field_size_limit(10**9)


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for b in iter(lambda: x.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    prop = {}
    for l in open(V6, encoding="utf-8"):
        if not l.strip():
            continue
        x = json.loads(l)
        a = x.get("asse_a") or {}
        if a.get("stato") == CFG["via6"]["asse_a"] and a.get("ict") == CFG["via6"]["ict"]:
            prop[x["cig"].strip().upper()] = a.get("servizio", "")
    righe = collections.defaultdict(list)
    with open(ICT, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            c = r["cig"].strip().upper()
            if c in prop:
                righe[c].append(r)
    esce, scartati = [], []
    conta = collections.Counter()
    for c in sorted(prop):
        rr = righe.get(c)
        if not rr:
            scartati.append([c, prop[c], "CIG non in ict.csv"]); conta["non in ict.csv"] += 1; continue
        cpv_ict = [r["cod_cpv"] for r in rr if r["cpv_ict"] == "1"]
        testo = " ".join(r["testo"] for r in rr)
        m = VIETA.search(testo)
        if cpv_ict:
            scartati.append([c, prop[c], f"CPV ICT {cpv_ict[0]}"]); conta["CPV ICT"] += 1; continue
        if m:
            scartati.append([c, prop[c], f"segnale cloud/infrastruttura nel testo: «{m.group(0)}»"]); conta["segnale nel testo"] += 1; continue
        r0 = rr[0]
        euro = float(r0["importo"] or 0)
        esce.append({"cig": c, "a": "escluso-non-ict",
                     "motivo": f"via 6 non ICT ({prop[c]}) + CPV {r0['cod_cpv']} fuori dalla lista bianca, testo senza segnali cloud",
                     "fonte": "config/perimetro_via6.yaml", "anno": r0["anno"], "strato": r0["strato"], "importo": euro})
        conta["esce"] += 1
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "perimetro-cig.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cig", "a", "motivo", "fonte", "anno", "strato", "importo"])
        for e in esce:
            w.writerow([e[k] for k in ("cig", "a", "motivo", "fonte", "anno", "strato", "importo")])
    with open(os.path.join(OUT, "scartati.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cig", "servizio_via6", "condizione_mancante"])
        w.writerows(scartati)
    per = collections.defaultdict(lambda: [0, 0.0])
    for e in esce:
        k = ("dal-2024" if int(e["anno"] or 0) >= 2024 else "2020-2023", e["strato"])
        per[k][0] += 1; per[k][1] += e["importo"]
    ris = {"formato": "spesaict.perimetro-via6/1", "versione": VERSIONE, "regola": CFG["versione"], "data": GIORNO,
           "strumento": "tools/verifiche/perimetro_via6.py",
           "ingressi": {"via6": {"file": os.path.relpath(V6, R), "sha256": sha(V6)},
                        "ict": {"file": os.path.relpath(ICT, R), "sha256": sha(ICT)},
                        "config": {"file": os.path.relpath(CFG_P, R), "sha256": sha(CFG_P)}},
           "proposte_via6_non_ict": len(prop), "conta": dict(sorted(conta.items())),
           "escono_per_periodo_e_strato": [{"periodo": k[0], "strato": k[1], "cig": v[0], "euro_lordi": round(v[1], 2)}
                                           for k, v in sorted(per.items())]}
    with open(os.path.join(OUT, "riepilogo.json"), "w", encoding="utf-8") as f:
        json.dump(ris, f, ensure_ascii=False, indent=1)
        f.write("\n")
    L = [f"# Regola di perimetro via 6 + CPV — {GIORNO}", "",
         f"Strumento `tools/verifiche/perimetro_via6.py` {VERSIONE}, regola {CFG['versione']}.", "",
         f"Proposte «non ICT» della via 6: {len(prop)}. " + ", ".join(f"{k}: {v}" for k, v in sorted(conta.items())), "",
         "| periodo | strato | CIG | M€ lordi |", "|---|---|---:|---:|"]
    for x in ris["escono_per_periodo_e_strato"]:
        L.append(f"| {x['periodo']} | {x['strato']} | {x['cig']} | {x['euro_lordi'] / 1e6:,.1f} |")
    open(os.path.join(OUT, "riepilogo.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
