"""Regressione (28/12/2026): A2, «escluso-certo» con parole cloud nell'oggetto diventa «incerto» anche con confidenza alta."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
from verifica_imbuto import verifica  # noqa: E402


def esito(conf="alta"):
    return {"confidenza": conf, "fonte_primaria": False,
            "asse_a": {"stato": "escluso-certo", "e_cloud": "n", "servizio": "licenze"},
            "asse_b": {"stato": "non-applicabile"}}


# atto che cita il CIG: la confidenza resta «alta» dopo R1-R2 (è il caso che prima saltava A2)
CITATO = [{"sha256": "x", "esito_recupero": "ok", "pertinenza": "cig-citato"}]


def test_alta_con_cloud_nell_oggetto_diventa_incerto():
    e = dict(esito(), fonte_primaria=True)
    v, _, _ = verifica(e, {"testo": "LICENZE SOFTWARE E SERVIZI CLOUD AVANZATI"}, CITATO)
    assert v["confidenza"] == "alta"
    assert v["asse_a"]["stato"] == "incerto" and "A2" in v["verifica"]["regole"]


def test_alta_senza_cloud_resta_escluso():
    e = dict(esito(), fonte_primaria=True)
    v, _, _ = verifica(e, {"testo": "FORNITURA DI CANCELLERIA"}, CITATO)
    assert v["asse_a"]["stato"] == "escluso-certo" and "A2" not in v["verifica"]["regole"]
