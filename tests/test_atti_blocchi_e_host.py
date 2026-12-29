"""Regressione (28/12/2026): atti.py rifiuta host non pubblici e non registra come «ok» blocchi e formati illeggibili."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
import atti  # noqa: E402

LUNGO = "x" * 200


@pytest.mark.parametrize("url", ["http://127.0.0.1:8790/a", "http://10.0.0.5/x", "http://169.254.169.254/latest",
                                 "file:///etc/passwd", "ftp://example.org/a", "http://[::1]/"])
def test_host_non_pubblico(url):
    assert atti.url_non_pubblico(url)


def test_redirect_verso_loopback():
    class R:
        is_redirect = True
        url = "https://example.org/a"
        headers = {"location": "http://127.0.0.1/segreto"}
    with pytest.raises(atti.UrlNonPubblico):
        atti.controlla_redirect(R())


def test_pagina_di_blocco_html():
    t = "Request Rejected The requested URL was rejected. " + LUNGO
    assert atti.esito_contenuto("https://www.gazzettaufficiale.it/x", b"<html>", t, False, "text/html")[0] == "bloccato"


@pytest.mark.parametrize("testa,url", [(b"PK\x03\x04abc", "https://e.it/a.pdf.zip"), (b"\x30\x80%PDF-", "https://e.it/a"),
                                       (b"\x89PNG\r\n", "https://e.it/a"), (b"xx", "https://e.it/a.pdf.p7m")])
def test_formati_illeggibili(testa, url):
    assert atti.esito_contenuto(url, testa, LUNGO, False, "")[0] == "illeggibile"


def test_documento_vero_resta_ok():
    assert atti.esito_contenuto("https://e.it/d.pdf", b"%PDF-1.7", "Determina CIG B0 " + LUNGO, True, "application/pdf") == ("ok", "")
