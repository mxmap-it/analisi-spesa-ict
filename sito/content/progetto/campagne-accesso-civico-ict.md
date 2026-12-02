---
title: "Campagne di accesso civico sulla spesa ICT"
date: 2026-12-02
description: "Quattro campagne di accesso civico generalizzato, solo sulla spesa ICT: documenti mancanti delle convenzioni, acquisti fatti con le convenzioni, progetti PSN, contratti ICT incerti. Obiettivi, documenti chiesti e non chiesti, richieste ed enti calcolati dai dati, calendario stimato. In preparazione: nessuna richiesta inviata. Versione 0.1."
weight: 47
gruppo: documenti
---

**Stato: in preparazione, versione 0.1 (2/12/2026), #86 e #58.** Nessuna richiesta è stata inviata. Perimetro, testi, calendario e approvazione spettano a Fabio; per la sua decisione del 19/11/2026 le richieste partono solo dopo il rendiconto del risultato parziale (#78). Ciò che segue è una **proposta per Fabio**, con numeri calcolati dai dati.

**Decisione di Fabio del 2/12/2026:** le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT**. Niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)).

Le campagne gireranno sull'istanza di [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/) sul server, con il [modello generico di richiesta](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html) (accesso civico generalizzato, art. 5 c. 2 d.lgs. 33/2013) e, per ogni campagna, il **blocco di categoria** riportato sotto. Lo strumento che le prepara si ferma alla prova a secco: [dall'osservatorio a una campagna](/progetto/accesso-civico-campagne/).

## Le quattro campagne in breve

| | campagna | a quale domanda risponde | destinatari | richieste | enti | documenti chiesti | fine stimata (minimo / prudente) | priorità |
|---|---|---|---|---|---|---|---|---|
| **A** | [Convenzioni e accordi quadro ICT: documenti non pubblicati dalle centrali di committenza](#campagna-a) | Che cosa compra la PA con ciascun lotto | centrali di committenza (Consip, soggetti aggregatori regionali, Presidenza del Consiglio per il PSN) e stazioni appaltanti delle iniziative | 17 | 15 | 66 | 25/1/2027 / 1/3/2027 | 1 |
| **C** | [Polo Strategico Nazionale: piani dei fabbisogni, progetti e contratti di utenza degli enti](#campagna-c) | Quale parte della spesa PSN è infrastruttura in Italia e quale è cloud degli hyperscaler | enti aderenti al PSN (anche con fondi PNRR Misura 1.1) | 444 | 439 | 1.776 | 2/2/2027 / 7/4/2027 | 1 |
| **B** | [Acquisti con le convenzioni cloud e licenze: ordinativi, piani dei fabbisogni, prodotti e quantità](#campagna-b) | Quanta parte di ciascun contratto derivato è cloud e di quale giurisdizione | enti aderenti (stazione appaltante dei CIG derivati in BDNCP) | 869 | 590 | 3.035 | 1/3/2027 / 5/5/2027 | 3 |
| **D** | [Contratti ICT incerti: determine e contratti non trovati dopo i livelli L0-L6](#campagna-d) | Spostare contratti dal residuo incerto | stazioni appaltanti dei contratti incerti (priorità ai fondi PNRR Misure 1.1 e 1.2) | 6.991 (di cui 4.219 fuori calendario) | 4.248 | 20.973 | 23/6/2027 / 4/9/2028 | 4 |
| | **totale** | | | **8.321** | **4.334** | **25.850** | **23/6/2027 / 4/9/2028** | |

Enti contati una volta sola nel totale: 4.334; 685 ricevono richieste da più di una campagna ([code per ente](#code-per-ente)). Un CIG chiesto da una campagna non torna nelle successive (C prima di B, B prima di D).

## Calendario stimato e limiti

Simulazione giorno per giorno dal **11/1/2027** (data ipotetica, nessuna data decisa), con i limiti della [politica di invio](https://hermescenter.github.io/accessociviconline/limiti-di-invio.html) di Accesso Civico Online:

- al massimo **1 richiesta ogni 7 giorni per ente**, contando tutte le campagne;
- al massimo **5 documenti per richiesta**, e un ente compare **una volta per campagna**: oltre i primi 5 documenti servono «giri» successivi (una campagna di Accesso Civico Online per giro);
- al massimo 3 invii al giorno verso lo stesso dominio PEC; rampa 50/200/500 invii al giorno per campagna; casella del richiedente: 100 invii al giorno (default prudente di Accesso Civico Online, da verificare sul contratto del gestore);
- solo lunedì-venerdì 9-12, niente vigilie di festivi né 5-25 agosto.

Due scenari per i giri successivi allo stesso ente: **minimo** (7 giorni, la sola regola della piattaforma) e **prudente** (37 giorni: si aspetta la risposta, 30 giorni per legge, prima del giro successivo).

| scenario | richieste in calendario | primo invio | ultimo invio | settimane | giorni di invio |
|---|---|---|---|---|---|
| minimo | 4.102 | 11/1/2027 | 23/6/2027 | 24 | 112 |
| prudente | 4.102 | 11/1/2027 | 4/9/2028 | 87 | 128 |

Il collo di bottiglia non è la casella ma la **coda dei singoli enti** con molti contratti: un'azienda sanitaria con decine di CIG incerti riceve una richiesta a settimana per mesi. I domini PEC più carichi: pec.it (679), legalmail.it (549), pec.istruzione.it (420), postacert.toscana.it (325), pecveneto.it (274), pec.rupar.puglia.it (249).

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

Conteggi: voci 537; voci escluse: offerta tecnica integrale (non richiesta) 80.

Fuori calendario (scarti): 33 voci di 3 enti, cf escluso 8; tipologia esclusa 25 (Hera S.p.A., società quotata (art. 2-bis c. 2 lett. b) 8; Stazioni Appaltanti 17; Gestori di Pubblici Servizi 8).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | iniziative / voci | valore ICT lordo dei derivati delle iniziative in BDNCP (con importi da verificare), M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `a1-consip-cloud-licenze` Consip: iniziative cloud e licenze (IaaS/PaaS, SaaS, SPC Cloud, Cloud enabling, Microsoft EA, multibrand) | 1 | 1 | 1 | 14 / 58 | 5.830,7 | 1 | societa-pubbliche 1 |
| `a2-psn-dtd` PSN: convenzione, listino, flussi (Presidenza del Consiglio, Dipartimento per la trasformazione digitale) | 1 | 1 | 1 | 1 / 3 | 2.077,9 | 1 | centrali 1 |
| `a3-aggregatori` Soggetti aggregatori regionali e altre centrali pubbliche | 2 | 13 | 13 | 34 / 190 | 860,8 | 1 | regioni 5, comuni 3, societa-pubbliche 3, centrali 2 |
| `a4-consip-altre-ict` Consip: altre iniziative ICT (servizi applicativi, sanità digitale, system management, reti, PC, sicurezza) | 3 | 2 | 1 | 32 / 173 | 45.871,9 | 2 | societa-pubbliche 2 |
| **totale** | | **17** | **15** | | **54.641,3** | | |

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
- gestori di pubblici servizi, stazioni appaltanti e società quotate contati e fuori calendario; le società in controllo pubblico restano (categoria societa-pubbliche)

Conteggi: fuori anni o importo 0 17; documenti già acquisiti 21.

Fuori calendario (scarti): 118 CIG di 83 enti, tipologia esclusa 67; cf non in IndicePA 49; senza PEC in IndicePA 1; senza codice fiscale 1 (Stazioni Appaltanti 18; Gestori di Pubblici Servizi 49).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `c1-centrali` Amministrazioni centrali (PNRR Misura 1.1 PAC) | 1 | 60 | 58 | 119 | 1.072,5 | 3 | centrali 60 |
| `c2-sanita` Aziende sanitarie e ospedaliere (PNRR Misura 1.1 ASL/AO) | 1 | 140 | 140 | 339 | 837,9 | 1 | sanita 140 |
| `c3-regioni-enti-locali` Regioni, agenzie regionali, comuni e altri enti locali | 2 | 180 | 180 | 276 | 481,3 | 1 | comuni 152, regioni 28 |
| `c4-altri` Università, scuole e altri enti | 3 | 64 | 61 | 124 | 1.118,0 | 3 | societa-pubbliche 30, altre 28, istruzione-ricerca 6 |
| **totale** | | **444** | **439** | | **3.509,7** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2022 12, 2023 133, 2024 200, 2025 206, 2026 90.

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
- gestori di pubblici servizi, stazioni appaltanti e società quotate contati e fuori calendario; le società in controllo pubblico restano (categoria societa-pubbliche)

Conteggi: fuori anni o importo 0 11; già chiesto in cmp-ict-c-psn-progetti 1.

Fuori calendario (scarti): 634 CIG di 163 enti, cf non in IndicePA 241; tipologia esclusa 388; senza PEC in IndicePA 5 (Gestori di Pubblici Servizi 281; Stazioni Appaltanti 107).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `b1-microsoft-ea` Microsoft Enterprise Agreement 6, 7, 8, 9 e ID 2871 | 1 | 344 | 335 | 1.169 | 2.576,7 | 4 | sanita 146, comuni 72, centrali 46, regioni 35, societa-pubbliche 34, altre 11 |
| `b2-iaas-paas` Crediti IaaS/PaaS: AQ Cloud IaaS e PaaS 2 (ID 2746, sei lotti per provider) e AQ ID 2213 lotto 1 | 2 | 106 | 106 | 155 | 784,3 | 1 | centrali 30, sanita 28, comuni 16, societa-pubbliche 14, regioni 10, altre 4, istruzione-ricerca 4 |
| `b3-saas` SaaS: PRINCO (ID 2297 e 2928), ITSM (ID 2453), CRM e marketing (ID 2700) | 2 | 97 | 97 | 139 | 142,2 | 1 | comuni 54, centrali 13, sanita 12, societa-pubbliche 7, regioni 6, altre 4, istruzione-ricerca 1 |
| `b4-spc-cloud-toscana` SPC Cloud lotto 1 (contratto quadro 2016) e Sistema Cloud Toscana | 3 | 322 | 311 | 821 | 566,1 | 2 | comuni 111, sanita 95, centrali 34, regioni 32, societa-pubbliche 22, altre 17, istruzione-ricerca 11 |
| **totale** | | **869** | **590** | | **4.069,3** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 175, 2021 261, 2022 229, 2023 164, 2024 262, 2025 240, 2026 237.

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
- una richiesta per ente con al massimo 5 CIG (3 documenti che elencano i CIG), ordinati per priorità dell'elenco e poi importo
- i CIG PNRR 1.1/1.2 incerti che non sono passati per L0-L6 si contano a parte e non si chiedono (prima L0-L6)
- gestori di pubblici servizi, stazioni appaltanti e società quotate contati e fuori calendario; le società in controllo pubblico restano (categoria societa-pubbliche)

Conteggi: non più incerto in stati-finali 5.314; già chiesto in cmp-ict-c-psn-progetti 839; già chiesto in cmp-ict-b-convenzioni-acquisti 753; pnrr incerti senza L0-L6 (non chiesti) 8.281.

Fuori calendario (scarti): 5.835 CIG di 1.260 enti, cf non in IndicePA 2.387; tipologia esclusa 3.384; senza PEC in IndicePA 9; cf escluso 54; senza codice fiscale 1 (Gestori di Pubblici Servizi 2.703; Stazioni Appaltanti 681; Hera S.p.A., società quotata (art. 2-bis c. 2 lett. b) 54).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `d1-pnrr-cloud` Fondi PNRR cloud (Misure 1.1 e 1.2) | 1 | 1.554 | 1.553 | 1.746 | 210,8 | 2 | comuni 1477, istruzione-ricerca 46, sanita 28, centrali 1, regioni 1, societa-pubbliche 1 |
| `d2-oltre-1m` Importo da 1 M€ | 2 | 206 | 191 | 375 | 5.241,0 | 3 | sanita 77, comuni 36, centrali 35, regioni 21, societa-pubbliche 19, istruzione-ricerca 14, altre 4 |
| `d3-140k-1m` Importo da 140.000 € a 1 M€ (sopra la soglia dell'affidamento diretto di servizi) | 3 | 1.012 | 768 | 2.761 | 862,4 | 16 | comuni 341, sanita 312, centrali 95, istruzione-ricerca 94, regioni 72, societa-pubbliche 56, altre 42 |
| `d4-sotto-140k` Importo sotto 140.000 € (proposta: solo un campione, fuori calendario) | 4 | 4.219 | 3.257 | 10.518 | 780,7 | 28 | comuni 2295, istruzione-ricerca 640, sanita 565, altre 233, centrali 220, regioni 143, societa-pubbliche 123 |
| **totale** | | **6.991** | **4.248** | | **7.094,9** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 722, 2021 975, 2022 1.341, 2023 2.716, 2024 2.326, 2025 2.196, 2026 1.551.

Gli importi sono quelli lordi dei CIG in BDNCP: alcuni sono massimali o importi da verificare (per esempio un CIG da 2,2 miliardi di «servizi di demand e PMO»), quindi la colonna in euro serve a ordinare, non a misurare.

Nota: Sostituisce, per la parte di contratti, la «campagna 0» cmp-spesa-ict-2026 (9/11/2026). Le priorità dell'elenco vengono da elenco_mancanti.py (criticità x peso del valore).

## Code per ente

4.334 enti; richieste per ente: >10: 58, 4-10: 390, 2-3: 1.035, 1: 2.851. Enti in più campagne per combinazione: BD 282, BCD 249, CD 135, ABCD 11, BC 5, ABD 1, ACD 1, AD 1.

| ente | campagne | richieste | A | B | C | D | ultimo invio (minimo) | ultimo invio (prudente) |
|---|---|---|---|---|---|---|---|---|
| Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb | BCD | 49 | 0 | 1 | 1 | 47 | 17/6/2027 | 4/9/2028 |
| Asst Fatebenefratelli Sacco | BCD | 46 | 0 | 2 | 1 | 43 | 17/6/2027 | 4/9/2028 |
| Consiglio Nazionale delle Ricerche - CNR | BD | 37 | 0 | 1 | 0 | 36 | 15/4/2027 | 4/10/2027 |
| Azienda Ospedaliero Universitaria Consorziale Policlinico di Bari | CD | 30 | 0 | 0 | 1 | 29 | 28/4/2027 | 24/1/2028 |
| ROMA CAPITALE | BCD | 23 | 0 | 4 | 1 | 18 | 12/4/2027 | 10/11/2027 |
| Universita' degli Studi di Napoli Federico II | BD | 20 | 0 | 1 | 0 | 19 | 19/3/2027 | 19/7/2027 |
| Universita' degli Studi di Padova | BD | 20 | 0 | 1 | 0 | 19 | 8/3/2027 | 5/5/2027 |
| Comune di Milano | BCD | 19 | 0 | 5 | 1 | 13 | 15/3/2027 | 7/5/2027 |
| Azienda Socio Sanitaria Territoriale di Cremona | BCD | 19 | 0 | 1 | 1 | 17 | 8/4/2027 | 4/10/2027 |
| Azienda Ospedaliera Universitaria Integrata Verona | BD | 18 | 0 | 1 | 0 | 17 | 29/3/2027 | 28/6/2027 |
| Liguria Digitale Spa | BCD | 17 | 0 | 5 | 1 | 11 | 1/3/2027 | 10/3/2027 |
| Azienda Socio Sanitaria Territoriale di Lodi | BD | 17 | 0 | 2 | 0 | 15 | 18/3/2027 | 19/7/2027 |
| Universita' degli Studi di Roma La Sapienza | D | 16 | 0 | 0 | 0 | 16 | 25/2/2027 | 24/3/2027 |
| Consip Spa | ABCD | 15 | 3 | 4 | 1 | 7 | 5/4/2027 | 28/5/2027 |
| Presidenza del Consiglio dei Ministri | ABCD | 15 | 1 | 2 | 3 | 9 | 22/2/2027 | 7/4/2027 |

Elenco completo (una riga per ente, con codice IPA, dominio PEC e date stimate): `esiti/2026-12-02/accesso-civico/campagne/enti.csv`; una riga per richiesta, con i documenti: `richieste.csv.gz`; scarti con motivo: `scarti.csv`.

## Proposte e dubbi per Fabio

1. **Ordine.** Proposta: A e C per prime (A tocca 15 centrali di committenza; C il valore PSN di cui non si conosce il servizio), B dopo la risposta di Consip ad A: se Consip consegna ordinativi e transato per marchio, molte richieste B diventano inutili. D per ultima.
2. **Giri allo stesso ente: 7 o 37 giorni?** Per esempio l'Azienda sanitaria dell'Alto Adige ha 49 richieste (47 in D): con 7 giorni l'ultima parte il 17/6/2027, aspettando ogni risposta il 4/9/2028. In alternativa si possono chiedere meno contratti per ente (i primi 5-10 per importo).
3. **Società.** Le società in controllo pubblico (Consip, Sogei, Liguria Digitale e le altre in-house) restano dentro; gestori di pubblici servizi e «stazioni appaltanti» di IndicePA (Trenitalia, Anas e 2.703 CIG di gestori nella sola D) sono fuori, perché l'accesso civico vale solo per le attività di pubblico interesse (art. 2-bis c. 3). Hera è esclusa perché quotata.
4. **Contratti piccoli.** La sotto-campagna D sotto 140.000 € conta 4.219 richieste a 3.257 enti per 780,7 M€: proposta di chiederne solo un campione casuale stratificato e stimare il resto. Oggi è fuori calendario.
5. **PNRR Misura 1.2.** 8.281 CIG PNRR incerti non sono mai passati per i livelli L0-L6 di acquisizione: non si chiedono finché non si è cercato prima in rete (regola dell'imbuto).
6. **Testo.** Il modello generalizzato v1 di Accesso Civico Online stampa i documenti chiesti ma non ancora «documenti non richiesti» e «ripiego»: lo strumento li carica come variabili della pratica; serve una versione del modello che li stampi (proposta da fare nel repository di Accesso Civico Online).
7. **Casella.** Con 100 invii al giorno la casella non è il limite; il contratto del gestore PEC e il richiedente restano da decidere.

## Come si rifanno i numeri

```console
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py 2026-12-02   # numeri, code, calendario
python3 tools/pagina_campagne_ict.py 2026-12-02                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA e i file BDNCP del mirror (CIG derivati, 3.944 righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.1 | 2/12/2026 | prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di richiesta, numeri e calendario stimato da `campagne_accesso_civico_ict.py` 0.1 (#86) |
