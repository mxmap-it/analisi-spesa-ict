"""Regressione (28/12/2026): fondazioni, consorzi, università, istituti e società non diventano «[persona fisica]»
nei CIG che hanno anche un aggiudicatario persona fisica."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools/cruscotto"))
import indice_contratti as ic  # noqa: E402


@pytest.mark.parametrize("nome", ["FONDAZIONE BRUNO KESSLER", "CONSORZIO STABILE ALFA", "UNIVERSITA' DEGLI STUDI DI PISA",
                                  "ISTITUTO ALFA", "SOCIETA' COOPERATIVA BETA", "COOPERATIVA GAMMA", "ASSOCIAZIONE DELTA",
                                  "ALFA S.R.L.", "BETA SPA"])
def test_enti_riconosciuti(nome):
    assert ic.RX_SOCIETA.search(nome)


def test_oscura_solo_la_persona():
    agg, _ = ic.oscura("MARIO ROSSI ; FONDAZIONE BRUNO KESSLER", "", {"MARIO ROSSI"})
    assert agg == f"{ic.PF} ; FONDAZIONE BRUNO KESSLER"


def test_cognome_simile_a_una_forma_societaria_resta_oscurabile():
    assert not ic.RX_SOCIETA.search("COOPER MARIO")
    assert ic.RX_SOCIETA.search("COOP ALLEANZA")
