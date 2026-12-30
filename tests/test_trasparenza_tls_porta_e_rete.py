"""TLS: porta dell'URL e validità ignota (None) per gli errori di rete (rilievo del 28/12/2026)."""
import socket
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import diagnosi  # noqa: E402


def test_connessione_rifiutata_non_rende_invalido_il_certificato():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    porta = s.getsockname()[1]
    s.close()  # porta chiusa: connessione rifiutata
    t = diagnosi.tls("127.0.0.1", porta)
    assert t["valido"] is None
    assert t["errore"]


def test_diagnostica_usa_la_porta_dell_url_e_verifica_il_certificato(monkeypatch):
    visti, verify = [], []
    monkeypatch.setattr(diagnosi, "origine", lambda n: {"origine": n, "ip": "", "asn": "", "asn_nome": "", "host": "h", "sistema": "s", "python": "p"})
    monkeypatch.setattr(diagnosi, "dns", lambda h: {"host": h, "a": ["192.0.2.1"], "aaaa": [], "alias": [], "canonico": h, "errore": ""})
    monkeypatch.setattr(diagnosi, "tls", lambda h, porta=443: visti.append(porta) or {"host": h, "valido": None, "errore": "ConnectionRefusedError"})
    monkeypatch.setattr(diagnosi, "con_ritentativi", lambda f, *a, **k: verify.append(k.get("verify")) or {"status": 200, "errore": ""})
    monkeypatch.setattr(diagnosi.time, "sleep", lambda s: None)
    diagnosi.diagnostica({"cf": "X", "at_url": "https://ente.example:8443/trasparenza"}, "server", browser=False)
    assert visti == [8443]
    assert verify and all(verify)
