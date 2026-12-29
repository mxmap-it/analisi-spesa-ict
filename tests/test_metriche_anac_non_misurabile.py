"""Regressione (28/12/2026): metriche ANAC con rete giù, tolleranza di I1, cambio d'anno di I4/I8, id negli errori."""
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import cruscotto_anac  # noqa: E402
import metriche_anac as m  # noqa: E402


class Risp:
    def __init__(self, status, headers=None):
        self.status_code, self.headers = status, headers or {}


@pytest.fixture
def rete_giu(monkeypatch):
    monkeypatch.setattr(m, "head", lambda url: None)
    monkeypatch.setattr(m, "ckan", lambda *a, **k: None)


def test_rete_giu_non_misurabile(rete_giu, tmp_path, monkeypatch):
    oggi = date(2026, 12, 27)
    assert m.i1_ocds_mensile(oggi)["esito"] == m.NON_MISURABILE
    assert m.i4_mesi_duplicati(oggi)["esito"] == m.NON_MISURABILE
    assert m.i5_continuita(oggi)["esito"] == m.NON_MISURABILE
    assert m.i7_dimensioni()["esito"] == m.NON_MISURABILE
    assert m.i8_elencate_inesistenti(oggi)["esito"] == m.NON_MISURABILE
    monkeypatch.setattr(m, "ARCHIVIO", tmp_path)
    (tmp_path / "manifest.jsonl").write_text(
        json.dumps({"esito": "nuovo", "url": f"{m.DL}/cig/filesystem/2025/x.zip"}) + "\n{troncata", encoding="utf-8")
    r6 = m.i6_sparizioni()
    assert r6["esito"] == m.NON_MISURABILE and r6["prova"]["righe_manifest_scartate"] == 1


def test_i1_giorni_1_2_valutano_mese_scaduto(monkeypatch):
    chiesti = []

    def head(url):
        chiesti.append(url)
        return Risp(404)
    monkeypatch.setattr(m, "head", head)
    r = m.i1_ocds_mensile(date(2027, 1, 1))
    assert r["esito"] == "violato"
    assert r["prova"]["url"].endswith("/2026/11.json")
    assert len(r["prova"]["mesi_mancanti_ultimi_12"]) == 12  # non si svuota al cambio d'anno


def test_i8_cambio_anno_e_oggi(monkeypatch):
    visti = []
    monkeypatch.setattr(m, "ckan", lambda azione, id: visti.append(id) or {"resources": [{"name": "r", "url": "u"}]})
    monkeypatch.setattr(m, "head", lambda url: Risp(404))
    r = m.i8_elencate_inesistenti(date(2027, 1, 5))
    assert "smartcig-2025" in visti and "ocds-appalti-ordinari-2025" in visti
    assert r["esito"] == "violato"


def test_errore_conserva_id(monkeypatch, tmp_path):
    for nome in ("i1_ocds_mensile", "i3_licenza", "i4_mesi_duplicati", "i5_continuita", "i8_elencate_inesistenti"):
        monkeypatch.setattr(m, nome, lambda oggi: m.esito("Ix", True, "c", {}))
    for nome in ("i2_api_rest", "i7_dimensioni", "i9_user_agent"):
        monkeypatch.setattr(m, nome, lambda: m.esito("Ix", True, "c", {}))

    def rotta():
        raise ValueError("x")
    monkeypatch.setattr(m, "i6_sparizioni", rotta)
    monkeypatch.setattr(m, "STATO", tmp_path)
    monkeypatch.setattr(sys, "argv", ["metriche_anac.py", "--oggi", "2026-12-28"])
    m.main()
    righe = json.loads((tmp_path / "2026-12-28.json").read_text(encoding="utf-8"))["metriche"]
    assert {"id": "I6", "esito": "errore"}.items() <= righe[5].items()


def test_cruscotto_tollera_id_e_non_misurabile():
    ms = sorted([{"id": "?"}, {"id": "I10"}, {"id": "I2"}], key=cruscotto_anac.chiave_id)
    assert [x["id"] for x in ms] == ["I2", "I10", "?"]
    assert "non-misurabile" not in cruscotto_anac.MISURATI
