#!/usr/bin/env python3
"""Censimento statico degli strumenti in tools/ per pipeline/stages.json (#93). Versione 0.1 (13/12/2026).

Legge il codice (senza eseguirlo) e, per ogni script .py/.sh/.js di tools/ (esclusi node_modules, __pycache__, test),
ricava: descrizione (prima riga del docstring o del commento), ingressi (config/fonti-verifiche.yaml se c'è, altrimenti
i percorsi scritti nel codice), uscite (percorsi in righe che scrivono), rete (requests, urllib, playwright, curl, gh…),
memoria (duckdb/pandas; mirror ANAC completo), «solo server» (mirror, archivio, cig_completo da 11 GB), tipo e
percorsi fissi da parametrizzare (/home, ~/, C:/, /tmp, indirizzo del server, esiti/<data> scritti nel codice come ingresso).

Le fasi con "origine": "curata" in stages.json sono scritte a mano (comando, ingressi, uscite, tempi misurati) e NON si
toccano; per gli strumenti che hanno già una fase curata (campo "strumento") non si crea la voce di censimento.

Uso:
  python3 pipeline/censisci.py              # controlla: strumenti senza fase, fasi senza strumento (exit 1 se ce ne sono)
  python3 pipeline/censisci.py --aggiorna   # aggiunge gli strumenti nuovi e rinfresca le voci "censimento"
Solo libreria standard + PyYAML; pochi secondi, nessun accesso in rete.
"""
import json, re, sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[1]
STAGES = R / "pipeline/stages.json"
FONTI = R / "config/fonti-verifiche.yaml"

ESCLUSI = ("node_modules", "__pycache__", "/tests/", "test_")
RETE = re.compile(r"^\s*(import requests|from requests|import urllib\.request|from urllib\.request|import httpx|import aiohttp|"
                  r"from playwright|import playwright|from selenium)|\brequests\.(get|post|head|Session)\b|urlopen\(|\bcurl\b|\bwget\b|"
                  r"\bgh (api|release|issue)\b|\bfetch\(|chromium|\bssh\b|\bsmtplib\b|\bimaplib\b", re.M)
LLM = re.compile(r"anthropic|claude -p|\bclaude\b.*--model|openai", re.I)
PESANTE = re.compile(r"^\s*(import duckdb|import pandas|from pandas|import polars)", re.M)
FISSI = [(re.compile(r"/home/[a-z]"), "percorso assoluto /home/…"), (re.compile(r"~/analisi-spesa-ict|~/visibilita|~mxmap"), "percorso ~/ del server"),
         (re.compile(r"[A-Z]:[/\\\\]Users|/c/Users"), "percorso Windows"), (re.compile(r"['\"]/tmp/"), "/tmp (vietato da AGENTS.md § 4)"),
         (re.compile(r"51\.158\.36\.151|sslip\.io"), "indirizzo del server")]
PERCORSO = re.compile(r"(?<![\w/.-])((?:lavoro|archivio|esiti|dati|config|report|sito/content|sito/static|sito/data|docs|liste|stato|schemi)"
                      r"/[A-Za-z0-9_.*{}<>\[\]/-]*)")
SCRIVE = re.compile(r"write|dump|mkdir|to_csv|open\([^)]*['\"][wa]b?['\"]|OUT|USCIT|DEST|>\s*\S|COPY .* TO|savefig|tee ", re.I)
DATA_FISSA = re.compile(r"esiti/20\d\d-\d\d-\d\d/")


def descrizione(testo, est):
    if est == ".py":
        m = re.search(r'^(?:#.*\n|\s*\n)*(?:[rRuU]?)("""|\'\'\')\s*(.+?)$', testo, re.M)
        if m:
            return m.group(2).strip().rstrip('"').strip()
    for riga in testo.splitlines()[:12]:
        r = riga.strip()
        if r.startswith("#!") or not r:
            continue
        if r.startswith(("#", "//", "/*", "*")):
            t = r.lstrip("#/* ").strip()
            if t and not t.startswith(("-*-", "eslint", "!")):
                return t
    return ""


def uso(testo):
    righe = []
    for riga in testo.splitlines()[:80]:
        if re.search(r"(python3?|\.venv/bin/python|bash|node|nice)\s+[^\n]*tools/", riga):
            righe.append(re.sub(r"\s+", " ", riga.strip().lstrip("#").strip())[:200])
        if len(righe) >= 3:
            break
    return righe


def censisci_file(p, fonti):
    rel = str(p.relative_to(R))
    testo = p.read_text(encoding="utf-8", errors="replace")
    est = p.suffix
    corpo = re.sub(r'^(?:#.*\n|\s*\n)*[rRuU]?("""|\'\'\')[\s\S]*?\1', "", testo, count=1) if est == ".py" else testo
    codice = "\n".join(l for l in corpo.splitlines() if not l.lstrip().startswith(("#", "//")))
    sid = "censimento." + rel[len("tools/"):].rsplit(".", 1)[0].replace("/", ".")
    interprete = {".py": "{py}", ".sh": "bash", ".js": "node"}[est]
    legge, scrive = set(), set()
    for riga in codice.splitlines():
        for m in PERCORSO.finditer(riga):
            q = m.group(1).rstrip("/.")
            if len(q) < 6:
                continue
            (scrive if SCRIVE.search(riga) and not q.startswith(("archivio/mirror", "config/")) else legge).add(q)
    if rel in fonti:
        for i in fonti[rel].get("ingressi") or []:
            if i.get("percorso"):
                legge.add(i["percorso"])
    scrive -= {x for x in scrive if x.startswith("config/")}
    rete = bool(RETE.search(codice))
    llm = bool(LLM.search(codice)) and "llm" in rel
    pesante = bool(PESANTE.search(codice))
    tutto = " ".join(legge)
    server = []
    if "archivio/mirror" in tutto or "archivio/blobs" in tutto or "archivio/manifest" in tutto:
        server.append("legge il mirror (archivio/)")
    if "cig_completo" in tutto:
        server.append("legge lavoro/cig_completo (11 GB)")
    if pesante and ("dati.anticorruzione" in tutto or "cig_completo" in tutto):
        server.append("duckdb su tutti i CIG (> 4 GB)")
    fissi = sorted({motivo for rx, motivo in FISSI if rx.search(codice)})
    if any(DATA_FISSA.search(x) for x in legge):
        fissi.append("legge esiti/<data> fissata nel codice")
    nome = p.stem
    if llm:
        tipo = "llm"
    elif re.search(r"guardiano|avvia|catena|giro|sync_server|coda_mirror|_dopo|scarica_ripresa", nome):
        tipo = "servizio"
    elif any(x.startswith(("sito/", "docs/")) for x in scrive) or re.match(r"pagin|pubblica|costruisci_sito|griglia_pagina", nome):
        tipo = "publish"
    elif rete:
        tipo = "harvest"
    elif re.search(r"verifica|link_|confronta|concordanza|ripetibil|controlla|metriche|stato_mirror|test", nome):
        tipo = "check"
    else:
        tipo = "transform"
    fase = ("1-mirror" if re.match(r"(mirror|sonda|archivia|censisci_anac|indice_mirror|stato_mirror|guardiano|ocds_periodo|catena)", nome) and "/" not in rel[6:]
            else "1-mirror" if rel.startswith("tools/acquisizione/") and re.search(r"mirror|bdap|mef_|scarica|consip_elenco", nome)
            else "2-integrita" if re.search(r"anac_integrita|metriche_anac|verifica_anac|cruscotto|documento_anac", rel)
            else "3-imbuto" if rel.startswith("tools/analisi/") or re.search(r"verifiche/(imbuto|perimetro|lente|datacenter|inhouse|rivenditori|tetti)", rel)
            else "4-acquisizione-atti" if re.search(r"tools/(acquisizione|trasparenza|convenzioni)/", rel)
            else "5-classificazione" if rel.startswith("tools/llm/") or "annotazioni" in rel or "revisione" in rel
            else "6-accesso-civico" if "accesso_civico" in rel or re.search(r"campagne|programmazione|vincolo_4|ambito_soggettivo|esiti_accesso", rel)
            else "7-pagine" if tipo == "publish"
            else "4-verifiche")
    voce = {
        "id": sid, "strumento": rel, "origine": "censimento", "da_curare": True,
        "descrizione": descrizione(testo, est)[:240], "uso": uso(testo),
        "cmd": [interprete, rel], "fase": fase, "tipo": tipo,
        "legge": sorted(legge)[:40], "scrive": sorted(scrive)[:30],
        "rete": rete or llm, "memoria": "alta" if server and pesante else "media" if pesante else "bassa",
        "tempo": "non misurato", "solo_server": bool(server), "motivo_server": server,
        "da_parametrizzare": fissi,
    }
    if llm:
        voce["manuale"] = "usa un modello linguistico (chiave e tetto di spesa: tools/llm/claude_tetto.py)"
    if tipo == "servizio":
        voce["manuale"] = "orchestrazione o servizio del server (cron, guardiani): non si lancia da run.py"
    return voce


def strumenti():
    for p in sorted((R / "tools").rglob("*")):
        if p.suffix in (".py", ".sh", ".js") and p.is_file() and not any(e in str(p) for e in ESCLUSI):
            yield p


def main():
    S = json.loads(STAGES.read_text("utf-8"))
    fonti = (yaml.safe_load(FONTI.read_text("utf-8")) or {}).get("strumenti", {}) if FONTI.exists() else {}
    curate = {s["strumento"] for s in S["stages"] if s.get("origine") == "curata" and s.get("strumento")}
    nuovi = {}
    for p in strumenti():
        rel = str(p.relative_to(R))
        if rel not in curate:
            v = censisci_file(p, fonti)
            nuovi[v["id"]] = v
    vecchi = {s["id"]: s for s in S["stages"] if s.get("origine") != "curata"}
    mancanti = sorted(set(nuovi) - set(vecchi))
    spariti = sorted(i for i, s in vecchi.items() if not (R / s.get("strumento", "")).is_file())
    spariti += sorted(s["id"] for s in S["stages"] if s.get("origine") == "curata" and s.get("strumento") and not (R / s["strumento"]).exists())
    if "--aggiorna" in sys.argv:
        tenute = [s for s in S["stages"] if s.get("origine") == "curata"]
        for s in tenute:  # i percorsi fissi si ricalcolano anche per le fasi curate (proprietà del codice, non della fase)
            p = R / (s.get("strumento") or "")
            if p.is_file() and p.suffix in (".py", ".sh", ".js") and str(p).startswith(str(R / "tools")):
                auto = censisci_file(p, fonti)["da_parametrizzare"]
                s["da_parametrizzare"] = sorted(set(s.get("da_parametrizzare") or []) | set(auto))
        for i, v in nuovi.items():
            # i campi scritti a mano in una voce di censimento (tempo, memoria misurati, nota) restano
            vec = vecchi.get(i, {})
            for k in ("tempo", "memoria", "nota", "dopo", "misurato", "solo_server", "motivo_server"):
                if k in vec and vec.get("curato_" + k):
                    v[k] = vec[k]
                    v["curato_" + k] = True
        S["stages"] = tenute + sorted(nuovi.values(), key=lambda s: (s["fase"], s["id"]))
        STAGES.write_text(json.dumps(S, ensure_ascii=False, indent=1) + "\n", "utf-8")
        print(f"stages.json: {len(tenute)} fasi curate, {len(nuovi)} voci di censimento ({len(mancanti)} nuove)")
        return 0
    for i in mancanti:
        print(f"strumento senza fase: {nuovi[i]['strumento']}  (python3 pipeline/censisci.py --aggiorna)")
    for i in spariti:
        print(f"fase senza strumento: {i}")
    print(f"{len(nuovi) + len(curate)} strumenti, {len(mancanti)} senza fase, {len(spariti)} fasi senza strumento")
    return 1 if mancanti or spariti else 0


if __name__ == "__main__":
    sys.exit(main())
