"""Regressione (28/12/2026): una metrica in eccezione (id «?») non blocca il cruscotto ANAC, e l'esito
mostrato come «ultima misura» è quello dell'ultimo giorno, non l'ultimo disponibile per la metrica."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import cruscotto_anac  # noqa: E402


def _giorno(base, g, metriche):
    (base / "stato/metriche").mkdir(parents=True, exist_ok=True)
    (base / f"stato/metriche/{g}.json").write_text(json.dumps({"metriche": metriche}), encoding="utf-8")


def test_id_interrogativo_e_metrica_assente(tmp_path, monkeypatch):
    (tmp_path / "report/anac").mkdir(parents=True)
    (tmp_path / "sito/content/enti").mkdir(parents=True)   # nel repository la cartella della pagina c'è già
    (tmp_path / "report/anac/problemi.yaml").write_text(
        "- {id: P1, titolo: T, gravita: alta, stato: aperto, pronto_per_anac: false, metrica: I3}\n", encoding="utf-8")
    _giorno(tmp_path, "2027-01-04", [{"id": "I1", "controllo": "c1", "esito": "rispettato"},
                                     {"id": "I3", "controllo": "c3", "esito": "violato"}])
    _giorno(tmp_path, "2027-01-05", [{"id": "I1", "controllo": "c1", "esito": "rispettato"},
                                     {"id": "?", "esito": "errore"}])
    monkeypatch.setattr(cruscotto_anac, "R", tmp_path)
    cruscotto_anac.main()
    out = json.loads((tmp_path / "sito/static/dati/anac-cruscotto.json").read_text(encoding="utf-8"))
    assert [m["id"] for m in out["metriche"]] == ["I1", "I3"]
    i3 = out["metriche"][1]
    assert i3["ultimo"] == "non misurata" and i3["ultimo_giorno_misurata"] == "2027-01-04"
    pagina = (tmp_path / "sito/content/enti/anac-cruscotto.md").read_text(encoding="utf-8")
    assert "Ultima misura: 2027-01-05: 0 metriche violate su 2" in pagina
    assert "ultimo esito il 2027-01-04: violato" in pagina
