"""Regressione (28/12/2026): registro.js costruisce campione-v3 dagli esiti verificati del giro 2, non dai grezzi."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(shutil.which("node") is None, reason="node non disponibile")
def test_registro_usa_verificati(tmp_path):
    (tmp_path / "tools/llm").mkdir(parents=True)
    shutil.copy(RADICE / "tools/llm/registro.js", tmp_path / "tools/llm/registro.js")
    met = tmp_path / "report/metodo"
    (met / "llm/lotti").mkdir(parents=True)
    (met / "llm/giro2/esiti").mkdir(parents=True)
    (met / "campione-misura-v3-proposta.csv").write_text("cig,versione,via,provider,giurisdizione,servizio,regola\n", encoding="utf-8")
    (met / "campione-misura-v3-cieco.csv").write_text("cig\nX1\n", encoding="utf-8")
    (met / "llm/lotti/l.jsonl").write_text(json.dumps({"cig": "X1", "testo": "t", "ente": "e"}) + "\n", encoding="utf-8")
    grezzo = {"cig": "X1", "e_cloud": "s", "servizio": "saas", "giurisdizione": "IT", "confidenza": "alta",
              "fonte_primaria": True, "accordo_regole": "s", "data": "2026-11-01"}
    (met / "llm/giro2/esiti/g.jsonl").write_text(json.dumps(grezzo) + "\n", encoding="utf-8")
    ver = dict(grezzo, confidenza="media", fonte_primaria=False,
               verifica={"regole": ["R1", "R2"], "prima": {"confidenza": "alta"}, "strumento": "tools/llm/verifica_esiti.py"})
    (met / "llm/giro2/verificati.jsonl").write_text(json.dumps(ver) + "\n", encoding="utf-8")
    subprocess.run(["node", str(tmp_path / "tools/llm/registro.js")], check=True, capture_output=True)
    r = json.loads((tmp_path / "dati/classificazioni/campione-v3.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert r["esito"]["confidenza"] == "media" and r["esito"]["fonte_primaria"] is False
    assert r["revisione"]["stato"] == "da-rivedere"
    assert r["passaggi"][-1]["tipo"] == "verifica" and r["passaggi"][-1]["risultato"]["regole_applicate"] == ["R1", "R2"]
