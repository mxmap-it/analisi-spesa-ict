"""censimento.py: sorvegliante, ripresa dopo errori nostri, riclassifica del browser (rilievi del 28/12/2026)."""
import sqlite3
import sys
import types
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import censimento  # noqa: E402
import comune  # noqa: E402


def test_ente_finito_esce_dal_sorvegliante():
    in_corso = {}
    with censimento.ente_in_corso(in_corso, "CF1"):
        assert len(in_corso) == 1
    assert in_corso == {}
    try:
        with censimento.ente_in_corso(in_corso, "CF2"):
            raise RuntimeError("x")
    except RuntimeError:
        pass
    assert in_corso == {}


def test_ripresa_riprova_errore_dello_strumento(tmp_path, monkeypatch):
    monkeypatch.setattr(comune, "DB", tmp_path / "stato.sqlite")
    c = comune.connetti()
    for cf in ("OK", "ERR", "NUOVO"):
        c.execute("INSERT INTO enti(cf, at_url) VALUES(?, ?)", (cf, f"https://{cf.lower()}.example/at"))
    c.execute("INSERT INTO esiti VALUES('r','OK','t','accessibile','{}')")
    c.execute("INSERT INTO esiti VALUES('r','ERR','t','errore dello strumento','{}')")
    c.commit()
    provati = []
    finta = types.SimpleNamespace(prova_ente=lambda s, r, e: provati.append(e["cf"]) or {"esito": "accessibile"})
    monkeypatch.setitem(sys.modules, "sonda", finta)
    censimento.cmd_sonda(Namespace(run="r", campione=0, paralleli=1))
    assert sorted(provati) == ["ERR", "NUOVO"]
    esiti = dict(sqlite3.connect(tmp_path / "stato.sqlite").execute("SELECT cf, esito FROM esiti"))
    assert esiti["ERR"] == "accessibile"


def test_irraggiungibile_ora_raggiungibile_non_diventa_blocco():
    d = {"esito": "irraggiungibile", "dettaglio_esito": "timeout", "at_url": "https://e.example/at", "browser": {"status": 200}}
    n = censimento.riclassifica_irraggiungibile(dict(d), lambda: {"esito": "accessibile", "dettaglio_esito": ""})
    assert n["esito"] == "accessibile"
    assert n["esito_prima_prova"] == "irraggiungibile"
    assert n["browser"] == {"status": 200}


def test_irraggiungibile_ai_client_ma_aperto_dal_browser_e_blocco():
    d = {"esito": "irraggiungibile", "dettaglio_esito": "timeout", "at_url": "https://e.example/at"}
    n = censimento.riclassifica_irraggiungibile(dict(d), lambda: {"esito": "irraggiungibile"})
    assert n["esito"] == "bloccato da WAF/anti-bot"
