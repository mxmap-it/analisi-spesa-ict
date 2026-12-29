#!/usr/bin/env python3
"""Metriche di non ricorrenza per i problemi ANAC.

Ogni problema della sezione 5 del rapporto ANAC (I1-I9) ha un controllo
automatico: se il controllo passa, il problema non c'è; se fallisce, c'è, con la
prova. Rilanciato ogni giorno, dice se un problema è stato risolto e se torna.

Esito in stato/metriche/<data>.json, mai sovrascritto nel tempo: è lo storico che
alimenta la scheda dell'ente e la dashboard.

    metriche_anac.py [--oggi AAAA-MM-GG]

Esiti possibili: «rispettato», «violato», «non-misurabile» (mancano le risposte necessarie: rete o portale giù,
WAF che rifiuta, catalogo non leggibile; non conta fra i giorni misurati del cruscotto), «errore» (metrica non
eseguita, con il suo id).

Revisioni del metodo:
  prossima (28/12/2026)  terzo esito «non-misurabile»; I1 nei giorni 1-2 valuta il mese prima del precedente
                         (non più «rispettato» per la sola tolleranza) e elenca i mancanti sugli ultimi 12 mesi
                         scaduti (campo mesi_mancanti_ultimi_12); I4 dal 2024-01 e I8 dal 2025 a inizio fisso,
                         I8 usa --oggi e registra i dataset non leggibili; I5 registra a parte i cataloghi non
                         leggibili; I6 legge il manifest riga per riga ed è «non-misurabile» (prima
                         «rispettato») con il manifest assente, senza URL delta archiviati o senza
                         nessuna risposta utile; I2, I3, I7, I9 «non-misurabile» senza risposte
                         (prima «violato» o «rispettato»); una metrica in errore conserva il
                         suo id (prima «?»). Vale dal giro successivo; i file già in stato/metriche
                         non si riscrivono.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from datetime import date, datetime, timezone
from pathlib import Path

import time

import requests

BASE = Path(__file__).resolve().parent.parent
STATO = Path(os.environ.get("STATO_ROOT", BASE / "stato")) / "metriche"
ARCHIVIO = Path(os.environ.get("ARCHIVIO_ROOT", BASE / "archivio"))

PORTALE = "https://dati.anticorruzione.it/opendata"
DL = f"{PORTALE}/download/dataset"
API = f"{PORTALE}/api/3/action"
UA_BROWSER = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/140.0 Safari/537.36 analisi-spesa-ict (+https://github.com/mxmap-it/analisi-spesa-ict)")
H = {"User-Agent": UA_BROWSER, "Accept": "*/*"}

s = requests.Session()
ERRORI: dict[str, str] = {}


def head(url: str) -> requests.Response | None:
    """Stato e intestazioni con un GET in streaming: alcuni host non gestiscono bene HEAD."""
    time.sleep(0.5)  # cortesia: il mirror sta già interrogando lo stesso server
    try:
        r = s.get(url, headers=H, timeout=60, allow_redirects=True, stream=True)
        r.close()
        return r
    except requests.RequestException as e:
        ERRORI[url] = type(e).__name__
        return None


def ckan(azione: str, **p) -> dict | None:
    try:
        r = s.get(f"{API}/{azione}", params=p, headers=H, timeout=90)
        return r.json()["result"] if r.status_code == 200 else None
    except (requests.RequestException, ValueError, KeyError):
        return None


def mesi_fino_a(oggi: date, da: tuple[int, int]):
    y, m = da
    while (y, m) < (oggi.year, oggi.month):
        yield y, m
        m += 1
        if m == 13:
            y, m = y + 1, 1


NON_MISURABILE = "non-misurabile"
# Inizio fisso delle finestre (28/12/2026): prima dipendevano da date.today() e al cambio d'anno
# I4 perdeva i mesi già esaminati e I8 le risorse rotte già accertate.
I4_DA = (2024, 1)
I8_DA_ANNO = 2025


def esito(id_: str, ok: bool | None, controllo: str, prova: dict) -> dict:
    """ok=None: mancano le risposte necessarie (rete o portale giù, WAF), quindi né rispettato né violato."""
    e = NON_MISURABILE if ok is None else ("rispettato" if ok else "violato")
    return {"id": id_, "esito": e, "controllo": controllo, "prova": prova}


def utile(r: requests.Response | None) -> bool:
    """Risposta che dice qualcosa sulla risorsa: non un errore di rete, un rifiuto del WAF o un guasto del server."""
    return r is not None and r.status_code not in (403, 429) and r.status_code < 500


def mese_prima(y: int, m: int) -> tuple[int, int]:
    return (y, m - 1) if m > 1 else (y - 1, 12)


# ---------------------------------------------------------------------------
def i1_ocds_mensile(oggi: date) -> dict:
    """Dopo il giorno 2 deve esistere il file OCDS del mese precedente; nei giorni 1-2 si valuta il mese
    prima del precedente, già scaduto (prima I1 risultava «rispettato» per la sola tolleranza)."""
    y, m = mese_prima(oggi.year, oggi.month)
    if oggi.day <= 2:
        y, m = mese_prima(y, m)
    url = f"{DL}/ocds/filesystem/bulk/{y}/{m:02d}.json"
    r = head(url)
    # finestra mobile di 12 mesi scaduti: l'elenco non si svuota più al cambio d'anno
    da = (y - 1, m + 1) if m < 12 else (y, 1)
    mancanti = [f"{a}/{b:02d}" for a, b in mesi_fino_a(date(y, m, 1), da)
                if (h := head(f"{DL}/ocds/filesystem/bulk/{a}/{b:02d}.json")) is None or h.status_code != 200]
    if r is None or r.status_code != 200:
        mancanti.append(f"{y}/{m:02d}")
    ok = (r.status_code == 200) if utile(r) else None
    return esito("I1", ok, "file OCDS dell'ultimo mese scaduto (il precedente dopo il giorno 2) pubblicato",
                 {"url": url, "http": r.status_code if r is not None else None, "mesi_mancanti_ultimi_12": mancanti})


def i2_api_rest() -> dict:
    """Gli endpoint documentati rispondono e lo swagger è JSON valido."""
    stati = {}
    risposte = 0
    for ep in ("version", "releases", "awards"):
        u = f"https://api.anticorruzione.it/opendata/ocds/api/v1/1.0.0/{ep}"
        r = head(u)
        stati[ep] = r.status_code if r is not None else f"errore: {ERRORI.get(u)}"
        risposte += r is not None and r.status_code not in (403, 429)
    sw_risposta = False
    try:
        sw = s.get(f"{PORTALE}/ocds/api/spec/swagger.json", headers=H, timeout=60)
        sw_risposta = sw.status_code not in (403, 429)
        json.loads(sw.text)
        swagger_ok = True
    except (requests.RequestException, ValueError):
        swagger_ok = False
    ok = swagger_ok and all(isinstance(v, int) and v < 400 for v in stati.values())
    if not risposte and not sw_risposta:  # nessuna risposta (rete giù o WAF): un 5xx resta invece una violazione
        ok = None
    return esito("I2", ok, "endpoint dell'API REST OCDS raggiungibili e swagger valido",
                 {"endpoint": stati, "swagger_json_valido": swagger_ok})


def i3_licenza(oggi: date) -> dict:
    """La licenza del catalogo coincide con quella dichiarata nel file."""
    pkg = ckan("package_show", id=f"ocds-appalti-ordinari-{oggi.year}") or \
        ckan("package_show", id=f"ocds-appalti-ordinari-{oggi.year - 1}")
    lic_cat = (pkg or {}).get("license_title")
    lic_file = None
    letto = False
    for y, m in sorted(mesi_fino_a(oggi, (oggi.year - 1, 1)), reverse=True):
        try:
            r = s.get(f"{DL}/ocds/filesystem/bulk/{y}/{m:02d}.json",
                      headers={**H, "Range": "bytes=0-2047"}, timeout=60)
            if r.status_code in (200, 206):
                letto = True
                t = r.text
                i = t.find('"license"')
                if i >= 0:
                    lic_file = t[i:t.find("\n", i)].split('"')[3]
                    break
        except requests.RequestException:
            continue
    by_sa_cat = lic_cat and "share" in lic_cat.lower()
    by_sa_file = lic_file and "by-sa" in lic_file.lower()
    ok = lic_cat is not None and lic_file is not None and bool(by_sa_cat) == bool(by_sa_file)
    if pkg is None or not letto:  # catalogo o file non leggibili: non si può confrontare
        ok = None
    return esito("I3", ok, "licenza del catalogo uguale a quella nel file OCDS",
                 {"catalogo": lic_cat, "file": lic_file})


def i4_mesi_duplicati(oggi: date) -> dict:
    """Mesi OCDS diversi non devono servire lo stesso contenuto."""
    firme: dict[str, list[str]] = {}
    for y, m in mesi_fino_a(oggi, I4_DA):
        url = f"{DL}/ocds/filesystem/bulk/{y}/{m:02d}.json"
        r = head(url)
        if r is None or r.status_code != 200 or "Content-Length" not in r.headers:
            continue
        n = int(r.headers["Content-Length"])
        # firma: dimensione + un blocco a metà file, che salta l'intestazione con l'uri
        try:
            b = s.get(url, headers={**H, "Range": f"bytes={n // 2}-{n // 2 + 65535}"}, timeout=90).content
        except requests.RequestException:
            continue
        firma = f"{n}:{hashlib.sha256(b).hexdigest()[:16]}"
        firme.setdefault(firma, []).append(f"{y}/{m:02d}")
    gruppi = [v for v in firme.values() if len(v) > 1]
    return esito("I4", (not gruppi) if firme else None, "nessun mese OCDS con contenuto identico a un altro",
                 {"mesi_esaminati": sum(len(v) for v in firme.values()),
                  "contenuti_distinti": len(firme), "gruppi_duplicati": gruppi})


def i5_continuita(oggi: date) -> dict:
    """Le serie mensili dei delta non hanno buchi dentro la finestra pubblicata."""
    buchi = {}
    non_leggibili = []
    for ds in ("cig", "smartcig", "aggiudicazioni", "aggiudicatari"):
        pkg = ckan("package_show", id=ds)
        if not pkg:
            non_leggibili.append(ds)
            continue
        mesi = sorted({r["name"][:6] for r in pkg["resources"]
                       if r.get("name", "")[:8].isdigit() and r.get("format", "").upper() == "CSV"})
        if not mesi:
            continue
        attesi = [f"{y}{m:02d}" for y, m in mesi_fino_a(date(int(mesi[-1][:4]), int(mesi[-1][4:]), 28),
                                                         (int(mesi[0][:4]), int(mesi[0][4:])))] + [mesi[-1]]
        mancanti = [x for x in attesi if x not in mesi]
        if mancanti:
            buchi[ds] = mancanti
    # un buco accertato è una violazione; senza buchi ma con cataloghi non letti non si può dire «rispettato»
    ok = False if buchi else (None if non_leggibili else True)
    return esito("I5", ok, "nessun mese mancante nelle serie di delta", {"buchi": buchi, "non_leggibili": non_leggibili})


def i6_sparizioni() -> dict:
    """Ciò che abbiamo archiviato è ancora pubblicato."""
    man = ARCHIVIO / "manifest.jsonl"
    if not man.exists():
        return esito("I6", None, "nessuna risorsa delta archiviata sparita dalla fonte", {"nota": "manifest assente"})
    urls = set()
    scartate = 0
    with man.open(encoding="utf-8") as f:  # riga per riga: il manifest è grande e può avere l'ultima riga a metà
        for riga in f:
            try:
                r = json.loads(riga)
            except json.JSONDecodeError:
                scartate += 1
                continue
            if r.get("esito") in ("nuovo", "invariato") and "/filesystem/20" in r.get("url", ""):
                urls.add(r["url"])
    sparite, risposte = [], 0
    for u in sorted(urls):
        h = head(u)
        risposte += utile(h)
        if h is not None and h.status_code == 404:
            sparite.append(u)
    ok = False if sparite else (True if risposte else None)
    return esito("I6", ok, "nessuna risorsa delta archiviata sparita dalla fonte",
                 {"controllate": len(urls), "con_risposta": risposte, "righe_manifest_scartate": scartate,
                  "sparite": [u.split("/dataset/")[1] for u in sparite]})


def i7_dimensioni() -> dict:
    """Il size del catalogo corrisponde al Content-Length servito (campione)."""
    pkg = ckan("package_show", id="cig")
    if not pkg:
        return esito("I7", None, "dimensione dichiarata entro il 5% di quella servita",
                     {"campione": [], "nota": "catalogo non leggibile"})
    scarti, risposte = [], 0
    for r in pkg.get("resources", [])[:6]:
        dich = int(r["size"]) if str(r.get("size") or "").isdigit() else None
        h = head(r.get("url", ""))
        risposte += utile(h)
        reale = int(h.headers["Content-Length"]) if h is not None and "Content-Length" in h.headers else None
        if dich and reale:
            scarti.append({"risorsa": r.get("name"), "dichiarato": dich, "servito": reale,
                           "rapporto": round(dich / reale, 2)})
    ok = bool(scarti) and all(abs(x["rapporto"] - 1) < 0.05 for x in scarti)
    if not risposte:  # nessun Content-Length leggibile per un guasto di rete o del portale
        ok = None
    return esito("I7", ok, "dimensione dichiarata entro il 5% di quella servita", {"campione": scarti})


def i8_elencate_inesistenti(oggi: date) -> dict:
    """Ogni risorsa elencata nel catalogo esiste: delta, annuali smartcig e OCDS (dal 2025, anche dopo il cambio d'anno)."""
    rotte, non_leggibili, risposte = [], [], 0
    elenco = (["cig", "smartcig", "aggiudicazioni", "aggiudicatari"]
              + [f"smartcig-{y}" for y in range(I8_DA_ANNO, oggi.year)]
              + [f"ocds-appalti-ordinari-{y}" for y in range(I8_DA_ANNO, oggi.year + 1)])
    for ds in elenco:
        pkg = ckan("package_show", id=ds)
        if pkg is None:
            non_leggibili.append(ds)
            continue
        for r in pkg.get("resources", []):
            h = head(r.get("url", ""))
            risposte += utile(h)
            if h is not None and h.status_code == 404:
                rotte.append(f"{ds}/{r.get('name')}")
    ok = False if rotte else (True if risposte else None)
    return esito("I8", ok, "nessuna risorsa elencata che risponda 404", {"rotte": rotte, "dataset_non_leggibili": non_leggibili})


def i9_user_agent() -> dict:
    """Con un user-agent non da browser il server serve il file o un errore esplicito."""
    url = f"{DL}/stazioni-appaltanti/filesystem/stazioni-appaltanti_csv.zip"
    esiti = {}
    # HEAD e GET separati: il 27/10/2026 il difetto riguardava solo HEAD (GET serviva il file)
    for ua in ("python-requests/2.32", "curl/8.5"):
        for metodo in ("HEAD", "GET"):
            try:
                r = s.request(metodo, url, headers={"User-Agent": ua, "Range": "bytes=0-99"} if metodo == "GET"
                              else {"User-Agent": ua}, timeout=60, allow_redirects=True, stream=True)
                esiti[f"{metodo} {ua}"] = {"http": r.status_code, "tipo": r.headers.get("Content-Type")}
                r.close()
            except requests.RequestException:
                esiti[f"{metodo} {ua}"] = {"http": None, "tipo": None}
    falsi_ok = [k for k, e in esiti.items() if e["http"] in (200, 206) and "html" in (e["tipo"] or "")]
    risposte = [k for k, e in esiti.items() if e["http"] is not None and e["http"] not in (403, 429) and e["http"] < 500]
    return esito("I9", (not falsi_ok) if risposte else None, "nessuna risposta 200 text/html al posto del file o dei suoi metadati, per HEAD e GET", esiti)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--oggi", default=date.today().isoformat())
    a = ap.parse_args()
    oggi = date.fromisoformat(a.oggi)
    risultati = []
    for id_, f in (("I1", lambda: i1_ocds_mensile(oggi)), ("I2", i2_api_rest), ("I3", lambda: i3_licenza(oggi)),
                   ("I4", lambda: i4_mesi_duplicati(oggi)), ("I5", lambda: i5_continuita(oggi)), ("I6", i6_sparizioni),
                   ("I7", i7_dimensioni), ("I8", lambda: i8_elencate_inesistenti(oggi)), ("I9", i9_user_agent)):
        try:
            r = f()
        except Exception as e:  # una metrica rotta non deve fermare le altre; l'id resta quello vero
            r = {"id": id_, "esito": "errore", "controllo": "metrica non eseguita", "prova": {"errore": repr(e)}}
        risultati.append(r)
        print(f"{r['id']:3s} {r['esito']:10s} {r['controllo']}", flush=True)
    STATO.mkdir(parents=True, exist_ok=True)
    out = STATO / f"{oggi.isoformat()}.json"
    out.write_text(json.dumps({"ente": "ANAC", "istante": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                               "metriche": risultati}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nscritto {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
