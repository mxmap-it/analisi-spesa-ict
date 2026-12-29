"""Regressione (28/12/2026): congela non sostituisce impronte e registro se una sorgente manca o è vuota;
ripristina scrive in una copia .part e la rinomina solo se lo sha256 coincide."""
import gzip
import hashlib
import pathlib
import sys

import pytest
import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import ingressi_lavoro as il  # noqa: E402


def _imposta(monkeypatch, tmp_path, ingressi):
    monkeypatch.setattr(il, "R", tmp_path)
    monkeypatch.setattr(il, "REG", tmp_path / "config/ingressi-lavoro.yaml")
    monkeypatch.setattr(il, "GIT", tmp_path / "dati/ingressi")
    monkeypatch.setattr(il, "INGRESSI", ingressi)


def test_congela_cartella_assente_non_scrive(tmp_path, monkeypatch):
    _imposta(monkeypatch, tmp_path, {"lavoro/cig_completo": ("impronta", "u", "r")})
    imp = tmp_path / "dati/ingressi/cig_completo.sha256"
    imp.parent.mkdir(parents=True)
    imp.write_text("abc  x.csv\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        il.congela()
    assert imp.read_text(encoding="utf-8") == "abc  x.csv\n"
    assert not il.REG.exists()


def test_congela_cartella_vuota_non_scrive(tmp_path, monkeypatch):
    _imposta(monkeypatch, tmp_path, {"lavoro/cig_completo": ("impronta", "u", "r")})
    (tmp_path / "lavoro/cig_completo").mkdir(parents=True)
    with pytest.raises(SystemExit):
        il.congela()
    assert not il.REG.exists()


def test_ripristina_git_via_part(tmp_path, monkeypatch):
    _imposta(monkeypatch, tmp_path, {})
    dati = b"a,b\n1,2\n"
    copia = tmp_path / "dati/ingressi/x.csv.gz"
    copia.parent.mkdir(parents=True)
    copia.write_bytes(gzip.compress(dati))
    reg = {"ingressi": [{"percorso": "lavoro/x.csv", "via": "git", "sha256": hashlib.sha256(dati).hexdigest(),
                         "copia": "dati/ingressi/x.csv.gz"}]}
    il.REG.parent.mkdir(parents=True)
    il.REG.write_text(yaml.safe_dump(reg), encoding="utf-8")
    # resto di un ripristino interrotto: non blocca il successivo
    (tmp_path / "lavoro").mkdir()
    (tmp_path / "lavoro/x.csv.part").write_bytes(b"a,")
    assert il.ripristina()
    assert (tmp_path / "lavoro/x.csv").read_bytes() == dati
    assert not (tmp_path / "lavoro/x.csv.part").exists()


def test_ripristina_copia_diversa_non_sostituisce(tmp_path, monkeypatch):
    _imposta(monkeypatch, tmp_path, {})
    copia = tmp_path / "dati/ingressi/x.csv.gz"
    copia.parent.mkdir(parents=True)
    copia.write_bytes(gzip.compress(b"troncato"))
    reg = {"ingressi": [{"percorso": "lavoro/x.csv", "via": "git", "sha256": "0" * 64, "copia": "dati/ingressi/x.csv.gz"}]}
    il.REG.parent.mkdir(parents=True)
    il.REG.write_text(yaml.safe_dump(reg), encoding="utf-8")
    assert not il.ripristina()
    assert not (tmp_path / "lavoro/x.csv").exists()
