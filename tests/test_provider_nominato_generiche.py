"""Regressione (28/12/2026): R2, il provider non è «nominato nell'oggetto» per una sola parola generica."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
from verifica_imbuto import provider_nominato, verifica  # noqa: E402

OGGETTO = "SERVIZIO URBI SMART (CONSERVAZIONE DIGITALE A NORMA)"


def test_parola_generica_non_basta():
    assert not provider_nominato("PA Digitale S.p.A.", OGGETTO)
    assert not provider_nominato("Clever Cloud", "servizi cloud per l'ente")


def test_parola_distintiva_o_nome_intero():
    assert provider_nominato("TIM (Cloud Flex)", "Servizi TIM per l'ente")
    assert provider_nominato("Clever Cloud", "piattaforma Clever Cloud")
    assert provider_nominato("Amazon Web Services", "licenze Amazon")


def test_verifica_abbassa_alta():
    e = {"confidenza": "alta", "fonte_primaria": False,
         "asse_a": {"stato": "incluso-certo", "e_cloud": "s", "servizio": "saas"},
         "asse_b": {"stato": "incluso-certo", "provider_prodotto": "PA Digitale S.p.A.", "giurisdizione": "IT"}}
    atti = [{"sha256": "x", "esito_recupero": "ok", "pertinenza": "contesto"}]
    v, _, _ = verifica(e, {"testo": OGGETTO}, atti)
    assert v["confidenza"] == "media" and "R2" in v["verifica"]["regole"]
    assert v["asse_b"]["stato"] == "incerto"
