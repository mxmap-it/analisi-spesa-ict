"""censimento.py browser: la prova ripetuta usa la riga di enti (url_l190 per robots.txt) e la ripresa della
caratterizzazione riprova solo «non verificata (errore di navigazione)» (rilettura del 28/12/2026)."""
import sqlite3
import sys
import types
from argparse import Namespace
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import censimento  # noqa: E402
import comune  # noqa: E402
import diagnosi  # noqa: E402


def test_prova_ripetuta_con_la_riga_di_enti(tmp_path, monkeypatch):
    monkeypatch.setattr(comune, "DB", tmp_path / "stato.sqlite")
    c = comune.connetti()
    c.execute("INSERT INTO enti(cf, sito_ipa, url_l190, at_url) VALUES('CF1','https://e.example/','https://e.example/l190/dataset.xml','')")
    c.commit()
    e = censimento.ente_per_riprova(c, "CF1", {"at_url": "https://e.example/at", "at_provenienza": "home-sito-indicepa"})
    assert e["url_l190"] == "https://e.example/l190/dataset.xml"
    assert e["at_url"] == "https://e.example/at" and e["at_provenienza"] == "home-sito-indicepa"
    assert e["cf"] == "CF1"
    assert c.row_factory is None
    assert censimento.ente_per_riprova(c, "ASSENTE", {"at_url": "https://x.example/"})["at_url"] == "https://x.example/"


def test_prova_ripetuta_bloccata_riceve_la_conferma_del_browser():
    d = {"esito": "irraggiungibile", "dettaglio_esito": "timeout", "at_url": "https://e.example/at", "browser": {"status": 200}}
    n = censimento.riclassifica_irraggiungibile(dict(d), lambda: {"esito": "bloccato da WAF/anti-bot", "da_confermare_con_browser": True})
    assert n["esito"] == "bloccato da WAF/anti-bot"
    assert "browser accettato: blocco selettivo dei client non-browser" in n["conferma_browser"]


def test_ripresa_caratterizza_riprova_solo_errori_di_navigazione(tmp_path, monkeypatch):
    monkeypatch.setattr(comune, "DB", tmp_path / "stato.sqlite")
    c = comune.connetti()
    for cf in ("OK", "NAV", "NUOVO"):
        c.execute("INSERT INTO enti(cf, at_url) VALUES(?, ?)", (cf, f"https://{cf.lower()}.example/at"))
        c.execute("INSERT INTO esiti VALUES('r',?,'t','accessibile','{}')", (cf,))
    c.execute("INSERT INTO caratteri VALUES('r','OK','t','non trovato',0,'{}')")
    c.execute("INSERT INTO caratteri VALUES('r','NAV','t','non verificata (errore di navigazione)',0,'{}')")
    c.commit()

    @contextmanager
    def finto_pw():
        yield None

    sync_api = types.ModuleType("playwright.sync_api")
    sync_api.sync_playwright = finto_pw
    monkeypatch.setitem(sys.modules, "playwright", types.ModuleType("playwright"))
    monkeypatch.setitem(sys.modules, "playwright.sync_api", sync_api)
    provati = []
    monkeypatch.setattr(diagnosi, "caratterizza", lambda pw, e, cig, headed=False: provati.append(e["cf"]) or {"ts": "t", "ricercabilita": "trovato"})
    monkeypatch.setattr(censimento.time, "sleep", lambda s: None)
    censimento.cmd_caratterizza(Namespace(run="r", campione=0, headed=False))
    assert sorted(provati) == ["NAV", "NUOVO"]
    k = dict(sqlite3.connect(tmp_path / "stato.sqlite").execute("SELECT cf, ricercabilita FROM caratteri"))
    assert k["NAV"] == "trovato" and k["OK"] == "non trovato"
