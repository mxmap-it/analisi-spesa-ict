"""Regressione (28/12/2026): un JSON non valido non fa più fallire la normalizzazione dell'intero file."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
from normalizza_jsonl import normalizza  # noqa: E402


def test_escape_non_valido_riparato(tmp_path):
    f = tmp_path / "g3-073.jsonl"
    f.write_text('{"cig": "A1", "m": "ok"}\n{"cig": "B2EB93DB84", "m": "L\\\'AMMINISTRAZIONE"}\n', encoding="utf-8")
    assert normalizza(f) == (2, 0)
    righe = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    assert righe[1]["m"] == "L'AMMINISTRAZIONE"


def test_oggetto_indentato_valido_resta_accanto_a_uno_rotto(tmp_path):
    f = tmp_path / "y.jsonl"
    f.write_text('{\n  "cig": "A1",\n  "m": "ok"\n}\n{"cig": "A2", rotto\n{\n  "cig": "A3"\n}\n', encoding="utf-8")
    assert normalizza(f) == (2, 1)
    assert [json.loads(l)["cig"] for l in f.read_text(encoding="utf-8").splitlines()] == ["A1", "A3"]


def test_riga_irrecuperabile_negli_scarti(tmp_path):
    f = tmp_path / "x.jsonl"
    f.write_text('{"cig": "A1", "p": "C:\\\\dir"}\n{"cig": "A2", rotto\n{"cig": "A3"}\n', encoding="utf-8")
    assert normalizza(f) == (2, 1)
    assert json.loads(f.read_text(encoding="utf-8").splitlines()[0])["p"] == "C:\\dir"
    assert "A2" in (tmp_path / "x.jsonl.scarti").read_text(encoding="utf-8")
