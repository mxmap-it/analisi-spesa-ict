"""Regressione (28/12/2026) di tools/raccomandazioni_pagina.py: sigle con confini di parola (ICE in «IndicePA», API in
«capienza»), data della voce indipendente dal giorno di esecuzione, prove in lavoro/ senza link GitHub."""
import importlib.util
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("raccomandazioni_pagina", R / "tools/raccomandazioni_pagina.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def test_indicepa_non_e_ente():
    assert "Enti e stazioni appaltanti" not in M.destinatari({"destinatario": "AgID (IndicePA)"})
    assert "Enti e stazioni appaltanti" not in M.destinatari(
        {"destinatario": "InfoCamere e Unioncamere, AgID (IndicePA), MIMIT"})
    assert "Enti e stazioni appaltanti" in M.destinatari({"destinatario": "ICE e ASL"})


def test_api_solo_come_parola():
    v = {"titolo": "Capienza e recapito dei capitoli", "richiesta": "x", "perche_serve": "y"}
    assert "Dati aperti e accesso ai dataset" not in M.temi(v)
    assert "Dati aperti e accesso ai dataset" in M.temi({"titolo": "API PVL", "richiesta": "", "perche_serve": ""})


def test_data_non_dipende_dalle_scadenze_citate():
    v = {"id": "R9999", "stato": "verificato il 19/11/2026",
         "evidenza": "scadenze 10/11 e 1/12/2026; altra scadenza 1/12/2099"}
    assert M.data(v) == "2026-11-19"
    assert M.data({"id": "R9999", "stato": "verificato", "prova": "esiti/2026-11-18/x.json"}) == "2026-11-18"


def test_lavoro_senza_link():
    s = M.link_file("lavoro/imbuto/ict.csv")
    assert "github.com" not in s and "non pubblicata" in s
    assert M.link_file("tools/raccomandazioni_pagina.py").startswith("[tools/raccomandazioni_pagina.py](")
    assert not M.pubblicato("lavoro/imbuto/ict.csv")
