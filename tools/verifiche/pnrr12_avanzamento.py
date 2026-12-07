#!/usr/bin/env python3
"""Avanzamento dell'acquisizione L3-L4 sui CIG PNRR 1.1/1.2 incerti mai passati per L0-L6 (#86; lanciatore
tools/acquisizione/pnrr12.sh, ingresso tools/acquisizione/pnrr12_ingresso.py). Leggero: legge solo i file di progresso.

Per CIG (ultima riga per CIG in ogni file):
  provato   L3: riga in out/esiti.jsonl con esito diverso da «senza-link»; L4/L4-js: ente (cf) in l4/enti.jsonl o
            l4-js/enti.jsonl, o riga del CIG in l4/esiti.jsonl, l4-js/esiti.jsonl;
  trovato   il CIG compare in una pagina (esiti come tools/verifiche/residuo_s6_riepilogo.py TROVATO) o in L4/L4-js;
  cita      almeno un documento scaricato contiene il CIG (cig_presente; per L4 dopo at_cig.filtra_documenti).
Residuo = CIG dell'ingresso senza documento che cita il CIG (provati e non ancora provati): è l'ingresso della futura
campagna E di accesso civico. Si scrive in lavoro/pnrr12/residuo.csv (cig, cf, stazione_appaltante, importo, anno,
misura, cup, oggetto, gia_chiesto, provato, livelli_provati, esito_migliore) e, quando tutte le fasi L3-L4 sono finite,
anche in lavoro/pnrr12/residuo-l5l6.csv (elenco per L5 ricerca con modello e L6 annotatori: NON si lanciano da soli).
Uscite: esiti/<DATA>/acquisizione/pnrr12-avanzamento.json (campo residuo_cig), lavoro/pnrr12/STATO.md.
Uso (server): .venv/bin/python tools/verifiche/pnrr12_avanzamento.py [DATA]
"""
import collections, csv, datetime, json, os, shutil, sys, time
from pathlib import Path

R = Path(__file__).resolve().parents[2]
D = Path(os.environ.get("PNRR12_DIR", R / "lavoro/pnrr12"))
csv.field_size_limit(10**9)
os.environ.setdefault("SPESAICT_BASE", str(R))
sys.path.insert(0, str(R / "tools/acquisizione"))
TROVATO = {"documenti", "cig-nella-pagina", "cig-in-sottopagina", "cig-nella-home", "cig-nell-elenco", "cig-con-ricerca",
           "nessun-documento", "mepa-cig-in-vetrina"}
FASI = [("L3 link PVL (piattaforme_cig.py)", "out/FINITO.txt"), ("MePA vetrina (mepa_cig.py)", "out/FINITO-mepa.txt"),
        ("ingresso L4 (residuo dopo L3)", "l4-ingresso.csv"), ("L4 Amministrazione trasparente (at_cig.py)", "l4/FINITO.txt"),
        ("L4-js pagine AT con browser (at_cig_js.py)", "l4-js/FINITO-1-js.txt"),
        ("L4-js Difesa di notte", "l4-js/FINITO-2-difesa.txt")]


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if p.exists() else []


def num(x):
    try: return float(x or 0)
    except ValueError: return 0.0


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else str(datetime.date.today())
    if not (D / "ingresso.csv").exists():
        print("manca", D / "ingresso.csv"); return
    ing = {r["cig"]: r for r in csv.DictReader(open(D / "ingresso.csv", encoding="utf-8"))}
    l3 = {}
    for r in jl(D / "out/esiti.jsonl"): l3[r["cig"]] = r
    l4 = {r["cig"]: r for r in jl(D / "l4/esiti.jsonl")}
    l4js = {r["cig"]: r for r in jl(D / "l4-js/esiti.jsonl")}
    enti4 = {e["cf"] for e in jl(D / "l4/enti.jsonl")}
    enti4js = {e["cf"] for e in jl(D / "l4-js/enti.jsonl")}
    a_l4 = {r["cig"] for r in csv.DictReader(open(D / "l4-ingresso.csv", encoding="utf-8"))} if (D / "l4-ingresso.csv").exists() else set()
    if l4 or l4js:
        import at_cig  # filtro dei non-documenti (#73)
        for recs in (l4, l4js):
            for r in recs.values(): r["documenti"], _ = at_cig.filtra_documenti(r.get("documenti") or [])
    cita = lambda r: bool(r) and any(d.get("cig_presente") for d in r.get("documenti") or [])
    tot = collections.defaultdict(collections.Counter); per_liv = collections.defaultdict(collections.Counter)
    residuo = []
    for c, r in ing.items():
        imp = num(r["importo"]); liv = []
        x3 = l3.get(c)
        if x3 and x3["esito"] not in ("senza-link", "non-tentato-js"): liv.append("L3-mepa" if x3["esito"].startswith("mepa") else "L3")
        if c in a_l4 and (r["cf"] in enti4 or c in l4): liv.append("L4")
        if c in a_l4 and (r["cf"] in enti4js or c in l4js): liv.append("L4-js")
        trov = bool(x3 and x3["esito"] in TROVATO) or c in l4 or c in l4js
        ci = cita(x3) or cita(l4.get(c)) or cita(l4js.get(c))
        for k in ("totale", r["misura"]):
            t = tot[k]; t["cig"] += 1; t["euro"] += imp
            if r["link"]: t["con_link_pvl"] += 1
            if liv: t["provati"] += 1; t["euro_provati"] += imp
            if trov: t["trovati"] += 1; t["euro_trovati"] += imp
            if ci: t["con_documento_che_cita_cig"] += 1; t["euro_con_documento_che_cita_cig"] += imp
            else: t["residuo"] += 1; t["euro_residuo"] += imp
        for lv in liv:   # per livello: L3/L3-mepa dall'ultima riga L3; L4 e L4-js dalle righe per CIG (solo i trovati)
            rec = x3 if lv.startswith("L3") else (l4 if lv == "L4" else l4js).get(c)
            p = per_liv[lv]; p["provati"] += 1
            if rec and (not lv.startswith("L3") or rec["esito"] in TROVATO): p["trovati"] += 1
            if cita(rec): p["cita_cig"] += 1
        if not ci:
            esito = (l4js.get(c) or l4.get(c) or x3 or {}).get("esito", "")
            residuo.append({"cig": c, "cf": r["cf"], "stazione_appaltante": r["stazione_appaltante"], "importo": r["importo"],
                            "anno": r["anno"], "misura": r["misura"], "cup": r["cup"], "oggetto": r["oggetto"],
                            "gia_chiesto": r["gia_chiesto"], "provato": "1" if liv else "0", "livelli_provati": " ".join(liv),
                            "esito_migliore": esito})
    residuo.sort(key=lambda x: -num(x["importo"]))
    campi = list(residuo[0]) if residuo else ["cig"]
    with open(D / "residuo.csv.tmp", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader(); w.writerows(residuo)
    os.replace(D / "residuo.csv.tmp", D / "residuo.csv")
    fasi = {n: (D / p).exists() for n, p in FASI}
    finito = all(fasi.values())
    if finito: shutil.copyfile(D / "residuo.csv", D / "residuo-l5l6.csv")
    # fase 6 (L3 notte, host AT esclusi da robots.txt, solo ORE_AT): CIG con link PVL senza riga L3; non blocca L3-L4
    # perché quei CIG passano comunque da L4 sul loro ente (verifica del 7/12/2026: 40 su 40)
    attesa6 = [c for c, r in ing.items() if r["link"] and c not in l3]
    fase6 = {"finita": (D / "out/FINITO-at.txt").exists(), "cig_in_attesa": len(attesa6),
             "cig_in_attesa_provati_l4": sum(1 for c in attesa6 if c in a_l4 and (ing[c]["cf"] in enti4 or c in l4))}
    rnd = lambda x: {k: round(v, 2) for k, v in x.items()}
    out = {"generato": time.strftime("%Y-%m-%dT%H:%M:%S"), "data": data, "ticket": "#86",
           "definizione": "CIG PNRR 1.1/1.2 (report/metodo/pnrr-contratti-v3.csv) incerti in stati-finali.csv.gz, fuori dalle "
                          "fonti B/C dell'elenco unico dei mancanti del 20/11/2026 (mai passati per L0-L6)",
           "fasi_finite": fasi, "l3_l4_finito": finito, "fase_6_l3_notte": fase6,
           "cig_ingresso": tot["totale"]["cig"], "cig_provati": tot["totale"]["provati"], "cig_trovati": tot["totale"]["trovati"],
           "cig_con_documento_che_cita_cig": tot["totale"]["con_documento_che_cita_cig"],
           "residuo_cig": tot["totale"]["residuo"], "residuo_euro": round(tot["totale"]["euro_residuo"], 2),
           "residuo_file": str((D / "residuo.csv").relative_to(R)) if D.is_relative_to(R) else str(D / "residuo.csv"),
           "residuo_l5l6_file": "lavoro/pnrr12/residuo-l5l6.csv" if finito else None,
           "uso_residuo": "ingresso della futura campagna E di accesso civico (CIG senza documento che cita il CIG); "
                          "i CIG con gia_chiesto non vuoto sono già nelle campagne B/C",
           "per_misura": {k: rnd(v) for k, v in sorted(tot.items())}, "per_livello": {k: dict(v) for k, v in per_liv.items()},
           "esiti_l3": dict(collections.Counter(r["esito"] for r in l3.values()).most_common()),
           "enti_l4": len(enti4), "enti_l4js": len(enti4js), "token": 0}
    p = R / f"esiti/{data}/acquisizione/pnrr12-avanzamento.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    t = tot["totale"]
    righe = [f"# PNRR 1.1/1.2 incerti senza L0-L6: acquisizione L3-L4 (#86)", "",
             f"Aggiornato {time.strftime('%F %T')} da tools/verifiche/pnrr12_avanzamento.py.", "",
             "| | CIG | euro |", "|---|---:|---:|",
             f"| ingresso | {t['cig']} | {t['euro']:,.0f} |", f"| provati (almeno un livello) | {t['provati']} | {t['euro_provati']:,.0f} |",
             f"| trovati (CIG in una pagina) | {t['trovati']} | {t['euro_trovati']:,.0f} |",
             f"| con documento che cita il CIG | {t['con_documento_che_cita_cig']} | {t['euro_con_documento_che_cita_cig']:,.0f} |",
             f"| **residuo** (campagna E) | {t['residuo']} | {t['euro_residuo']:,.0f} |", "",
             "Per misura: " + "; ".join(f"M{k}: {v['cig']} CIG, residuo {v['residuo']}" for k, v in sorted(tot.items()) if k != "totale"), "",
             "## Fasi", ""] + [f"- [{'x' if v else ' '}] {n}" for n, v in fasi.items()] + [
             f"- [{'x' if fase6['finita'] else ' '}] L3 notte, host AT esclusi da robots.txt (fase 6, non blocca): "
             f"{fase6['cig_in_attesa']} CIG in attesa, {fase6['cig_in_attesa_provati_l4']} già provati in L4",
             "", "## Livelli", ""] + [f"- {k}: {dict(v)}" for k, v in per_liv.items()] + [
             "", "## Residuo", "",
             f"- `lavoro/pnrr12/residuo.csv`: {t['residuo']} CIG senza documento che cita il CIG (compresi i non ancora provati), "
             "ordinati per importo: ingresso della campagna E di accesso civico.",
             ("- `lavoro/pnrr12/residuo-l5l6.csv`: L3-L4 finiti, elenco per L5 (ricerca con modello) e L6 (annotatori). "
              "NON si lanciano in automatico: decide Fabio." if finito else
              "- `residuo-l5l6.csv` si scrive quando tutte le fasi L3-L4 sono finite (L5/L6 non partono da soli)."),
             "", f"Misura: `{p.relative_to(R)}`. Ripresa: `bash tools/acquisizione/pnrr12.sh` (idempotente, flock).", ""]
    (D / "STATO.md").write_text("\n".join(righe), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("cig_ingresso", "cig_provati", "cig_trovati", "cig_con_documento_che_cita_cig", "residuo_cig")}))


if __name__ == "__main__":
    main()
