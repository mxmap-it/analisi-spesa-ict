"""tools/sonda.py: 206 Partial Content al GET con Range è «disponibile» (rilievo del 28/12/2026)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("sonda_risorse", Path(__file__).resolve().parents[1] / "tools" / "sonda.py")
sonda_risorse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sonda_risorse)


class Risp:
    def __init__(self, status, headers):
        self.status_code, self.headers = status, headers

    def close(self):
        pass


class Sess:
    def head(self, *a, **k):
        return Risp(200, {"Content-Type": "application/zip"})  # HEAD senza Content-Length

    def get(self, *a, **k):
        return Risp(206, {"Content-Type": "application/zip", "Content-Range": "bytes 0-0/1490", "Content-Length": "1"})


def test_206_e_disponibile(monkeypatch):
    monkeypatch.setattr(sonda_risorse.time, "sleep", lambda s: None)
    r = sonda_risorse.sonda(Sess(), {"autorita": "gleif", "dataset": "golden-copy", "url": "https://x.example/f.zip"})
    assert r["metodo"] == "GET-range"
    assert r["http"] == 206
    assert r["dimensione"] == 1490
    assert r["esito"] == "disponibile"
