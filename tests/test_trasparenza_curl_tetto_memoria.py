"""tentativo_curl legge al massimo 3 MB come i tentativi requests (rilievo del 28/12/2026)."""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import diagnosi  # noqa: E402

FINTO = """#!{py}
import sys
if "--version" in sys.argv:
    print("curl 9.9.9 (finto)")
    sys.exit(0)
out = sys.stdout.buffer
out.write({prima!r})
out.write(b"HTTP/1.1 200 OK\\r\\nContent-Type: text/html\\r\\n\\r\\n")
try:
    for _ in range({blocchi}):
        out.write(b"x" * 65536)
    out.write(b"\\n@@CURL@@200 https://ente.example/at")
    out.flush()
except BrokenPipeError:
    pass
"""


def _curl(tmp_path, monkeypatch, blocchi, prima=b""):
    f = tmp_path / "curl"
    f.write_text(FINTO.format(py=sys.executable, blocchi=blocchi, prima=prima))
    f.chmod(0o755)
    monkeypatch.setattr(shutil, "which", lambda n: str(f))
    return diagnosi.tentativo_curl("https://ente.example/at", [])


def test_corpo_enorme_si_ferma_al_tetto(tmp_path, monkeypatch):
    d = _curl(tmp_path, monkeypatch, 200)  # ~13 MB
    assert d["troncato"] is True
    assert d["status"] == 200
    assert d["byte"] <= diagnosi.CURL_MAX_BYTE
    assert d["errore"] == ""


def test_troncato_url_finale_dai_location(tmp_path, monkeypatch):
    redir = b"HTTP/1.1 301 Moved\r\nLocation: /trasparenza/\r\n\r\n"
    d = _curl(tmp_path, monkeypatch, 200, prima=redir)
    assert d["troncato"] is True
    assert d["status"] == 200
    assert d["url_finale"] == "https://ente.example/trasparenza/"


def test_corpo_piccolo_invariato(tmp_path, monkeypatch):
    d = _curl(tmp_path, monkeypatch, 1)
    assert d["troncato"] is False
    assert d["status"] == 200
    assert d["url_finale"] == "https://ente.example/at"
    assert 65536 <= d["byte"] <= 65537  # più l'a capo che precede il marcatore di -w
