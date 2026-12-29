#!/usr/bin/env python3
"""Collega un CIG a un documento (determina, contratto, convenzione): lo archivia, ne estrae il testo, lo registra.

    atti.py CIG URL [--metodo "ricerca web" --query "..." --tipo determina --ente "..."]

1. scarica l'URL nell'archivio append-only content-addressed (tools/archivia.py, sha256);
2. estrae il testo: pdftotext; se il PDF non ha testo (scansione) OCR con tesseract (ita); HTML -> testo;
3. salva il testo in dati/atti/testi/<sha256>.txt e appende una riga spesaict.atto/1 a dati/atti/atti-server.jsonl;
4. stampa JSON con l'esito, la pertinenza (il CIG compare nel testo?) e i primi 3000 caratteri del testo.

Pensato per essere chiamato dall'agente che classifica (claude -p) al posto di WebFetch, che non legge i PDF.
Schema: schemi/atto.schema.json. Metodo: sito/content/progetto/formato-classificazione.md
"""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import re
import socket
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import requests

RADICE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RADICE / "tools"))
import archivia  # noqa: E402

TESTI = RADICE / "dati/atti/testi"
REGISTRO = RADICE / "dati/atti/atti-server.jsonl"


def testo_pdf(blob: Path) -> tuple[str, bool]:
    t = subprocess.run(["pdftotext", "-layout", str(blob), "-"], capture_output=True, text=True, errors="replace").stdout
    if len(re.sub(r"\s", "", t)) > 200:
        return t, False
    # scansione: OCR pagina per pagina (massimo 30 pagine per non caricare il server condiviso)
    with tempfile.TemporaryDirectory(dir=RADICE / "lavoro") as d:
        subprocess.run(["pdftoppm", "-r", "200", "-l", "30", "-png", str(blob), f"{d}/p"], capture_output=True)
        parti = []
        for img in sorted(Path(d).glob("p*.png")):
            parti.append(subprocess.run(["nice", "tesseract", str(img), "-", "-l", "ita"], capture_output=True,
                                        text=True, errors="replace").stdout)
    return "\n".join(parti), True


def testo_html(blob: Path) -> str:
    h = blob.read_text(encoding="utf-8", errors="replace")
    h = re.sub(r"(?is)<(script|style).*?</\1>", " ", h)
    return re.sub(r"[ \t]+", " ", unescape(re.sub(r"<[^>]+>", " ", h)))


def url_non_pubblico(url: str) -> str | None:
    """Motivo per rifiutare l'URL, None se è http/https verso un host pubblico (28/12/2026: l'URL arriva da un agente
    che legge pagine web non fidate, e il testo scaricato si pubblica; niente loopback, reti private, metadati)."""
    p = urlsplit(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        return f"schema o host non ammesso: {url[:80]}"
    try:
        indirizzi = {i[4][0] for i in socket.getaddrinfo(p.hostname, p.port or (443 if p.scheme == "https" else 80))}
    except (socket.gaierror, UnicodeError, ValueError) as e:
        return f"host non risolvibile: {e}"
    for ind in indirizzi:
        ip = ipaddress.ip_address(ind.split("%")[0])
        if not ip.is_global or ip.is_multicast:
            return f"indirizzo non pubblico: {p.hostname} -> {ip}"
    return None


class UrlNonPubblico(requests.exceptions.InvalidURL):
    pass


def controlla_redirect(r, *_, **__):
    """Hook di requests: ripete il controllo sull'host prima di seguire ogni redirect."""
    if r.is_redirect:
        dest = urljoin(r.url, r.headers.get("location", ""))
        if (motivo := url_non_pubblico(dest)):
            raise UrlNonPubblico(f"redirect rifiutato: {motivo}")
    return r


# firme di pagine di blocco viste negli atti (27 CIG al 28/12/2026), oltre a quelle di visibilita_pa
FIRME_BLOCCO = re.compile(r"request rejected|the requested url was rejected|enable javascript|abilita(re)? javascript|"
                          r"controllo se sei un robot|making sure you.re not a bot|anubis|access denied|captcha", re.I)


def esito_contenuto(url: str, testa: bytes, testo: str, pdf: bool, tipo: str, blob: Path | None = None) -> tuple[str, str]:
    """(esito_recupero, nota) dal contenuto: «bloccato» per le pagine di blocco servite con 200, «illeggibile» per i
    formati che non si sanno estrarre (ZIP/DOCX, P7M, immagini) o per un testo troppo corto."""
    if not pdf:
        if testa.startswith(b"PK\x03\x04"):
            return "illeggibile", "archivio ZIP/DOCX/ODT: estrazione non supportata"
        if url.lower().split("?")[0].endswith(".p7m") or (testa[:1] == b"\x30" and b"%PDF-" in testa):
            return "illeggibile", "firma P7M: estrazione del PDF non supportata"
        if testa.startswith((b"\x89PNG", b"\xff\xd8\xff", b"GIF8", b"II*\x00", b"MM\x00*")):
            return "illeggibile", "immagine: estrazione non supportata"
        html = "html" in (tipo or "").lower() or re.search(rb"(?i)<(!doctype\s+html|html|head|body)\b", testa[:2048])
        if blob is not None and html:
            motivo = archivia.html_rifiutato(url, 200, {"content-type": tipo or ""}, blob)
            if motivo and "non disponibile" not in motivo:
                return "bloccato", motivo
        if len(testo) < 3000 and FIRME_BLOCCO.search(testo):
            return "bloccato", "pagina di blocco o guscio JavaScript al posto del documento"
    if len(testo.strip()) <= 100:
        return "illeggibile", ""
    return "ok", ""


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("cig"); a.add_argument("url")
    a.add_argument("--livello", default="L5"); a.add_argument("--metodo", default=""); a.add_argument("--query", default="")
    a.add_argument("--tipo", default="altro"); a.add_argument("--ente", default="")
    x = a.parse_args()
    if (motivo := url_non_pubblico(x.url)):
        # nessuna richiesta, ma il fallimento si registra comunque (AGENTS.md § 9): «non-trovato» con il motivo
        # in nota, come prima per i domini non risolvibili; niente ripiego su copie vecchie dello stesso URL
        rec, rifiutato = {"esito": "errore", "errore": f"URL rifiutato: {motivo}"}, True
    else:
        sess = archivia.requests.Session()
        sess.headers["User-Agent"] = archivia.UA
        sess.hooks["response"].append(controlla_redirect)
        rec = archivia.archivia(sess, x.url, accetta_html=True)
        archivia.scrivi_manifest(rec)
        # redirect verso un host non pubblico: niente ripiego sull'ultima copia riuscita dello stesso URL
        rifiutato = "redirect rifiutato" in str(rec.get("errore", ""))
    sha = None if rifiutato else (rec.get("sha256") or (archivia.ultima_riuscita(x.url) or {}).get("sha256"))
    out = {"schema": "spesaict.atto/1", "cig": x.cig, "url": x.url,
           "trovato_con": {"livello": x.livello, "metodo": x.metodo, "query": x.query},
           "recuperato_il": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "http_status": rec.get("http"), "mime": rec.get("tipo", ""), "byte": rec.get("dimensione"),
           "sha256": sha or "", "tipo_atto": x.tipo, "ente": x.ente}
    if not sha:
        out.update(esito_recupero="bloccato" if rec.get("http") in (401, 403, 429) else "non-trovato", nota=str(rec.get("errore", "")))
        testo = ""
    else:
        blob = archivia.percorso_blob(sha)
        pdf = blob.read_bytes()[:5] == b"%PDF-"
        testo, ocr = testo_pdf(blob) if pdf else (testo_html(blob), False)
        tsha = hashlib.sha256(testo.encode()).hexdigest()
        TESTI.mkdir(parents=True, exist_ok=True)
        (TESTI / f"{sha}.txt").write_text(testo, encoding="utf-8")
        out["estrazione"] = {"strumento": "tesseract" if ocr else ("pdftotext" if pdf else "html"), "ocr": ocr,
                             "testo_sha256": tsha, "caratteri": len(testo)}
        out["pertinenza"] = "cig-citato" if x.cig.upper() in testo.upper() else "contesto"
        esito_r, nota = esito_contenuto(x.url, blob.read_bytes()[:4096], testo, pdf, rec.get("tipo", ""), blob)
        out["esito_recupero"] = esito_r
        if nota:
            out["nota"] = nota
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    with REGISTRO.open("a", encoding="utf-8") as f:
        f.write(json.dumps(out, ensure_ascii=False) + "\n")
    print(json.dumps({**out, "testo_estratto": testo[:3000]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
