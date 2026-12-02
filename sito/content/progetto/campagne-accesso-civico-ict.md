---
title: "Campagne di accesso civico sulla spesa ICT"
date: 2026-12-02
description: "Cinque campagne di accesso civico generalizzato, solo sulla spesa ICT: documenti mancanti delle convenzioni, acquisti fatti con le convenzioni, progetti PSN, contratti ICT incerti, residuo dei contratti PNRR cloud dopo la ricerca in rete. Obiettivi, documenti chiesti e non chiesti, richieste ed enti calcolati dai dati, calendario stimato. In preparazione: nessuna richiesta inviata. Versione 0.2."
weight: 47
gruppo: documenti
---

**Stato: in preparazione, versione 0.2 (2/12/2026), #86 e #58.** Nessuna richiesta è stata inviata. Perimetro, testi, calendario e approvazione spettano a Fabio; per la sua decisione del 19/11/2026 le richieste partono solo dopo il rendiconto del risultato parziale (#78). Ciò che segue è una **proposta per Fabio**, con numeri calcolati dai dati.

**Decisioni di Fabio del 2/12/2026** ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)):

- le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT**; niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno;
- una richiesta può riguardare **fino a 10 contratti (CIG) dello stesso ente**, con i documenti chiesti per ciascuno: il limite di 5 documenti per richiesta di Accesso Civico Online vale **per tipo di documento**;
- **tutti i contratti da 5.000 €** in su, niente campione sotto 140.000 €;
- restano **tutte le pubbliche amministrazioni e tutte le società in controllo pubblico**, anche fuori da IndicePA; escono, con il motivo registrato come problema, gli enti a cui l'accesso civico non si applica ([perimetro](#perimetro-dellaccesso-civico));
- i contratti PNRR cloud incerti mai cercati in rete si cercano prima con i livelli L0-L6; il residuo è la **campagna E**;
- richiedente: **Associazione Hermes (Hermes Center)**, nella persona del legale rappresentante; indirizzo pubblico dell'istanza ancora da decidere;
- l'ordine delle campagne si decide più avanti: quello sotto è una proposta.

Le campagne gireranno sull'istanza di [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/) sul server, con il [modello generico di richiesta](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html) (accesso civico generalizzato, art. 5 c. 2 d.lgs. 33/2013) e, per ogni campagna, il **blocco di categoria** riportato sotto. Lo strumento che le prepara si ferma alla prova a secco: [dall'osservatorio a una campagna](/progetto/accesso-civico-campagne/).

## Le cinque campagne in breve

| | campagna | a quale domanda risponde | destinatari | richieste | enti | documenti chiesti | fine stimata (minimo / prudente) | priorità |
|---|---|---|---|---|---|---|---|---|
| **A** | [Convenzioni e accordi quadro ICT: documenti non pubblicati dalle centrali di committenza](#campagna-a) | Che cosa compra la PA con ciascun lotto | centrali di committenza (Consip, soggetti aggregatori regionali, Presidenza del Consiglio per il PSN) e stazioni appaltanti delle iniziative | 18 | 16 | 69 | 25/1/2027 / 1/3/2027 | 1 |
| **C** | [Polo Strategico Nazionale: piani dei fabbisogni, progetti e contratti di utenza degli enti](#campagna-c) | Quale parte della spesa PSN è infrastruttura in Italia e quale è cloud degli hyperscaler | enti aderenti al PSN (anche con fondi PNRR Misura 1.1) | 502 | 497 | 2.008 | 2/2/2027 / 5/4/2027 | 1 |
| **B** | [Acquisti con le convenzioni cloud e licenze: ordinativi, piani dei fabbisogni, prodotti e quantità](#campagna-b) | Quanta parte di ciascun contratto derivato è cloud e di quale giurisdizione | enti aderenti (stazione appaltante dei CIG derivati in BDNCP) | 983 | 648 | 3.418 | 1/3/2027 / 29/3/2027 | 3 |
| **D** | [Contratti ICT incerti: determine e contratti non trovati dopo i livelli L0-L6](#campagna-d) | Spostare contratti dal residuo incerto | stazioni appaltanti dei contratti incerti (priorità ai fondi PNRR Misure 1.1 e 1.2) | 7.056 | 4.788 | 21.168 | 17/2/2028 / 12/7/2028 | 4 |
| **E** | [PNRR 1.2 residuo dopo la ricerca: determine e contratti dei progetti PNRR cloud non trovati in rete](#campagna-e) | Quale servizio cloud e di quale giurisdizione è stato comprato con i fondi PNRR cloud, per spostare i contratti dal residuo incerto a escluso certo o incluso certo. | stazioni appaltanti dei contratti PNRR cloud incerti (Comuni, soprattutto) | 4.141 (provvisorie: prima della ricerca in rete) | 4.124 | 12.423 | 27/9/2028 / 27/10/2028 | 5 |
| | **totale** | | | **12.700** | **8.000** | **39.086** | **27/9/2028 / 27/10/2028** | |

Enti contati una volta sola nel totale: 8.000; 1.679 ricevono richieste da più di una campagna ([code per ente](#code-per-ente)). Un CIG chiesto da una campagna non torna nelle successive (C prima di B, B prima di D, D prima di E).

## Calendario stimato e limiti

Simulazione giorno per giorno dal **11/1/2027** (data ipotetica, nessuna data decisa), con i limiti della [politica di invio](https://hermescenter.github.io/accessociviconline/limiti-di-invio.html) di Accesso Civico Online:

- al massimo **1 richiesta ogni 7 giorni per ente**, contando tutte le campagne;
- al massimo **5 tipi di documento e 10 CIG per richiesta**, e un ente compare **una volta per campagna**: oltre i primi 10 CIG servono «giri» successivi (una campagna di Accesso Civico Online per giro);
- al massimo 3 invii al giorno verso lo stesso dominio PEC; rampa 50/200/500 invii al giorno per campagna; casella del richiedente: 100 invii al giorno (default prudente di Accesso Civico Online, da verificare sul contratto del gestore);
- solo lunedì-venerdì 9-12, niente vigilie di festivi né 5-25 agosto.

Due scenari per i giri successivi allo stesso ente: **minimo** (7 giorni, la sola regola della piattaforma) e **prudente** (37 giorni: si aspetta la risposta, 30 giorni per legge, prima del giro successivo).

| scenario | richieste in calendario | primo invio | ultimo invio | settimane | giorni di invio |
|---|---|---|---|---|---|
| minimo | 12.700 | 11/1/2027 | 27/9/2028 | 90 | 397 |
| prudente | 12.700 | 11/1/2027 | 27/10/2028 | 94 | 397 |

Il collo di bottiglia non è la casella ma la **coda dei singoli enti** con molti contratti: un'azienda sanitaria con decine di CIG incerti riceve una richiesta a settimana per mesi. I domini PEC più carichi: pec.it (1.187), legalmail.it (1.059), pec.istruzione.it (628), pec.regione.lombardia.it (455), asmepec.it (423), postacert.toscana.it (392).

## Campagna A

**Convenzioni e accordi quadro ICT: documenti non pubblicati dalle centrali di committenza** (`cmp-ict-a-convenzioni-documenti`, file `config/accesso-civico/campagne/cmp-ict-a-convenzioni-documenti.yaml`, priorità 1).

**Domanda dell'analisi.** Che cosa compra la PA con ciascun lotto (prodotto, marchio, prezzo) e quanto è stato ordinato per lotto e marchio: con listini e flussi per marchio si attribuisce il prodotto, quindi la giurisdizione, a tutti i contratti attuativi di un lotto in una volta, senza chiedere i documenti ente per ente (metodo-convenzioni-trasparenza, metodo-cloud-provider).

### Blocco di categoria del modello di richiesta

- **Categoria:** A. Convenzioni e accordi quadro ICT: documenti mancanti
- **Destinatari:** centrali di committenza (Consip, soggetti aggregatori regionali, Presidenza del Consiglio per il PSN) e stazioni appaltanti delle iniziative
- **Riferimento:** iniziativa (nome, ID o CIG dei lotti) e pagina ufficiale controllata, per ogni documento
- **Obiettivo:** sapere che cosa compra la PA con ciascun lotto (prodotto, marchio, prezzo) e quanto è stato ordinato per amministrazione, per attribuire la giurisdizione a tutti i contratti attuativi di un lotto
- **Documenti richiesti:**
  1. listini e offerte economiche aggiudicate, con l'elenco dei prodotti e dei marchi
  2. allegati e appendici citati negli atti pubblicati ma non allegati
  3. provvedimento di aggiudicazione, convenzione o accordo quadro stipulato e atti di modifica, proroga o incremento
  4. flussi di monitoraggio del transato o erogato per amministrazione aderente (elenco degli ordinativi)
- **Documenti NON richiesti:** offerta tecnica integrale; documentazione amministrativa dei concorrenti; corrispondenza interna; documenti già pubblicati (basta il link).
- **Ripiego in caso di motivi ostativi** (art. 5-bis): solo il listino dei prezzi unitari e l'elenco dei prodotti con il marchio; per i flussi di monitoraggio solo i totali per amministrazione e anno.
- **Periodo:** 2020-2026. Modello generico: [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html).

### Criteri di selezione

- voci della fonte A dell'elenco unico dei mancanti (esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz) con criticità 2 o 3
- una richiesta = al massimo 5 documenti; dentro l'ente le voci in ordine di criticità e poi di valore dell'iniziativa
- le voci si raggruppano nelle 4 categorie del modello di richiesta: un documento chiesto = una categoria per un gruppo di al massimo 15 iniziative dello stesso ente; l'offerta tecnica integrale non si chiede
- gestori di pubblici servizi, stazioni appaltanti e società quotate (Hera) contati e fuori calendario; le società in controllo pubblico (Consip) restano

Conteggi: voci 537; voci escluse: offerta tecnica integrale (non richiesta) 83.

Fuori calendario (scarti): 16 voci di 2 enti, società quotata 8; gestore di pubblici servizi senza prova di controllo pubblico 8 (Hera S.p.A., società quotata (art. 2-bis c. 2 lett. b) 8; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) 8).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | iniziative / voci | valore ICT lordo dei derivati delle iniziative in BDNCP (con importi da verificare), M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `a1-consip-cloud-licenze` Consip: iniziative cloud e licenze (IaaS/PaaS, SaaS, SPC Cloud, Cloud enabling, Microsoft EA, multibrand) | 1 | 1 | 1 | 14 / 58 | 5.830,7 | 1 | societa-pubbliche 1 |
| `a2-psn-dtd` PSN: convenzione, listino, flussi (Presidenza del Consiglio, Dipartimento per la trasformazione digitale) | 1 | 1 | 1 | 1 / 3 | 2.077,9 | 1 | centrali 1 |
| `a3-aggregatori` Soggetti aggregatori regionali e altre centrali pubbliche | 2 | 14 | 14 | 37 / 204 | 914,7 | 1 | regioni 5, societa-pubbliche 4, comuni 3, centrali 2 |
| `a4-consip-altre-ict` Consip: altre iniziative ICT (servizi applicativi, sanità digitale, system management, reti, PC, sicurezza) | 3 | 2 | 1 | 32 / 173 | 45.871,9 | 2 | societa-pubbliche 2 |
| **totale** | | **18** | **16** | | **54.695,2** | | |

Nota: Le bozze per ente già preparate il 6/11 (report/convenzioni/accesso-civico/bozze/mancanti-*) restano il testo di riferimento; questa campagna le ricostruisce a blocchi di 5 documenti per Accesso Civico Online. Hera (quotata) è esclusa; Trenitalia e Anas (gestori di pubblici servizi in IndicePA) restano fuori calendario finché Fabio non decide sull'art. 2-bis c. 3.

## Campagna C

**Polo Strategico Nazionale: piani dei fabbisogni, progetti e contratti di utenza degli enti** (`cmp-ict-c-psn-progetti`, file `config/accesso-civico/campagne/cmp-ict-c-psn-progetti.yaml`, priorità 1).

**Domanda dell'analisi.** Quale parte della spesa PSN è infrastruttura in Italia e quale è cloud degli hyperscaler (extra-UE): dai dati ANAC il servizio è scritto nell'oggetto per l'1 % del valore (approfondimento-psn-ea.md); i progetti dei piani dei fabbisogni lo dicono per riga (psn-database/documenti-psn.csv, 51 documenti già letti).

### Blocco di categoria del modello di richiesta

- **Categoria:** C. Progetti del Polo Strategico Nazionale
- **Destinatari:** enti aderenti al PSN (anche con fondi PNRR Misura 1.1)
- **Riferimento:** CIG del contratto di utenza o di adesione con anno; codice del piano (…-PPdF-PnRn) quando noto
- **Obiettivo:** sapere quali servizi PSN ha scelto l'ente (Housing, Hosting, Private, Hybrid, Secure Public Cloud), con quale fornitore tecnologico e dove (data center o region), per separare infrastruttura in Italia e cloud degli hyperscaler
- **Documenti richiesti:**
  1. Piano dei fabbisogni e Progetto del piano dei fabbisogni (tutte le revisioni)
  2. Contratto di utenza con gli allegati economici
  3. Elenco dei servizi attivati con tipologia (Housing, Hosting, Private, Hybrid, Secure Public Cloud), fornitore tecnologico e localizzazione (data center o region)
  4. Varianti del progetto o del contratto
- **Documenti NON richiesti:** indirizzi IP e schemi di rete; configurazioni di sicurezza e credenziali; piani di disaster recovery di dettaglio; nomi dei sistemi.
- **Ripiego in caso di motivi ostativi** (art. 5-bis): elenco dei servizi con la sola tipologia, il fornitore e il paese o la region; in subordine il Piano con le parti tecniche oscurate.
- **Periodo:** 2022-2026. Modello generico: [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html).

### Criteri di selezione

- CIG derivati della convenzione PSN (cig_accordo_quadro 9066973ECE) e CIG che l'imbuto attribuisce al PSN (provider «Polo Strategico Nazionale» in lavoro/imbuto/ict.csv o servizio psn in report/metodo/pnrr-contratti-v3.csv)
- esclusi i CIG con documenti già acquisiti in report/convenzioni/psn-database/documenti-psn.csv
- una richiesta per ente con al massimo 10 CIG, ordinati per importo; 4 documenti per richiesta
- perimetro dell'accesso civico del programma (perimetro_foia): restano tutte le PA e tutte le società in controllo pubblico, anche fuori da IndicePA (indicepa-expand, MEF 2023); escono con motivo quotate, partecipate di minoranza, gestori e stazioni appaltanti senza prova di controllo pubblico
- solo CIG da 5.000 € (importo_min_cig del programma, decisione di Fabio del 2/12/2026)

Conteggi: fuori anni o importo 0 17; documenti già acquisiti 21; CIG sotto la soglia minima di importo 5.

Fuori calendario (scarti): 29 CIG di 19 enti, cf non in IndicePA né in indicepa-expand 10; stazione appaltante di IndicePA senza prova di controllo pubblico 11; senza PEC in IndicePA 1; gestore di pubblici servizi senza prova di controllo pubblico 2; nessuna prova di controllo pubblico 1; società quotata 2; partecipazione pubblica di minoranza 1; senza codice fiscale 1 (Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) 11; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) 2; fuori da IndicePA (indicepa-expand) 1; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) 2; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `c1-centrali` Amministrazioni centrali (PNRR Misura 1.1 PAC) | 1 | 64 | 62 | 133 | 1.204,1 | 3 | centrali 64 |
| `c2-sanita` Aziende sanitarie e ospedaliere (PNRR Misura 1.1 ASL/AO) | 1 | 141 | 141 | 342 | 838,3 | 1 | sanita 141 |
| `c3-regioni-enti-locali` Regioni, agenzie regionali, comuni e altri enti locali | 2 | 180 | 180 | 273 | 481,2 | 1 | comuni 152, regioni 28 |
| `c4-altri` Università, scuole e altri enti | 3 | 117 | 114 | 194 | 2.036,1 | 3 | societa-pubbliche 79, altre 32, istruzione-ricerca 6 |
| **totale** | | **502** | **497** | | **4.559,7** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2022 13, 2023 142, 2024 220, 2025 237, 2026 105.

Nota: La richiesta parallela a DTD della ripartizione aggregata per servizio (raccomandazione R26) e il listino del PSN stanno nella campagna A (sotto-campagna a2-psn-dtd). Alcuni progetti hanno una clausola di confidenzialità (documenti-psn.csv): il ripiego chiede almeno l'allegato economico.

## Campagna B

**Acquisti con le convenzioni cloud e licenze: ordinativi, piani dei fabbisogni, prodotti e quantità** (`cmp-ict-b-convenzioni-acquisti`, file `config/accesso-civico/campagne/cmp-ict-b-convenzioni-acquisti.yaml`, priorità 3).

**Domanda dell'analisi.** Quanta parte di ciascun contratto derivato è cloud e di quale giurisdizione: per gli Enterprise Agreement Microsoft la quota SaaS/Azure rispetto alle licenze installate (oggi un intervallo 0-100 % su circa 430 M€ generici, approfondimento-psn-ea.md); per IaaS/PaaS e SaaS il prodotto e la quantità; per SPC Cloud lotto 1 e Cloud Toscana i servizi del piano dei fabbisogni.

### Blocco di categoria del modello di richiesta

- **Categoria:** B. Acquisti effettivi tramite convenzioni
- **Destinatari:** enti aderenti (stazione appaltante dei CIG derivati in BDNCP)
- **Riferimento:** CIG derivati con anno; convenzione o accordo quadro e lotto
- **Obiettivo:** sapere che cosa è stato comprato davvero (prodotti, licenze, servizi cloud, quantità), per separare cloud e licenze installate e attribuire la giurisdizione
- **Documenti richiesti:**
  1. Ordinativo di fornitura o contratto attuativo, con gli allegati
  2. Piano dei fabbisogni (e progetto dei fabbisogni approvato)
  3. Elenco dei prodotti, licenze o servizi acquistati con quantità e prezzi unitari
  4. Atti di rinnovo, estensione o modifica
- **Documenti NON richiesti:** fatture integrali e documenti di pagamento; configurazioni tecniche; dati degli utenti (nominativi degli assegnatari delle licenze); atti di gara della centrale di committenza.
- **Ripiego in caso di motivi ostativi** (art. 5-bis): elenco aggregato dei prodotti con quantità e importo per voce.
- **Periodo:** 2020-2026. Modello generico: [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html).

### Criteri di selezione

- CIG derivati in BDNCP (cig_accordo_quadro = un lotto elencato sotto), anni di pubblicazione 2020-2026, importo > 0, ultima versione del CIG
- un CIG già chiesto dalla campagna C (PSN) non si chiede qui; i CIG chiesti qui non si chiedono in D
- una richiesta per ente con al massimo 10 CIG, ordinati per importo; documenti per richiesta: 3 (4 dove c'è il piano dei fabbisogni)
- perimetro dell'accesso civico del programma (perimetro_foia): restano tutte le PA e tutte le società in controllo pubblico, anche fuori da IndicePA (indicepa-expand, MEF 2023); escono con motivo quotate, partecipate di minoranza, gestori e stazioni appaltanti senza prova di controllo pubblico
- solo CIG da 5.000 € (importo_min_cig del programma, decisione di Fabio del 2/12/2026)

Conteggi: fuori anni o importo 0 11; CIG sotto la soglia minima di importo 240; già chiesto in cmp-ict-c-psn-progetti 1.

Fuori calendario (scarti): 144 CIG di 37 enti, cf non in IndicePA né in indicepa-expand 20; gestore di pubblici servizi senza prova di controllo pubblico 4; nessuna prova di controllo pubblico 11; senza PEC in IndicePA 5; società quotata 85; stazione appaltante di IndicePA senza prova di controllo pubblico 17; natura giuridica non determinabile 1; partecipazione pubblica di minoranza 1 (Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) 4; fuori da IndicePA (indicepa-expand) 12; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) 85; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) 17; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `b1-microsoft-ea` Microsoft Enterprise Agreement 6, 7, 8, 9 e ID 2871 | 1 | 411 | 403 | 1.325 | 3.908,1 | 2 | sanita 146, societa-pubbliche 95, comuni 67, centrali 53, regioni 35, altre 15 |
| `b2-iaas-paas` Crediti IaaS/PaaS: AQ Cloud IaaS e PaaS 2 (ID 2746, sei lotti per provider) e AQ ID 2213 lotto 1 | 2 | 126 | 126 | 182 | 790,7 | 1 | centrali 34, societa-pubbliche 33, sanita 26, comuni 14, regioni 10, altre 6, istruzione-ricerca 3 |
| `b3-saas` SaaS: PRINCO (ID 2297 e 2928), ITSM (ID 2453), CRM e marketing (ID 2700) | 2 | 103 | 103 | 144 | 192,2 | 1 | comuni 41, societa-pubbliche 24, centrali 15, sanita 12, altre 5, regioni 5, istruzione-ricerca 1 |
| `b4-spc-cloud-toscana` SPC Cloud lotto 1 (contratto quadro 2016) e Sistema Cloud Toscana | 3 | 343 | 330 | 883 | 675,6 | 2 | sanita 96, comuni 88, societa-pubbliche 58, centrali 39, regioni 31, altre 21, istruzione-ricerca 10 |
| **totale** | | **983** | **648** | | **5.566,7** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 188, 2021 303, 2022 266, 2023 205, 2024 277, 2025 262, 2026 271.

Nota: Proposta: partire con B dopo la risposta di Consip alla campagna A (ordinativi e transato per marchio), che può rendere superflua una parte delle richieste agli enti aderenti. L'EA7 (ID 2441, CIG 9013132FCE) non è ancora nella base dati delle convenzioni (#62): i derivati si prendono da BDNCP.

## Campagna D

**Contratti ICT incerti: determine e contratti non trovati dopo i livelli L0-L6** (`cmp-ict-d-contratti-incerti`, file `config/accesso-civico/campagne/cmp-ict-d-contratti-incerti.yaml`, priorità 4).

**Domanda dell'analisi.** Spostare contratti dal residuo incerto (stati incerto-s6 e incerto-marchio di lavoro/imbuto/stati-finali.csv.gz) a escluso certo o incluso certo, cominciando dai fondi PNRR cloud (Misure 1.1 e 1.2) e dagli importi più alti.

### Blocco di categoria del modello di richiesta

- **Categoria:** D. Altri contratti ICT e cloud
- **Destinatari:** stazioni appaltanti dei contratti incerti (priorità ai fondi PNRR Misure 1.1 e 1.2)
- **Riferimento:** CIG con anno e oggetto
- **Obiettivo:** spostare il contratto dal residuo incerto a escluso certo o incluso certo, sapendo se è cloud e di quale giurisdizione
- **Documenti richiesti:**
  1. Contratto con il capitolato o la descrizione del servizio
  2. Offerta economica aggiudicata o dettaglio delle voci
  3. Documento che indica prodotto o piattaforma e localizzazione dei dati
- **Documenti NON richiesti:** offerte tecniche dei non aggiudicatari; atti già pubblicati (basta il link); configurazioni; dati personali.
- **Ripiego in caso di motivi ostativi** (art. 5-bis): indicazione del prodotto, del fornitore tecnologico e del paese dei dati; in subordine il capitolato con le parti tecniche oscurate.
- **Periodo:** 2020-2026. Modello generico: [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html).

### Criteri di selezione

- voci delle fonti B (residuo imbuto) e C (via 6 ferma a C1) dell'elenco unico dei mancanti del 20/11/2026: CIG già passati per L0-L6 senza documento che citi il CIG
- solo CIG ancora incerti in lavoro/imbuto/stati-finali.csv.gz (incerto-s6, incerto-marchio)
- esclusi i CIG già chiesti in B o C
- una richiesta per ente con al massimo 10 CIG (3 tipi di documento, ciascuno per ogni CIG della lista: decisione di Fabio del 2/12/2026), ordinati per priorità dell'elenco e poi importo
- i CIG PNRR 1.1/1.2 incerti che non sono passati per L0-L6 non si chiedono qui: prima la ricerca in rete, poi il residuo nella campagna E
- perimetro dell'accesso civico del programma (perimetro_foia): restano tutte le PA e tutte le società in controllo pubblico, anche fuori da IndicePA (indicepa-expand, MEF 2023); escono con motivo quotate, partecipate di minoranza, gestori e stazioni appaltanti senza prova di controllo pubblico
- solo CIG da 5.000 € (importo_min_cig del programma, decisione di Fabio del 2/12/2026)

Conteggi: non più incerto in stati-finali 5.314; già chiesto in cmp-ict-c-psn-progetti 924; già chiesto in cmp-ict-b-convenzioni-acquisti 852; CIG sotto la soglia minima di importo 193; pnrr incerti senza L0-L6 (campagna E) 8.282.

Fuori calendario (scarti): 2.248 CIG di 393 enti, gestore di pubblici servizi senza prova di controllo pubblico 890; nessuna prova di controllo pubblico 200; senza PEC in IndicePA 10; società quotata 521; cf non in IndicePA né in indicepa-expand 373; stazione appaltante di IndicePA senza prova di controllo pubblico 172; partecipazione pubblica di minoranza 57; natura giuridica non determinabile 14; ente di diritto privato senza controllo pubblico 2; ente cessato senza successore 8; senza codice fiscale 1 (Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) 890; fuori da IndicePA (indicepa-expand) 214; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) 467; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) 172; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) 57; Hera S.p.A., società quotata (art. 2-bis c. 2 lett. b) 54; art. 2-bis c. 3 (indicepa-expand) 2; (indicepa-expand) 8).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `d1-pnrr-cloud` Fondi PNRR cloud (Misure 1.1 e 1.2) | 1 | 1.507 | 1.506 | 1.723 | 213,6 | 2 | comuni 1463, sanita 29, societa-pubbliche 7, istruzione-ricerca 5, altre 1, centrali 1, regioni 1 |
| `d2-oltre-1m` Importo da 1 M€ | 2 | 246 | 240 | 485 | 5.660,9 | 2 | sanita 77, societa-pubbliche 55, centrali 36, comuni 36, regioni 19, istruzione-ricerca 14, altre 9 |
| `d3-140k-1m` Importo da 140.000 € a 1 M€ (sopra la soglia dell'affidamento diretto di servizi) | 3 | 1.055 | 946 | 3.522 | 1.107,1 | 8 | comuni 325, sanita 232, societa-pubbliche 214, centrali 86, istruzione-ricerca 71, altre 69, regioni 58 |
| `d4-5k-140k` Importo da 5.000 a 140.000 € (tutti, niente campione: decisione di Fabio del 2/12/2026) | 4 | 4.248 | 3.823 | 12.880 | 969,1 | 14 | comuni 2134, societa-pubbliche 653, istruzione-ricerca 537, sanita 348, altre 282, centrali 190, regioni 104 |
| **totale** | | **7.056** | **4.788** | | **7.950,7** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 839, 2021 1.098, 2022 1.494, 2023 2.825, 2024 2.438, 2025 2.320, 2026 1.729.

Gli importi sono quelli lordi dei CIG in BDNCP: alcuni sono massimali o importi da verificare (per esempio un CIG da 2,2 miliardi di «servizi di demand e PMO»), quindi la colonna in euro serve a ordinare, non a misurare.

Nota: Sostituisce, per la parte di contratti, la «campagna 0» cmp-spesa-ict-2026 (9/11/2026). Le priorità dell'elenco vengono da elenco_mancanti.py (criticità x peso del valore).

## Campagna E

**PNRR 1.2 residuo dopo la ricerca: determine e contratti dei progetti PNRR cloud non trovati in rete** (`cmp-ict-e-pnrr-residuo`, file `config/accesso-civico/campagne/cmp-ict-e-pnrr-residuo.yaml`, priorità 5).

**Domanda dell'analisi.** Quale servizio cloud e di quale giurisdizione è stato comprato con i fondi PNRR cloud, per spostare i contratti dal residuo incerto a escluso certo o incluso certo.

### Blocco di categoria del modello di richiesta

- **Categoria:** D. Altri contratti ICT e cloud
- **Destinatari:** stazioni appaltanti dei contratti PNRR cloud incerti (Comuni, soprattutto)
- **Riferimento:** CIG con anno e oggetto; CUP del progetto PNRR se noto
- **Obiettivo:** sapere quale servizio cloud è stato acquistato con i fondi PNRR, da quale fornitore tecnologico e dove sono i dati
- **Documenti richiesti:**
  1. Contratto o ordinativo con il capitolato o la descrizione del servizio
  2. Determina di affidamento con gli allegati tecnici, relativa ai CIG {cig}
  3. Documento che indica prodotto o piattaforma cloud (qualificazione ACN) e localizzazione dei dati
- **Documenti NON richiesti:** offerte tecniche dei non aggiudicatari; atti già pubblicati (basta il link); rendicontazione PNRR e documenti di pagamento; dati personali.
- **Ripiego in caso di motivi ostativi** (art. 5-bis): indicazione del servizio cloud, del fornitore tecnologico e del paese dei dati.
- **Periodo:** 2020-2026. Modello generico: [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html).

### Criteri di selezione

- CIG con misura 1.1 o 1.2 in report/metodo/pnrr-contratti-v3.csv, incerti in lavoro/imbuto/stati-finali.csv.gz (incerto-s6, incerto-marchio), assenti dall'elenco unico dei mancanti (mai passati per L0-L6)
- dopo la ricerca in rete (tools/acquisizione/pnrr12.sh) solo i CIG di lavoro/pnrr12/residuo.csv; prima, numeri provvisori su tutti
- esclusi i CIG già chiesti in C, B o D
- solo CIG da 5.000 € (importo_min_cig del programma, decisione di Fabio del 2/12/2026)
- una richiesta per ente con al massimo 10 CIG (3 tipi di documento, ciascuno per ogni CIG della lista), ordinati per importo
- perimetro dell'accesso civico del programma (perimetro_foia): restano tutte le PA e tutte le società in controllo pubblico

Conteggi: provvisorio 1; candidati PNRR incerti senza L0-L6 8.301; trovati dalla ricerca in rete (non chiesti) 0; CIG sotto la soglia minima di importo 3.063; già chiesto in cmp-ict-b-convenzioni-acquisti 17; già chiesto in cmp-ict-c-psn-progetti 2.

Fuori calendario (scarti): 15 CIG di 12 enti, cf non in IndicePA né in indicepa-expand 11; ente cessato senza successore 3; natura giuridica non determinabile 1 ((indicepa-expand) 3; fuori da IndicePA (indicepa-expand) 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `e1-misura-12-oltre-140k` Misura 1.2, importo da 140.000 € | 1 | 14 | 14 | 15 | 29,8 | 1 | comuni 7, sanita 6, societa-pubbliche 1 |
| `e2-misura-12` Misura 1.2, importo da 5.000 a 140.000 € | 2 | 4.127 | 4.115 | 5.189 | 90,4 | 8 | comuni 3830, istruzione-ricerca 262, sanita 21, societa-pubbliche 13, regioni 1 |
| `e3-misura-11` Misura 1.1 | 3 | 0 | 0 | 0 | 0,0 | 0 |  |
| **totale** | | **4.141** | **4.124** | | **120,3** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2022 375, 2023 3.022, 2024 432, 2025 537, 2026 33.

Nota: Numeri provvisori finché la ricerca in rete non finisce: lavoro/pnrr12/STATO.md e esiti/<data>/acquisizione/pnrr12-avanzamento.json.

## Perimetro dell'accesso civico

L'accesso civico generalizzato vale per le pubbliche amministrazioni e, «in quanto compatibile», per le società in controllo pubblico (art. 2-bis c. 1 e c. 2 d.lgs. 33/2013); per società partecipate di minoranza e gestori di pubblici servizi solo per l'attività di pubblico interesse (c. 3); non per le società quotate. Gli enti si risolvono per codice fiscale in quest'ordine:

1. **IndicePA** (mirror); «Gestori di pubblici servizi» e «Stazioni appaltanti» di IndicePA restano solo con una prova di controllo pubblico;
2. **[indicepa-expand](https://visibilita.51-158-36-151.sslip.io/public/indicepa-expand/)** (progetto visibilita-pa, metodo 0.5.1 del 2/12/2026, copia in `dati/ingressi/indicepa-expand/2026-12r1/`): stazioni appaltanti ANAC assenti da IndicePA che dovrebbero esserci (società in controllo pubblico per il censimento MEF, amministrazioni per categoria, enti pubblici economici); articolazioni ed enti soppressi si **riconducono all'ente di appartenenza o al successore**;
3. **censimento MEF delle partecipazioni 2023**: quota pubblica a catena ≥ 50 % o controllo dichiarato (stessa regola delle [società ICT pubbliche](/rendiconti/societa-ict-pubbliche/)).

Enti con almeno una richiesta, per base: IndicePA 7.319, IndicePA, gestore o stazione appaltante in controllo pubblico 432, fuori IndicePA, indicepa-expand public_control_mef 110, ricondotto all'ente di appartenenza o al successore 52, fuori IndicePA, indicepa-expand public_administration_category 44, fuori IndicePA e indicepa-expand, controllo pubblico MEF 2023 37, fuori IndicePA, indicepa-expand public_economic_entity_category 4, fuori IndicePA e indicepa-expand, società ICT pubblica 2. Enti che non sono semplici voci di IndicePA (società in controllo pubblico, enti ricondotti, enti fuori da IndicePA): **684** (elenco in `enti-fuori-indicepa-o-societa.csv`); 201 non sono in IndicePA e la **PEC va trovata** (316 richieste).

**Esclusioni (accesso civico non applicabile)**, ciascuna registrata come problema (R93 in [raccomandazioni](/progetto/raccomandazioni/)):

| motivo | CIG o voci | enti | importo, M€ |
|---|---|---|---|
| gestore di pubblici servizi senza prova di controllo pubblico | 904 | 103 | 644,8 |
| società quotata | 616 | 32 | 1.093,8 |
| nessuna prova di controllo pubblico | 212 | 42 | 237,2 |
| stazione appaltante di IndicePA senza prova di controllo pubblico | 200 | 48 | 113,2 |
| partecipazione pubblica di minoranza | 59 | 14 | 11,0 |
| natura giuridica non determinabile | 16 | 11 | 1,7 |
| ente cessato senza successore | 11 | 7 | 0,7 |
| ente di diritto privato senza controllo pubblico | 2 | 2 | 0,3 |

**Lacune dei dati** (non esclusioni: l'ente esiste ma non si sa dove scrivere):

| motivo | CIG o voci | enti | importo, M€ |
|---|---|---|---|
| cf non in IndicePA né in indicepa-expand | 414 | 143 | 307,6 |
| senza PEC in IndicePA | 16 | 3 | 102,6 |
| senza codice fiscale | 2 | 1 | 0,0 |

## Code per ente

8.000 enti; richieste per ente: >10: 33, 4-10: 430, 2-3: 1.936, 1: 5.601. Enti in più campagne per combinazione: DE 892, BD 281, BCD 251, CD 127, BDE 41, CDE 32, BCDE 22, ABCD 10, BC 8, CE 7, BE 3, ABD 2, ABCDE 1, ACD 1, AD 1.

| ente | campagne | richieste | A | B | C | D | E | ultimo invio (minimo) | ultimo invio (prudente) |
|---|---|---|---|---|---|---|---|---|---|
| Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb | BCDE | 28 | 0 | 1 | 1 | 24 | 2 | 26/8/2027 | 12/7/2028 |
| Asst Fatebenefratelli Sacco | BCDE | 26 | 0 | 2 | 1 | 22 | 1 | 22/7/2027 | 26/4/2028 |
| Azienda Tutela della Salute Liguria | BCD | 23 | 0 | 2 | 1 | 20 | 0 | 24/6/2027 | 9/2/2028 |
| Consiglio Nazionale delle Ricerche - CNR | BD | 20 | 0 | 1 | 0 | 19 | 0 | 1/7/2027 | 5/6/2028 |
| Arma dei Carabinieri | BCD | 19 | 0 | 4 | 1 | 14 | 0 | 17/6/2027 | 17/3/2028 |
| STATO MAGGIORE ESERCITO UFFICIO GENERALE DEL CENTRO DI RESPONSABILITA' AMMINISTRATIVA "ESERCITO ITALIANO " | BD | 18 | 0 | 3 | 0 | 15 | 0 | 10/6/2027 | 9/2/2028 |
| Ministero della Difesa | BCD | 17 | 0 | 3 | 1 | 13 | 0 | 3/6/2027 | 3/1/2028 |
| Lepida Scpa | BDE | 17 | 0 | 1 | 0 | 8 | 8 | 9/7/2027 | 24/1/2028 |
| Azienda Ospedaliero Universitaria Consorziale Policlinico di Bari | CD | 16 | 0 | 0 | 1 | 15 | 0 | 10/6/2027 | 24/1/2028 |
| ROMA CAPITALE | BCD | 15 | 0 | 4 | 1 | 10 | 0 | 4/5/2027 | 4/8/2027 |
| Comune di Milano | BCD | 14 | 0 | 5 | 1 | 8 | 0 | 5/5/2027 | 4/8/2027 |
| ACI Informatica | BD | 14 | 0 | 3 | 0 | 11 | 0 | 11/5/2027 | 10/9/2027 |
| MINISTERO INTERNO-DIP.VIGILI FUOCO,SOCC.PUBBL.E DIFESA CIVILE | BCD | 13 | 0 | 3 | 1 | 9 | 0 | 4/5/2027 | 4/8/2027 |
| Consip Spa | ABCD | 12 | 3 | 4 | 1 | 4 | 0 | 29/3/2027 | 21/4/2027 |
| Liguria Digitale Spa | BCD | 12 | 0 | 4 | 1 | 7 | 0 | 5/5/2027 | 4/8/2027 |

Elenco completo (una riga per ente, con codice IPA, dominio PEC e date stimate): `esiti/2026-12-02/accesso-civico/campagne/enti.csv`; una riga per richiesta, con i documenti: `richieste.csv.gz`; scarti con motivo: `scarti.csv`.

## Proposte e dubbi per Fabio

1. **Ordine (da decidere più avanti).** Proposta: A e C per prime (A tocca le centrali di committenza; C il valore PSN di cui non si conosce il servizio), B dopo la risposta di Consip ad A (se Consip consegna ordinativi e transato per marchio, molte richieste B diventano inutili), poi D, ed E a ricerca in rete finita.
2. **Il collo di bottiglia è il limite per dominio PEC.** Con tutti i contratti da 5.000 € il limite di 3 invii al giorno per dominio pesa sui gestori PEC condivisi da migliaia di enti: pec.it 1.187 richieste, legalmail.it 1.059 richieste, pec.istruzione.it 628 richieste. Solo pec.it richiede circa 395 giorni di invio. Prova [S] dell'agente (stesse richieste, limite contato per casella dell'ente sui 23 domini con più di 30 richieste): fine il 9/9/2027 invece del 27/9/2028 (scenario minimo). Proposta per Fabio: nella politica di invio di Accesso Civico Online contare il limite per casella sui domini dei gestori PEC condivisi.
3. **Giri allo stesso ente: 7 o 37 giorni?** Per esempio Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb ha 28 richieste (24 in D, già con 10 CIG ciascuna): con 7 giorni l'ultima parte il 26/8/2027, aspettando ogni risposta il 12/7/2028.
4. **Esclusioni da guardare una per una.** Trenitalia (513 CIG) e Rete Ferroviaria Italiana (87) escono come gestori senza prova di controllo pubblico: il censimento MEF non dichiara la catena MEF → FS → controllate, e il gruppo FS emette obbligazioni quotate (società «quotate» per il TUSP, art. 2 lett. p). Invitalia (59 CIG), RAI e Cassa depositi e prestiti escono come quotate per il flag «emittente di strumenti quotati» del MEF: da confermare. ANCI, Infratel Italia e Autostrade dello Stato escono come «stazioni appaltanti» di IndicePA senza prova di controllo pubblico nel censimento MEF: per Infratel (gruppo Invitalia) e Autostrade dello Stato il controllo pubblico è probabile ma non provato dai dati usati (da verificare). Tutte sono registrate come problema (R93).
5. **PEC da trovare.** 201 enti fuori da IndicePA (società in controllo pubblico, enti pubblici economici, amministrazioni come il Museo archeologico nazionale di Taranto) restano in calendario ma senza PEC nota: va cercata sul sito o nel registro delle imprese prima dell'invio, ente per ente.
6. **Campagna E provvisoria.** I numeri di E contano tutti i 8.301 CIG PNRR candidati (di cui 3.063 sotto 5.000 €): la ricerca in rete (`tools/acquisizione/pnrr12.sh`, avviata il 2/12) li ridurrà; stato in `lavoro/pnrr12/STATO.md`.
7. **Testo e richiedente.** Richiedente: Associazione Hermes nella persona del legale rappresentante. Indirizzo pubblico dell'istanza da decidere (forse sotto hermescenter.org). La lista di 10 CIG per richiesta e il limite per tipo di documento sono stati portati nel modello di Accesso Civico Online.

## Come si rifanno i numeri

```console
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py 2026-12-02   # numeri, code, calendario
python3 tools/pagina_campagne_ict.py 2026-12-02                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA, indicepa-expand (run 0.5.1), censimento MEF 2023, società ICT pubbliche e i file BDNCP del mirror (CIG derivati, 12.225 righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.2 | 2/12/2026 | decisioni di Fabio del 2/12 sera: fino a 10 CIG dello stesso ente per richiesta (limite di 5 documenti letto per tipo), tutti i CIG da 5.000 € (D4 in calendario, niente campione), perimetro dell'accesso civico (società in controllo pubblico anche fuori da IndicePA da indicepa-expand e MEF; esclusioni con motivo e R93), campagna E «PNRR residuo dopo la ricerca» con numeri provvisori, richiedente Associazione Hermes; `campagne_accesso_civico_ict.py` 0.2 (#86) |
| 0.1 | 2/12/2026 | prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di richiesta, numeri e calendario stimato da `campagne_accesso_civico_ict.py` 0.1 (#86) |
