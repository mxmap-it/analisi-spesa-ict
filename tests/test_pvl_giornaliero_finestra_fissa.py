"""Regressione (28/12/2026) di tools/pvl_giornaliero.sh: la ripresa usa una finestra fissa di 30 giorni (un giorno in
«discrepanza» seguito da un giorno «ok» si riscarica) e il log elenca i giorni ancora non ok."""
import datetime
import os
import shutil
import subprocess
from pathlib import Path

import pytest

R = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not all(shutil.which(x) for x in ("bash", "flock", "comm", "date")),
                                reason="servono bash, flock, comm e date (GNU)")


def test_discrepanza_seguita_da_ok_si_riscarica(tmp_path):
    (tmp_path / "lavoro/pvl").mkdir(parents=True)
    oggi = datetime.date.today()
    g10, g11 = (oggi - datetime.timedelta(days=5)).isoformat(), (oggi - datetime.timedelta(days=4)).isoformat()
    (tmp_path / "lavoro/pvl/stato.jsonl").write_text(
        f'{{"giorno": "{g10}", "esito": "discrepanza", "totale": 9000, "unici": 8990}}\n'
        f'{{"giorno": "{g11}", "esito": "ok"}}\n', encoding="utf-8")
    py = tmp_path / ".venv/bin/python"
    py.parent.mkdir(parents=True)
    py.write_text('#!/bin/bash\necho "$@" >> "$PVL_RADICE/argomenti.txt"\n', encoding="utf-8")
    py.chmod(0o755)
    subprocess.run(["bash", str(R / "tools/pvl_giornaliero.sh")], env={**os.environ, "PVL_RADICE": str(tmp_path)},
                   check=True, timeout=60)
    arg = (tmp_path / "argomenti.txt").read_text(encoding="utf-8").splitlines()
    scarica = [a for a in arg if a.split()[1] == "scarica"][0].split()
    da = scarica[scarica.index("--da") + 1]
    assert da == (oggi - datetime.timedelta(days=30)).isoformat()
    assert da <= g10
    log = (tmp_path / "log/pvl-giornaliero.log").read_text(encoding="utf-8")
    assert f"giorni ancora non ok (discrepanza o errore): {g10}" in log


def test_senza_stato_scarica_comunque(tmp_path):
    py = tmp_path / ".venv/bin/python"
    py.parent.mkdir(parents=True)
    py.write_text('#!/bin/bash\necho "$@" >> "$PVL_RADICE/argomenti.txt"\n', encoding="utf-8")
    py.chmod(0o755)
    subprocess.run(["bash", str(R / "tools/pvl_giornaliero.sh")], env={**os.environ, "PVL_RADICE": str(tmp_path)},
                   check=True, timeout=60)
    assert any(" scarica " in f" {a} " for a in (tmp_path / "argomenti.txt").read_text(encoding="utf-8").splitlines())
