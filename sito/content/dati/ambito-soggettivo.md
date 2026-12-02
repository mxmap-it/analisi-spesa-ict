---
title: "Dati aperti: ambito soggettivo dell'accesso civico"
date: 2026-12-02
description: "Cartella dei dati aperti sull'ambito soggettivo dell'accesso civico (art. 2-bis d.lgs. 33/2013): schede per ente in JSON e CSV, titoli quotati, JSON Schema. Versione 0.4 del 2026-12-02, licenza CC BY-SA 4.0."
weight: 10
---

**Versione 0.4 del 2026-12-02** (regole `config/ambito_soggettivo.yaml`, sha256 `fbce36020ad2…`). Licenza **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.it)**. Generati da `tools/pagina_societa_quotate.py` 0.2; formato `spesaict.ambito-soggettivo-dati/1`. Accesso Civico Online li importa con `aco ambito aggiorna`.

Per ogni ente che le campagne di accesso civico dovevano scartare o di cui era dubbia la natura, i file dicono se l'accesso civico si applica (art. 2-bis d.lgs. 33/2013), perché, con quale livello di verifica (**[V]** verificato da noi sulla fonte primaria, **[R]** riferito) e con quali prove. Analisi e metodo: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/) e [ambito soggettivo dell'accesso civico](/progetto/ambito-soggettivo-accesso-civico/).

## File

| file | contenuto | dimensione | sha256 |
|---|---|---|---|
| [ambito.json](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.json) | tutte le schede per ente: tipo, categoria dell'art. 2-bis, esito, livello, motivazione, catena di controllo, titoli, prove con sha256, URL dell'analisi da citare, frase per il blocco «Ambito di applicazione» | 116.078 byte | `4f0ded0005d4e08a…` |
| [ambito.schema.json](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.schema.json) | JSON Schema (draft 2020-12) di ambito.json | 4.594 byte | `01d6d328edf6fc79…` |
| [ambito.csv](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.csv) | una riga per ente (le colonne principali di ambito.json) | 13.969 byte | `61f4590d17d4fcdd…` |
| [titoli.csv](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/titoli.csv) | una riga per titolo (ISIN, emissione, mercato, rimborso, in circolazione, entro il termine, fonte) | 13.533 byte | `06180752f229596d…` |

Gli sha256 si riferiscono ai file di questa versione; quelli completi stanno nel registro git del progetto.

## Contenuto

44 enti con scheda: dentro: l'accesso civico si applica 26, fuori: «società quotata» o partecipata da quotata 14, solo attività di pubblico interesse (c. 3): fuori dalle campagne 4. Tutti gli enti esaminati, comprese le regole per nome (es. consorzi di bonifica), sono nella tabella [`dati/ambito-soggettivo/enti.csv`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/dati/ambito-soggettivo/enti.csv) del repository.

Altre cartelle di dati: [indice dei dati aperti](/dati/).
