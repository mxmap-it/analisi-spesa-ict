"""Firme di blocco: con HTTP 200 le stringhe presenti anche in pagine normali non sono un blocco (rilievo del 28/12/2026)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import diagnosi  # noqa: E402
import sonda  # noqa: E402

TESTO = "<p>" + "Contenuto della sezione amministrazione trasparente. " * 60 + "</p>"
LINK = "".join(f'<a href="/p{i}">voce {i}</a>' for i in range(20))


def test_script_cloudflare_in_pagina_normale_non_e_blocco():
    html = f'<html><head><script src="/cdn-cgi/challenge-platform/scripts/jsd/main.js"></script></head><body>{TESTO}{LINK}</body></html>'
    assert sonda.firme(200, {"Server": "cloudflare"}, html) == []
    assert diagnosi.riconosci_blocco(200, {"Server": "cloudflare"}, html, [])["vendor_blocco"] == []


def test_recaptcha_in_modulo_di_pagina_piccola_non_e_blocco():
    html = f'<html><body>{TESTO[:3000]}{LINK}<form><div class="g-recaptcha"></div></form></body></html>'
    assert len(html) < 20_000
    assert sonda.firme(200, {}, html) == []


def test_intestazioni_imperva_sono_cdn_non_blocco():
    r = diagnosi.riconosci_blocco(200, {"X-Iinfo": "1-2-3", "X-CDN": "Imperva"}, f"<html><body>{TESTO}{LINK}</body></html>", [])
    assert r["vendor_blocco"] == []
    assert "Imperva/Incapsula" in r["cdn"]


def test_pagina_d_errore_piccola_con_captcha_non_e_blocco():
    cap = "<html><body><h1>Pagina non trovata</h1><div class='g-recaptcha'></div></body></html>"
    for st in (404, 410):
        assert sonda.firme(st, {}, cap) == []
        assert diagnosi.riconosci_blocco(st, {}, cap, [])["vendor_blocco"] == []
    assert sonda.firme(404, {}, "<title>Just a moment...</title>") == ["Cloudflare challenge"]  # le forti restano


def test_pagina_interstiziale_resta_blocco():
    cf = "<html><head><title>Just a moment...</title></head><body><script src='/cdn-cgi/challenge-platform/x'></script></body></html>"
    assert "Cloudflare challenge" in sonda.firme(200, {}, cf)
    cap = "<html><body><div class='g-recaptcha'></div></body></html>"
    assert sonda.firme(200, {}, cap) == ["CAPTCHA"]
    assert diagnosi.riconosci_blocco(403, {}, cap, [])["captcha"] is True
    assert sonda.firme(200, {"cf-mitigated": "challenge"}, f"<html>{TESTO}{LINK}</html>") == ["Cloudflare challenge"]
