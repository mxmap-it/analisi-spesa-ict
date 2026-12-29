"""Regressione (28/12/2026): dopo la rinomina di un asset, il documento che prende il vecchio nome non cancella
la copia appena rinominata; un asset che porta il digest di un altro documento del piano non si cancella mai."""
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools/convenzioni"))
import release_documenti as rd  # noqa: E402


def _prepara(tmp_path, monkeypatch, documenti, lista):
    arch = tmp_path / "archivio"
    righe = []
    for nome, dati in documenti:
        s = hashlib.sha256(dati).hexdigest()
        p = rd.blob(arch, s)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(dati)
        righe.append({"iniziativa": "ini", "asset": nome, "sha256": s})
    out = tmp_path / "out"
    out.mkdir()
    (out / "piano.json").write_text(json.dumps({"righe": righe, "nomi": {}}), encoding="utf-8")
    chiamate = []

    def api(metodo, url, dati=None, tipo=None, tentativi=6):
        chiamate.append((metodo, url))
        if metodo == "PATCH":
            return {"name": dati["name"]}
        if metodo == "POST":
            return {"id": 99, "digest": "sha256:" + hashlib.sha256(dati).hexdigest()}
        return None

    monkeypatch.setattr(rd, "api", api)
    monkeypatch.setattr(rd, "release", lambda ini, nome: {"id": 1, "upload_url": "https://u/{?name}"})
    monkeypatch.setattr(rd, "assets", lambda rid: lista)
    monkeypatch.setattr(rd.time, "sleep", lambda s: None)
    a = type("A", (), {"out": str(out), "archivio": str(arch)})()
    return a, righe, chiamate


def test_vecchio_nome_non_cancella_lo_zip_rinominato(tmp_path, monkeypatch):
    zipdati, pdf = b"PKzip", b"%PDF capitolato"
    lista = [{"id": 7, "name": "Capitolato.pdf", "state": "uploaded",
              "digest": "sha256:" + hashlib.sha256(zipdati).hexdigest()}]
    a, righe, chiamate = _prepara(tmp_path, monkeypatch, [("Allegati.zip", zipdati), ("Capitolato.pdf", pdf)], lista)
    rd.carica(a)
    assert not [c for c in chiamate if c[0] == "DELETE"]
    assert ("PATCH", "https://api.github.com/repos/mxmap-it/convenzioni-ict-documenti/releases/assets/7") in chiamate
    assert any(c[0] == "POST" and "Capitolato.pdf" in c[1] for c in chiamate)


def test_nome_occupato_da_altro_documento_del_piano(tmp_path, monkeypatch):
    a_dati, b_dati = b"%PDF a", b"%PDF b"
    # B è caricato col nome che il piano assegna ad A, e il suo nome nel piano è già occupato: niente rinomina
    lista = [{"id": 7, "name": "A.pdf", "state": "uploaded", "digest": "sha256:" + hashlib.sha256(b_dati).hexdigest()},
             {"id": 8, "name": "B.pdf", "state": "uploaded", "digest": "sha256:" + hashlib.sha256(b"vecchio").hexdigest()}]
    a, righe, chiamate = _prepara(tmp_path, monkeypatch, [("A.pdf", a_dati), ("B.pdf", b_dati)], lista)
    rd.carica(a)
    assert not [c for c in chiamate if c[0] == "DELETE" and c[1].endswith("/7")]
