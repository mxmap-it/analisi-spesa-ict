"""Regressione (28/12/2026): nella Mappa dell'imbuto gli esiti DIVERSO, MANCANTE, «pubblicato assente» e sconosciuti
non devono contare fra gli «stessi numeri» (tools/pagina_mappa_imbuto.py, classe_confronto)."""
import collections
import importlib.util
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("pagina_mappa_imbuto", R / "tools/pagina_mappa_imbuto.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def test_esiti_uguali_restano_riprodotti():
    assert M.classe_confronto("uguale (sha256)") == "uguale byte per byte"
    assert M.classe_confronto("uguale nel contenuto, ordine delle righe diverso (sha256 canonico uguale)").startswith("stesso contenuto")
    assert M.classe_confronto("uguale nei numeri: 3 campi diversi solo per virgola-mobile 3").startswith("stessi numeri")
    assert M.classe_confronto("uguale dopo aver riportato i percorsi della prova ai nomi pubblicati").startswith("stessi numeri")


def test_diverso_mancante_assente_non_si_riproducono():
    esiti = ["uguale (sha256)", "DIVERSO: 120 righe solo nel pubblicato, 0 solo nel rifatto",
             "MANCANTE (il passo non ha prodotto il file)", "pubblicato assente", "esito mai visto",
             "uguale nel contenuto, ordine delle righe diverso (sha256 canonico DIVERSO)"]
    cc = collections.Counter(M.classe_confronto(x) for x in esiti)
    assert cc[M.NON_RIPRODOTTO] == 5
    assert cc["uguale byte per byte"] == 1
