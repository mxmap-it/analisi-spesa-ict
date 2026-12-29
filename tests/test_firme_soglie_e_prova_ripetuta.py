"""Firme: le soglie di 20/30 kB di prima restano (la regola nuova non aggiunge blocchi); browser: la prova ripetuta
fallita resta nei dati, sessione con max_redirects=10 (rilettura del 28/12/2026)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import censimento  # noqa: E402
import diagnosi  # noqa: E402
import sonda  # noqa: E402

JS = "<html><body><noscript>Please enable JavaScript to pass the verification challenge</noscript>"


def test_js_challenge_oltre_30kb_con_5xx_non_e_firma():
    corpo = JS + "<script>" + "x" * 40_000 + "</script></body></html>"
    assert "JS-challenge generica" not in sonda.firme(503, {}, corpo)
    assert diagnosi.riconosci_blocco(503, {}, corpo, [])["vendor_blocco"] == []


def test_200_pesante_con_poco_testo_non_aggiunge_firme():
    corpo = JS + "<div class='g-recaptcha'></div><script>" + "x" * 25_000 + "</script></body></html>"
    assert sonda.pagina_interstiziale(corpo)
    assert sonda.firme(200, {}, corpo) == []
    assert diagnosi.riconosci_blocco(200, {}, corpo, [])["vendor_blocco"] == []


def test_firme_piccole_restano():
    assert sonda.firme(403, {}, JS + "</body></html>") == ["JS-challenge generica"]


def test_prova_ripetuta_fallita_conservata():
    d = {"esito": "irraggiungibile", "dettaglio_esito": "timeout", "at_url": "https://e.example/at"}
    nuovo = {"esito": "irraggiungibile", "richieste": [{"errore": "ConnectTimeout"}]}
    n = censimento.riclassifica_irraggiungibile(dict(d), lambda: nuovo)
    assert n["esito"] == "bloccato da WAF/anti-bot"
    assert n["prova_ripetuta"]["richieste"] == [{"errore": "ConnectTimeout"}]


def test_sessione_del_browser_con_max_redirects():
    src = Path(censimento.__file__).read_text(encoding="utf-8")
    corpo = src[src.index("def cmd_browser"):src.index("def salva_tentativi")]
    assert "sess.max_redirects = 10" in corpo
