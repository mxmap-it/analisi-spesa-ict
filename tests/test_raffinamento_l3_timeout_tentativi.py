"""Regressione (28/12/2026): leggi_l3 tratta il tempo scaduto come il tetto (75), un errore non consuma subito i
tentativi, errori isolati fanno riprendere più tardi (75) e al tempo scaduto si termina anche il processo nipote."""
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
import raffinamento as rf  # noqa: E402


def prepara(tmp_path, monkeypatch, n=1):
    lav, rv = tmp_path / "lav", tmp_path / "rv"
    (lav / "pacchetti").mkdir(parents=True); rv.mkdir()
    (rv / "istruzioni-l3.md").write_text("istruzioni", encoding="utf-8")
    for i in range(n):
        (lav / "pacchetti" / f"d{i + 1:04d}.jsonl").write_text(json.dumps({"cig": f"C{i}"}) + "\n", encoding="utf-8")
    monkeypatch.setattr(rf, "LAV", lav); monkeypatch.setattr(rf, "RV", rv); monkeypatch.setattr(rf, "ISTR", rv / "istruzioni-l3.md")
    return lav


def test_timeout_come_tetto(tmp_path, monkeypatch):
    lav = prepara(tmp_path, monkeypatch)

    def run(*a, **k):
        raise subprocess.TimeoutExpired(a[0], k.get("timeout"))
    monkeypatch.setattr(rf, "esegui", run)
    assert rf.leggi_l3() == 75
    assert not (lav / "log" / "d0001.tentativi").exists()


def test_errori_non_consumano_tentativi(tmp_path, monkeypatch):
    lav = prepara(tmp_path, monkeypatch, n=4)
    monkeypatch.setattr(rf, "esegui", lambda *a, **k: subprocess.CompletedProcess(a[0], 1, "", "errore"))
    assert rf.leggi_l3() == 1
    assert not list((lav / "log").glob("*.tentativi"))


def test_pacchetto_che_fallisce_sempre_finisce_i_tentativi(tmp_path, monkeypatch):
    lav = prepara(tmp_path, monkeypatch)
    chiamate = []

    def run(*a, **k):
        chiamate.append(1)
        return subprocess.CompletedProcess(a[0], 1, "", "errore")
    monkeypatch.setattr(rf, "esegui", run)
    codici = [rf.leggi_l3() for _ in range(2 * rf.ERRORI_PACCHETTO_MAX + 2)]
    # finché il pacchetto ha errori si riprende più tardi (la catena non passa a esito), poi si salta
    assert codici == [75] * (2 * rf.ERRORI_PACCHETTO_MAX) + [0, 0]
    assert (lav / "log" / "d0001.tentativi").read_text() == "2"
    assert len(chiamate) == 2 * rf.ERRORI_PACCHETTO_MAX


def test_esegui_termina_il_gruppo():
    t = time.monotonic()
    with pytest.raises(subprocess.TimeoutExpired):
        rf.esegui(["sh", "-c", "sleep 30 & sleep 30"], timeout=0.5)
    assert time.monotonic() - t < 10  # il nipote che tiene aperte le pipe è terminato con il gruppo
