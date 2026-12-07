#!/usr/bin/env python3
"""Spostamenti PROPOSTI nell'imbuto dalle risposte di accesso civico (via L7, #91; spec 20 di Accesso Civico Online).

Legge l'esportazione dei metadati estratti dalle risposte (formato ``aco.estrazione-export/1``: API
``GET /api/v1/campagne/{codice}/estrazioni`` di Accesso Civico Online) e gli schemi di estrazione delle campagne
(``config/accesso-civico/estrazione/cmp-ict-*.yaml``), e confronta i valori validi con lo stato di ogni CIG
nell'imbuto (``lavoro/imbuto/stati-finali.csv.gz``). Per ogni CIG produce, per i due assi del metodo
(formato-classificazione.md: «è cloud?» e «giurisdizione del prodotto»), la proposta che viene dai documenti:

- valori usati: solo ``valido`` e con confidenza >= soglia dello schema; i CIG del valore, o l'unico CIG della pratica
  (con più CIG e nessun CIG sul valore: «cig_non_attribuito», escluso);
- livello di verifica: ``L7-confermata`` (estrazione confermata o corretta da una persona in ACO) o ``L7-proposta``
  (proposta dell'LLM sopra soglia, da rivedere);
- valori diversi per lo stesso CIG e asse: «conflitto», l'asse resta incerto;
- giurisdizione dal PRODOTTO (fornitore tecnologico), mai dal rivenditore né dal paese dei dati (metodo-cloud-provider.md);
- CIG già certi con una proposta diversa: «discrepanza», da rivedere, mai uno spostamento; CIG assenti dagli stati
  dell'imbuto: «cig-non-nell-imbuto».

NON applica nulla all'imbuto ufficiale (decisione del 7/12/2026: finché non ci sono risposte vere). Calcola i KPI
«del consumatore» degli schemi: euro di incerto risolti per asse e giurisdizione, CIG spostati per campagna.

Uso:
  python3 tools/verifiche/esiti_accesso_civico.py --esempio           # esportazione sintetica, controlla l'esito atteso
  python3 tools/verifiche/esiti_accesso_civico.py --export FILE.json [--export ...] [--stati CSV.gz] [--uscita DIR]
Uscita: spostamenti-proposti.csv e riepilogo.json in --uscita (predefinita esiti/<OGGI>/accesso-civico-l7/; con
--esempio lavoro/accesso-civico/esiti-l7-prova/).
"""
import argparse
import collections
import csv
import datetime
import gzip
import hashlib
import json
import sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[2]
SCHEMI = R / "config/accesso-civico/estrazione"
ESEMPIO = SCHEMI / "esempio"
STATI = R / "lavoro/imbuto/stati-finali.csv.gz"
VERSIONE = "0.1.1"
INCERTI = {"incerto-s6", "incerto-marchio"}
ESCLUSI = {"ict-non-cloud", "escluso-non-ict", "fuori-misura", "dc-proprio", "inhouse-certo"}
GIUR = {"IT", "UE", "EXTRA-UE"}
ATTESO_ESEMPIO = {  # cig -> (esito cloud, esito giurisdizione); controllo di --esempio
    "SINT0000C1": ("spostamento:incluso-certo", "spostamento:EXTRA-UE"),
    "SINT0000D1": ("spostamento:escluso-certo", "non-applicabile"),
    "SINT0000D2": ("spostamento:incluso-certo", "spostamento:IT"),
    "SINT0000E1": ("nessuna-proposta", "conflitto"),
    "SINT0000D3": ("nessuna-proposta", "discrepanza"),
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def schemi() -> dict:
    out = {}
    for f in sorted(SCHEMI.glob("cmp-ict-*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        out[d["codice"]] = {"soglia": d.get("soglia_confidenza", 0.8), "file": str(f.relative_to(R)), "sha256": sha(f)}
    return out


def stato_attuale(r: dict | None) -> tuple[str, str]:
    """(asse cloud, giurisdizione) dell'imbuto per un CIG."""
    if r is None:
        return "assente", "assente"
    s = r["stato"]
    if s in INCERTI:
        return "incerto", "incerto"
    if s == "cloud-certo":
        return "incluso-certo", (r.get("giurisdizione") or "incerto")
    if s in ESCLUSI:
        return "escluso-certo", "non-applicabile"
    return s, "incerto"


def leggi_stati(percorso: Path, cig: set[str]) -> dict:
    """Solo le righe dei CIG che servono, a flusso (niente tabelle intere in memoria, AGENTS.md § 4)."""
    apri = gzip.open if percorso.suffix == ".gz" else open
    with apri(percorso, "rt", encoding="utf-8") as f:
        return {r["cig"]: r for r in csv.DictReader(f) if r["cig"] in cig}


def proposte(esportazioni: list[dict], soglie: dict) -> tuple[dict, collections.Counter]:
    """cig -> asse -> lista di proposte {valore, livello, campagna, estrazione, ...}; più i valori scartati per motivo."""
    per = collections.defaultdict(lambda: collections.defaultdict(list))
    scarti = collections.Counter()
    for e in esportazioni:
        if e.get("stato") == "scartata":
            continue
        soglia = soglie.get(e["schema"], {}).get("soglia", 0.8)
        livello = "L7-confermata" if e.get("stato") in ("confermata", "corretta") else "L7-proposta"
        cig_pratica = [k["cig"] for k in e.get("contratti", []) if k.get("cig")]
        for v in e.get("valori", []):
            k = v.get("consumatore") or {}
            if k.get("asse") not in ("cloud", "giurisdizione"):
                continue
            if not v.get("valido"):
                scarti["non_valido"] += 1
                continue
            if (v.get("confidenza") or 0) < soglia:
                scarti["sotto_soglia"] += 1
                continue
            cigs = [v["cig"]] if v.get("cig") else (cig_pratica if len(cig_pratica) == 1 else [])
            if not cigs:
                scarti["cig_non_attribuito"] += 1
                continue
            for c in cigs:
                per[c][k["asse"]].append({"valore": k.get("valore"), "livello": livello, "campagna": e.get("campagna"),
                                          "pratica": e.get("pratica"), "estrazione": e.get("id"),
                                          "schema": e.get("schema"), "schema_versione": e.get("schema_versione"),
                                          "documento_sha256": (e.get("documento") or {}).get("sha256"),
                                          "campo": v.get("campo"), "valore_estratto": v.get("valore"),
                                          "citazione": v.get("citazione")})
    return per, scarti


def decidi(attuale: str, ps: list[dict], *, certi: set[str]) -> tuple[str, str | None]:
    """Esito per un asse: spostamento, conferma, discrepanza, conflitto o nessuna proposta."""
    valori = {p["valore"] for p in ps if p["valore"] in certi}
    if not ps or not valori:
        return "nessuna-proposta", None
    if len(valori) > 1:
        return "conflitto", None
    (v,) = valori
    if attuale == "assente":
        return "cig-non-nell-imbuto", v  # CIG fuori dall'universo dell'imbuto: si segnala, non si sposta
    if attuale == "incerto":
        return f"spostamento:{v}", v
    return ("conferma", v) if attuale == v else ("discrepanza", v)


def calcola(esportazioni: list[dict], stati_csv: Path) -> dict:
    sc = schemi()
    per, scarti = proposte(esportazioni, sc)
    stati = leggi_stati(stati_csv, set(per))
    righe, kpi_euro, kpi_cig = [], collections.Counter(), collections.Counter()
    for cig in sorted(per):
        r = stati.get(cig)
        cloud_att, giur_att = stato_attuale(r)
        ps_c, ps_g = per[cig].get("cloud", []), per[cig].get("giurisdizione", [])
        esito_c, nuovo_c = decidi(cloud_att, ps_c, certi={"incluso-certo", "escluso-certo"})
        cloud_dopo = nuovo_c if esito_c.startswith("spostamento") else cloud_att
        if cloud_dopo == "escluso-certo":
            esito_g, nuovo_g = "non-applicabile", None
        else:
            esito_g, nuovo_g = decidi(giur_att if giur_att != "non-applicabile" else "incerto", ps_g, certi=GIUR)
        euro = float(r["euro_lordi"]) if r and r.get("euro_lordi") else 0.0
        tutte = ps_c + ps_g
        livello = "L7-confermata" if tutte and all(p["livello"] == "L7-confermata" for p in tutte) else "L7-proposta"
        campagna = tutte[0]["campagna"] if tutte else None
        for asse, esito, nuovo in (("cloud", esito_c, nuovo_c), ("giurisdizione", esito_g, nuovo_g)):
            if esito.startswith("spostamento"):
                g = nuovo if asse == "giurisdizione" else (nuovo_g if esito_g.startswith("spostamento") else "-")
                kpi_euro[(campagna, asse, g)] += euro
                kpi_cig[(campagna, asse)] += 1
        prova = (ps_g or ps_c)[0]
        righe.append({"cig": cig, "anno": r["anno"] if r else "", "stato_imbuto": r["stato"] if r else "assente",
                      "cloud_attuale": cloud_att, "cloud_esito": esito_c, "giurisdizione_attuale": giur_att,
                      "giurisdizione_esito": esito_g, "euro_lordi": euro, "via": "L7 accesso civico",
                      "livello_verifica": livello, "campagna": campagna, "pratica": prova["pratica"],
                      "estrazioni": ";".join(sorted({str(p["estrazione"]) for p in tutte})),
                      "documenti_sha256": ";".join(sorted({p["documento_sha256"] or "" for p in tutte})),
                      "prove": " || ".join(f"{p['campo']}={p['valore_estratto']} «{p['citazione']}»" for p in tutte)[:900],
                      "applicato": False})
    return {"righe": righe, "scarti": dict(scarti),
            "kpi": {"euro_incerto_risolti": [{"campagna": c, "asse": a, "giurisdizione": g, "valore": round(v, 2)}
                                             for (c, a, g), v in sorted(kpi_euro.items(), key=str)],
                    "cig_spostati": [{"campagna": c, "asse": a, "valore": n} for (c, a), n in sorted(kpi_cig.items(), key=str)]},
            "schemi": sc}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--export", action="append", default=[], help="esportazione aco.estrazione-export/1 (JSON)")
    ap.add_argument("--stati", default=str(STATI))
    ap.add_argument("--esempio", action="store_true", help="esportazione e stati sintetici, con controllo dell'esito")
    ap.add_argument("--uscita")
    a = ap.parse_args()
    if a.esempio:
        a.export, a.stati = [str(ESEMPIO / "export-sintetico.json")], str(ESEMPIO / "stati-sintetici.csv")
        uscita = Path(a.uscita) if a.uscita else R / "lavoro/accesso-civico/esiti-l7-prova"
    else:
        if not a.export:
            ap.error("serve --export (o --esempio)")
        uscita = Path(a.uscita) if a.uscita else R / f"esiti/{datetime.date.today().isoformat()}/accesso-civico-l7"
    esportazioni, ingressi = [], []
    for f in map(Path, a.export):
        d = json.loads(f.read_text(encoding="utf-8"))
        esportazioni += d["estrazioni"] if isinstance(d, dict) else d
        ingressi.append({"file": str(f), "sha256": sha(f), "sintetico": bool(isinstance(d, dict) and d.get("sintetico"))})
    stati = Path(a.stati)
    if not stati.exists():
        print(f"manca {stati}: senza stati dell'imbuto non si confronta nulla", file=sys.stderr)
        return 2
    esito = calcola(esportazioni, stati)
    uscita.mkdir(parents=True, exist_ok=True)
    with open(uscita / "spostamenti-proposti.csv", "w", newline="", encoding="utf-8") as f:
        campi = list(esito["righe"][0]) if esito["righe"] else ["cig"]
        w = csv.DictWriter(f, fieldnames=campi, lineterminator="\n")
        w.writeheader()
        w.writerows(esito["righe"])
    conta = collections.Counter((r["cloud_esito"].split(":")[0], r["giurisdizione_esito"].split(":")[0]) for r in esito["righe"])
    riepilogo = {"strumento": f"tools/verifiche/esiti_accesso_civico.py {VERSIONE}", "applicato_all_imbuto": False,
                 "ingressi": ingressi, "stati_imbuto": {"file": str(stati), "sha256": sha(stati)},
                 "schemi": esito["schemi"], "cig": len(esito["righe"]),
                 "esiti": {f"{c}|{g}": n for (c, g), n in sorted(conta.items())}, "scarti": esito["scarti"],
                 "kpi_consumatore": esito["kpi"]}
    (uscita / "riepilogo.json").write_text(json.dumps(riepilogo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: riepilogo[k] for k in ("cig", "esiti", "scarti", "kpi_consumatore")}, ensure_ascii=False, indent=1))
    print(f"scritto {uscita.relative_to(R) if uscita.is_relative_to(R) else uscita}/ (nulla applicato all'imbuto)")
    if a.esempio:
        trovato = {r["cig"]: (r["cloud_esito"], r["giurisdizione_esito"]) for r in esito["righe"]}
        attesi_scarti = {"cig_non_attribuito": 1, "sotto_soglia": 1}
        if trovato != ATTESO_ESEMPIO or esito["scarti"] != attesi_scarti:
            print(f"ESITO DIVERSO DALL'ATTESO: {trovato} {esito['scarti']}", file=sys.stderr)
            return 1
        print("esempio: esito uguale all'atteso (5 CIG, 1 senza CIG attribuito, 1 sotto soglia)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
