"""Regressione (28/12/2026): registro.js costruisce campione-v3 dagli esiti verificati del giro 2, non dai grezzi;
un verificato più vecchio del grezzo (data diversa) non si usa e si avvisa."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[1]
GREZZO = {"cig": "X1", "e_cloud": "s", "servizio": "saas", "giurisdizione": "IT", "confidenza": "alta",
          "fonte_primaria": True, "accordo_regole": "s", "data": "2026-11-01"}


def costruisci(tmp_path, ver):
    (tmp_path / "tools/llm").mkdir(parents=True)
    shutil.copy(RADICE / "tools/llm/registro.js", tmp_path / "tools/llm/registro.js")
    met = tmp_path / "report/metodo"
    (met / "llm/lotti").mkdir(parents=True)
    (met / "llm/giro2/esiti").mkdir(parents=True)
    (met / "campione-misura-v3-proposta.csv").write_text("cig,versione,via,provider,giurisdizione,servizio,regola\n", encoding="utf-8")
    (met / "campione-misura-v3-cieco.csv").write_text("cig\nX1\n", encoding="utf-8")
    (met / "llm/lotti/l.jsonl").write_text(json.dumps({"cig": "X1", "testo": "t", "ente": "e"}) + "\n", encoding="utf-8")
    (met / "llm/giro2/esiti/g.jsonl").write_text(json.dumps(GREZZO) + "\n", encoding="utf-8")
    (met / "llm/giro2/verificati.jsonl").write_text(json.dumps(ver) + "\n", encoding="utf-8")
    p = subprocess.run(["node", str(tmp_path / "tools/llm/registro.js")], check=True, capture_output=True, text=True)
    r = json.loads((tmp_path / "dati/classificazioni/campione-v3.jsonl").read_text(encoding="utf-8").splitlines()[0])
    return r, p.stderr


def verificato(**k):
    return dict(GREZZO, confidenza="media", fonte_primaria=False, giurisdizione="non-determinabile",
                verifica={"regole": ["R1", "R2"], "prima": {"confidenza": "alta", "fonte_primaria": True, "giurisdizione": "IT"},
                          "documenti_archiviati": 1, "documenti_cig_citato": 0, "atti": [],
                          "strumento": "tools/llm/verifica_esiti.py"}, **k)


@pytest.mark.skipif(shutil.which("node") is None, reason="node non disponibile")
def test_registro_usa_verificati(tmp_path):
    r, _ = costruisci(tmp_path, verificato())
    assert r["esito"]["confidenza"] == "media" and r["esito"]["fonte_primaria"] is False
    assert r["revisione"]["stato"] == "da-rivedere"
    assert r["esito"]["giurisdizione"] == "non-determinabile"
    ver_p = r["passaggi"][-1]
    assert ver_p["tipo"] == "verifica" and ver_p["risultato"]["regole_applicate"] == ["R1", "R2"]
    assert ver_p["parametri"]["documenti_archiviati"] == 1
    # il passaggio del modello resta quello che il modello ha detto, prima della verifica
    mod = r["passaggi"][-2]["risultato"]
    assert r["passaggi"][-2]["tipo"] == "modello"
    assert (mod["confidenza"], mod["fonte_primaria"], mod["giurisdizione"]) == ("alta", True, "IT")


@pytest.mark.skipif(shutil.which("node") is None, reason="node non disponibile")
def test_verificato_stantio_non_usato(tmp_path):
    v = verificato()
    v["data"] = "2026-10-01"  # verifica di un esito grezzo poi rifatto
    r, err = costruisci(tmp_path, v)
    assert r["esito"]["confidenza"] == "alta" and r["passaggi"][-1]["tipo"] == "modello"
    assert "verifica_esiti.py" in err
