"""Ricercabilità: la ripetizione della query o una frase di zero risultati non è «trovato» (rilievo del 28/12/2026)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "trasparenza"))

import diagnosi  # noqa: E402

CIG = "B9CBB18180"


def test_zero_risultati_con_eco_non_e_trovato():
    html = (f'<html><head><title>Ricerca {CIG}</title><script>var q="{CIG}";</script></head><body>'
            f'<input name="q" value="{CIG}"><h1>Nessun risultato per "{CIG}"</h1></body></html>')
    assert diagnosi.termine_trovato(html, CIG) is False
    assert diagnosi.termine_trovato("<body><p>La ricerca non ha prodotto risultati</p></body>", CIG) is False
    assert diagnosi.termine_trovato(f"<body><p>0 risultati</p><span>{CIG}</span></body>", CIG) is False


def test_solo_eco_della_query_non_e_trovato():
    html = f'<html><body><h2>Risultati della ricerca per «{CIG}»</h2><ul></ul></body></html>'
    assert diagnosi.termine_trovato(html, CIG) is False
    html2 = f'<html><body><p>Hai cercato: {CIG}</p></body></html>'
    assert diagnosi.termine_trovato(html2, CIG) is False


def test_atto_con_il_cig_e_trovato():
    html = (f'<html><body><h2>Risultati per «{CIG}»</h2><ul><li><a href="/atto/1">Determina n. 12 — '
            f'affidamento servizi cloud, CIG {CIG}</a></li></ul></body></html>')
    assert diagnosi.termine_trovato(html, CIG) is True
    ban = '<html><body><h2>Risultati per «determina»</h2><a href="/a">Determina n. 4 del 2025</a></body></html>'
    assert diagnosi.termine_trovato(ban, "determina") is True


def test_intestazione_senza_eco_seguita_dal_risultato():
    html = '<html><body><h2>Risultati della ricerca</h2><ul><li><a href="/a">Determina n. 4 del 2025</a></li></ul></body></html>'
    assert diagnosi.termine_trovato(html, "determina") is True


def test_ricerca_di_mercato_prima_del_cig_e_trovato():
    for frase in (f"Determina a contrarre a seguito di ricerca di mercato, CIG {CIG}",
                  f"Esito della ricerca di mercato (CIG: {CIG})",
                  f"Risultati della procedura, CIG {CIG}"):
        assert diagnosi.termine_trovato(f'<html><body><ul><li><a href="/a">{frase}</a></li></ul></body></html>', CIG) is True


def test_apostrofo_non_e_virgoletta_di_eco():
    html = f"<html><body><ul><li><a href='/a'>Esito della ricerca sull'{CIG}</a></li></ul></body></html>"
    assert diagnosi.termine_trovato(html, CIG) is True


def test_eco_con_tag_in_linea_non_e_trovato():
    html = f'<html><body><p>Nessun risultato per <strong>{CIG}</strong></p></body></html>'
    assert diagnosi.termine_trovato(html, CIG) is False


def test_blocco_laterale_vuoto_non_annulla_il_risultato():
    lato = "<aside><h3>Eventi</h3><p>Nessun contenuto</p><p>Nessun elemento</p><p>Non sono stati trovati avvisi</p></aside>"
    atto = f'<main><ul><li><a href="/atto/1">Determina n. 7, CIG {CIG}</a></li></ul></main>'
    assert diagnosi.termine_trovato(f"<html><body>{lato}{atto}</body></html>", CIG) is True
    lontano = "<aside><p>Bandi: nessun risultato</p>" + "<p>voce di menu</p>" * 20 + "</aside>"
    assert diagnosi.termine_trovato(f"<html><body>{lontano}{atto}</body></html>", CIG) is True
