"""tools/stato_ticket.sh: la scheda si cerca per numero E repository; più schede = nessuna modifica (28/12/2026)."""
import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "stato_ticket.sh"

GH = """#!{py}
import os, sys
a = sys.argv[1:]
with open(os.environ["GH_LOG"], "a") as f:
    f.write(repr(a) + "\\n")
if a[:2] == ["project", "view"]:
    print("PID")
elif a[:2] == ["project", "item-list"]:
    print(os.environ.get("GH_ITEMS", "").replace("|", "\\n"))
elif a[:2] == ["project", "item-add"]:
    print("NUOVO")
"""


def _esegui(tmp_path, items):
    gh = tmp_path / "gh"
    gh.write_text(GH.format(py=sys.executable))
    gh.chmod(0o755)
    log = tmp_path / "log"
    env = os.environ | {"PATH": f"{tmp_path}:{os.environ['PATH']}", "GH_LOG": str(log), "GH_ITEMS": items}
    r = subprocess.run(["bash", str(SCRIPT), "4", "Done"], capture_output=True, text=True, env=env)
    return r, log.read_text()


def test_filtro_per_repository(tmp_path):
    r, log = _esegui(tmp_path, "ITEM1")
    assert r.returncode == 0
    riga = next(x for x in log.splitlines() if "item-list" in x)
    assert '.content.repository=="mxmap-it/analisi-spesa-ict"' in riga
    assert "item-edit" in log


def test_piu_schede_nessuna_modifica(tmp_path):
    r, log = _esegui(tmp_path, "ITEM1|ITEM2")
    assert r.returncode != 0
    assert "item-edit" not in log
