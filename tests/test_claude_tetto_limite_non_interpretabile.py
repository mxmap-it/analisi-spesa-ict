"""Regressione (28/12/2026): un limite dell'abbonamento con reset non interpretabile esce con 75, non con un errore."""
import io
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
import claude_tetto as ct  # noqa: E402


@pytest.mark.parametrize("uscita,codice,atteso", [
    ("You've hit your weekly limit · resets Jan 3, 2027", 1, 75),
    ("errore qualunque", 1, 1),
    ('{"result": "ok"}', 0, 0),
])
def test_limite_non_interpretabile(tmp_path, monkeypatch, uscita, codice, atteso):
    monkeypatch.setattr(ct, "REGISTRO", tmp_path / "consumi.jsonl")
    monkeypatch.setattr(ct, "consumo", lambda *a: 0.0)
    monkeypatch.setattr(ct.subprocess, "run", lambda cmd, **k: subprocess.CompletedProcess(cmd, codice, uscita, ""))
    monkeypatch.setattr(ct.time, "sleep", lambda s: pytest.fail("non deve aspettare"))
    monkeypatch.setattr(sys, "stdin", io.StringIO("prompt"))
    monkeypatch.setattr(sys, "argv", ["claude_tetto.py", "--progetto", "prova", "--", "claude", "-p"])
    assert ct.main() == atteso
