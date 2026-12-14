#!/usr/bin/env python3
"""Scaricatore degli avvisi della Pubblicità a valore legale (PVL) di ANAC (#57).

Perché: il link ai documenti di gara / pagina dell'ente che dettaglio-cig mostra
in fondo alla scheda (campo LINK_SITO_COMMITTENTE, API protetta da CAPTCHA
mosparo) non è nei dataset bulk. Lo stesso dato, come `documenti_di_gara_link`,
è negli avvisi PVL, esposti da un'API JSON pubblica senza CAPTCHA:

    GET https://pubblicitalegale.anticorruzione.it/api/v0/avvisi
        ?dataPubblicazioneStart=DD/MM/YYYY&dataPubblicazioneEnd=DD/MM/YYYY
        &page=N&size=1000&sortField=idAvviso&sortDirection=ASC

Metodo: un giorno di pubblicazione alla volta, pagine da 1000 ordinate per
idAvviso (ordine stabile). Ogni pagina grezza finisce in un blob indirizzato per
contenuto (stessa struttura di tools/archivia.py, ma gzip) e una riga in
`indice.jsonl`. Un giorno è «fatto» solo se gli idAvviso unici raccolti
coincidono con totalElements; altrimenti si registra la discrepanza.
Ripartibile: i giorni chiusi in `stato.jsonl` non si riscaricano.

    pvl_avvisi.py scarica --da 2024-01-01 --a 2026-11-03 [--pausa 2]
    pvl_avvisi.py estrai  > lavoro/pvl/link_cig.csv   (streaming dai blob)
    pvl_avvisi.py estrai-bandi [--dal AAAA-MM-GG] [--tutti] [--uscita CARTELLA]   (#97)

estrai-bandi (#97, richiesto da hermescenter/preferiamosoftwarelibero#7): una riga per lotto
dei bandi e delle indagini di mercato, con termine delle offerte, link ai documenti di gara,
CPV in codice (la PVL dà solo l'etichetta: il codice si ricava dalle coppie cod_cpv /
descrizione_cpv del dataset BDNCP «cig» già nel mirror) e il segnale «software» (CPV 48*/72*
di config/perimetro_cpv.yaml, segnale forte; oppure RX_SOFTWARE sul testo, segnale debole da controllare);
ict_testo = RX_ICT di tools/analisi/imbuto.py (ICT in senso largo).
Scrive in lavoro/pvl/bandi/ (percorso stabile, letto da altri progetti):
    bandi-AAAA-MM-GG.csv     tutti i lotti dei bandi pubblicati dal --dal (default: 120 giorni fa)
    bandi-software-aperti.csv solo software con termine non scaduto (salvo --tutti)
    LEGGIMI.md               formato delle colonne
Il cron giornaliero (scarica fino a ieri + estrai-bandi) è in tools/pvl_giornaliero.sh.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import requests

BASE = Path(__file__).resolve().parents[2]
ROOT = Path(os.environ.get("ARCHIVIO_ROOT", BASE / "archivio"))
LAVORO = Path(os.environ.get("PVL_LAVORO", BASE / "lavoro" / "pvl"))
API = "https://pubblicitalegale.anticorruzione.it/api/v0/avvisi"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/140.0 Safari/537.36 analisi-spesa-ict (+https://github.com/mxmap-it/analisi-spesa-ict)")
SIZE = 1000


def ora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def salva_blob(raw: bytes) -> str:
    h = hashlib.sha256(raw).hexdigest()
    p = ROOT / "blobs" / "sha256" / h[:2] / h[2:4] / f"{h}.json.gz"
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".part")
        with gzip.open(tmp, "wb") as f:
            f.write(raw)
        tmp.replace(p)
    return h


def blob_path(h: str) -> Path:
    return ROOT / "blobs" / "sha256" / h[:2] / h[2:4] / f"{h}.json.gz"


def giorni_fatti() -> set[str]:
    s = LAVORO / "stato.jsonl"
    if not s.exists():
        return set()
    out = set()
    for r in s.open(encoding="utf-8"):
        try:
            d = json.loads(r)
        except ValueError:
            continue
        if d.get("esito") == "ok":
            out.add(d["giorno"])
    return out


def scrivi(nome: str, rec: dict) -> None:
    with (LAVORO / nome).open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def get(sess: requests.Session, params: dict, pausa: float) -> bytes:
    attesa = 30
    for tentativo in range(8):
        time.sleep(pausa)
        try:
            r = sess.get(API, params=params, timeout=120)
            if r.status_code == 200:
                return r.content
            errore = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            errore = repr(e)
        print(f"{ora()} {params.get('dataPubblicazioneStart')} p{params.get('page')} "
              f"{errore}; riprovo fra {attesa}s", file=sys.stderr, flush=True)
        time.sleep(attesa)
        attesa = min(attesa * 2, 1800)
    raise RuntimeError(f"troppi errori: {params}")


def scarica(da: date, a: date, pausa: float) -> None:
    LAVORO.mkdir(parents=True, exist_ok=True)
    fatti = giorni_fatti()
    sess = requests.Session()
    sess.headers.update({"User-Agent": UA, "Accept": "application/json"})
    g = da
    while g <= a:
        k = g.isoformat()
        if k in fatti:
            g += timedelta(days=1)
            continue
        d = g.strftime("%d/%m/%Y")
        ids: set[str] = set()
        page, totale, pagine = 0, None, 0
        while True:
            params = {"dataPubblicazioneStart": d, "dataPubblicazioneEnd": d, "page": page,
                      "size": SIZE, "sortField": "idAvviso", "sortDirection": "ASC"}
            raw = get(sess, params, pausa)
            j = json.loads(raw)
            h = salva_blob(raw)
            totale = j.get("totalElements")
            n = len(j.get("content") or [])
            ids.update(x.get("idAvviso") for x in j.get("content") or [])
            scrivi("indice.jsonl", {"giorno": k, "page": page, "n": n, "totale": totale,
                                    "sha256": h, "bytes": len(raw), "ts": ora()})
            pagine += 1
            if j.get("last", True) or n == 0:
                break
            page += 1
        esito = "ok" if totale == len(ids) else "discrepanza"
        scrivi("stato.jsonl", {"giorno": k, "esito": esito, "totale": totale,
                               "unici": len(ids), "pagine": pagine, "ts": ora()})
        print(f"{ora()} {k} {esito} totale={totale} unici={len(ids)} pagine={pagine}", flush=True)
        g += timedelta(days=1)


def cammina(x, chiave_cig: list, chiave_link: list, sito: list) -> None:
    if isinstance(x, dict):
        for kk, v in x.items():
            if kk == "cig" and isinstance(v, str) and v:
                chiave_cig.append(v)
            elif kk == "indirizzo_internet_sa" and isinstance(v, str) and v.strip():
                sito.append(v.strip())
            elif kk == "documenti_di_gara_link" and isinstance(v, str) and v.strip():
                chiave_link.append(v.strip())
            else:
                cammina(v, chiave_cig, chiave_link, sito)
    elif isinstance(x, list):
        for v in x:
            cammina(v, chiave_cig, chiave_link, sito)


def estrai(out) -> None:
    """Una riga per (avviso, cig): streaming pagina per pagina, nessun CIG in memoria."""
    w = csv.writer(out)
    w.writerow(["cig", "id_avviso", "id_appalto", "codice_scheda", "tipologia",
                "data_pubblicazione", "cf_sa", "documenti_di_gara_link", "indirizzo_internet_sa", "link_eform_ted", "sha256_pagina"])
    visti: set[str] = set()
    for r in (LAVORO / "indice.jsonl").open(encoding="utf-8"):
        h = json.loads(r)["sha256"]
        if h in visti:
            continue
        visti.add(h)
        with gzip.open(blob_path(h), "rb") as f:
            j = json.load(f)
        for a in j.get("content") or []:
            cigs, links, siti, cf = [], [], [], ""
            ted = ""
            for t in a.get("templates") or []:
                tpl = t.get("template") or {}
                ted = ted or ((tpl.get("metadata") or {}).get("link_eform_ted") or "")
                cammina(tpl.get("sections"), cigs, links, siti)
                for s in tpl.get("sections") or []:
                    for sa in (s.get("fields") or {}).get("soggetti_sa") or []:
                        cf = cf or sa.get("codice_fiscale", "")
            link = " | ".join(dict.fromkeys(links))
            for c in dict.fromkeys(cigs) or [""]:
                w.writerow([c, a.get("idAvviso"), a.get("idAppalto"), a.get("codiceScheda"),
                            a.get("tipologia"), a.get("dataPubblicazione"), cf, link,
                            " | ".join(dict.fromkeys(siti)), ted, h])


# ───────────── estrai-bandi (#97) ─────────────
TIPI_BANDO = {"BANDI", "INDAGINI_DI_MERCATO_SOTTO_SOGLIA", "INDAGINI_DI_MERCATO_PARI_O_SOPRA_SOGLIA"}
COLONNE_BANDI = ["cig", "id_avviso", "id_appalto", "tipologia", "codice_scheda", "data_pubblicazione",
                 "termine_offerte", "cf_sa", "denominazione_sa", "oggetto", "oggetto_lotto", "natura",
                 "cpv_testo", "cpv_codice", "importo", "procedura", "luogo", "documenti_di_gara_link",
                 "link_eform_ted", "software", "ict_testo", "attivo", "prima_pubblicazione", "n_avvisi", "sha256_pagina"]


LEGGIMI_BANDI = """# Bandi dalla PVL (estrai-bandi, mxmap-it/analisi-spesa-ict#97)

Generati ogni giorno da `tools/pvl_giornaliero.sh` (scarica la PVL fino a ieri, poi `pvl_avvisi.py estrai-bandi`).
Fonte: avvisi della Pubblicità a valore legale di ANAC, tipologie BANDI e INDAGINI_DI_MERCATO_*. Una riga per lotto (CIG);
se un CIG compare in più avvisi (rettifiche) vale quello pubblicato per ultimo.

- `bandi-AAAA-MM-GG.csv`: tutti i lotti pubblicati negli ultimi 120 giorni (si tengono 7 file).
- `bandi-software-aperti.csv`: solo `software` non vuoto e `termine_offerte` da oggi in poi.
- `stato.json`: data di generazione, numero di righe, ultimo giorno scaricato.

Colonne: cig, id_avviso, id_appalto, tipologia, codice_scheda, data_pubblicazione, termine_offerte (termine_ricezione del lotto,
altrimenti dataScadenza dell'avviso, ISO 8601), cf_sa, denominazione_sa, oggetto (dell'avviso), oggetto_lotto, natura, cpv_testo
(etichetta PVL), cpv_codice (dalle coppie cod_cpv/descrizione_cpv del dataset BDNCP «cig»: codice più frequente per etichetta),
importo (valore complessivo stimato del lotto), procedura, luogo, documenti_di_gara_link, link_eform_ted,
software («cpv» = CPV 48*/72*, segnale forte; «testo» = parole del software nell'oggetto, segnale debole da controllare),
ict_testo (RX_ICT dell'imbuto, ICT in senso largo), attivo (valore PVL al momento dello scaricamento), prima_pubblicazione (primo
avviso con quel CIG: le rettifiche ripubblicano), n_avvisi (avvisi con quel CIG), sha256_pagina (blob di origine).
"""


def etichette_cpv() -> dict:
    """Etichetta CPV (maiuscolo) → codice più frequente, dalle coppie del dataset BDNCP «cig» nel mirror."""
    cache = LAVORO / "cpv_etichette.json"
    cartella = ROOT / "mirror" / "dati.anticorruzione.it" / "opendata" / "download" / "dataset" / "cig" / "filesystem"
    zips = sorted(cartella.glob("*-cig_csv.zip"))[-6:]
    firma = [z.name for z in zips]
    if cache.exists():
        c = json.loads(cache.read_text(encoding="utf-8"))
        if c.get("fonti") == firma:
            return c["mappa"]
    import io, zipfile
    from collections import Counter, defaultdict
    conta: dict = defaultdict(Counter)
    for z in zips:
        with zipfile.ZipFile(z) as zf:
            nome = next(n for n in zf.namelist() if n.endswith(".csv"))
            with zf.open(nome) as f:
                for r in csv.DictReader(io.TextIOWrapper(f, encoding="utf-8", errors="replace"), delimiter=";"):
                    et, cod = (r.get("descrizione_cpv") or "").strip().upper(), (r.get("cod_cpv") or "").strip()
                    if et and cod:
                        conta[et][cod] += 1
    mappa = {et: c.most_common(1)[0][0] for et, c in conta.items()}
    cache.write_text(json.dumps({"fonti": firma, "mappa": mappa}, ensure_ascii=False), encoding="utf-8")
    return mappa


# Segnale «software» sul testo, più stretto di RX_ICT (che comprende hardware, connettività, stampanti):
# serve a chi cerca gare di software (#97). Prima si tolgono le frasi delle piattaforme di gara, che
# nominano «sistema informatico» o «portale» senza che l'oggetto sia software.
RX_PIATTAFORMA = re.compile(r"sistema informatico di negoziazione|piattaforma (telematica|digitale|di e-procurement|di approvvigionamento)"
                            r"|portale (acquisti|appalti|gare)|\b(sintel|mepa|start|sater|empulia|acquistinretepa)\b", re.I)
RX_SOFTWARE = re.compile(r"\b(software|applicativ\w*|licenz\w+\s+(d'uso|software)|saas|cloud|sito\s+(web|internet)"
                         r"|portale\s+(web|istituzionale|dei\s+servizi)|sistema\s+informativo|piattaforma\s+(informatica|software|web)|manutenzione\s+(evolutiva|correttiva)"
                         r"|sviluppo\s+(di\s+)?(software|applicazioni|sistemi))", re.I)


def segnale_software(cpv: str, testo: str) -> str:
    if cpv[:2] in ("48", "72"):  # config/perimetro_cpv.yaml, divisioni 48 e 72
        return "cpv"
    if RX_SOFTWARE.search(RX_PIATTAFORMA.sub(" ", testo or "")):
        return "testo"
    return ""


def segnale_ict(testo: str) -> bool:
    if str(BASE / "tools" / "analisi") not in sys.path:
        sys.path.insert(0, str(BASE / "tools" / "analisi"))
    from imbuto import RX_ICT  # stessa regola dell'imbuto, non una copia
    return bool(RX_ICT.search(RX_PIATTAFORMA.sub(" ", testo or "")))


def estrai_bandi(dal: str, tutti: bool, uscita: str | None = None) -> None:
    mappa = etichette_cpv()
    out_dir = Path(uscita) if uscita else LAVORO / "bandi"  # --uscita: analisi (es. backtesting) senza toccare l'estratto quotidiano
    out_dir.mkdir(parents=True, exist_ok=True)
    oggi = date.today().isoformat()
    righe: dict = {}
    visti: set = set()
    for r in (LAVORO / "indice.jsonl").open(encoding="utf-8"):
        d = json.loads(r)
        if d["giorno"] < dal or d["sha256"] in visti:
            continue
        visti.add(d["sha256"])
        with gzip.open(blob_path(d["sha256"]), "rb") as f:
            j = json.load(f)
        for a in j.get("content") or []:
            if a.get("tipologia") not in TIPI_BANDO:
                continue
            for t in a.get("templates") or []:
                tpl = t.get("template") or {}
                meta = tpl.get("metadata") or {}
                cf = den = link_gen = proc = ""
                lotti = []
                for sez in tpl.get("sections") or []:
                    fl = sez.get("fields") or {}
                    for sa in fl.get("soggetti_sa") or []:
                        cf, den = cf or sa.get("codice_fiscale", ""), den or sa.get("denominazione_amministrazione", "")
                    link_gen = link_gen or (fl.get("documenti_di_gara_link") or "")
                    proc = proc or (fl.get("tipo_procedura_aggiudicazione") or "")
                    lotti += [it for it in sez.get("items") or [] if it.get("cig")]
                for it in lotti:
                    cpv_t = (it.get("cpv") or "").strip()
                    cpv_c = mappa.get(cpv_t.upper(), "")
                    testo = " ".join(x for x in (meta.get("descrizione"), it.get("descrizione"), cpv_t) if x)
                    termine = it.get("termine_ricezione") or a.get("dataScadenza") or ""
                    riga = {"cig": it["cig"], "id_avviso": a.get("idAvviso"), "id_appalto": a.get("idAppalto"),
                            "tipologia": a.get("tipologia"), "codice_scheda": a.get("codiceScheda"),
                            "data_pubblicazione": (a.get("dataPubblicazione") or "")[:10], "termine_offerte": termine,
                            "cf_sa": cf, "denominazione_sa": den, "oggetto": meta.get("descrizione") or "",
                            "oggetto_lotto": it.get("descrizione") or "", "natura": it.get("natura_principale") or "",
                            "cpv_testo": cpv_t, "cpv_codice": cpv_c, "importo": it.get("valore_complessivo_stimato") or "",
                            "procedura": proc, "luogo": it.get("luogo_istat") or it.get("luogo_nuts") or "",
                            "documenti_di_gara_link": it.get("documenti_di_gara_link") or link_gen,
                            "link_eform_ted": meta.get("link_eform_ted") or "",
                            "software": segnale_software(cpv_c, testo),
                            "ict_testo": segnale_ict(testo), "attivo": a.get("attivo"),
                            "sha256_pagina": d["sha256"]}
                    # stesso CIG in più avvisi (rettifiche): vale l'avviso pubblicato per ultimo
                    k = riga["cig"]
                    prima = min(riga["data_pubblicazione"], righe[k]["prima_pubblicazione"]) if k in righe else riga["data_pubblicazione"]
                    n = righe[k]["n_avvisi"] + 1 if k in righe else 1
                    if k not in righe or riga["data_pubblicazione"] >= righe[k]["data_pubblicazione"]:
                        righe[k] = riga
                    righe[k]["prima_pubblicazione"], righe[k]["n_avvisi"] = prima, n

    def scrivi_csv(nome, rr):
        tmp = out_dir / (nome + ".part")
        with tmp.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLONNE_BANDI)
            w.writeheader()
            w.writerows(sorted(rr, key=lambda x: (x["termine_offerte"], x["cig"])))
        tmp.replace(out_dir / nome)

    (out_dir / "LEGGIMI.md").write_text(LEGGIMI_BANDI, encoding="utf-8")
    tutte = list(righe.values())
    scrivi_csv(f"bandi-{oggi}.csv", tutte)
    sw = [x for x in tutte if x["software"] and (tutti or x["termine_offerte"][:10] >= oggi)]
    scrivi_csv("bandi-software-aperti.csv", sw)
    (out_dir / "stato.json").write_text(json.dumps({"generato": ora(), "dal": dal, "lotti": len(tutte),
        "software_aperti": len(sw), "ultimo_giorno_scaricato": max(giorni_fatti() or {""})}, indent=1), encoding="utf-8")
    for vecchio in sorted(out_dir.glob("bandi-20*.csv"))[:-7]:  # tiene una settimana di estratti completi
        vecchio.unlink()
    print(f"{ora()} estrai-bandi: {len(tutte)} lotti dal {dal}, software con termine aperto {len(sw)}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scarica")
    s.add_argument("--da", default="2024-01-01")
    s.add_argument("--a", default=date.today().isoformat())
    s.add_argument("--pausa", type=float, default=2.0)
    sub.add_parser("estrai")
    b = sub.add_parser("estrai-bandi")
    b.add_argument("--dal", default=(date.today() - timedelta(days=120)).isoformat())
    b.add_argument("--tutti", action="store_true", help="non togliere i bandi con termine scaduto")
    b.add_argument("--uscita", help="cartella di uscita diversa da lavoro/pvl/bandi (analisi, backtesting)")
    a = ap.parse_args()
    if a.cmd == "estrai-bandi":
        estrai_bandi(a.dal, a.tutti, a.uscita)
    elif a.cmd == "scarica":
        scarica(date.fromisoformat(a.da), date.fromisoformat(a.a), max(a.pausa, 1.0))
    else:
        estrai(sys.stdout)


if __name__ == "__main__":
    main()
