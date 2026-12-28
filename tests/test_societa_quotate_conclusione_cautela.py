"""Regressione (28/12/2026): la frase «risultano tutti rimborsati o scaduti» verso gli enti richiede in_circolazione
esplicitamente falso per ogni titolo ante-termine e porta la cautela per i titoli di livello [R]; il generatore segnala
i titoli scaduti ancora segnati in circolazione (tools/pagina_societa_quotate.py)."""
import importlib.util
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("pagina_societa_quotate", R / "tools/pagina_societa_quotate.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

E = {"esito": "includere", "tipo": "societa-controllo-pubblico", "denominazione": "Società di prova"}


def titolo(**k):
    return {"isin": "XS0000000001", "entro_termine": True, "regolamentato": True, "livello": "V", **k}


def test_titolo_in_circolazione_o_ignoto_nessuna_frase(capsys):
    assert M.conclusione(E, [titolo(in_circolazione=True)], "2015-12-31") is None
    assert M.conclusione(E, [titolo(in_circolazione=None)], "2015-12-31") is None
    assert "ERRORE" in capsys.readouterr().err


def test_rimborso_verificato_senza_cautela():
    f = M.conclusione(E, [titolo(in_circolazione=False)], "2015-12-31")
    assert "risultano tutti rimborsati o scaduti:" in f
    assert "dedotto" not in f


def test_livello_r_porta_la_cautela():
    f = M.conclusione(E, [titolo(isin="XS1608363690", in_circolazione=False, livello="R")], "2015-12-31")
    assert "XS1608363690 il rimborso è dedotto dalla data di scadenza, da verificare" in f


def test_elenco_escluse_dai_record():
    aperto = {"isin": "IT1", "entro_termine": True, "regolamentato": True, "in_circolazione": True}
    chiuso = {**aperto, "in_circolazione": False}
    soc = [{"denominazione": "A", "esito": "escludere", "titoli": [aperto]},
           {"denominazione": "B", "esito": "escludere", "titoli": [chiuso]},
           {"denominazione": "C", "esito": "includere", "titoli": [aperto]},
           {"denominazione": "D", "esito": "escludere", "titoli": [aperto]}]
    assert M.elenco_it(M.escluse_con_titoli(soc)) == "A e D"


def test_scaduto_ancora_in_circolazione():
    rr = [{"denominazione": "Alperia", "titoli": [
        {"isin": "XS1540956593", "scadenza": "2026-12-23", "in_circolazione": True},
        {"isin": "XS1703060746", "scadenza": "2027-10-18", "in_circolazione": True},
        {"isin": "XS0000000002", "scadenza": "2026", "in_circolazione": True}]}]
    assert M.scaduti_in_circolazione(rr, "2026-12-27") == [("Alperia", "XS1540956593", "2026-12-23")]
