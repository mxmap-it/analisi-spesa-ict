---
title: "Integrazioni: che cosa possono riusare altri progetti"
date: 2026-12-07
lastmod: 2026-12-07
description: "Che cosa il progetto espone per il riuso: dati aperti per contratto e per ente, schemi JSON, tabelle curate con fonte, strumenti e formati già usati da Accesso Civico Online e transparency-monitor. Licenze e come citarli. Versione 0.1."
weight: 38
gruppo: dati
---

**Versione 0.1 del 2026-12-07** (#78). Questa pagina elenca che cosa può riusare un altro progetto, per esempio un osservatorio, una redazione, un ente o uno strumento di accesso civico. Per ogni voce dice dove si trova e in quale formato.

- **Licenze.** I dati derivati sono sotto **CC BY-SA 4.0**; il codice è libero, come dice il repository. I dati di origine mantengono la loro licenza: ANAC CC BY-SA 4.0, IndicePA CC BY 4.0.
- **Come citare.** «analisi-spesa-ict.mxmap.it», con la versione e lo sha256 del file usato.
- **Ripetibilità.** Ogni numero nasce da uno strumento in `tools/verifiche/` che si riesegue da un clone del [repository](https://github.com/mxmap-it/analisi-spesa-ict).

## 1. Dati aperti

| che cosa | dove | formato | per che cosa |
|---|---|---|---|
| **esito per contratto**: stato sui due assi (cloud, giurisdizione), livello decisivo, via, importo netto, ente, campagna | [/dati/risultato-parziale/](/dati/risultato-parziale/) | CSV gzip + dizionario + SHA256SUMS | rifare o incrociare i numeri del [risultato parziale](/rendiconti/risultato-parziale/); filtrare per ente o per fornitore |
| ambito soggettivo dell'accesso civico per ente | [/dati/ambito-soggettivo/](/dati/ambito-soggettivo/) | JSON + JSON Schema + CSV | sapere se un ente è tenuto a rispondere (art. 2-bis d.lgs. 33/2013) |
| società ICT pubbliche e loro software | [/dati/inhouse/](/rendiconti/societa-ict-pubbliche/) | CSV, JSON | riconoscere gli affidamenti alle in-house |
| monitoraggio delle sezioni «Amministrazione trasparente» | [/dati/trasparenza/](/progetto/trasparenza-accessibilita/) | JSON | raggiungibilità delle sezioni, prove dei blocchi |
| richieste e raccomandazioni alle autorità | [/dati/raccomandazioni.json](/dati/raccomandazioni.json) | JSON, CSV | stato delle richieste ad ANAC, Consip, AgID e altri |
| indice del mirror dei dataset | [/dati/mirror/](/progetto/mirror-pubblico/) | CSV, JSON | sapere quali versioni dei dataset abbiamo, con sha256 |

Indice completo: [dati aperti](/dati/).

## 2. Schemi e formati

| schema | file | usato per |
|---|---|---|
| `spesaict.classificazione/1` | [`schemi/classificazione.schema.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/schemi/classificazione.schema.json) | una classificazione di un CIG con tutti i passaggi: regole, modello, ricerche, pagine, atti ([formato](/progetto/formato-classificazione/)) |
| `spesaict.atto/1` | [`schemi/atto.schema.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/schemi/atto.schema.json) | collegamento CIG → atto archiviato, con sha256 e livello di acquisizione |
| `spesaict.accesso-civico-campagna/1`, `-richiesta/1`, `-evento/1` | [`schemi/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/schemi) | campagne e richieste di accesso civico, nel formato che importa [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/) |
| analisi documentale | [`schemi/analisi-documentale.schema.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/schemi/analisi-documentale.schema.json) | estrazione strutturata dai documenti di gara |
| registro delle risorse | [`config/risorse.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/risorse.yaml) | stesso formato di source-observatory (DataCivicLab) |

## 3. Tabelle curate, con la fonte di ogni riga

| tabella | file | contenuto |
|---|---|---|
| marchi cloud e giurisdizione | [`config/marchi_cloud.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/marchi_cloud.yaml) | produttore → giurisdizione del prodotto |
| lotti delle convenzioni cloud | [`config/lotti_cloud.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/lotti_cloud.yaml) | lotto Consip o di aggregatore → servizio e produttore |
| rivenditori e capogruppo | [`config/rivenditori_capogruppo.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/rivenditori_capogruppo.yaml) | rivenditore → capogruppo |
| società ICT pubbliche | [`config/societa_inhouse_ict.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/societa_inhouse_ict.yaml) | in-house ICT con fonte |
| perimetro ICT per CPV | [`config/perimetro_cpv.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/perimetro_cpv.yaml), [`config/perimetro_via6.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/perimetro_via6.yaml) | lista bianca dei CPV ICT (Reg. 213/2008) e regola dei non ICT |
| ambito soggettivo | [`config/ambito_soggettivo.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/ambito_soggettivo.yaml) | regole e prove per tipo di ente |

## 4. Strumenti

| strumento | che cosa fa | riuso |
|---|---|---|
| archivio content-addressed (`tools/archivia.py`) | copia append-only dei dataset con sha256 e manifest | qualunque mirror di dati pubblici |
| imbuto e tabella unica (`tools/analisi/imbuto.py`, `tools/verifiche/imbuto_spostamenti.py`) | strati S0-S6 e livelli di raffinamento per CIG | altre categorie di spesa sui dati ANAC, cambiando perimetro e regole |
| campagne di accesso civico (`tools/verifiche/campagne_accesso_civico_ict.py`) | dall'elenco dei documenti mancanti alle richieste per ente, con ambito soggettivo e calendario | il file delle richieste si importa in Accesso Civico Online |
| cruscotto della qualità ANAC (`tools/metriche_anac.py`) | metriche I1-I9 dei dati ANAC | controllo della qualità di un dataset di contratti |

Progetti già collegati:
- **[Accesso Civico Online](https://hermescenter.github.io/accessociviconline/)** riceve le campagne e l'ambito soggettivo.
- **transparency-monitor** (visibilita-pa) fornisce indicepa-expand e il censimento delle sezioni «Amministrazione trasparente».
- Strumenti di terzi che riusiamo: [strumenti](/progetto/strumenti/) e [fonti e dataset](/progetto/fonti-e-dataset/).

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-07 | 0.1 | Prima versione (#78): dati aperti, schemi, tabelle curate, strumenti, progetti collegati. |
