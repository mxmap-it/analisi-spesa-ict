#!/usr/bin/env python3
"""Ambito soggettivo dell'accesso civico per gli enti esclusi o incerti delle campagne ICT (#86). Versione 0.4 (2/12/2026).

0.4 (decisioni di Fabio, 2/12/2026): una regola sulla denominazione può portare le sue `fonti` (es. consorzi di bonifica:
enti pubblici economici per legge) e chiedere il controllo dell'identità (`identita: indicepa`): per ogni ente si cerca il
cf in IndicePA (denominazione, cf validato, PEC) e l'esito va nella colonna `verifica`; se il cf non c'è, l'ente resta
nell'esito della regola ma la colonna lo segnala («identità non confermata»). Le controllate del Gruppo FS entrano solo
con la loro scheda (catena provata); il solo nome dà il tipo controllata-catena-da-provare (incerto).
0.3: niente inclusioni «a mano» (Fabio, 2/12/2026): la colonna `verifica` riporta anche la catena di controllo (`catena`)
e le condizioni del c. 2 lett. c (`lett_c`) delle schede; il campo `decisione` resta solo per i criteri decisi (es.
criterio_quotate), mai per includere un singolo ente.
0.2: una scheda per ente può fissare `esito` (con `decisione`, es. «Fabio 2/12/2026»): l'esito deciso vince su quello
del tipo, che resta come qualificazione giuridica; colonna `decisione` in enti.csv. Schede `obbligazioni` (verifica dei
titoli quotati emessi entro il 31/12/2015) riportate nella colonna `verifica`.

Applica le regole conoscitive di config/ambito_soggettivo.yaml (tipi di soggetto con base giuridica, fonti, esito) agli
scarti delle campagne di accesso civico (esiti/<data>/accesso-civico/campagne/scarti.csv, prodotto da
tools/verifiche/campagne_accesso_civico_ict.py, che questo strumento NON ricalcola) e al censimento MEF 2023.
Per ogni codice fiscale scartato (più quelli con una scheda nel YAML e quelli già nella tabella precedente, anche se le campagne li includono), in ordine (la prima che corrisponde vince):
  1. scheda per ente (`enti` nel YAML, verificata a mano con le fonti);
  2. regole sulla denominazione (`regole_nome`);
  3. flag del censimento MEF 2023 (`regole_mef`: azioni quotate, controllata da quotata, strumenti quotati);
  4. motivo dello scarto (`regole_motivo`).
Uscite:
  dati/ambito-soggettivo/enti.csv                       una riga per ente (cf, denominazione, tipo, regola, esito, ...);
  esiti/<data>/ambito-soggettivo/riepilogo.json         conteggi per esito e tipo, confronto con lo scarto, ingressi sha256.
Uso: python3 tools/verifiche/ambito_soggettivo.py [--scarti PATH] [--data AAAA-MM-GG]
Senza --scarti usa lo scarti.csv più recente in esiti/*/accesso-civico/campagne/. Pochi secondi, nessun accesso in rete.
"""
import argparse
import collections
import csv
import datetime as dt
import glob
import hashlib
import json
import re
from pathlib import Path

import yaml

VERSIONE = "0.4"
R = Path(__file__).resolve().parents[2]
CONF = R / "config/ambito_soggettivo.yaml"
IPA = R / ("archivio/mirror/indicepa.gov.it/ipa-dati/dataset/502ff370-1b2c-4310-94c7-f39ceb7500e3/resource/"
           "3ed63523-ff9c-41f6-a6fe-980f3d9e501f/download/amministrazioni.txt")
MEF = R / ("archivio/mirror/www.de.mef.gov.it/modules/documenti_it/attivo_patrimonio/partecipazioni_2023/"
           "dati_partecipazioni_anno_2023.csv")
OUT = R / "dati/ambito-soggettivo/enti.csv"
CIG_RE = re.compile(r"\b([0-9A-Z]{10})\b")
CAMPI = ["cf", "denominazione", "tipo", "regola", "esito", "base_giuridica", "livello", "fonti", "motivazione",
         "motivo_campagne", "campagne", "cig", "importo", "verifica", "decisione"]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cf11(v):
    v = re.sub(r"[^0-9A-Z]", "", (v or "").upper())
    return v.zfill(11) if v.isdigit() else v


def mef_flag():
    """cf -> insieme di flag MEF 2023 (azioni_quotate, strumenti_quotati, controllata_da_quotata)."""
    out = collections.defaultdict(set)
    if not MEF.exists():
        return out
    for x in csv.DictReader(open(MEF, encoding="latin1", newline=""), delimiter=";"):
        p = cf11(x["Partecipata Codice Fiscale"])
        if not p:
            continue
        if x["Emittente Azioni Quotate"] == "SI":
            out[p].add("azioni_quotate")
        if x["Emittente Strumenti Quotati"] == "SI":
            out[p].add("strumenti_quotati")
        if x["Società controllata da una quotata"] == "SI" or x.get("Società controllata da una quotata dichiarata") == "SI":
            out[p].add("controllata_da_quotata")
    return out


def indicepa():
    """cf -> (codice IPA, denominazione, cf validato, regione, PEC) dal mirror di IndicePA (amministrazioni.txt)."""
    out = {}
    if not IPA.exists():
        return out
    for x in csv.DictReader(open(IPA, encoding="utf-8-sig"), delimiter="\t"):
        c = cf11(x.get("cf"))
        if not c:
            continue
        pec = next((x[f"mail{i}"] for i in range(1, 6) if (x.get(f"tipo_mail{i}") or "").lower() == "pec"
                    and x.get(f"mail{i}") not in (None, "", "null")), "")
        if c not in out or (pec and not out[c][4]):
            out[c] = (x["cod_amm"], x["des_amm"], x.get("cf_validato", ""), x.get("Regione", ""), pec.strip().lower())
    return out


def identita(ipa, cf, parola):
    """Controllo dell'identità di un ente riconosciuto dal nome: cf in IndicePA con denominazione coerente e PEC."""
    x = ipa.get(cf)
    if not x:
        return "identità non confermata: cf non in IndicePA [segnalare; l'ente non si esclude per questo]"
    ok = re.search(parola, x[1], re.I) if parola else True
    return (f"identità: IndicePA {x[0]} «{x[1]}» ({x[3]}), cf validato {x[2] or '?'}, PEC {'presente' if x[4] else 'assente'}"
            + ("" if ok else " [denominazione IndicePA diversa: da controllare]"))


def scarti_per_ente(path):
    ee = {}
    for r in csv.DictReader(open(path, encoding="utf-8")):
        c = cf11(r["cf"]) or "(senza cf)"
        e = ee.setdefault(c, {"nome": collections.Counter(), "motivi": collections.Counter(), "campagne": set(),
                              "cig": {}})
        e["nome"][(r["ente"] or "").strip()] += 1
        e["motivi"][re.sub(r":.*", "", r["motivo"]).strip()] += 1
        e["campagne"].add(r["campagna"].replace("cmp-ict-", "")[:1].upper())
        m = CIG_RE.search(r["unita"] or "")
        k = m.group(1) if m else r["unita"]
        e["cig"][k] = max(e["cig"].get(k, 0.0), float(r["importo"] or 0))
    return ee


def classifica(conf, cf, nome, motivo, flag, ipa=None):
    """-> (tipo, regola, livello, motivazione, fonti, verifica)"""
    s = conf["enti"].get(cf)
    if s:
        return s["tipo"], "scheda", s["livello"], s["motivazione"], s.get("fonti", []), ""
    for r in conf["regole_nome"]:
        if re.search(r["regex"], nome, re.I):
            ver = identita(ipa or {}, cf, r.get("identita_parola")) if r.get("identita") == "indicepa" else ""
            return r["tipo"], f"nome:{r['regex'][:40]}", r["livello"], r.get("nota", ""), r.get("fonti", []), ver
    for k in ("azioni_quotate", "controllata_da_quotata", "strumenti_quotati"):
        if k in flag:
            r = conf["regole_mef"][k]
            return r["tipo"], f"mef:{k}", r["livello"], f"censimento MEF 2023: {k.replace('_', ' ')}", \
                ["mef-partecipazioni-2023"], ""
    r = conf["regole_motivo"].get(motivo)
    if r:
        return r["tipo"], f"motivo:{motivo}", r["livello"], r.get("nota", ""), [], ""
    return "non-determinato", "nessuna regola", "R", "", [], ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scarti")
    ap.add_argument("--data", default=dt.date.today().isoformat())
    a = ap.parse_args()
    scarti = Path(a.scarti) if a.scarti else Path(sorted(glob.glob(str(R / "esiti/*/accesso-civico/campagne/scarti.csv")))[-1])
    conf = yaml.safe_load(CONF.read_text(encoding="utf-8"))
    tipi = {t["id"]: t for t in conf["tipi"]}
    flag = mef_flag()
    ipa = indicepa()
    righe = []
    ee = scarti_per_ente(scarti)
    # 0.2: gli enti già classificati restano nella tabella anche se le campagne, grazie a questa stessa tabella, non li
    # scartano più (altrimenti un ente incluso uscirebbe alla rigenerazione successiva: dipendenza circolare)
    prec = {r["cf"]: r for r in csv.DictReader(open(OUT, encoding="utf-8"))} if OUT.exists() else {}
    for cf, r in prec.items():
        if cf not in ee:
            ee[cf] = {"nome": collections.Counter([r["denominazione"]]),
                      "motivi": collections.Counter({re.sub(r" \(\d+\)$", "", r["motivo_campagne"].split("; ")[0]): 1}),
                      "campagne": set(r["campagne"]), "cig": {f"_{i}": 0.0 for i in range(int(r["cig"] or 0))},
                      "importo_prec": float(r["importo"] or 0)}
    for cf in conf["enti"]:  # le schede compaiono sempre, anche se l'ente non è (più) fra gli scarti
        ee.setdefault(cf, {"nome": collections.Counter([conf["enti"][cf]["denominazione"]]),
                           "motivi": collections.Counter({"non scartato dalle campagne": 1}), "campagne": set(), "cig": {}})
    for cf, e in ee.items():
        nome = e["nome"].most_common(1)[0][0]
        motivo = e["motivi"].most_common(1)[0][0]
        tipo, regola, liv, mot, fonti, ver = classifica(conf, cf, nome, motivo, flag.get(cf, set()), ipa)
        t = tipi[tipo]
        sch = conf["enti"].get(cf, {})
        ob = sch.get("obbligazioni") or {}
        righe.append({
            "cf": cf, "denominazione": conf["enti"].get(cf, {}).get("denominazione", nome), "tipo": tipo,
            "regola": regola, "esito": sch.get("esito") or t["esito"], "base_giuridica": t["base"],
            # il livello dell'ente non può essere più forte di quello del tipo
            "livello": "V" if liv == "V" and t["livello"] == "V" else "R",
            "fonti": " ".join(dict.fromkeys(list(fonti) + list(t.get("fonti", [])))),
            "motivazione": mot, "motivo_campagne": "; ".join(f"{k} ({n})" for k, n in e["motivi"].most_common()),
            "campagne": "".join(sorted(e["campagne"])), "cig": len(e["cig"]),
            "importo": round(e.get("importo_prec") or sum(e["cig"].values())),
            "verifica": "; ".join(x for x in (
                f"obbligazioni ante-2016: {ob['esito']}" if ob else "",
                "catena: " + " ← ".join(f"{c['socio']} {c['quota']}" for c in sch["catena"]) if sch.get("catena") else "",
                "lett. c: " + ", ".join(f"{k}={v}" for k, v in sch["lett_c"].items()) if sch.get("lett_c") else "",
                ver,
            ) if x) or t.get("verifica", ""),
            "decisione": sch.get("decisione", "")})
    righe.sort(key=lambda r: (-r["importo"], r["cf"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CAMPI, lineterminator="\n")
        w.writeheader()
        w.writerows(righe)

    def somma(chiave):
        d = collections.defaultdict(lambda: {"enti": 0, "cig": 0, "importo": 0})
        for r in righe:
            x = d[r[chiave]]
            x["enti"] += 1
            x["cig"] += r["cig"]
            x["importo"] += r["importo"]
        return dict(sorted(d.items(), key=lambda kv: -kv[1]["importo"]))

    perimetro = [r for r in righe if r["cig"] and not r["motivo_campagne"].startswith("senza PEC")]
    rie = {
        "strumento": f"tools/verifiche/ambito_soggettivo.py {VERSIONE}", "data": a.data,
        "regole": f"config/ambito_soggettivo.yaml {conf['versione']} ({conf['stato']})",
        "enti": len(righe), "per_esito": somma("esito"), "per_tipo": somma("tipo"),
        "per_livello": dict(collections.Counter(r["livello"] for r in righe)),
        "da_riconsiderare": {  # enti che le campagne escludono ma che le regole includerebbero (in tutto o in parte)
            "includere": [(r["cf"], r["denominazione"], r["cig"]) for r in perimetro if r["esito"] == "includere"][:50],
            "includere-pubblico-interesse": {"enti": sum(r["esito"] == "includere-pubblico-interesse" for r in perimetro),
                                             "cig": sum(r["cig"] for r in perimetro if r["esito"] == "includere-pubblico-interesse")},
            "includere-ente-di-appartenenza": {"enti": sum(r["esito"] == "includere-ente-di-appartenenza" for r in perimetro),
                                               "cig": sum(r["cig"] for r in perimetro if r["esito"] == "includere-ente-di-appartenenza")},
        },
        "identita_non_confermata": [(r["cf"], r["denominazione"]) for r in righe if "identità non confermata" in r["verifica"]],
        "ingressi": {str(p.relative_to(R)): sha(p) for p in (scarti, CONF, MEF, IPA) if p.exists()},
        "uscita": {str(OUT.relative_to(R)): sha(OUT)},
    }
    od = R / f"esiti/{a.data}/ambito-soggettivo"
    od.mkdir(parents=True, exist_ok=True)
    (od / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: rie[k] for k in ("enti", "per_esito", "per_livello")}, ensure_ascii=False, indent=1))
    print(OUT.relative_to(R), rie["uscita"][str(OUT.relative_to(R))])


if __name__ == "__main__":
    main()
