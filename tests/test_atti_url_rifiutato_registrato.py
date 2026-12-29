"""Regressione (28/12/2026): un URL rifiutato (host non risolvibile o non pubblico) resta nel registro degli atti
come «non-trovato» con il motivo, senza richieste e senza ripiego su copie vecchie."""
import json
import socket
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
import atti  # noqa: E402
import archivia  # noqa: E402


def test_dns_non_risolvibile_registrato(tmp_path, monkeypatch):
    def gai(*a, **k):
        raise socket.gaierror("Name or service not known")
    monkeypatch.setattr(atti.socket, "getaddrinfo", gai)
    monkeypatch.setattr(atti, "REGISTRO", tmp_path / "atti.jsonl")
    monkeypatch.setattr(archivia, "archivia", lambda *a, **k: pytest.fail("nessuna richiesta"))
    monkeypatch.setattr(archivia, "ultima_riuscita", lambda u: {"sha256": "vecchio"})
    monkeypatch.setattr(sys, "argv", ["atti.py", "B000000001", "https://comune-morto.example.it/a.pdf"])
    assert atti.main() == 0
    r = json.loads((tmp_path / "atti.jsonl").read_text(encoding="utf-8"))
    assert r["schema"] == "spesaict.atto/1" and r["sha256"] == ""
    assert r["esito_recupero"] == "non-trovato" and "non risolvibile" in r["nota"]
