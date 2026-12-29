"""Regressione (28/12/2026): atti.py non ripiega su una vecchia copia dopo un redirect rifiutato; un URL di file
che risponde HTML è «bloccato»; archivia.ultima_riuscita tollera una riga di manifest a metà."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/llm"))
import atti  # noqa: E402  (mette tools/ nel path)
import archivia  # noqa: E402


def test_redirect_rifiutato_senza_ripiego(tmp_path, monkeypatch):
    monkeypatch.setattr(atti, "url_non_pubblico", lambda u: None)
    monkeypatch.setattr(atti, "REGISTRO", tmp_path / "atti.jsonl")
    monkeypatch.setattr(archivia, "archivia", lambda s, u, accetta_html=False: {
        "url": u, "esito": "errore", "errore": "UrlNonPubblico: redirect rifiutato: indirizzo non pubblico"})
    monkeypatch.setattr(archivia, "scrivi_manifest", lambda rec: None)
    monkeypatch.setattr(archivia, "ultima_riuscita", lambda u: {"sha256": "vecchio"})
    monkeypatch.setattr(sys, "argv", ["atti.py", "B000000000", "https://example.org/a"])
    assert atti.main() == 0
    r = json.loads((tmp_path / "atti.jsonl").read_text(encoding="utf-8"))
    assert r["sha256"] == "" and r["esito_recupero"] == "non-trovato" and "redirect rifiutato" in r["nota"]


def test_url_di_file_con_html_bloccato(tmp_path):
    blob = tmp_path / "b"
    blob.write_bytes(b"<html><body>pagina</body></html>")
    esito, nota = atti.esito_contenuto("https://e.it/determina.pdf", blob.read_bytes(), "pagina " + "x" * 200,
                                       False, "text/html", blob)
    assert esito == "bloccato" and "al posto del file" in nota


def test_ultima_riuscita_riga_a_meta(tmp_path, monkeypatch):
    man = tmp_path / "manifest.jsonl"
    man.write_text(json.dumps({"url": "u", "esito": "nuovo", "sha256": "s1"}) + '\n{"url": "u", "esi', encoding="utf-8")
    monkeypatch.setattr(archivia, "MANIFEST", man)
    assert archivia.ultima_riuscita("u")["sha256"] == "s1"
