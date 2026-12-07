#!/usr/bin/env python3
"""Conflitti fra l'ambito soggettivo del progetto e indicepa-expand (#86; regola dei consumatori in AGENTS.md § 4).

Confronta, per codice fiscale, l'esito dell'analisi dell'ambito soggettivo (schede di config/ambito_soggettivo.yaml e
tabella dati/ambito-soggettivo/enti.csv di tools/verifiche/ambito_soggettivo.py) con il run di indicepa-expand dichiarato
in config/accesso-civico/campagne-ict.yaml (perimetro_foia.indicepa_expand) e con il run precedente, se passato.
Conflitto = l'ambito dice dentro («includere», «includere-ente-di-appartenenza») e indicepa-expand dice fuori con un motivo
che non riconduce a un altro ente, oppure l'ambito dice «escludere» e indicepa-expand include. Prevale l'ambito
soggettivo (analisi giuridica del progetto): il conflitto si documenta, non si corregge il file altrui.
Uscita: esiti/<DATA>/accesso-civico/conflitti-indicepa-expand.{json,csv}.
Uso: python3 tools/verifiche/conflitti_indicepa_expand.py [DATA] [--precedente dati/ingressi/indicepa-expand/<run>]
"""
import collections, csv, datetime, gzip, hashlib, json, sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parents[2]
DENTRO = {"includere", "includere-ente-di-appartenenza"}
RICONDUCI = {"office_of_ipa_entity", "office_of_autonomous_entity", "merged_into_ipa_entity", "already_in_ipa"}


def cf11(c):
    c = (c or "").strip()
    return c.zfill(11) if c.isdigit() and len(c) < 11 else c


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def expand(cartella):
    out = {}
    for n in ("extension.csv.gz", "not-included.csv.gz"):
        for r in csv.DictReader(gzip.open(Path(cartella) / n, "rt", encoding="utf-8")):
            out[cf11(r["cf"])] = r
    return out


def stato_expand(x):
    if not x: return "assente"
    if x["included"] == "true": return "incluso"
    return "ricondotto" if x["reason"] in RICONDUCI else "escluso"


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    data = a[0] if a else str(datetime.date.today())
    prec = sys.argv[sys.argv.index("--precedente") + 1] if "--precedente" in sys.argv else None
    if prec and prec in a: a.remove(prec)
    prog = yaml.safe_load((R / "config/accesso-civico/campagne-ict.yaml").read_text(encoding="utf-8"))
    ie = prog["perimetro_foia"]["indicepa_expand"]
    cart = R / Path(ie["extension"]).parent
    ex = expand(cart); ex0 = expand(R / prec) if prec else {}
    amb = yaml.safe_load((R / "config/ambito_soggettivo.yaml").read_text(encoding="utf-8"))
    ours = {}
    for r in csv.DictReader(open(R / "dati/ambito-soggettivo/enti.csv", encoding="utf-8")):
        ours[cf11(r["cf"])] = {"denominazione": r["denominazione"], "esito": r["esito"], "tipo": r["tipo"],
                               "livello": r["livello"], "fonte": "dati/ambito-soggettivo/enti.csv", "cig": r["cig"]}
    for c, s in (amb.get("enti") or {}).items():
        if s.get("esito"):
            ours[cf11(c)] = dict(ours.get(cf11(c), {}), denominazione=s.get("denominazione", ""), esito=s["esito"],
                                 tipo=s.get("tipo", ""), livello=s.get("livello", ""), fonte="config/ambito_soggettivo.yaml (scheda)")
    righe, cnt = [], collections.Counter()
    for c, o in sorted(ours.items()):
        x = ex.get(c); st = stato_expand(x)
        cnt[(o["esito"], st)] += 1
        conf = (o["esito"] in DENTRO and st == "escluso") or (o["esito"] == "escludere" and st == "incluso")
        cambio = prec and stato_expand(ex0.get(c)) != st
        if conf or cambio:
            righe.append({"cf": c, "denominazione": o["denominazione"], "esito_ambito": o["esito"], "livello": o["livello"],
                          "fonte_ambito": o["fonte"], "expand": st, "expand_motivo": (x or {}).get("reason", ""),
                          "expand_precedente": stato_expand(ex0.get(c)) + (f" ({ex0[c]['reason']})" if c in ex0 else "") if prec else "",
                          "conflitto": "1" if conf else "0", "cig": o.get("cig", ""),
                          "prevale": "ambito soggettivo" if conf else ""})
    p = R / f"esiti/{data}/accesso-civico"; p.mkdir(parents=True, exist_ok=True)
    with open(p / "conflitti-indicepa-expand.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0]) if righe else ["cf"]); w.writeheader(); w.writerows(righe)
    out = {"generato": datetime.datetime.now().isoformat(timespec="seconds"), "ticket": "#86", "run": ie["run"], "metodo": ie["metodo"],
           "run_precedente": prec, "enti_ambito": len(ours),
           "conflitti": sum(r["conflitto"] == "1" for r in righe),
           "conflitti_per_tipo": dict(collections.Counter(f"{r['esito_ambito']} / expand {r['expand']} ({r['expand_motivo']})"
                                                          for r in righe if r["conflitto"] == "1")),
           "cambi_dal_run_precedente": sum(1 for r in righe if prec and not r["expand_precedente"].startswith(r["expand"])),
           "incrocio": {f"{k[0]} / {k[1]}": v for k, v in sorted(cnt.items())},
           "regola": "prevale l'ambito soggettivo del progetto (analisi giuridica); il conflitto si documenta",
           "ingressi": {str((cart / n).relative_to(R)): sha(cart / n) for n in ("extension.csv.gz", "not-included.csv.gz")} |
                       {"dati/ambito-soggettivo/enti.csv": sha(R / "dati/ambito-soggettivo/enti.csv"),
                        "config/ambito_soggettivo.yaml": sha(R / "config/ambito_soggettivo.yaml")}}
    (p / "conflitti-indicepa-expand.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("conflitti", "conflitti_per_tipo", "cambi_dal_run_precedente")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
