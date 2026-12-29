"""L'esportazione pubblica delle annotazioni non contiene il nome di chi annota, ma un codice stabile."""
import json
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools/annotazioni/esporta.py"


def esporta(radice):
    subprocess.run([sys.executable, str(radice / "tools/annotazioni/esporta.py")], check=True, capture_output=True)
    testo = (radice / "dati/annotazioni/annotazioni.jsonl").read_text(encoding="utf-8")
    return testo, [json.loads(r) for r in testo.splitlines()]


def test_codice_stabile_al_posto_del_nome(tmp_path):
    (tmp_path / "tools/annotazioni").mkdir(parents=True)
    (tmp_path / "stato").mkdir()
    shutil.copy(SCRIPT, tmp_path / "tools/annotazioni/esporta.py")
    db = sqlite3.connect(tmp_path / "stato/annotazioni.sqlite")
    db.execute("CREATE TABLE annotazioni (id INTEGER PRIMARY KEY, cig TEXT, annotatore TEXT, documento TEXT, note TEXT, ip_hash TEXT)")
    db.executemany("INSERT INTO annotazioni (cig, annotatore, documento, note, ip_hash) VALUES (?,?,?,?,?)",
                   [("X1", "Maria R.", "no", "", "h1"), ("X1", "Zeno", "determina", "", "h2"), ("X2", "Maria R.", "no", "", "h1")])
    db.commit()
    testo, righe = esporta(tmp_path)
    assert [r["annotatore"] for r in righe] == ["A1", "A2", "A1"]
    assert "Maria" not in testo and "Zeno" not in testo and "ip_hash" not in testo
    db.execute("INSERT INTO annotazioni (cig, annotatore, documento) VALUES ('X3', 'Anna', 'no')")
    db.commit()
    assert [r["annotatore"] for r in esporta(tmp_path)[1]] == ["A1", "A2", "A1", "A4"]
