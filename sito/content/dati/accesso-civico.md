---
title: "Dati aperti: accesso civico (non ancora pubblicati)"
date: 2026-12-02
description: "Cartella prevista per l'open data «accesso civico» (uffici, recapiti, moduli, RPCT e registri degli accessi per ente). Non ancora pubblicato: qui lo stato, la specifica e i file di lavoro già disponibili nel repository."
weight: 20
---

**Stato al 2/12/2026: l'open data «accesso civico» non è ancora pubblicato.** In questa cartella c'è solo un file di lavoro delle campagne, che non fa parte dell'open data: [`programmazione-mensile-enti.csv`](/dati/accesso-civico/programmazione-mensile-enti.csv), una riga per ente con richieste, documenti, mesi, data della prima e dell'ultima richiesta della [programmazione mensile](/progetto/campagne-accesso-civico-ict/#programmazione-prima-richiesta-singola-poi-una-al-mese) (rigenerato da `tools/verifiche/programmazione_mensile_aco.py`; stima, nessuna richiesta inviata). L'indirizzo `https://analisi-spesa-ict.mxmap.it/dati/accesso-civico/` è quello stabile previsto dalla [specifica dell'open data «accesso civico»](/progetto/opendata-accesso-civico/) (versione 0.1, #87): per ogni ente, a chi e come presentare una richiesta di accesso civico (ufficio, recapiti, moduli, RPCT, potere sostitutivo, registro degli accessi). Quando i file usciranno, questa pagina li elencherà con versione, data, dimensione e sha256. Licenza prevista: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.it), come gli altri dati del progetto.

Già disponibili, nel repository e non in questa cartella:

| file | contenuto |
|---|---|
| [`dati/accesso-civico/pec-enti.csv`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/dati/accesso-civico/pec-enti.csv) | PEC trovate per gli enti che ne sono privi in IndicePA, con URL, data, sha256 della pagina, livello e attendibilità (usata dalle [campagne ICT](/progetto/campagne-accesso-civico-ict/)) |
| [`/dati/ambito-soggettivo/`](/dati/ambito-soggettivo/) | ambito soggettivo dell'accesso civico per ente |

Altre cartelle: [indice dei dati aperti](/dati/).
