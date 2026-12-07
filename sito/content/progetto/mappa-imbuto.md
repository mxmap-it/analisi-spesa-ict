---
title: "Mappa dell'imbuto: dati, relazioni, limiti e mancanze"
date: 2026-11-19
lastmod: 2026-12-07
description: "Il punto di riferimento sempre aggiornato: quali dataset usa l'imbuto e come si collegano, il disegno dei livelli con i numeri, i limiti di ogni fonte, le mancanze con gravità e piano per risolverle, cosa è ripetibile."
weight: 10
gruppo: inizio
---

<!-- PAGINA GENERATA da tools/pagina_mappa_imbuto.py da config/mappa-imbuto.yaml e dagli esiti: non modificarla a mano. -->

**Versione 0.19, aggiornata il 2026-12-07.** Questa pagina è il **punto di riferimento** del progetto: si rigenera a ogni avanzamento. Testi, dataset, relazioni e mancanze stanno in [`config/mappa-imbuto.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/mappa-imbuto.yaml); i numeri si leggono dagli esiti più recenti, con il file indicato sotto ogni figura. I dettagli stanno nel rendiconto [«Imbuto: dove siamo»](/rendiconti/imbuto-dove-siamo/) e nella pagina di metodo [Raffinamento dell'imbuto a livelli](/progetto/raffinamento-imbuto/).

**Obiettivo:** misurare quanto spende la PA italiana in servizi cloud e infrastrutture informatiche, per giurisdizione del prodotto (Italia, UE, extra-UE), con un processo che si rifà ogni anno. **Unità:** il contratto (CIG). **Due domande per ogni contratto:** è cloud? di quale giurisdizione?

## 1. Il disegno dell'imbuto

![Il disegno dell'imbuto con i numeri dal 2024](/img/mappa-imbuto/imbuto.svg)

<small>Numeri dal 2024. Fonti: `esiti/2026-11-18/imbuto/strati.json`, `esiti/2026-11-19/imbuto/bdncp/riepilogo.json`, `esiti/2026-11-18/imbuto/raffinamento-l3.json`, esiti L4 in `report/metodo/llm/raffinamento-l4/esiti/`. Gli importi sono **dichiarati** (valore dei contratti): il totale al netto dei massimali di accordo quadro è nel rendiconto, § 2.7.</small>

Come funziona:
- **L1, gli strati.** Ogni contratto passa per gli strati in ordine:
  - S0 padri di accordo quadro, contati negli attuativi;
  - S1 non ICT, escluso con certezza;
  - S2 sotto 500 €;
  - S3 convenzione o lotto noto;
  - S4 marchio nel testo;
  - S5 ICT non cloud;
  - S6 incerto.
- **Il principio:** prima si esclude ciò che è certamente fuori, poi si include ciò che è certamente dentro, e lo sforzo costoso va solo sull'incerto.
- **I livelli di raffinamento** stanno **sopra** gli strati e non li modificano. Ognuno scrive una tabella per CIG, con il motivo e la via che ha deciso.

| livello | mezzo | ingresso | uscita | strumento | ripetibile |
|---|---|---|---|---|---|
| **L1** Imbuto a regole | testo, CPV, lotti di convenzione, marchi | tutti i CIG ANAC dal 2020 | strati S0-S6 | `tools/analisi/imbuto.py, tools/verifiche/imbuto_strati.py` | sì, identico |
| **B** Segnali BDNCP | quadro economico, aggiudicatari + Indice PA, avvio/fine, indicatori PNRR | CIG ICT S3-S6 | lavori fuori dalla misura cloud; in-house ristretta; durate; PNRR | `tools/verifiche/imbuto_bdncp.py` | sì, identico |
| **L2** Regole sul testo | stampanti, consumabili, cablaggio, salvo testo cloud | residuo S6 dal 2024 | fuori dalla misura cloud | `tools/llm/raffinamento.py l2` | sì, identico |
| **L3** Lettura del testo con Claude Opus | solo dati ANAC, senza web | S6 entrato per «sw» o «connettività» | non ICT / ICT non cloud con certezza alta; il resto a L4 | `tools/llm/raffinamento.py prepara-l3, leggi-l3, esito` | esiti versionati (modello linguistico) |
| **L4** Atti di gara con Claude Opus | ricerca e archiviazione degli atti (sha256) | incerti di L3, disaccordi sull'asse cloud | cloud sì/no e prodotto, con fonte primaria | `tools/llm/giro_imbuto.sh (GIRO_DIR raffinamento-l4)` | esiti versionati (modello linguistico) |
| **DC** Cloud in proprio: datacenter dell'ente e servizi delle in-house | regole su testo e CPV con prevalenza (config/datacenter_proprio.yaml), elenco delle in-house ICT (config/societa_inhouse_ict.yaml) | ICT non cloud e incerti dopo gli altri livelli (mai sopra una verifica manuale) | datacenter proprio (sovrano IT) per famiglia; servizi di datacenter e cloud affidati alle in-house | `tools/verifiche/datacenter_proprio.py, tools/verifiche/imbuto_spostamenti.py, tools/verifiche/inhouse_vista.py` | sì, identico |
| **PER** Regola di perimetro via 6 + CPV | proposta «non ICT» della via 6 + nessun CPV nella lista bianca + testo senza segnali cloud (config/perimetro_via6.yaml) | CIG letti dalla via 6 (G1, G3) su cui nessun altro livello ha deciso | non ICT (308 CIG dal 2024, 1,63 mld netti il 7/12; campione di 48: 46 non ICT, 2 ICT non cloud, 0 cloud) | `tools/verifiche/perimetro_via6.py, tools/verifiche/imbuto_spostamenti.py 0.3.0` | sì, identico |
| **L7** Accesso civico: documenti delle risposte (proposta) | risposte degli enti lette dall'LLM di Accesso Civico Online (solo LLM, decisione del 7/12/2026), campi degli schemi di estrazione A-E validati dal software | CIG ancora incerti per cui le campagne B-E chiedono gli atti; lotti delle convenzioni (A) | spostamenti proposti sui due assi (cloud, giurisdizione del prodotto) con livello L7-proposta o L7-confermata; nessuno applicato finché non ci sono risposte vere | `config/accesso-civico/estrazione/cmp-ict-{a..e}.yaml, tools/verifiche/esiti_accesso_civico.py 0.1` | esiti versionati (modello linguistico) |

## 2. I dati e come si collegano

![Relazioni fra i dataset dell'imbuto](/img/mappa-imbuto/relazioni.svg)

<small>Una freccia è un collegamento: la chiave (CIG, codice fiscale, CUP) e, dove misurata, la quota dei CIG ICT dal 2024 che il collegamento copre. Il CIG è il centro: tutto ciò che sappiamo di un contratto si attacca al suo codice.</small>

| dataset | chiave | cosa usiamo | a che cosa serve | stato |
|---|---|---|---|---|
| **CIG ANAC (annuali 2020-2025 e mensili)** | CIG | oggetto gara e lotto, CPV, importo del lotto, CF della stazione appaltante, CIG dell'accordo quadro, data, durata prevista, flag PNRR | Universo dell'imbuto: ogni contratto dal 2020 entra da qui. | usato |
| **SmartCIG (affidamenti semplificati)** | CIG | oggetto, importo, CF della stazione appaltante, fattispecie | Spesa sotto soglia (canoni, licenze, piccoli SaaS): imbuto sul solo testo dal 2024, strato a parte (§ 2.12 del rendiconto). | usato |
| **OCDS ANAC (73,8 GB)** | CIG (ocid) | fasi della gara, periodi, parti | Seconda via sul CIG; periodi e PNRR 1.2. | usato |
| **Aggiudicatari** | CIG → codice fiscale | CF, denominazione, ruolo nel raggruppamento | Chi vince: lente fornitore, canale diretto/rivenditore, in-house (B2). | usato |
| **Aggiudicazioni** | CIG | importo di aggiudicazione, data | Seconda via sull'importo: tetti contro spesa. | usato |
| **Quadro economico** | CIG | importo per natura (forniture, servizi, lavori) e per evento | B1: contratti che sono lavori; tetti sopra 50 M€. | usato |
| **Avvio e fine contratto** | CIG | stipula, inizio effettivo, termine, ultimazione | B3: durata effettiva, quota annua di spesa. | usato |
| **Stati di avanzamento (SAL)** | CIG | importo SAL, certificati di pagamento | Unica spesa eseguita in BDNCP: controvalidazione. | usato poco |
| **Indicatori PNRR/PNC** | CIG | quote di genere e giovani | B4: candidata terza via PNRR. | usato |
| **CUP** | CIG ↔ CUP | codice unico di progetto | Ponte verso i finanziamenti (PNRR) e le opere. | usato |
| **Pubblicazioni** | CIG | date GURI e GUUE | Aggancio a TED. | usato |
| **Stazioni appaltanti** | codice fiscale | denominazione, natura giuridica, flag in-house e partecipata | Anagrafica dei committenti; B2. | usato |
| **Indice PA (AgID)** | codice fiscale | ente, tipologia, URL istituzionale e trasparenza | Chi è pubblico (B2), abbinamento enti, URL delle sezioni Amministrazione trasparente. | usato |
| **Atti di gara: link PVL, MePA, sezioni Amministrazione trasparente** | CIG nel testo dell'atto | determine, capitolati, contratti (archiviati con sha256) | La prova del prodotto comprato: livelli L3-L4 dell'acquisizione e via 6. | usato |
| **TED (Gazzetta UE)** | numero di avviso, CIG nel testo | aggiudicatari, lotti | Seconda fonte degli aggiudicatari sopra soglia UE. | usato |
| **PA Digitale 2026 (finanziamenti PNRR)** | CUP | misura, ente, importo finanziato | Sottoinsieme prioritario: Misure 1.1 e 1.2 (catena v3 CUP → CIG). | usato |
| **SIOPE e BDAP (pagamenti)** | codice fiscale dell'ente / ministero | pagato per codice gestionale ICT | Riscontro con la spesa pagata (strato R, non si somma). | usato |
| **Dataset L. 190/2012 degli enti** | CIG | importo aggiudicato e liquidato per lotto | Unica spesa effettiva per CIG: campione di 200 enti. | a campione |
| **Censimento MEF delle partecipazioni pubbliche** | codice fiscale della società e dell'ente | ATECO, tipo di controllo, servizi affidati e modalità, quote, fatturato | Elenco delle società ICT in-house e controllate per codice fiscale (dataset /rendiconti/societa-ict-pubbliche/). | usato |
| **Tabelle curate (lotti, marchi, iniziative, perimetro CPV)** | lotto di AQ, marchio, CPV | provider, giurisdizione, fonte di ogni riga | Regole dell'imbuto (S3, S4) e dei livelli. | usato |
| **Risposte di accesso civico (metadati estratti da Accesso Civico Online)** | CIG | documenti ricevuti con sha256; campi degli schemi A-E (prodotto, fornitore tecnologico, modello di servizio, tipologia PSN, paese dei dati, importo) con citazione e confidenza | Via L7: documenti ottenuti con l'accesso civico per i CIG che restano incerti (schemi config/accesso-civico/estrazione/, spostamenti proposti da tools/verifiche/esiti_accesso_civico.py, #91). | **da usare** |
| **Imbuto (ict.csv) e tabelle dei livelli** | CIG | strato, sottoclasse, provider, giurisdizione, esito di ogni livello | Risultato: una riga per CIG con chi ha deciso cosa. | usato |

## 3. I limiti di ogni fonte

Ogni limite è un motivo per cui un numero potrebbe essere sbagliato. Dove c'è un codice il problema è documentato con evidenza: **P** nelle [schede dei problemi dei dati ANAC](/rendiconti/anac-2026-10-problemi/), **R** nelle [raccomandazioni agli enti](/progetto/raccomandazioni/).

- **CIG ANAC (annuali 2020-2025 e mensili)**
  - L'importo del lotto è valore del contratto, non spesa; negli attuativi è spesso il massimale dell'accordo quadro copiato (R22).
  - L'oggetto è testo libero breve: il prodotto comprato spesso non c'è.
  - Delta mensili rimossi e righe non conformi (P08, P16): li conserva il mirror.
- **SmartCIG (affidamenti semplificati)**
  - Mesi mancanti alla fonte (P09).
  - Nessun CPV e nessun aggiudicatario negli open data (R89): niente lente fornitore.
  - Dal 2024 una sola fattispecie (affidamento diretto); fino al 2023 anche le esclusioni (servizi sociali, difesa, in-house).
- **OCDS ANAC (73,8 GB)**
  - Pesante; usato solo a campione o per sottoinsiemi.
- **Aggiudicatari**
  - Manca per una parte dei CIG (177 CIG in-house su 816 dal 2024).
- **Quadro economico**
  - Copre il 62,4 % dei CIG ICT dal 2024.
  - A volte servizi compilati come lavori (siti web, pagoPA).
- **Avvio e fine contratto**
  - Copre il 13,4 % dei CIG ICT dal 2020: solo misura, non sostituisce la stima.
- **Stati di avanzamento (SAL)**
  - Copre il 2,2 % dei CIG ICT; importi progressivi da non sommare due volte.
- **Indicatori PNRR/PNC**
  - Coincide con il flag del CIG: non è una via indipendente.
- **CUP**
  - Il CUP c'è anche per investimenti non PNRR: da solo non dice PNRR.
- **Pubblicazioni**
  - Manca per il 19 % dei CIG ICT.
- **Stazioni appaltanti**
  - flag_inHouse e flag_partecipata «false» su tutte le 48.040 righe (R84).
- **Indice PA (AgID)**
  - URL della sezione trasparenza spesso errato (R82).
- **Atti di gara: link PVL, MePA, sezioni Amministrazione trasparente**
  - Per il residuo S6 solo 535 CIG su 59.406 hanno un atto che cita il CIG.
- **TED (Gazzetta UE)**
  - Solo gare sopra soglia UE.
- **PA Digitale 2026 (finanziamenti PNRR)**
  - Il 32 % dei CIG della Misura 1.2 non ha il flag PNRR nel CIG.
- **SIOPE e BDAP (pagamenti)**
  - Nessun CIG nei dati aperti: abbinamento solo per ente e anno (R83).
  - Mirror BDAP parziale: il robots.txt della fonte esclude catalogo e CSV (/SpodCkanApi/*); archiviati i 82 CSV usati nelle misure, gli altri attendono la decisione di Fabio (R85, #25).
- **Dataset L. 190/2012 degli enti**
  - XML con lotti per il 48,5 % degli enti del campione; dati da ripulire.
- **Censimento MEF delle partecipazioni pubbliche**
  - Dati al 31/12/2023, pubblicati il 10/3/2026.
  - ATECO e tipo di controllo dichiarati dagli enti, a volte incoerenti.
  - Nei CIG le in-house si riconoscono ancora per nome: passaggio al codice fiscale in #82.
- **Tabelle curate (lotti, marchi, iniziative, perimetro CPV)**
  - Vanno mantenute a mano: ogni riga ha la fonte.
- **Risposte di accesso civico (metadati estratti da Accesso Civico Online)**
  - Nessuna risposta reale finché le campagne non partono: oggi solo l'esempio sintetico.
  - Valori proposti dall'LLM: spostano un CIG solo se validi, sopra soglia e, per entrare nei numeri, confermati da una persona.

## 4. Che cosa manca, quanto pesa, come lo risolviamo

![Mancanze dell'imbuto per peso e gravità](/img/mappa-imbuto/mancanze.svg)

<small>I pesi **non si sommano**: una mancanza può stare dentro un'altra. Per esempio il PSN (M2) è una parte del residuo S6 (M1). Gli importi da verificare (M4) toccano contratti di tutti gli strati.</small>

**Gravità**, con un criterio fisso per poterla confrontare nel tempo:
- **alta:** può spostare la quota cloud o la giurisdizione di oltre 1 miliardo, oppure riguarda oltre il 10 % della spesa ICT senza misura;
- **media:** pesa fra 0,1 e 1 miliardo, oppure tocca un passo intermedio senza cambiare il risultato finale;
- **bassa:** pesa sotto 0,1 miliardi, oppure è un problema di qualità del dato già aggirato.

| | mancanza | peso | gravità | perché conta | come la risolviamo | ticket | stato |
|---|---|---|---|---|---|---|---|
| M4 | **Importi che sono massimali, non spesa** | S3-S6 dal 2024: 56,06 mld al netto dei tetti; ancora incerti 14,4 mld in 80 CIG (misura della 0.3.1) | alta | Gli attuativi riportano spesso il massimale dell'accordo quadro: contarli gonfia la spesa. | Regole dei tetti v2 misurate su campione, quadro economico e aggiudicazioni come seconda via, revisione sugli atti; raccomandazione R22. | [#66](https://github.com/mxmap-it/analisi-spesa-ict/issues/66) | mitigata |
| M1 | **Atti non raggiungibili per il residuo incerto** | S6 dal 2024 dopo i livelli (tabella unica 0.3.0, 7/12): 47.021 CIG, 12,84 mld dichiarati (8,66 netti massimali, di cui PSN 3,30); prima 59.406 CIG / 16,37 mld. La regola di perimetro via 6 + CPV (PER, #78) ha tolto 308 CIG non ICT (1,63 mld netti). Le campagne B-E chiedono gli atti di 4,46 mld netti del residuo; da 40.000 € in su, dal 2024, nessun incerto resta fuori senza motivo (rendiconto del risultato parziale 1.1, § 6.3) | alta | Senza l'atto non si sa quale prodotto si compra: il contratto resta incerto su entrambi gli assi. | Raffinamento a livelli (L2-L4) per togliere ciò che non è cloud; l'accesso civico massivo solo alla fine, dopo il rendiconto del risultato parziale (#78), sulla lista degli atti che restano mancanti. Strumento pronto e provato fino alla prova a secco, nessun invio (2/12/2026, #86). Decisione di Fabio del 2/12: campagne solo sulla spesa ICT. Decisioni di Fabio del 2/12 sera: fino a 10 CIG per richiesta, tutti i CIG da 5.000 €, tutte le società in controllo pubblico (anche fuori IndicePA, da indicepa-expand e MEF), esclusioni con motivo (R93), richiedente Associazione Hermes. Cinque campagne in preparazione (pagina «Campagne di accesso civico sulla spesa ICT», 0.2): A documenti delle convenzioni (18 richieste, 16 enti), C progetti PSN (502, 497), B acquisti con le convenzioni (983, 648), D contratti incerti (7.056, 4.788), E residuo PNRR dopo la ricerca in rete (definitiva il 7/12: la ricerca L3-L4 di tools/acquisizione/pnrr12.sh, finita il 4/12, ha provato 8.049 degli 8.301 CIG PNRR 1.1/1.2 mai cercati e trovato in una pagina 2.134, ma solo 29 hanno un documento che cita il CIG; restano 8.272 CIG / 129,6 M€ per L5-L6, di cui 5.177 da 5.000 € in E: 4.119 richieste a 4.102 enti). Campagne 0.9 del 7/12 (indicepa-expand 2026-12r2): 12.867 richieste a 8.040 enti; con la programmazione mensile 20.907 PEC, 474 enti oltre il vincolo dei 4 mesi (scenari S5/S7 da decidere). Progetto del 3/12 (#89): pipeline giornaliera che cerca ogni giorno i documenti dei contratti incerti nuovi (L0-L4, sezione AT da transparency-monitor) e manda il residuo a una campagna permanente di Accesso Civico Online (spec 19, proposta); nessun invio prima delle decisioni di Fabio. | [#57](https://github.com/mxmap-it/analisi-spesa-ict/issues/57), [#71](https://github.com/mxmap-it/analisi-spesa-ict/issues/71), [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78), [#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58), [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86), [#89](https://github.com/mxmap-it/analisi-spesa-ict/issues/89) | in corso |
| M2 | **PSN: servizio comprato non noto** | 847 CIG, 4,03 mld dal 2024 | alta | Il PSN eroga sia cloud sovrano sia servizi su hyperscaler: senza il piano dei fabbisogni la giurisdizione non si attribuisce. | Fatto (#45 chiuso il 19/11): Libro PSN 2025 (hyperscaler 5,4 % dei ricavi, ~8 % dell'ordinato) e piani dei fabbisogni di 9 enti sanitari (23,3 % dei canoni per produttore/gestione, 7,4 % per localizzazione); 3,30 mld al netto dei massimali. Resta: piani dei fabbisogni di altre regioni (#70); Contratti di Utenza non pubblici (R50, R78); accesso civico a PSN S.p.A. e DTD solo alla fine, dopo il rendiconto del risultato parziale (#78). | [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78), [#70](https://github.com/mxmap-it/analisi-spesa-ict/issues/70), [#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58) | in corso |
| M3 | **Licenze e software con marchio noto ma cloud da accertare (Microsoft EA, Oracle)** | dal 2024 dopo i livelli (tabella unica, 7/12): 1.765 CIG, 3,95 mld dichiarati (1,66 netti massimali, marchio extra-UE 1,56); prima 3.889 CIG / 5,37 mld | alta | Lo stesso contratto Microsoft o Oracle può essere licenza on premises o abbonamento cloud. | Regole per prodotto (L1-L4 delle licenze), censimento dei prodotti negli EA, transato per famiglia da Consip (R23). | [#66](https://github.com/mxmap-it/analisi-spesa-ict/issues/66), [#40](https://github.com/mxmap-it/analisi-spesa-ict/issues/40) | in corso |
| M5 | **Precisione dell'esclusione non ICT (S1): misurata, 98,7 % dei CIG** | 3,21 milioni di CIG dal 2024 (85,9 %); campione a cieco di 399: ICT persi 1,3 % dei CIG (Wilson 0,45-3,8 %, circa 42.000), 2,3-2,8 mld di valore dei CIG; 0 potenzialmente cloud (limite 1,7 %) | media | Gli errori sono ICT non cloud (PC, assistenza PC, connettività con CPV 642, centralini): spostano il totale ICT di qualche punto, non la quota cloud né la giurisdizione (0 cloud nel campione). | Fatto: tools/verifiche/imbuto_s1_precisione.py (estrai, misura, classi), esiti/2026-11-19/imbuto/s1-precisione/, annotazioni in report/metodo/imbuto/s1-campione-misura.csv, rendiconto § 2.11. Proposte P1-P5 pesate e non applicate (P2 CPV 64221 applicabile; P3 telefonia decisione di perimetro per Fabio); da rifare a ogni versione dell'imbuto. | [#77](https://github.com/mxmap-it/analisi-spesa-ict/issues/77), [#66](https://github.com/mxmap-it/analisi-spesa-ict/issues/66) | mitigata |
| M7 | **Spesa in-house senza CIG (Regione Lombardia → ARIA, MEF → Sogei)** | ARIA circa 189 M€ l'anno [R]; MEF circa 0,3 mld l'anno [stima] | media | Gli affidamenti alle società in-house spesso non hanno CIG: la spesa c'è nei pagamenti ma non nei contratti. | Strato di riscontro R con SIOPE e BDAP per ente; bilanci delle in-house; raccomandazione R83. | [#67](https://github.com/mxmap-it/analisi-spesa-ict/issues/67), [#52](https://github.com/mxmap-it/analisi-spesa-ict/issues/52) | in corso |
| M9 | **Cloud di un hyperscaler dentro il servizio di un fornitore italiano o europeo** | Misura 1.2: SaaS dei fornitori 150,2 M€, hosting provato per 128,6 M€ (85,6 %): hyperscaler 28,3, misto 47,8, IT/UE 50,9, ignoto 23,2; quota extra-UE della 1.2 per infrastruttura 6,5 / 30,8 / 62,0 % (localizzazione 3,2 / 21,7 / 50,8 %). Cloud certo non extra-UE dal 2024: 322,5 M€, di cui SAP 213,6 M€ con hosting non noto (proprio o hyperscaler) | media | Un SaaS italiano (o SAP) che gira su AWS, Azure o Google è giurisdizione extra-UE per l'infrastruttura, ma il contratto non lo dice; le schede ACN lo dichiarano solo in 21 casi su 125 lette. | Tabella config/saas_infrastruttura.yaml (29 fornitori: atti A, schede ACN e DNS B); verifiche infrastruttura_sottostante.py e saas_schede_acn.py; residuo: scelta public/private dei Comuni Maggioli (37,9 M€, offerta o asseverazione PA Digitale 2026), hosting dei contratti SAP (atti), raccomandazione R78 (infrastruttura nella scheda ACN). | [#70](https://github.com/mxmap-it/analisi-spesa-ict/issues/70) | in corso |
| M8 | **Valore dei contratti, non spesa annua** | il valore dei CIG è circa 3,5 volte il pagato; date effettive solo per il 13 % dei CIG | media | La misura finale è la spesa per anno: va ripartita sulla durata e confrontata col pagato. | Quota annua dalla durata (B3 dove c'è la data effettiva), SIOPE/BDAP per il pagato, liquidato L. 190 a campione. | [#74](https://github.com/mxmap-it/analisi-spesa-ict/issues/74), [#12](https://github.com/mxmap-it/analisi-spesa-ict/issues/12) | in corso |
| M12 | **Ripetibilità: ingressi solo sul server e file non canonici** | nessun numero cambia (test del 19/11: 22 file, tutti i numeri riprodotti) | media | Da un clone pulito mancherebbero tre ingressi (lavoro/pvl/cig_link.csv, lavoro/convenzioni/attuativi.csv, pacchetti L3); ict.csv cambia ordine delle righe a ogni esecuzione e alcune somme in euro differiscono sotto il millesimo. | Fatto il 19/11: ingressi nel registro config/ingressi-lavoro.yaml (attuativi, indice PVL e pacchetti L3 compressi in git in dati/ingressi/; cig_link.csv come blob sha256 nell'archivio, con ricetta per rigenerarlo), tools/ingressi_lavoro.py verifica|ripristina chiamato da ripetibilita.sh; imbuto.py scrive ict.csv ordinato per CIG (prova: i due ict.csv con ordine diverso danno lo stesso sha256 dopo l'ordinamento, esiti/2026-11-19/ripetibilita/ordina-ict.json); somme in euro della distribuzione in centesimi interi. Resta: rifare il test completo alla prossima versione dell'imbuto (il file di produzione si ordina alla prossima rigenerazione). 7/12 (#78): prova da clone pulito della catena del risultato parziale (perimetro, tabella unica, fuori elenco, campagne, risultato, dati aperti), tools/verifiche/ripetibilita_risultato.sh, esito in esiti/2026-12-07/ripetibilita-risultato/; il passo a di ripetibilita.sh (ict.csv dal mirror) resta quello del 19/11. | [#71](https://github.com/mxmap-it/analisi-spesa-ict/issues/71), [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78) | mitigata |
| M13 | **Contratti non ricercabili né annotabili uno per uno dal pubblico** | risolta il 19/11/2026 con il cruscotto dei contratti: 667.303 CIG dell'imbuto (289.192 in S3-S6 dal 2024) ricercabili, con gli esiti di 12 livelli, gli atti archiviati e l'annotazione libera; i totali strato x giurisdizione riproducono l'imbuto riga per riga (341/341) | media | Chi legge i risultati deve poter cercare un contratto, vedere chi ha deciso cosa e segnalare un errore: è il controllo pubblico sul metodo. | Cruscotto /contratti/ (pagina statica sul sito, servizio delle annotazioni esteso in sola lettura su lavoro/cruscotto/contratti.sqlite, tools/cruscotto/indice_contratti.py, verifica tools/verifiche/cruscotto_riproduzione.py); persone fisiche aggiudicatarie oscurate. Restano: stato finale per CIG quando esiste la tabella unica degli spostamenti (#78), ricostruzione notturna e nome stabile del servizio (proposte per Fabio). | [#53](https://github.com/mxmap-it/analisi-spesa-ict/issues/53), [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78) | risolta |
| M14 | **Nessuna controprova dichiarata dagli enti: il censimento del patrimonio ICT di AgID non è pubblicato** | spesa ICT, cloud e data center dichiarati da ogni ente nel censimento 2026 (scadenze 10/11 e 1/12/2026): nessun dato aperto | media | Il totale misurato dagli appalti non ha un controllo indipendente dichiarato dagli enti: oggi c'è solo il pagato SIOPE/BDAP, che non distingue il cloud. Non cambia i numeri, ne limita la verifica. | Raccomandazione R48 (dataset per ente); se non pubblicato, accesso civico generalizzato ad AgID solo dopo il rendiconto del risultato parziale (#78), con l'ok di Fabio; Cruscotto Italia come seconda controprova a fine percorso (#39). | [#60](https://github.com/mxmap-it/analisi-spesa-ict/issues/60), [#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58), [#39](https://github.com/mxmap-it/analisi-spesa-ict/issues/39) | decisione di Fabio |
| M10 | **Giurisdizione degli inclusi certi misurata solo a campione** | dal 2024 dopo i livelli (7/12), netti: cloud certo 1,29 mld (extra-UE 74,8 %, UE 18,6 %, IT 6,4 %), datacenter dell'ente 1,94, in-house 0,14 (prima 1,09 + 0,42); in-house verificata per CIG il 19/11 (Cloud Toscana e CINECA) | bassa | Settimo campione a cieco fatto il 19/11/2026 sulle regole v4.5 congelate (210 CIG): big tech precisione 89,1 % (Wilson 81,9-93,6), pesata sull'universo 98,9 % in euro; richiamo 99,0 % (94,5-99,8), 0 mancati su 60 nello strato N. Resta: un solo annotatore (Claude), niente atti per i CIG del campione. | Misura di riferimento per il rendiconto finale (metodo-cloud-provider.md); la dashboard (M13) permette la revisione pubblica dei singoli contratti. | [#40](https://github.com/mxmap-it/analisi-spesa-ict/issues/40), [#72](https://github.com/mxmap-it/analisi-spesa-ict/issues/72), [#53](https://github.com/mxmap-it/analisi-spesa-ict/issues/53) | mitigata |
| M6 | **SmartCIG: misurati a parte, peso cloud sotto 0,06 mld dal 2024** | 8,02 milioni di SmartCIG dal 2024 (11,95 mld); ICT ≥ 500 € 242.810 CIG / 0,50 mld; cloud certo 6.989 CIG / 13,6 M€ (extra-UE 88,9 %), residuo 22.432 / 45,1 M€ (cloud per circa l'80 % nel campione) | bassa | Dal 2024 lo SmartCIG resta solo per piccoli affidamenti diretti: molti contratti, poco valore. Senza CPV e aggiudicatari gli strati poggiano solo sul testo (R89). | Fatto: tools/verifiche/imbuto_smartcig.py (profilo, imbuto, riepilogo, misura), esiti/2026-11-19/imbuto/smartcig/, campione a cieco 33/40 (report/metodo/imbuto/smartcig-campione-cieco.csv), rendiconto § 2.12. Strato a parte, non sommato ai CIG. Resta: il 2020-2023 (28-48 mld l'anno con le esclusioni) se l'imbuto storico rientra nel perimetro; marchio «Nuvola» da correggere (Madisoft, non TIM). | [#76](https://github.com/mxmap-it/analisi-spesa-ict/issues/76) | mitigata |
| M11 | **Qualità dei dati ANAC: campi vuoti o compilati male** | flag in-house vuoto su 48.040 righe; PNRR senza flag sul 32 % dei CIG 1.2; quadro economico a volte sbagliato | bassa | Ogni campo vuoto obbliga a una via indiretta (Indice PA, catena CUP, lettura del testo). | Vie indirette documentate; raccomandazioni ad ANAC (R22, R84) con metrica, nessuna inviata senza Fabio. | [#74](https://github.com/mxmap-it/analisi-spesa-ict/issues/74), [#54](https://github.com/mxmap-it/analisi-spesa-ict/issues/54) | mitigata |

## 5. Ripetibilità

- **Deterministici: L1, B, L2.** Con gli stessi file d'ingresso (sha256 nel manifest dell'archivio e nei riepiloghi) danno lo stesso risultato, byte per byte.
- **Non deterministici: L3 e L4.** Usano un modello linguistico, che riletto da capo dà risposte vicine ma non identiche. Per questo i loro esiti sono versionati in git e si **rileggono**, non si rigenerano; lo scarto si misura sui campioni a cieco.
- **I comandi in ordine** sono nella pagina [Raffinamento dell'imbuto a livelli](/progetto/raffinamento-imbuto/#rifarlo-ogni-anno) e in [RIPRODURRE.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/RIPRODURRE.md).

**Ultimo test di ripetibilità** ([`esiti/2026-11-19/ripetibilita/esito.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-11-19/ripetibilita/esito.md)): rifatti da zero i passi deterministici in 69.0 minuti, 22 file confrontati con quelli pubblicati. **Tutti i numeri pubblicati si riproducono.**

| esito del confronto | file |
|---|---|
| uguale byte per byte | 14 |
| stessi numeri, differenze sotto il millesimo di euro o nello sha256 registrato | 5 |
| stesso contenuto, righe in ordine diverso | 3 |

Le differenze che restano, e cosa si fa, sono la mancanza M12 qui sopra.

## 6. Come si aggiorna questa pagina

1. **Quando cambia qualcosa, si aggiorna il file dati.** È [`config/mappa-imbuto.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/mappa-imbuto.yaml). Per esempio:
   - un dataset nuovo, con la sua chiave e i suoi limiti;
   - una relazione nuova;
   - una mancanza che cambia stato;
   - un livello nuovo.

   Ogni numero scritto lì deve essere già pubblicato in un rendiconto, con la sua fonte.
2. **Si rigenera:** `python3 tools/pagina_mappa_imbuto.py`. I numeri dell'imbuto si rileggono dagli esiti più recenti.
3. **Si costruisce il sito e si pubblica:** `hugo --source sito --minify --cleanDestinationDir`, poi commit di sorgente e `docs/`, poi push.
4. **Si annota la modifica** nel registro qui sotto, nel YAML, alla voce `registro`.

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-07 | 0.19 | Livello L7 e dataset «risposte di accesso civico» (proposta, #91): schemi di estrazione A-E, spostamenti proposti da esiti_accesso_civico.py, mai applicati senza risposte vere; decisioni di Fabio del 7/12 (interpretazione solo via LLM; domande e metadati per campagna). |
| 2026-12-07 | 0.18 | Livello PER (regola di perimetro via 6 + CPV, #78): 308 CIG non ICT tolti dal residuo (1,63 mld netti); M1 aggiornata (residuo 8,66 mld netti, campagne B-E sul 4,46 mld del residuo); M12: prova da clone pulito del risultato parziale; grafico della giurisdizione dopo i livelli nella pagina dell'imbuto; stato finale ufficiale unico (lavoro/imbuto/stati-finali.csv.gz). |
| 2026-12-07 | 0.17 | M1, M3, M10: numeri della tabella unica rieseguita il 7/12 (L4 finito, 977 CIG letti); rendiconto del risultato parziale 1.0 e punto nave del 7/12 (#78). |
| 2026-12-07 | 0.16 | M1: ricerca in rete sui CIG PNRR 1.1/1.2 mai cercati finita (29 su 8.301 con documento che cita il CIG), campagna E definitiva (5.177 CIG, 4.119 richieste); campagne ricalcolate con indicepa-expand 2026-12r2 (#86). Nessun CIG cambia stato sui due assi: i documenti trovati vanno ancora classificati. |
| 2026-12-03 | 0.15 | M1: progetto della pipeline giornaliera e della campagna permanente di accesso civico (pagina 0.1, spec 19 di Accesso Civico Online, #89). |
| 2026-12-02 | 0.14 | M1: decisioni di Fabio del 2/12 sera (10 CIG per richiesta, soglia 5.000 €, perimetro dell'accesso civico con indicepa-expand e MEF, campagna E PNRR residuo); 12.700 richieste a 8.000 enti (#86). |
| 2026-12-02 | 0.13 | M1: campagne di accesso civico solo sulla spesa ICT (decisione di Fabio), quattro campagne A-D con richieste, enti e calendario calcolati (#86). |
| 2026-12-02 | 0.12 | M1: campagne di accesso civico su Accesso Civico Online pronte fino alla prova a secco (campagna_aco.py, 20 enti reali, nessun invio, #86). |
| 2026-11-20 | 0.11 | Dataset nuovo: censimento MEF delle partecipazioni (2012-2023 nel mirror); elenco delle società ICT pubbliche per codice fiscale con siti e analisi open source/riuso (#82). Riproducibilità estesa a tutte le fonti: #81. |
| 2026-11-20 | 0.10 | Livello DC: cloud in proprio (datacenter dell'ente, sovrano IT, decisione di Fabio 20/11) e servizi delle in-house ICT; 1,94 mld dal 2024, precisione in euro 85,7 % a cieco (#52). |
| 2026-11-19 | 0.9 | M5 misurata (#77): esclusione S1 precisa al 98,7 % dei CIG su 399 a cieco, 0 cloud, ICT persi 2,3-2,8 mld di valore, gravità media, mitigata. M6 misurata (#76): SmartCIG dal 2024 nell'imbuto sul solo testo, cloud certo 13,6 M€ + residuo 45,1 M€, gravità bassa, mitigata; dataset smartcig usato; R89. |
| 2026-11-19 | 0.8.1 | M13 risolta: cruscotto dei contratti con ricerca, esiti dei livelli, atti, annotazione e drilldown dai totali (#53). |
| 2026-11-19 | 0.8 | M9 misurata (#70): hosting dei SaaS della 1.2 provato per l'85,6 % dell'euro, extra-UE 6,5/30,8/62,0 %, SAP 213,6 M€ con hosting non noto; gravità da alta a media. M10 mitigata dal settimo campione a cieco (big tech 98,9 % in euro pesata). M2 aggiornata (#45 chiuso). In-house verificata per CIG: Cloud Toscana padre AQ, CINECA DC proprio (#52). |
| 2026-11-19 | 0.7.1 | Limite nuovo su SIOPE e BDAP: mirror BDAP parziale, robots.txt che esclude i CSV (R85, #25). |
| 2026-11-19 | 0.7 | M12 mitigata: ingressi fuori dal mirror nel registro config/ingressi-lavoro.yaml (git e archivio con sha256), ict.csv in ordine canonico, euro al centesimo; resta il test completo alla prossima versione. |
| 2026-11-19 | 0.6 | Tabella unica degli spostamenti dei livelli (#71): M1 e M3 pesate dopo i livelli; nuovo esito spostamenti. |
| 2026-11-19 | 0.5 | Mancanza M14: censimento del patrimonio ICT di AgID non pubblicato (pagina archiviata il 19/11, R48), controprova dichiarata dagli enti (#60). |
| 2026-11-19 | 0.4 | Mancanza M13 (dashboard per ricercare e annotare tutti i contratti, decisione di Fabio); M5 senza il rimando ai volontari. |
| 2026-11-19 | 0.3 | Esito del test di ripetibilità (tutti i numeri riprodotti) e mancanza M12; link alle schede dei problemi e alle raccomandazioni sul sito. |
| 2026-11-19 | 0.2 | Decisione di Fabio: accesso civico massivo solo alla fine, dopo il rendiconto del risultato parziale (#78); M1 e M2 aggiornate. |
| 2026-11-19 | 0.1 | Prima versione (punto nave chiesto da Fabio il 19/11): dataset e relazioni, disegno con L1-L4 e livello B, limiti, 11 mancanze con gravità e piano, ripetibilità. |
