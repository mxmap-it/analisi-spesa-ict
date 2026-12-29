"""tools/sync_server.sh: lucchetto, cartelle assenti, errori registrati (rilievo del 28/12/2026)."""
import fcntl
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "sync_server.sh"
pytestmark = pytest.mark.skipif(not (shutil.which("git") and shutil.which("flock")), reason="servono git e flock")


def _git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout


def _clone(tmp_path):
    remoto = tmp_path / "remoto.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remoto))
    lav = tmp_path / "lav"
    _git(tmp_path, "clone", "-q", str(remoto), str(lav))
    for k, v in (("user.name", "t"), ("user.email", "t@example.invalid"), ("commit.gpgsign", "false")):
        _git(lav, "config", k, v)
    (lav / "tools").mkdir()
    shutil.copy(SCRIPT, lav / "tools" / "sync_server.sh")
    (lav / ".gitignore").write_text("lavoro/\nstato/\n")
    _git(lav, "add", "-A")
    _git(lav, "commit", "-qm", "base")
    _git(lav, "push", "-q", "-u", "origin", "HEAD:main")
    return lav


def _sync(lav):
    return subprocess.run(["bash", "tools/sync_server.sh"], cwd=lav, capture_output=True, text=True)


def test_cartelle_assenti_non_bloccano_le_altre(tmp_path):
    lav = _clone(tmp_path)
    (lav / "esiti").mkdir()
    (lav / "esiti" / "nuovo.json").write_text("{}")
    _sync(lav)  # report/metodo/llm/* e dati non esistono
    assert "esiti/nuovo.json" in _git(lav, "ls-files")
    assert not (lav / "stato" / "sync-ERRORE.txt").exists()


def test_lucchetto_occupato_esce_senza_fare_nulla(tmp_path, monkeypatch):
    lav = _clone(tmp_path)
    (lav / "lavoro").mkdir()
    (lav / "esiti").mkdir()
    (lav / "esiti" / "nuovo.json").write_text("{}")
    with open(lav / "lavoro" / ".lock-git", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        monkeypatch.setenv("SYNC_ATTESA", "0")
        r = _sync(lav)
    assert r.returncode == 0
    assert "esiti/nuovo.json" not in _git(lav, "ls-files")


def test_push_fallito_registrato(tmp_path):
    lav = _clone(tmp_path)
    _git(lav, "remote", "set-url", "origin", str(tmp_path / "inesistente.git"))
    _sync(lav)
    assert "pull/push falliti" in (lav / "stato" / "sync-ERRORE.txt").read_text()
