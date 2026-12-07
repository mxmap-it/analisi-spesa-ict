---
title: "Campagne di accesso civico sulla spesa ICT"
date: 2026-12-07
description: "Cinque campagne di accesso civico generalizzato, solo sulla spesa ICT: documenti mancanti delle convenzioni, acquisti fatti con le convenzioni, progetti PSN, contratti ICT incerti, residuo dei contratti PNRR cloud dopo la ricerca in rete. Obiettivi, documenti chiesti e non chiesti, richieste ed enti calcolati dai dati, calendario stimato, analisi delle risposte (campi e KPI per campagna). In preparazione: nessuna richiesta inviata. Versione 0.16."
weight: 47
gruppo: documenti
---

**Stato: in preparazione, versione 0.16 (7/12/2026), #86, #58 e #91.** Nessuna richiesta è stata inviata. Perimetro, testi, calendario e approvazione spettano a Fabio; per la sua decisione del 19/11/2026 le richieste partono solo dopo il rendiconto del risultato parziale (#78). Ciò che segue è una **proposta per Fabio**, con numeri calcolati dai dati.

**Decisioni di Fabio del 2/12/2026** ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)):

- le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT**; niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno;
- una richiesta può riguardare **fino a 10 contratti (CIG) dello stesso ente**, con i documenti chiesti per ciascuno: il limite di 5 documenti per richiesta di Accesso Civico Online vale **per tipo di documento**;
- **tutti i contratti da 5.000 €** in su, niente campione sotto 140.000 €;
- restano **tutte le pubbliche amministrazioni e tutte le società in controllo pubblico**, anche fuori da IndicePA; escono, con il motivo registrato come problema, gli enti a cui l'accesso civico non si applica ([perimetro](#perimetro-dellaccesso-civico));
- i contratti PNRR cloud incerti mai cercati in rete si cercano prima con i livelli L0-L6; il residuo è la **campagna E**;
- richiedente: **Associazione Hermes (Hermes Center)**, nella persona del legale rappresentante; indirizzo pubblico dell'istanza ancora da decidere;
- l'ordine delle campagne si decide più avanti: quello sotto è una proposta.

**Decisioni e correzioni di Fabio del 2/12/2026:**

- **nessun limite per gestore o dominio PEC** (decisione di Fabio del 2/12/2026, che chiude la proposta registrata prima per errore come decisione): il limite vale per ente e per casella; un solo scenario di calendario ([calendario](#calendario-stimato-e-limiti));
- **niente inclusioni a mano:** ogni ente entra o esce per un criterio dell'art. 2-bis verificato su fonte primaria ([ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/)): Infratel Italia e Autostrade dello Stato entrano (c. 2 lett. b), ANCI esce (c. 3);
- **l'ambito di ogni ente si decide con analisi documentata pubblicata, non con decisioni puntuali di Fabio** (indicazione di Fabio del 2/12/2026): esiti per società nel [rendiconto sull'ambito soggettivo del Gruppo FS e delle emittenti](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (analisi del progetto, da revisione legale); a Fabio resta il criterio generale;
- **regola della capogruppo con catena provata:** le controllate del Gruppo FS entrano solo se l'elenco delle partecipazioni del bilancio consolidato FS 2025 le riporta come controllate e il codice fiscale è confermato; Trenord (joint venture al 50 %) no;
- **consorzi di bonifica dentro** come enti pubblici economici (art. 2-bis c. 2 lett. a), natura pubblica stabilita dalla legge ([perché prima erano in dubbio](/progetto/ambito-soggettivo-accesso-civico/#consorzi-di-bonifica));
- la **PEC degli enti che ne sono privi** si cerca con una procedura riproducibile, con prova di ogni indirizzo ([PEC da trovare](#pec-degli-enti-che-ne-sono-privi)).

**Decisioni di Fabio del 3/12/2026:**

- **invio 7 giorni su 7, nelle 24 ore**: festivi, vigilie e agosto non sono più esclusi di default (restano opzioni);
- prima campagna con **1 casella di sola ricezione e 3 caselle di invio di gestori diversi**; la taratura misura i limiti inviando a **ritmo costante** (invii distribuiti in modo uniforme nelle 24 ore al valore corrente, poi aumento graduale);
- **vincolo: entro 4 mesi dall'inizio si invia tutto** (tutte le richieste di tutte le campagne). Con la regola attuale non ci si sta: [scenari e criticità](#vincolo-4-mesi), con la scelta per gli enti anomali lasciata a Fabio.

Le campagne gireranno sull'istanza di [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/) sul server, con il [modello generico di richiesta](https://hermescenter.github.io/accessociviconline/legale/modello-richiesta.html) (accesso civico generalizzato, art. 5 c. 2 d.lgs. 33/2013) e, per ogni campagna, il **blocco di categoria** riportato sotto. Lo strumento che le prepara si ferma alla prova a secco: [dall'osservatorio a una campagna](/progetto/accesso-civico-campagne/).

## Le cinque campagne in breve

| | campagna | a quale domanda risponde | destinatari | richieste | enti | documenti chiesti | fine stimata (minimo / prudente) | priorità |
|---|---|---|---|---|---|---|---|---|
| **A** | [Convenzioni e accordi quadro ICT: documenti non pubblicati dalle centrali di committenza](#campagna-a) | Che cosa compra la PA con ciascun lotto | centrali di committenza (Consip, soggetti aggregatori regionali, Presidenza del Consiglio per il PSN) e stazioni appaltanti delle iniziative | 19 | 17 | 73 | 25/1/2027 / 1/3/2027 | 1 |
| **C** | [Polo Strategico Nazionale: piani dei fabbisogni, progetti e contratti di utenza degli enti](#campagna-c) | Quale parte della spesa PSN è infrastruttura in Italia e quale è cloud degli hyperscaler | enti aderenti al PSN (anche con fondi PNRR Misura 1.1) | 511 | 506 | 2.044 | 2/2/2027 / 7/4/2027 | 1 |
| **B** | [Acquisti con le convenzioni cloud e licenze: ordinativi, piani dei fabbisogni, prodotti e quantità](#campagna-b) | Quanta parte di ciascun contratto derivato è cloud e di quale giurisdizione | enti aderenti (stazione appaltante dei CIG derivati in BDNCP) | 1.002 | 660 | 3.480 | 1/3/2027 / 31/3/2027 | 3 |
| **D** | [Contratti ICT incerti: determine e contratti non trovati dopo i livelli L0-L6](#campagna-d) | Spostare contratti dal residuo incerto | stazioni appaltanti dei contratti incerti (priorità ai fondi PNRR Misure 1.1 e 1.2) | 7.438 | 4.878 | 22.314 | 15/1/2028 / 11/6/2030 | 4 |
| **E** | [PNRR 1.2 residuo dopo la ricerca: determine e contratti dei progetti PNRR cloud non trovati in rete](#campagna-e) | Quale servizio cloud e di quale giurisdizione è stato comprato con i fondi PNRR cloud, per spostare i contratti dal residuo incerto a escluso certo o incluso certo. | stazioni appaltanti dei contratti PNRR cloud incerti (Comuni, soprattutto) | 4.119 | 4.102 | 12.357 | 19/7/2027 / 1/11/2027 | 5 |
| | **totale** | | | **13.089** | **8.068** | **40.268** | **15/1/2028 / 11/6/2030** | |

Enti contati una volta sola nel totale: 8.068; 1.697 ricevono richieste da più di una campagna ([code per ente](#code-per-ente)). Un CIG chiesto da una campagna non torna nelle successive (C prima di B, B prima di D, D prima di E).

## Calendario stimato e limiti

Simulazione giorno per giorno dal **11/1/2027** (data ipotetica, nessuna data decisa), con i limiti della [politica di invio](https://hermescenter.github.io/accessociviconline/limiti-di-invio.html) di Accesso Civico Online:

- al massimo **1 richiesta ogni 7 giorni per ente**, contando tutte le campagne;
- al massimo **5 tipi di documento e 10 CIG per richiesta**, e un ente compare **una volta per campagna**: oltre i primi 10 CIG servono «giri» successivi (una campagna di Accesso Civico Online per giro);
- nessun limite per gestore o dominio PEC (decisione di Fabio del 2/12/2026); rampa 50/200/500 invii al giorno per campagna; caselle del richiedente: 3 di invio con tetto di 200 invii al giorno ciascuna a regime [S] (decisione di Fabio D-27: più caselle economiche con limiti misurati, [limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html));
- 7 giorni su 7, senza esclusioni (festivi, vigilie e agosto sono opzioni spente); invii distribuiti nelle 24 ore (decisioni di Fabio D-27 del 2/12/2026 e del 3/12/2026).

Due scenari per i giri successivi allo stesso ente: **minimo** (7 giorni, la sola regola della piattaforma) e **prudente** (37 giorni: si aspetta la risposta, 30 giorni per legge, prima del giro successivo).

| scenario | richieste in calendario | primo invio | ultimo invio | settimane | giorni di invio |
|---|---|---|---|---|---|
| minimo | 13.089 | 11/1/2027 | 15/1/2028 | 53 | 146 |
| prudente | 13.089 | 11/1/2027 | 11/6/2030 | 179 | 215 |

Nello scenario prudente la fine dipende dai giri verso pochi enti (Trenitalia): l'ordine degli invii può spostarla di qualche settimana anche nella direzione opposta a quella attesa.

Il collo di bottiglia non è la casella ma la **coda dei singoli enti** con molti contratti: un'azienda sanitaria con decine di CIG incerti riceve una richiesta a settimana per mesi. I domini PEC più carichi (solo informazione: nessun limite per dominio): pec.it (1.251), legalmail.it (1.121), pec.istruzione.it (624), pec.regione.lombardia.it (458), asmepec.it (418), postacert.toscana.it (393).

## Programmazione: prima richiesta singola, poi una al mese

**Decisione di Fabio del 2/12/2026** ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)): per ogni ente la **prima richiesta riguarda un solo documento**; dopo **30 giorni** parte la seconda con il resto **aggregato** (fino a 10 CIG e 5 tipi di documento per richiesta), poi una al mese finché l'ente ha richieste. Tutte le campagne di uno stesso ente confluiscono nella stessa sequenza: **al massimo una richiesta al mese per ente**. Nessun limite per dominio PEC. Questa programmazione **sostituisce** il calendario della sezione precedente (giri a 7 o 37 giorni), che resta come confronto.

Come si conta (scelte dichiarate, da confermare da Fabio):

- **documento** = un tipo di documento per un contratto (CIG); per la campagna A, che non chiede per CIG, un tipo di documento per un'iniziativa (convenzione o accordo quadro). Una richiesta con 3 tipi e 10 CIG conta 30 documenti;
- **regola del primo documento** (proposta, riproducibile): campagna con priorità più alta secondo ordine_campagne (proposta A, C, B, D, E) fra quelle che hanno richieste per l'ente; nella campagna, la sotto-campagna con priorità più alta e il suo primo giro (lo stesso ordine del calendario); nel giro, il contratto (CIG; per A l'iniziativa) di importo maggiore; per quel contratto, il documento con criticità più alta: il primo dell'elenco documenti_richiesti del modello della campagna (per A la categoria con criticità più alta fra quelle chieste per l'iniziativa);
- i 30 giorni sono **giorni di calendario contati dall'invio** della richiesta precedente (non dalla consegna); con l'invio 7 giorni su 7 (decisione di Fabio del 3/12/2026) non ci sono giorni senza invii; se si attivano le esclusioni opzionali (festivi, vigilie, agosto) si va al primo giorno utile;
- una richiesta appartiene a una sola campagna di [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/) (un ente compare una volta per campagna): le richieste aggregate sono quelle della sezione precedente, senza mescolare campagne; il primo giro perde il documento già chiesto con la singola;
- caselle del richiedente (**decisione di Fabio del 2/12/2026**, D-27 di Accesso Civico Online): 3 caselle PEC economiche di invio più 1 di ricezione; ogni casella di invio parte dalla taratura (50 invii al giorno) e sale fino a 200 al giorno [S] nelle 24 ore ([limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html)); rampa 50/200/500 al giorno per campagna, con le richieste singole di ogni campagna come campagna a sé;
- quando la casella non basta, ogni giorno passa prima l'ente con **più richieste ancora da inviare** (così la coda lunga non slitta), poi l'ordine delle campagne;
- **mese** = 30 giorni dal 11/1/2027 (data ipotetica, nessuna data decisa): mese 1 dal 11/1/2027 al 9/2/2027, e così via.

In Accesso Civico Online la sequenza si ottiene con una campagna di richieste singole per ogni campagna (`ict-<lettera>-singola`, limite `richiesta_singola`) e con le campagne dei giri (limite `prima_richiesta_singola`), tutte con `giorni_fra_richieste_per_ente` = 30 ([politica di invio](https://hermescenter.github.io/accessociviconline/limiti-di-invio.html), spec 04 CAM-R04c e CAM-R04d); `tools/accesso_civico/campagna_aco.py --campagna <id> --singola` prepara la prima.

**Totale:** 8.068 enti, **21.157 PEC** (8.068 singole e 13.089 aggregate; prima erano 13.089), **90.348 documenti** (gli stessi di prima). Nessun ente riceve soltanto la richiesta singola: la prima richiesta di ogni ente chiedeva sempre più di un documento, quindi ogni ente ha almeno una richiesta aggregata dopo la singola.

### Enti per numero di richieste e di documenti

![Enti per numero di richieste](/img/programmazione-mensile/enti-per-richieste.svg)

| richieste per ente | enti | % | richieste |
|---|---|---|---|
| 1 | 0 | 0,0 | 0 |
| 2 | 5.604 | 69,5 | 11.208 |
| 3 | 1.528 | 18,9 | 4.584 |
| 4 | 443 | 5,5 | 1.772 |
| 5 | 148 | 1,8 | 740 |
| 6-10 | 290 | 3,6 | 2.056 |
| 11-20 | 49 | 0,6 | 621 |
| >20 | 6 | 0,1 | 176 |
| **totale** | **8.068** | 100 | **21.157** |

Percentili delle richieste per ente: mediana 2, 75° 3, 90° 4, 95° 5, 99° 9, massimo 54 (media 2,6). Istogramma completo (richieste: enti): 2: 5.604, 3: 1.528, 4: 443, 5: 148, 6: 111, 7: 102, 8: 35, 9: 24, 10: 18, 11: 15, 12: 17, 13: 9, 14: 1, 15: 1, 16: 1, 17: 2, 18: 2, 20: 1, 21: 2, 24: 1, 27: 1, 29: 1, 54: 1.

![Enti per numero di documenti](/img/programmazione-mensile/enti-per-documenti.svg)

| documenti per ente | enti | % | documenti |
|---|---|---|---|
| 1 | 0 | 0,0 | 0 |
| 2-5 | 4.603 | 57,1 | 13.852 |
| 6-10 | 2.092 | 25,9 | 14.355 |
| 11-20 | 605 | 7,5 | 8.664 |
| 21-50 | 441 | 5,5 | 13.751 |
| 51-100 | 204 | 2,5 | 14.408 |
| >100 | 123 | 1,5 | 25.318 |
| **totale** | **8.068** | 100 | **90.348** |

Percentili dei documenti per ente: mediana 3, 75° 6, 90° 18, 95° 42, 99° 134, massimo 1.519 (media 11,2).

**Per categoria di ente:**

| categoria | enti | richieste | documenti | 2 | 3 | 4 | 5 | 6-10 | 11-20 | >20 | mediana / 90° / max richieste | mediana / 90° / max documenti |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| comuni | 5.888 | 14.068 | 36.809 | 4.251 | 1.235 | 277 | 64 | 58 | 3 | 0 | 2 / 3 / 17 | 3 / 12 / 369 |
| sanità | 218 | 1.376 | 15.981 | 7 | 18 | 33 | 32 | 118 | 7 | 3 | 6 / 9 / 29 | 58 / 121 / 730 |
| regioni | 92 | 408 | 3.832 | 27 | 16 | 19 | 8 | 14 | 8 | 0 | 4 / 9 / 12 | 16 / 136 / 227 |
| centrali | 124 | 674 | 7.466 | 22 | 25 | 18 | 9 | 38 | 10 | 2 | 4 / 10 / 21 | 30 / 162 / 542 |
| università e ricerca | 718 | 1.627 | 6.537 | 636 | 44 | 14 | 8 | 14 | 2 | 0 | 2 / 3 / 13 | 3 / 9 / 273 |
| società | 664 | 1.961 | 12.369 | 407 | 130 | 55 | 21 | 41 | 10 | 0 | 2 / 5 / 18 | 6 / 39 / 405 |
| altro | 364 | 1.043 | 7.354 | 254 | 60 | 27 | 6 | 7 | 9 | 1 | 2 / 4 / 54 | 6 / 30 / 1.519 |

**Per campagna** (richieste e documenti di quella campagna nella sequenza di ogni ente, richiesta singola compresa; la colonna «1» conta gli enti con una sola richiesta di quella campagna):

| campagna | enti | singole | aggregate | documenti | 1 | 2 | 3 | 4 | 5 | 6-10 | >10 | prima PEC | ultima PEC | fine precedente (minimo / prudente) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** | 17 | 17 | 19 | 255 | 0 | 16 | 0 | 1 | 0 | 0 | 0 | 11/1/2027 | **11/4/2027** | 25/1/2027 / 1/3/2027 |
| **C** | 506 | 494 | 511 | 3.844 | 10 | 494 | 1 | 1 | 0 | 0 | 0 | 11/1/2027 | **11/5/2027** | 2/2/2027 / 7/4/2027 |
| **B** | 660 | 361 | 1.002 | 8.900 | 136 | 390 | 95 | 33 | 6 | 0 | 0 | 11/1/2027 | **8/9/2027** | 1/3/2027 / 31/3/2027 |
| **D** | 4.878 | 4.089 | 7.438 | 61.818 | 230 | 3.403 | 916 | 198 | 58 | 59 | 14 | 11/1/2027 | **20/5/2031** | 15/1/2028 / 11/6/2030 |
| **E** | 4.102 | 3.107 | 4.119 | 15.531 | 988 | 3.110 | 2 | 1 | 0 | 1 | 0 | 12/1/2027 | **30/4/2029** | 19/7/2027 / 1/11/2027 |

La richiesta singola cade nella campagna più prioritaria dell'ente: D 4.089, E 3.107, C 494, B 361, A 17 enti (lettere della campagna).

### Calendario per mese

![PEC inviate per mese](/img/programmazione-mensile/pec-per-mese.svg)

| mese | dal | al | enti che ricevono una PEC | PEC inviate | di cui singole | documenti richiesti | prime richieste partite (cumulate) |
|---|---|---|---|---|---|---|---|
| 1 | 11/1/2027 | 9/2/2027 | 8.068 | 8.068 | 8.068 | 8.068 | 8.068 |
| 2 | 10/2/2027 | 11/3/2027 | 8.068 | 8.068 | 0 | 26.672 | 8.068 |
| 3 | 12/3/2027 | 10/4/2027 | 2.464 | 2.464 | 0 | 16.245 | 8.068 |
| 4 | 11/4/2027 | 10/5/2027 | 936 | 936 | 0 | 9.251 | 8.068 |
| 5 | 11/5/2027 | 9/6/2027 | 493 | 493 | 0 | 6.997 | 8.068 |
| 6 | 10/6/2027 | 9/7/2027 | 345 | 345 | 0 | 5.991 | 8.068 |
| 7 | 10/7/2027 | 8/8/2027 | 234 | 234 | 0 | 4.175 | 8.068 |
| 8 | 9/8/2027 | 7/9/2027 | 132 | 132 | 0 | 2.714 | 8.068 |
| 9 | 8/9/2027 | 7/10/2027 | 97 | 97 | 0 | 2.162 | 8.068 |
| 10 | 8/10/2027 | 6/11/2027 | 73 | 73 | 0 | 1.704 | 8.068 |
| 11 | 7/11/2027 | 6/12/2027 | 55 | 55 | 0 | 1.338 | 8.068 |
| 12 | 7/12/2027 | 5/1/2028 | 40 | 40 | 0 | 897 | 8.068 |
| 13-54 | 6/1/2028 | 18/6/2031 | da 23 a 1 al mese | 152 | 0 | 4.134 | 8.068 |

Ogni ente riceve al massimo una PEC per mese, quindi «enti» e «PEC» coincidono. Dal mese 13 restano solo gli enti della coda lunga (dettaglio mese per mese in `riepilogo.json`, chiave `per_mese`).

**Caselle e mese delle prime richieste.** Decisione di Fabio del 2/12/2026 (D-27 di Accesso Civico Online): niente casella Legalmail Massiva (450 € + IVA l'anno, troppo costosa); **più caselle PEC economiche**, anche di gestori diversi, con i limiti di ciascuna **misurati** dalla taratura di Accesso Civico Online (ogni casella parte da 2 invii al minuto, 20 all'ora e 50 al giorno e cresce del 25 % dopo ogni giorno «provato», con invii almeno all'80 % del limite, fino al tetto; nella stima il giorno provato si conta sul pool; al primo segnale del gestore torna all'ultimo valore sicuro), più **1 casella di ricezione** che non invia e resta il domicilio per le risposte, e invii distribuiti nelle **24 ore** dei giorni utili. Il tetto a regime è una **stima** [S]: 200 invii al giorno, il limite pubblicato di Postecertifica Base. Nello scenario base (3 caselle di invio) tutte le 8.068 prime richieste partono **entro il mese 1** (giorno più carico: 600 PEC il 26/1/2027, contro un tetto di 600). Il numero di caselle non cambia la fine: la decide la coda degli enti con più richieste. Scenari (stesse richieste e regole, cambiano solo caselle e limiti; `scenari_casella` nel programma):

| scenario | invii al giorno all'avvio | invii al giorno a regime | PEC nel mese 1 | giorno più carico | tutte le prime partite entro il mese | ultima prima richiesta | fine |
|---|---|---|---|---|---|---|---|
| 2 caselle di invio, taratura da 50/giorno | 100 | 400 | 8.068 | 400 | 1 | 4/2/2027 | 20/5/2031 (mese 54) |
| 2 caselle di invio, a regime (200/giorno) | 400 | 400 | 8.068 | 400 | 1 | 3/2/2027 | 20/5/2031 (mese 54) |
| 3 caselle di invio, taratura da 50/giorno | 150 | 600 | 8.068 | 600 | 1 | 1/2/2027 | 20/5/2031 (mese 54) |
| 3 caselle di invio, a regime (200/giorno) | 600 | 600 | 8.068 | 600 | 1 | 31/1/2027 | 20/5/2031 (mese 54) |
| 5 caselle di invio, taratura da 50/giorno | 250 | 1.000 | 8.068 | 1.000 | 1 | 29/1/2027 | 20/5/2031 (mese 54) |
| 5 caselle di invio, a regime (200/giorno) | 1.000 | 1.000 | 8.068 | 1.000 | 1 | 29/1/2027 | 20/5/2031 (mese 54) |
| riferimento 0.8: 1 casella Legalmail Massiva (30/1000/5000), finestra 9-12 | 3.000 | 3.000 | 8.068 | 1.000 | 1 | 29/1/2027 | 20/5/2031 (mese 54) |

Ogni scenario conta 1 casella di ricezione in più, che non invia. «All'avvio» è la capacità del primo giorno con la taratura (50 per casella); «a regime» il tetto dopo la taratura. La riga di riferimento è la proposta della 0.10 (una casella Legalmail Massiva, finestra 9-12), scartata da Fabio per il costo. **Rischi noti dalle condizioni dei gestori**, registrati come informazione nella decisione D-27 di Accesso Civico Online: alcune caselle ordinarie vietano l'uso da software (Poste/Postel «senza l'uso di software automatici», Legalmail ordinaria «programmi software automatizzati»), Aruba vieta di aggirare i limiti con più account, e una sospensione del gestore blocca anche la ricezione: per questo la casella di ricezione è separata e una casella sospesa esce dal pool con un avviso. Dettaglio, fonti e copie con sha256 nell'[analisi di Accesso Civico Online](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html) (0.2). Quali gestori comprare resta una decisione di Fabio.

### Coda lunga: i 20 enti con più richieste

| ente | categoria | campagne | richieste | documenti | mesi | prima PEC | ultima PEC |
|---|---|---|---|---|---|---|---|
| Trenitalia S.p.A. | altro | AD | 54 | 1.519 | 54 | 11/1/2027 | 20/5/2031 |
| Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb | sanità | BCDE | 29 | 730 | 29 | 11/1/2027 | 30/4/2029 |
| Asst Fatebenefratelli Sacco | sanità | BCDE | 27 | 645 | 27 | 11/1/2027 | 1/3/2029 |
| Azienda Tutela della Salute Liguria | sanità | BCD | 24 | 581 | 24 | 11/1/2027 | 1/12/2028 |
| Consiglio Nazionale delle Ricerche - CNR | centrali | BD | 21 | 542 | 21 | 11/1/2027 | 2/9/2028 |
| Arma dei Carabinieri | centrali | BCD | 21 | 463 | 21 | 11/1/2027 | 2/9/2028 |
| STATO MAGGIORE ESERCITO UFFICIO GENERALE DEL CENTRO DI RESPONSABILITA' AMMINISTRATIVA "ESERCITO ITALIANO " | altro | BD | 20 | 464 | 20 | 11/1/2027 | 3/8/2028 |
| Ministero della Difesa | centrali | BCD | 18 | 428 | 18 | 11/1/2027 | 4/6/2028 |
| Lepida Scpa | società | BDE | 18 | 405 | 18 | 11/1/2027 | 4/6/2028 |
| Azienda Ospedaliero Universitaria Consorziale Policlinico di Bari | sanità | CD | 17 | 415 | 17 | 11/1/2027 | 5/5/2028 |
| ROMA CAPITALE | comuni | BCD | 17 | 369 | 17 | 11/1/2027 | 5/5/2028 |
| ACI Informatica | società | BD | 16 | 341 | 16 | 11/1/2027 | 5/4/2028 |
| Comune di Milano | comuni | BCD | 15 | 272 | 15 | 11/1/2027 | 6/3/2028 |
| MINISTERO INTERNO-DIP.VIGILI FUOCO,SOCC.PUBBL.E DIFESA CIVILE | altro | BCD | 14 | 267 | 14 | 11/1/2027 | 5/2/2028 |
| RAI - RADIOTELEVISIONE ITALIANA S.P.A. | altro | BD | 13 | 291 | 13 | 11/1/2027 | 6/1/2028 |
| Consip Spa | società | ABCD | 13 | 279 | 13 | 11/1/2027 | 6/1/2028 |
| Anas Spa | società | ABCD | 13 | 275 | 13 | 11/1/2027 | 6/1/2028 |
| Universita' degli Studi di Padova | università e ricerca | BD | 13 | 273 | 13 | 11/1/2027 | 6/1/2028 |
| Universita' degli Studi di Napoli Federico II | università e ricerca | BD | 13 | 268 | 13 | 11/1/2027 | 6/1/2028 |
| Istituto Poligrafico e Zecca dello Stato S.P.A. | società | BD | 13 | 259 | 13 | 11/1/2027 | 6/1/2028 |

### Fine stimata e confronto

| programmazione | PEC | fine stimata |
|---|---|---|
| precedente, giri allo stesso ente dopo 7 giorni (minimo) | 13.089 | 15/1/2028 |
| precedente, giri dopo 37 giorni (prudente) | 13.089 | 11/6/2030 |
| **prima singola, poi una al mese** | **21.157** | **20/5/2031** (mese 54) |

La fine la decide un solo ente: Trenitalia S.p.A. con 54 richieste (1.519 documenti) riceve l'ultima il 20/5/2031. Senza i 6 enti con più di 20 richieste il programma finirebbe molto prima: il 99 % degli enti ha al massimo 9 richieste, cioè 9 mesi. Proposta per Fabio, già nei dubbi sotto: per gli enti della coda lunga più CIG per richiesta o un canale concordato con l'ente.

Esiti: [CSV per ente](/dati/accesso-civico/programmazione-mensile-enti.csv) (cf, denominazione, categoria, richieste, documenti, mesi, data della prima e dell'ultima richiesta, campagne, documento della richiesta singola); in git `esiti/2026-12-07/accesso-civico/programmazione-mensile/` con `riepilogo.json`, `enti.csv`, `richieste.csv.gz` (una riga per PEC con mese, data, campagna, CIG e testo dei documenti) e i grafici. Si rifà con `nice .venv/bin/python tools/verifiche/programmazione_mensile_aco.py 2026-12-07`.

## Vincolo dei 4 mesi: scenari e criticità {#vincolo-4-mesi}

**Decisione di Fabio del 3/12/2026:** entro **4 mesi** dall'inizio si invia **tutto**, cioè tutte le richieste di tutte le campagne. Con mese = 30 giorni, sono 120 giorni: dal 11/1/2027 al 10/5/2027 (data di inizio ipotetica). Stesse regole di sopra: 7 giorni su 7, senza esclusioni (festivi, vigilie e agosto sono opzioni spente), 3 caselle di invio di gestori diversi più 1 di sola ricezione, taratura da 50 invii al giorno per casella a ritmo costante, rampa per campagna. Calcolo: `tools/verifiche/vincolo_4_mesi_aco.py` 0.2; nessuna richiesta è stata inviata.

**Ritmo costante della taratura, verificato sul software** (decisione di Fabio del 3/12/2026; Accesso Civico Online, [spec 04](https://hermescenter.github.io/accessociviconline/spec/04-campagne-scheduler.html) SCH-R02.6 e LIM-07/LIM-08, [spec 02](https://hermescenter.github.io/accessociviconline/spec/02-pec.html) PEC-R05d, D-29): lo scheduler gira ogni 5 minuti (288 giri nelle 24 ore) e la quota di ogni giro non supera 1,2 × tetto del giorno / 288, dove il tetto è il minimo fra rampa, limite di campagna e capacità del pool; le caselle ricevono gli invii in proporzione alla loro capacità. Con 50 invii al giorno per casella vuol dire circa un invio ogni 29 minuti per casella, tutto il giorno; un avvio a metà giornata o una pausa **non** si recuperano con una raffica. La taratura conta il giorno «provato» sul giorno di calendario (invii ≥ 80 % del limite, senza segnali) e solo allora alza il limite del 25 %; al primo segnale torna all'ultimo valore sicuro. Prima della D-29 la quota del giorno poteva essere recuperata a raffica dopo un avvio tardivo: corretto con test nel commit `123112d` di Accesso Civico Online.

### Situazione attuale: quanto sfora

Con la regola «prima singola, poi una aggregata ogni 30 giorni» un ente riceve al massimo **4 richieste in 4 mesi**: l'ultima richiesta singola parte il giorno 21 (con 3 giorni di margine, la quarta cade entro il giorno 114). Ogni ente con più di 4 richieste sfora: sono gli **enti oltre soglia**.

| | totale | entro il mese 4 | **oltre il mese 4** | % oltre |
|---|---|---|---|---|
| enti | 8.068 | 7.575 | **493** | 6,1 |
| richieste (PEC) | 21.157 | 19.536 | **1.621** | 7,7 |
| documenti | 90.348 | 60.236 | **30.112** | 33,3 |

Gli enti oltre soglia sono 493: pochi enti, ma con 3.593 richieste, 44.591 documenti (49,4 % del totale) e 18.384,8 M€ di CIG su 21.363,6 (86,1 %). Ultimo invio con la regola attuale: **20/5/2031, mese 54**. Per categoria: sanità 160, comuni 125, società 72, centrali 59, regioni 30, università e ricerca 24, altro 23.

| mese | dal | al | enti | PEC | documenti |
|---|---|---|---|---|---|
| 1 | 11/1/2027 | 9/2/2027 | 8.068 | 8.068 | 8.068 |
| 2 | 10/2/2027 | 11/3/2027 | 8.068 | 8.068 | 26.672 |
| 3 | 12/3/2027 | 10/4/2027 | 2.464 | 2.464 | 16.245 |
| 4 | 11/4/2027 | 10/5/2027 | 936 | 936 | 9.251 |
| 5 | 11/5/2027 | 9/6/2027 | 493 | 493 | 6.997 |
| 6 | 10/6/2027 | 9/7/2027 | 345 | 345 | 5.991 |
| 7-54 | 10/7/2027 | 18/6/2031 | da 234 a 1 al mese | 783 | 17.124 |

| categoria | enti | richieste | documenti | enti oltre il mese 4 | richieste oltre | documenti oltre |
|---|---|---|---|---|---|---|
| sanità | 218 | 1.376 | 15.981 | 160 | 536 | 9.831 |
| centrali | 124 | 674 | 7.466 | 59 | 247 | 4.703 |
| società | 664 | 1.961 | 12.369 | 72 | 249 | 4.657 |
| altro | 364 | 1.043 | 7.354 | 23 | 155 | 3.767 |
| comuni | 5.888 | 14.068 | 36.809 | 125 | 253 | 3.483 |
| regioni | 92 | 408 | 3.832 | 30 | 110 | 2.042 |
| università e ricerca | 718 | 1.627 | 6.537 | 24 | 71 | 1.629 |

Il carico non è uniforme: la sanità ha 160 enti oltre soglia su 218. Istogramma delle richieste per ente (richieste: enti): 2: 5.604, 3: 1.528, 4: 443, 5: 148, 6: 111, 7: 102, 8: 35, 9: 24, 10: 18, 11: 15, 12: 17, 13: 9, 14: 1, 15: 1, 16: 1, 17: 2, 18: 2, 20: 1, 21: 2, 24: 1, 27: 1, 29: 1, 54: 1.

### Scenari che rispettano i 4 mesi

Ogni scenario cambia la regola **solo per gli enti oltre soglia**; gli altri 7.575 enti restano come oggi (singola, poi una al mese). Tutti gli scenari sono simulati con le stesse caselle, la taratura e la rampa. **Carico per richiesta [S]:** documenti × 5-15 minuti (trovare l'atto, valutare omissis e limiti dell'art. 5-bis, inviare): ipotesi nostra, non misurata. La [Circolare FOIA 2/2017](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/) (§ 7 lett. d, letta sul testo archiviato, sha256 `3795d479…`) [V] chiede di valutare la ragionevolezza con l'attività di elaborazione, le risorse «da quantificare in rapporto al numero di ore di lavoro per unità di personale» e la rilevanza dell'interesse; ammette il diniego solo per un onere che comprometta il buon andamento, dopo aver proposto al richiedente di ridefinire la domanda, e consente di valutare **l'impatto cumulativo** di più domande dello stesso soggetto in un periodo limitato. Riferimento per «richiesta leggera»: 50 documenti, il massimo per richiesta già deciso da Fabio (10 CIG per 5 tipi).

| scenario | regola per gli enti oltre soglia | richieste | documenti chiesti uno per uno | max richieste per ente | richiesta più pesante (documenti, ore [S]) | richieste oltre 50 documenti | max documenti in 30 giorni per ente | mese dell'ultimo invio | enti oltre il mese 4 o rinviati | documenti oltre o rinviati | importo degli enti oltre soglia chiesto nel dettaglio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **S0 attuale** | prima singola, poi una aggregata ogni 30 giorni, 10 CIG e 5 tipi per richiesta | 21.157 | 90.348 | 54 | 75 (6,2-18,8 h; Consip Spa) | 1 | 75 | 54 | 493 | 30.112 | 100,0 % |
| **S1 (i) aggregazione** | enti oltre soglia: più CIG per richiesta per stare in 4 richieste (per campagna o mescolando le campagne, la soluzione con la richiesta più leggera) | 19.527 | 90.348 | 5 | 759 (63,2-189,8 h; Trenitalia S.p.A.) | 197 | 759 | 5 | 1 | 154 | 100,0 % |
| **S2 (ii) 15 giorni** | enti oltre soglia: una richiesta ogni 15 giorni, 10 CIG per richiesta | 21.157 | 90.348 | 54 | 75 (6,2-18,8 h; Consip Spa) | 1 | 111 | 27 | 97 | 10.235 | 100,0 % |
| **S2b (ii) 7 giorni** | enti oltre soglia: una richiesta ogni 7 giorni (minimo della piattaforma), 10 CIG per richiesta | 21.157 | 90.348 | 54 | 75 (6,2-18,8 h; Consip Spa) | 1 | 160 | 13 | 7 | 1.923 | 100,0 % |
| **S3 (i)+(ii)** | enti oltre soglia: ogni 15 giorni e più CIG per richiesta per stare in 7 richieste (come S1) | 20.812 | 90.348 | 7 | 303 (25,2-75,8 h; Trenitalia S.p.A.) | 87 | 606 | 4 | 0 | 0 | 100,0 % |
| **S4 (iii) tetto** | enti oltre soglia: nei 4 mesi solo i contratti di importo maggiore che entrano in 3 richieste aggregate da 10 CIG; il resto in una fase 2 (fuori dal vincolo) | 19.536 | 62.655 | 4 | 75 (6,2-18,8 h; Consip Spa) | 1 | 75 | 4 | 493 | 27.693 | 73,0 % |
| **S5 (iv) elenco** | enti oltre soglia: singola, poi una richiesta «elenco» (3 documenti già esistenti), poi i contratti di importo maggiore in 2 richieste da 10 CIG | 19.536 | 58.052 | 4 | 75 (6,2-18,8 h; Consip Spa) | 1 | 75 | 4 | 0 | 0 | 66,7 % |
| **S6 (ii)+(iii) 15 giorni e tetto** | enti oltre soglia: ogni 15 giorni, i contratti di importo maggiore in 6 richieste da 10 CIG; il resto in una fase 2 | 20.608 | 78.314 | 7 | 75 (6,2-18,8 h; Consip Spa) | 1 | 111 | 4 | 132 | 12.034 | 97,7 % |
| **S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto** | enti oltre soglia: ogni 15 giorni; singola, «elenco», poi i contratti di importo maggiore in 5 richieste da 10 CIG; gli altri CIG solo nell'elenco | 20.867 | 76.123 | 7 | 75 (6,2-18,8 h; Consip Spa) | 1 | 111 | 4 | 0 | 0 | 96,5 % |

La richiesta da 75 documenti di Consip Spa è della campagna A (documenti per iniziativa, non per CIG) e resta uguale in tutti gli scenari. «Elenco» = una richiesta di **3 documenti che l'ente già detiene** e che elencano i suoi contratti e servizi cloud: piano triennale ICT o piano di migrazione al cloud, inventario dei servizi cloud in uso, registro dei contratti o tabelle dell'art. 1 c. 32 l. 190/2012; i CIG «solo nell'elenco» non hanno una richiesta di documenti propria.

**Pro e contro** (i numeri sono quelli della tabella):

- **S0 attuale.** Pro: carico leggero e prevedibile: una richiesta al mese, al massimo 50 documenti (10 CIG per 5 tipi). Contro: non rispetta il vincolo: gli enti con più di 4 richieste finiscono oltre il mese 4, l'ultimo al mese 54.
- **S1 (i) aggregazione.** Pro: tutto chiesto nel dettaglio, poche richieste per ente. Contro: richieste enormi (fino a 759 documenti, 63,2-189,8 ore di lavoro [S]); 197 richieste oltre 50 documenti: rischio concreto di diniego per manifesta irragionevolezza o di invito a ridefinire l'oggetto (Circolare 2/2017 § 7 lett. d); 593 richieste mescolano campagne, cosa che Accesso Civico Online non prevede (una richiesta, una campagna); il raggruppamento per anno o per tipo di documento cambia la forma, non il carico.
- **S2 (ii) 15 giorni.** Pro: richieste leggere come oggi; motivazione: gli enti con molti contratti hanno uffici acquisti più grandi [S]. Contro: non basta: 97 enti restano oltre il mese 4 (fine al mese 27); fino a 111 documenti in 30 giorni per ente, e la Circolare 2/2017 consente all'ente di valutare l'impatto cumulativo di più domande dello stesso richiedente.
- **S2b (ii) 7 giorni.** Pro: richieste leggere; usa il minimo della piattaforma (7 giorni). Contro: non basta: 7 enti oltre il mese 4 (fine al mese 13); una richiesta a settimana per mesi, fino a 160 documenti in 30 giorni: impatto cumulativo alto.
- **S3 (i)+(ii).** Pro: rispetta il vincolo chiedendo tutto (0 enti fuori). Contro: richieste fino a 303 documenti, 87 oltre 50, fino a 606 documenti in 30 giorni per ente; 553 richieste miste.
- **S4 (iii) tetto.** Pro: richieste leggere, entro il mese 4; resta il 73,0 % dell'importo degli enti oltre soglia. Contro: non rispetta il vincolo: 9.078 CIG di 493 enti rinviati a una fase 2 (1.621 richieste).
- **S5 (iv) elenco.** Pro: rispetta il vincolo con 4 richieste al massimo per ente e richieste leggere; nel dettaglio il 66,7 % dell'importo degli enti oltre soglia. Contro: 11.047 CIG coperti solo dall'«elenco»: se l'ente risponde che i documenti chiesti non esistono, per quei CIG non si ottiene nulla; l'accesso generalizzato riguarda documenti e dati detenuti, l'ente non è tenuto a elaborarne di nuovi [R: Linee guida ANAC 1309/2016 § 4.2, da verificare].
- **S6 (ii)+(iii) 15 giorni e tetto.** Pro: richieste leggere, entro il mese 4; nel dettaglio il 97,7 % dell'importo degli enti oltre soglia. Contro: non rispetta il vincolo: 3.985 CIG di 132 enti rinviati a una fase 2.
- **S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto.** Pro: rispetta il vincolo (0 enti fuori), richieste leggere, al massimo 7 per ente; nel dettaglio il 96,5 % dell'importo degli enti oltre soglia; l'elenco copre gli altri 5.183 CIG. Contro: due richieste al mese agli enti oltre soglia (fino a 111 documenti in 30 giorni): impatto cumulativo da motivare; stessi limiti dell'«elenco» di S5.

**Rispettano il vincolo** (nessun ente oltre il mese 4 né rinviato): S3, S5, S7; di questi senza richieste più pesanti di oggi: S5, S7. **Non lo rispettano:** S1 (1 enti), S2 (97 enti), S2b (7 enti), S4 (493 enti), S6 (132 enti).

**Proposta per Fabio: S7** (intervallo di 15 giorni, richiesta «elenco» e contratti di importo maggiore nel dettaglio, solo per gli enti oltre soglia): tutto parte entro il mese 4, ogni ente riceve al massimo 7 richieste da al massimo 50 documenti (salvo la richiesta A di Consip), e nel dettaglio resta il 96,5 % dell'importo degli enti oltre soglia. L'alternativa più prudente sul carico è **S5** (stesso schema con l'intervallo di 30 giorni: al massimo 4 richieste, una al mese, ma nel dettaglio solo il 66,7 %). S3 rispetta il vincolo solo con richieste da centinaia di documenti. La scelta per gli enti anomali resta a Fabio, caso per caso (sotto).

Esempio concreto (Trenitalia, 505 CIG): oggi 54 richieste fino al mese 54; con S7 7 richieste in 4 mesi (singola, elenco, 5 da 10 CIG con i contratti più grandi) e 472 CIG solo nell'elenco; con S1 4 richieste, ma una da 759 documenti.

### Criticità e anomalie da decidere caso per caso

Per ogni gruppo: i dati e una **proposta per Fabio** di strategia (analisi apposita, richiesta su misura, rendiconto automatico dai dati pubblici).

**1. Trenitalia.** 505 CIG nelle campagne (voci per campagna: A 1, D 505), 382,0 M€, 54 richieste e 1.519 documenti con la regola attuale. Ambito: inclusa con rischio alto di diniego (segue FS Italiane). Dal [rendiconto automatico](/rendiconti/soggetti/trenitalia/): dei suoi 630 CIG ICT nella misura (467,8 M€), 419 per 374,9 M€ sono aggiudicati a **FSTechnology**, società ICT del gruppo; i maggiori sono «contratti applicativi» annuali (tabella dei contratti di importo maggiore nel rendiconto). **Proposta:** S7 con una richiesta su misura al posto dei documenti per CIG: i contratti applicativi con FSTechnology (uno per anno) e l'elenco dei servizi cloud acquistati tramite FSTechnology; rendiconto automatico pubblicato in ogni caso; un diniego per ambito si registra (R93) e chiude la sequenza.

**2. Coda lunga: i 20 enti con più richieste.**

| ente | categoria | campagne | CIG | M€ | richieste oggi | documenti | ultimo mese oggi | S7: richieste | S7: CIG nel dettaglio | S7: CIG solo nell'elenco |
|---|---|---|---|---|---|---|---|---|---|---|
| Trenitalia S.p.A. | altro | AD | 505 | 382,0 | 54 | 1.519 | 54 | 7 | 33 | 472 |
| Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb | sanità | BCDE | 241 | 101,5 | 29 | 730 | 29 | 7 | 23 | 218 |
| Asst Fatebenefratelli Sacco | sanità | BCDE | 214 | 55,4 | 27 | 645 | 27 | 7 | 28 | 186 |
| Azienda Tutela della Salute Liguria | sanità | BCD | 191 | 67,0 | 24 | 581 | 24 | 7 | 31 | 160 |
| Consiglio Nazionale delle Ricerche - CNR | centrali | BD | 180 | 48,3 | 21 | 542 | 21 | 7 | 44 | 136 |
| Arma dei Carabinieri | centrali | BCD | 151 | 147,7 | 21 | 463 | 21 | 7 | 24 | 127 |
| STATO MAGGIORE ESERCITO UFFICIO GENERALE DEL CENTRO DI RESPONSABILITA' AMMINISTRATIVA "ESERCITO ITALIANO " | altro | BD | 154 | 43,7 | 20 | 464 | 20 | 7 | 48 | 106 |
| Ministero della Difesa | centrali | BCD | 140 | 248,6 | 18 | 428 | 18 | 7 | 20 | 120 |
| Lepida Scpa | società | BDE | 135 | 13,8 | 18 | 405 | 18 | 7 | 35 | 100 |
| Azienda Ospedaliero Universitaria Consorziale Policlinico di Bari | sanità | CD | 138 | 20,0 | 17 | 415 | 17 | 7 | 48 | 90 |
| ROMA CAPITALE | comuni | BCD | 118 | 113,8 | 17 | 369 | 17 | 7 | 28 | 90 |
| ACI Informatica | società | BD | 113 | 44,8 | 16 | 341 | 16 | 7 | 27 | 86 |
| Comune di Milano | comuni | BCD | 86 | 94,7 | 15 | 272 | 15 | 7 | 21 | 65 |
| MINISTERO INTERNO-DIP.VIGILI FUOCO,SOCC.PUBBL.E DIFESA CIVILE | altro | BCD | 86 | 111,7 | 14 | 267 | 14 | 7 | 24 | 62 |
| RAI - RADIOTELEVISIONE ITALIANA S.P.A. | altro | BD | 97 | 67,2 | 13 | 291 | 13 | 7 | 44 | 53 |
| Consip Spa | società | ABCD | 49 | 3.310,3 | 13 | 279 | 13 | 7 | 13 | 36 |
| Anas Spa | società | ABCD | 86 | 159,6 | 13 | 275 | 13 | 7 | 32 | 54 |
| Universita' degli Studi di Padova | università e ricerca | BD | 90 | 12,0 | 13 | 273 | 13 | 7 | 29 | 61 |
| Universita' degli Studi di Napoli Federico II | università e ricerca | BD | 89 | 13,1 | 13 | 268 | 13 | 7 | 35 | 54 |
| Istituto Poligrafico e Zecca dello Stato S.P.A. | società | BD | 86 | 98,7 | 13 | 259 | 13 | 7 | 37 | 49 |

**Proposta:** S7 per tutti; per le aziende sanitarie (6 dei primi 20, quasi tutti CIG incerti della campagna D) un'**analisi apposita** prima dell'invio: molti CIG incerti di un'azienda sanitaria sono rinnovi o lotti della stessa gara, e una richiesta per gara al posto che per CIG riduce il carico; per Consip la campagna A resta a sé (centrale di committenza, documenti per iniziativa).

**3. Società «inclusa con rischio alto» e altre società dell'[analisi giuridica](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/).**

| società | conclusione | rischio di diniego | CIG nelle campagne | M€ | richieste oggi | documenti |
|---|---|---|---|---|---|---|
| Trenitalia S.p.A. | inclusa-rischio-alto | alto | 505 | 382,0 | 54 | 1.519 |
| ANAS S.p.A. | inclusa-rischio-alto | alto | 86 | 159,6 | 13 | 275 |
| Rete Ferroviaria Italiana S.p.A. | inclusa-rischio-alto | alto | 96 | 120,0 | 12 | 289 |
| RAI - Radiotelevisione italiana S.p.A. | inclusa-rischio-alto | molto alto | 97 | 67,2 | 13 | 291 |
| FSTechnology S.p.A. | inclusa-rischio-alto | alto | 9 | 63,8 | 4 | 27 |
| Grandi Stazioni Rail S.p.A. | inclusa-rischio-alto | alto | 6 | 18,3 | 4 | 18 |
| TEA - Territorio Energia Ambiente Mantova S.p.A. | inclusa-rischio-alto | alto | 6 | 16,0 | 3 | 18 |
| Veritas S.p.A. | inclusa-rischio-alto | alto | 20 | 8,4 | 6 | 60 |
| SEA - Società Esercizi Aeroportuali S.p.A. | inclusa-rischio-alto | alto | 6 | 5,8 | 4 | 18 |
| Busitalia-Sita Nord S.r.l. | inclusa-rischio-alto | alto | 8 | 1,2 | 3 | 24 |
| Ferservizi S.p.A. | inclusa-rischio-alto | alto | 2 | 1,1 | 2 | 6 |
| AGSM AIM S.p.A. (oggi MAGIS S.p.A.) | inclusa-rischio-alto | alto | 10 | 0,8 | 3 | 30 |
| Ferrovie dello Stato Italiane S.p.A. | inclusa-rischio-alto | alto | 1 | 0,4 | 2 | 3 |
| ESTRA S.p.A. | inclusa-rischio-alto | alto | 2 | 0,2 | 3 | 6 |
| Busitalia Campania S.p.A. | inclusa-rischio-alto | alto | 1 | 0,1 | 2 | 3 |
| FS Engineering S.p.A. (già Italferr S.p.A.) | inclusa-rischio-alto | alto | 1 | 0,1 | 2 | 3 |
| Busitalia Veneto S.p.A. | inclusa-rischio-alto | alto | 1 | 0,1 | 2 | 3 |
| Invitalia S.p.A. (Agenzia nazionale per l'attrazione degli investimenti e lo sviluppo d'impresa) | inclusa | medio | 60 | 41,4 | 11 | 186 |
| ATM - Azienda Trasporti Milanesi S.p.A. | inclusa | basso | 57 | 29,7 | 11 | 173 |
| MM S.p.A. | inclusa | basso | 38 | 22,6 | 7 | 114 |
| CAP Holding S.p.A. | inclusa | basso | 38 | 16,7 | 7 | 114 |
| Infratel Italia S.p.A. | inclusa | medio | 11 | 13,8 | 5 | 34 |
| SMAT - Società Metropolitana Acque Torino S.p.A. | inclusa | basso | 29 | 9,7 | 7 | 87 |
| Autostrade dello Stato S.p.A. | inclusa | basso | 7 | 9,5 | 3 | 26 |
| TPER S.p.A. | inclusa | basso | 4 | 3,2 | 5 | 12 |
| Trenord S.r.l. | esclusa | – | 23 voci escluse | 22,7 | – | – |
| Cassa depositi e prestiti S.p.A. | esclusa | – | 81 voci escluse | 36,8 | – | – |
| Associazione nazionale dei Comuni italiani (ANCI) | esclusa | – | 11 voci escluse | 46,1 | – | – |
| SACE S.p.A. | esclusa | – | 3 voci escluse | 0,9 | – | – |
| Alto Garda Servizi S.p.A. | esclusa | – | 2 voci escluse | 1,7 | – | – |
| Alperia S.p.A. | esclusa | – | 3 voci escluse | 0,5 | – | – |
| Dolomiti Energia Holding S.p.A. | esclusa | – | 2 voci escluse | 0,1 | – | – |
| Aeroporti di Roma S.p.A. | esclusa | – | 39 voci escluse | 10,5 | – | – |

**Proposta:** per le «inclusa con rischio alto» (Gruppo FS, ANAS, Veritas, SEA, AGSM AIM, TEA, ESTRA) la sequenza normale con le basi in subordine già nel blocco «Ambito di applicazione»; per la **RAI** (rischio molto alto: precedente specifico) solo la richiesta singola come prova, e le altre solo se non c'è diniego per ambito; per tutte un **rendiconto automatico** ([RAI](/rendiconti/soggetti/rai/), [Trenitalia](/rendiconti/soggetti/trenitalia/)). Le escluse (CDP, SACE, Alperia, Dolomiti Energia, Alto Garda Servizi, Trenord, Aeroporti di Roma) non ricevono richieste: rendiconto automatico ([CDP](/rendiconti/soggetti/cassa-depositi-e-prestiti/)).

**4. Esclusi dall'accesso civico** (scarti delle campagne, 207 enti; lacune dei dati a parte):

| motivo | enti | voci | M€ |
|---|---|---|---|
| società quotata | 19 | 319 | 269,4 |
| nessuna prova di controllo pubblico | 37 | 202 | 193,9 |
| stazione appaltante di IndicePA senza prova di controllo pubblico | 41 | 159 | 100,2 |
| gestore di pubblici servizi senza prova di controllo pubblico | 77 | 242 | 64,6 |
| partecipazione pubblica di minoranza | 14 | 62 | 12,1 |
| natura giuridica non determinabile | 10 | 15 | 1,7 |
| ente cessato senza successore | 7 | 12 | 0,8 |
| ente di diritto privato senza controllo pubblico | 2 | 2 | 0,3 |

| i 12 esclusi di importo maggiore | motivo | campagne | voci | M€ |
|---|---|---|---|---|
| HERA S.P.A. | società quotata | AD | 67 | 122,5 |
| E-DISTRIBUZIONE SPA | nessuna prova di controllo pubblico | D | 8 | 120,7 |
| ENAV S.P.A. | società quotata | BD | 53 | 46,2 |
| Associazione Nazionale Dei Comuni Italiani | stazione appaltante di IndicePA senza prova di controllo pubblico | BD | 11 | 46,1 |
| 'CASSA DEPOSITI E PRESTITI SOCIETA' PER AZIONI'                  (DENOMINATA ANCHE : 'CDP S.P.A.) | società quotata | BD | 81 | 36,8 |
| POSTE ITALIANE - SOCIETA' PER AZIONI | società quotata | D | 31 | 29,6 |
| Fondimpresa | stazione appaltante di IndicePA senza prova di controllo pubblico | D | 9 | 26,5 |
| TRENORD S.R.L. | nessuna prova di controllo pubblico | D | 23 | 22,7 |
| TERNA-RETE ELETTRICA NAZIONALE SOCIETA' PER AZIONI | nessuna prova di controllo pubblico | D | 26 | 18,8 |
| MILANO SERRAVALLE - MILANO TANGENZIALI S.P.A. | nessuna prova di controllo pubblico | BD | 47 | 13,3 |
| Sistemi Salerno - Servizi Idrici S.p.A. | gestore di pubblici servizi senza prova di controllo pubblico | D | 4 | 10,5 |
| 'AEROPORTI DI ROMA S.P.A'  IN FORMA ABBREVIATA 'ADR S.P.A' | società quotata | D | 39 | 10,5 |

Per le voci della campagna A l'importo è il valore dell'iniziativa (convenzione o accordo quadro, contato una volta), non la spesa dell'ente: per Hera è quasi tutto di un'iniziativa A. In tutte le tabelle degli esclusi (qui e nella sezione «Perimetro») l'importo conta una volta per CIG, anche se il CIG è scartato in più campagne, e una volta per iniziativa A; «voci» conta invece le voci scartate.

**Proposta:** quotate e controllate di quotate (Hera, ENAV, CDP, Poste, Aeroporti di Roma, ENI, IREN, ACEA…): **rendiconto automatico** e, dove la spesa passa per una convenzione o un accordo quadro, accesso civico verso la centrale di committenza o l'amministrazione vigilante; «nessuna prova di controllo pubblico» e «gestore senza prova»: **analisi apposita dell'ambito soggettivo**, perché fra gli esclusi ci sono anomalie evidenti (per esempio l'Archivio centrale dello Stato, istituto del Ministero della cultura [S], da ricondurre all'ente di appartenenza; Croce Rossa Italiana, da classificare); ogni esclusione resta registrata (R93). Elenco completo: `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/esclusi.csv`.

**5. Enti ancora senza PEC:** 41 enti, 91 richieste. I primi per importo: CONINET SOCIETA' PER AZIONI IN BREVE CONINET S.P.A. (9 CIG, 263,1 M€); GRANDI STAZIONI RAIL S.P.A. (6 CIG, 18,3 M€); UNI.CO.G.E. SRL (3 CIG, 13,7 M€); M.O.F. S.C.P.A. - SOCIETA' CONSORTILE PER LA GESTIONE DEL CENTRO AGROALIMENTARE ALL'INGROSSO DI FONDI (2 CIG, 12,1 M€); CONSORTIUM GARR GEST.AMPLIAM.RETE RICERCA (20 CIG, 9,6 M€); IRFIS - FINANZIARIA PER LO SVILUPPO DELLA SICILIA S.P.A (1 CIG, 6,8 M€); FONDO DI ASSISTENZA PER IL PERSONALE DELLA POLIZIA DI STATO (1 CIG, 3,1 M€); HERAMBIENTE S.P.A. (10 CIG, 2,6 M€). **Proposta:** domicilio digitale dal registro delle imprese consultato a mano (INI-PEC chiede un CAPTCHA, che non risolviamo) e registrato come voce `manuale`; in mancanza, la richiesta all'email ordinaria è valida (art. 65 CAD, Circolare 2/2017) ma senza ricevuta di consegna. Elenco: `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/senza-pec.csv`.

### Proposta: rendiconti automatici per soggetto

Per ogni soggetto che si sottrae alla trasparenza (quotate e controllate escluse, società con rischio alto di diniego, enti che non pubblicano) un **rendiconto generato in automatico dai dati già nostri** e ripubblicato a ogni giro: CIG e importi BDNCP nell'imbuto, aggiudicatari, stato e giurisdizione cloud, pubblicità su PVL e Amministrazione trasparente, esito dell'ambito soggettivo con le fonti, posto nelle campagne. Prototipi: [Trenitalia](/rendiconti/soggetti/trenitalia/), [RAI](/rendiconti/soggetti/rai/), [Cassa depositi e prestiti](/rendiconti/soggetti/cassa-depositi-e-prestiti/) ([elenco](/rendiconti/soggetti/)); generatore `tools/verifiche/rendiconti_soggetti.py`, soggetti in `config/rendiconti-soggetti.yaml`. Estensione a tutti i soggetti: [#90](https://github.com/mxmap-it/analisi-spesa-ict/issues/90). Non sostituisce la richiesta: dice che cosa si sa già e che cosa manca.

Esiti: `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/` con `riepilogo.json`, `scenari.csv`, `enti-oltre-soglia.csv` (una riga per ente oltre soglia con l'esito in ogni scenario), `esclusi.csv`, `senza-pec.csv`.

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

Conteggi: voci 537; voci escluse: offerta tecnica integrale (non richiesta) 84.

Fuori calendario (scarti): 8 voci di 1 enti, società quotata 8 (art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) [ambito soggettivo: escludere] 8).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | iniziative / voci | valore ICT lordo dei derivati delle iniziative in BDNCP (con importi da verificare), M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `a1-consip-cloud-licenze` Consip: iniziative cloud e licenze (IaaS/PaaS, SaaS, SPC Cloud, Cloud enabling, Microsoft EA, multibrand) | 1 | 1 | 1 | 14 / 58 | 5.830,7 | 1 | societa-pubbliche 1 |
| `a2-psn-dtd` PSN: convenzione, listino, flussi (Presidenza del Consiglio, Dipartimento per la trasformazione digitale) | 1 | 1 | 1 | 1 / 3 | 2.077,9 | 1 | centrali 1 |
| `a3-aggregatori` Soggetti aggregatori regionali e altre centrali pubbliche | 2 | 15 | 15 | 38 / 211 | 916,8 | 1 | regioni 5, societa-pubbliche 4, comuni 3, centrali 2, altre 1 |
| `a4-consip-altre-ict` Consip: altre iniziative ICT (servizi applicativi, sanità digitale, system management, reti, PC, sicurezza) | 3 | 2 | 1 | 32 / 173 | 45.871,9 | 2 | societa-pubbliche 2 |
| **totale** | | **19** | **17** | | **54.697,3** | | |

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

Fuori calendario (scarti): 13 CIG di 10 enti, stazione appaltante di IndicePA senza prova di controllo pubblico 5; cf non in IndicePA né in indicepa-expand 4; gestore di pubblici servizi senza prova di controllo pubblico 1; nessuna prova di controllo pubblico 1; partecipazione pubblica di minoranza 1; senza codice fiscale 1 (Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: incerto] 5; [ambito soggettivo: incerto] 4; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: includere-pubblico-interesse] 1; fuori da IndicePA (indicepa-expand) [ambito soggettivo: incerto] 1; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) [ambito soggettivo: includere-pubblico-interesse] 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `c1-centrali` Amministrazioni centrali (PNRR Misura 1.1 PAC) | 1 | 65 | 63 | 135 | 1.245,3 | 3 | centrali 65 |
| `c2-sanita` Aziende sanitarie e ospedaliere (PNRR Misura 1.1 ASL/AO) | 1 | 141 | 141 | 344 | 840,5 | 1 | sanita 141 |
| `c3-regioni-enti-locali` Regioni, agenzie regionali, comuni e altri enti locali | 2 | 180 | 180 | 273 | 481,2 | 1 | comuni 152, regioni 28 |
| `c4-altri` Università, scuole e altri enti | 3 | 125 | 122 | 209 | 2.154,9 | 3 | societa-pubbliche 79, altre 40, istruzione-ricerca 6 |
| **totale** | | **511** | **506** | | **4.721,9** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2022 15, 2023 145, 2024 221, 2025 243, 2026 108.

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

Conteggi: fuori anni o importo 0 12; CIG sotto la soglia minima di importo 240; già chiesto in cmp-ict-c-psn-progetti 1.

Fuori calendario (scarti): 72 CIG di 25 enti, cf non in IndicePA né in indicepa-expand 9; gestore di pubblici servizi senza prova di controllo pubblico 4; nessuna prova di controllo pubblico 11; società quotata 30; stazione appaltante di IndicePA senza prova di controllo pubblico 16; natura giuridica non determinabile 1; partecipazione pubblica di minoranza 1 ([ambito soggettivo: incerto] 9; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: includere-pubblico-interesse] 4; fuori da IndicePA (indicepa-expand) [ambito soggettivo: incerto] 12; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) [ambito soggettivo: escludere] 30; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: includere-pubblico-interesse] 6; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: incerto] 10; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) [ambito soggettivo: includere-pubblico-interesse] 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `b1-microsoft-ea` Microsoft Enterprise Agreement 6, 7, 8, 9 e ID 2871 | 1 | 422 | 412 | 1.375 | 4.086,2 | 3 | sanita 146, societa-pubbliche 95, comuni 67, centrali 53, regioni 35, altre 26 |
| `b2-iaas-paas` Crediti IaaS/PaaS: AQ Cloud IaaS e PaaS 2 (ID 2746, sei lotti per provider) e AQ ID 2213 lotto 1 | 2 | 129 | 129 | 191 | 823,5 | 1 | centrali 34, societa-pubbliche 33, sanita 26, comuni 14, regioni 10, altre 9, istruzione-ricerca 3 |
| `b3-saas` SaaS: PRINCO (ID 2297 e 2928), ITSM (ID 2453), CRM e marketing (ID 2700) | 2 | 106 | 106 | 149 | 199,6 | 1 | comuni 41, societa-pubbliche 24, centrali 15, sanita 12, altre 8, regioni 5, istruzione-ricerca 1 |
| `b4-spc-cloud-toscana` SPC Cloud lotto 1 (contratto quadro 2016) e Sistema Cloud Toscana | 3 | 345 | 332 | 891 | 685,7 | 2 | sanita 96, comuni 88, societa-pubbliche 58, centrali 40, regioni 31, altre 22, istruzione-ricerca 10 |
| **totale** | | **1.002** | **660** | | **5.795,0** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 193, 2021 308, 2022 270, 2023 209, 2024 286, 2025 270, 2026 281.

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
- dal 7/12/2026 (#78, 0.3): anche i CIG incerti dal 2024 da 40.000 € in su che non sono nell'elenco unico né PNRR 1.1/1.2 (fonte F, tools/verifiche/incerti_fuori_elenco.py): letti dalla via 6 senza esito o con proposta non controvalidata, marchio incerto fuori dalle convenzioni, residuo entrato dopo l'ingresso L0-L6. Restano fuori quelli con un documento che cita il CIG già archiviato (si legge, non si chiede) e il 2020-2023 (massimali e licenze non verificati)

Conteggi: non più incerto in stati-finali 5.434; già chiesto in cmp-ict-c-psn-progetti 940; già chiesto in cmp-ict-b-convenzioni-acquisti 1.311; CIG sotto la soglia minima di importo 154; pnrr incerti senza L0-L6 (campagna E) 8.282.

Fuori calendario (scarti): 1.250 CIG di 336 enti, nessuna prova di controllo pubblico 190; società quotata 281; cf non in IndicePA né in indicepa-expand 319; partecipazione pubblica di minoranza 60; gestore di pubblici servizi senza prova di controllo pubblico 237; stazione appaltante di IndicePA senza prova di controllo pubblico 138; natura giuridica non determinabile 13; ente di diritto privato senza controllo pubblico 2; ente cessato senza successore 9; senza codice fiscale 1 (fuori da IndicePA (indicepa-expand) [ambito soggettivo: escludere] 43; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) [ambito soggettivo: escludere] 242; [ambito soggettivo: incerto] 230; [ambito soggettivo: escludere] 37; fuori da IndicePA (indicepa-expand) [ambito soggettivo: incerto] 137; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) [ambito soggettivo: includere-pubblico-interesse] 32; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: includere-pubblico-interesse] 218; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: incerto] 129; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) [ambito soggettivo: escludere] 27; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: escludere] 16; [ambito soggettivo: includere-pubblico-interesse] 50; art. 2-bis c. 2 lett. b (MEF 2023, emittente di strumenti quotati) [ambito soggettivo: includere-pubblico-interesse] 39; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) [ambito soggettivo: includere-pubblico-interesse] 5; fuori da IndicePA (indicepa-expand) [ambito soggettivo: includere-pubblico-interesse] 23; art. 2-bis c. 3 (indicepa-expand) [ambito soggettivo: includere-pubblico-interesse] 2; indicepa-expand [ambito soggettivo: escludere] 9; Gestori di Pubblici Servizi (art. 2-bis c. 3, solo attività di pubblico interesse) 3; Stazioni Appaltanti (art. 2-bis c. 3, solo attività di pubblico interesse) 4; art. 2-bis c. 3, solo attività di pubblico interesse (indicepa-expand) 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `d1-pnrr-cloud` Fondi PNRR cloud (Misure 1.1 e 1.2) | 1 | 1.507 | 1.506 | 1.723 | 213,6 | 2 | comuni 1463, sanita 29, societa-pubbliche 7, istruzione-ricerca 5, altre 1, centrali 1, regioni 1 |
| `d2-oltre-1m` Importo da 1 M€ | 2 | 379 | 361 | 924 | 8.052,1 | 3 | sanita 94, societa-pubbliche 77, comuni 65, centrali 53, altre 41, regioni 33, istruzione-ricerca 16 |
| `d3-140k-1m` Importo da 140.000 € a 1 M€ (sopra la soglia dell'affidamento diretto di servizi) | 3 | 1.178 | 1.024 | 4.192 | 1.427,3 | 15 | comuni 340, societa-pubbliche 239, sanita 236, altre 137, centrali 90, istruzione-ricerca 74, regioni 62 |
| `d4-5k-140k` Importo da 5.000 a 140.000 € (tutti, niente campione: decisione di Fabio del 2/12/2026) | 4 | 4.374 | 3.886 | 13.767 | 1.035,5 | 34 | comuni 2132, societa-pubbliche 664, istruzione-ricerca 532, altre 394, sanita 351, centrali 196, regioni 105 |
| **totale** | | **7.438** | **4.878** | | **10.728,5** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2020 936, 2021 1.205, 2022 1.555, 2023 2.883, 2024 2.707, 2025 2.540, 2026 1.934.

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

Conteggi: provvisorio 0; candidati PNRR incerti senza L0-L6 8.301; trovati dalla ricerca in rete (non chiesti) 29; CIG sotto la soglia minima di importo 3.063; già chiesto in cmp-ict-b-convenzioni-acquisti 17.

Fuori calendario (scarti): 15 CIG di 12 enti, cf non in IndicePA né in indicepa-expand 11; ente cessato senza successore 3; natura giuridica non determinabile 1 ([ambito soggettivo: incerto] 11; indicepa-expand [ambito soggettivo: escludere] 3; fuori da IndicePA (indicepa-expand) [ambito soggettivo: incerto] 1).

### Sotto-campagne

| sotto-campagna | priorità | richieste | enti | CIG | importo dei CIG, M€ | giri al massimo | per categoria di ente (richieste) |
|---|---|---|---|---|---|---|---|
| `e1-misura-12-oltre-140k` Misura 1.2, importo da 140.000 € | 1 | 13 | 13 | 14 | 28,3 | 1 | comuni 6, sanita 6, societa-pubbliche 1 |
| `e2-misura-12` Misura 1.2, importo da 5.000 a 140.000 € | 2 | 4.106 | 4.094 | 5.163 | 89,8 | 8 | comuni 3809, istruzione-ricerca 262, sanita 21, societa-pubbliche 13, regioni 1 |
| `e3-misura-11` Misura 1.1 | 3 | 0 | 0 | 0 | 0,0 | 0 |  |
| **totale** | | **4.119** | **4.102** | | **118,2** | | |

Richieste per anno dei CIG (una richiesta può coprire più anni): 2022 375, 2023 3.021, 2024 429, 2025 519, 2026 31.

Nota: Numeri provvisori finché la ricerca in rete non finisce: lavoro/pnrr12/STATO.md e esiti/<data>/acquisizione/pnrr12-avanzamento.json.

## Analisi delle risposte {#analisi-delle-risposte}

**Proposta del 7/12/2026 (#91): nessuna richiesta inviata, nessuna risposta reale.** Decisioni di Fabio del 7/12/2026 ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)): (a) all'inizio le risposte si interpretano **solo con un LLM**, con una pipeline semplice e completa; dopo si scorporano pezzi in software dedicato per ridurre il costo; (b) per ogni campagna si dichiarano le **domande** della richiesta e i **metadati** che le risposte devono arricchire, con un framework configurabile e i **KPI** da estrarre. Il framework sta in Accesso Civico Online ([spec 20](https://hermescenter.github.io/accessociviconline/spec/20-analisi-risposte.html), [guida](https://hermescenter.github.io/accessociviconline/analisi-risposte.html)); qui c'è la configurazione dell'osservatorio.

Come funziona, per ogni risposta: Accesso Civico Online estrae il testo di **tutti** i documenti (anche scansioni, `.p7m`, ZIP), l'LLM dice che documento è e a quale voce e CIG della richiesta corrisponde, poi propone i campi dello schema della campagna con la frase del documento da cui vengono; il **software** controlla citazione, tipo, valori ammessi e CIG. Un valore che non passa non conta. Dinieghi, documenti e casi incerti li rivede una persona.

### Domande e campi per campagna

File: `config/accesso-civico/estrazione/cmp-ict-{a..e}.yaml` (formato `aco.schema-estrazione/1`, soglia di confidenza 0,8).

| campagna | domande | campi | assi dell'imbuto |
|---|---|---|---|
| **A** convenzioni | listino aggiudicato; transato per amministrazione e anno; allegati citati arrivati; lotto | prodotto, marchio, codice, prezzo unitario, unità del prezzo, modello di servizio; amministrazione, codice fiscale, anno, importo transato; allegati ricevuti sì/no, allegati mancanti; lotto, CIG del lotto | marchio → giurisdizione con `config/marchi_cloud.yaml` e `config/lotti_cloud.yaml` (via 1); modello di servizio → cloud |
| **B** acquisti | che cosa, quanto e a che prezzo; cloud o licenze installate, di quale produttore; importo e periodo | prodotto, quantità, prezzo unitario, importo della voce; modello di servizio, fornitore tecnologico (e nome), giurisdizione dichiarata; importo, data di inizio e di fine | modello → cloud; fornitore tecnologico → giurisdizione; giurisdizione dichiarata solo come controllo |
| **C** PSN | servizi attivati e tipologia; fornitore tecnologico e region; importo e piano dei fabbisogni | servizio, tipologia (Housing, Hosting, Private, Hybrid, Secure Public Cloud, Public Cloud PSN Managed, servizi professionali), quantità; fornitore tecnologico, region o data center, paese dei dati; importo del servizio, importo, piano dei fabbisogni sì/no, codice del piano | tipologia → cloud (housing resta incerto: proposta per Fabio); fornitore → giurisdizione (AWS, Azure, Google, Oracle extra-UE; infrastruttura PSN IT) |
| **D** contratti incerti, **E** residuo PNRR | prodotto e cloud sì/no; fornitore tecnologico, produttore o rivenditore; dove sono i dati; importo e durata | prodotto o piattaforma, cloud sì/no, modello di servizio, fornitore tecnologico (e nome), rivenditore o produttore, aggiudicatario, paese e region dei dati, importo, durata in mesi, data di inizio | cloud e modello → cloud; fornitore → giurisdizione; rivenditore → canale (lente secondaria) |

Traduzione dei valori negli assi ([metodo](/progetto/metodo-cloud-provider/#via-l7-documenti-ottenuti-con-laccesso-civico), [formato](/progetto/formato-classificazione/)): la **giurisdizione** è quella del **produttore** (`microsoft`, `amazon`, `google`, `oracle`, `altro_extra_ue` → extra-UE; `altro_ue` → UE; `altro_it`, `psn` → IT; `non_indicato` → incerto), mai del rivenditore né del paese dei dati, che resta informativo; **cloud**: IaaS, PaaS, SaaS e «cloud: sì» → incluso; licenza installata e «cloud: no» → escluso; servizi professionali → incerto.

### KPI

| KPI | come si calcola | chi |
|---|---|---|
| risposte entro 30 giorni | quota delle richieste consegnate con la prima risposta entro 30 giorni | Accesso Civico Online |
| tempo mediano di risposta | giorni dalla consegna alla prima risposta | Accesso Civico Online |
| dinieghi per motivo | quota delle risposte con diniego, per motivo dell'art. 5-bis | Accesso Civico Online |
| parziali con ripiego soddisfatto | quota degli accoglimenti parziali chiusi «parziale, utile» | Accesso Civico Online |
| documenti ottenuti / richiesti | coppie (tipo di documento, CIG) coperte sul totale chiesto | Accesso Civico Online |
| campi sopra soglia | quota dei valori validi con confidenza ≥ 0,8, per campo | Accesso Civico Online |
| enti silenti al riesame | quota dei riesami senza risposta dopo 30 giorni | Accesso Civico Online |
| costo LLM per risposta | euro delle chiamate sul numero di risposte (non pubblico) | Accesso Civico Online |
| euro di incerto risolti | importo dei CIG spostati dall'incerto, per asse e giurisdizione | osservatorio |
| CIG spostati | numero di CIG spostati per campagna e asse | osservatorio |

Tutti per campagna e, dove ha senso, per categoria di ente; si leggono dall'API della campagna e, se la campagna diventa pubblica, dalla sua pagina pubblica.

### Spostamenti proposti nell'imbuto (via L7)

`tools/verifiche/esiti_accesso_civico.py` legge l'esportazione dei metadati (`aco.estrazione-export/1`) e gli stati dell'imbuto e propone, per ogni CIG, lo spostamento sui due assi con la **via «L7 accesso civico»** e il **livello di verifica** (`L7-proposta` se l'ha proposto l'LLM sopra soglia, `L7-confermata` se una persona l'ha confermato in Accesso Civico Online). Valori in conflitto per lo stesso CIG lasciano l'asse incerto; un CIG già certo con una proposta diversa è una **discrepanza** da rivedere. **Nulla si applica all'imbuto ufficiale** finché non ci sono risposte vere.

Prova con un'esportazione **sintetica** (`config/accesso-civico/estrazione/esempio/`, non sono dati): 5 CIG, 3 spostamenti (2 su entrambi gli assi), 1 conflitto di giurisdizione, 1 discrepanza; 2 valori scartati (CIG non attribuibile, confidenza sotto soglia); un CIG assente dagli stati dell'imbuto si segnala e non si sposta. Comando: `python3 tools/verifiche/esiti_accesso_civico.py --esempio` (controlla da sé l'esito atteso).

## Perimetro dell'accesso civico

L'accesso civico generalizzato vale per le pubbliche amministrazioni e, «in quanto compatibile», per le società in controllo pubblico (art. 2-bis c. 1 e c. 2 d.lgs. 33/2013); per società partecipate di minoranza e gestori di pubblici servizi solo per l'attività di pubblico interesse (c. 3); non per le società quotate. Gli enti si risolvono per codice fiscale in quest'ordine:

1. **IndicePA** (mirror); «Gestori di pubblici servizi» e «Stazioni appaltanti» di IndicePA restano solo con una prova di controllo pubblico;
2. **[indicepa-expand](https://visibilita.51-158-36-151.sslip.io/public/indicepa-expand/)** (progetto visibilita-pa/transparency-monitor, run 2026-12r2, metodo 0.5.2, lo stesso del rilascio «IndicePA arricchito 2026-12»; copia in `dati/ingressi/indicepa-expand/2026-12r2/`; dove diverge dall'analisi giuridica dell'ambito soggettivo prevale quest'ultima): stazioni appaltanti ANAC assenti da IndicePA che dovrebbero esserci (società in controllo pubblico per il censimento MEF, amministrazioni per categoria, enti pubblici economici); articolazioni ed enti soppressi si **riconducono all'ente di appartenenza o al successore**;
3. **censimento MEF delle partecipazioni 2023**: quota pubblica a catena ≥ 50 % o controllo dichiarato (stessa regola delle [società ICT pubbliche](/rendiconti/societa-ict-pubbliche/));
4. **nessuna inclusione o esclusione a mano** (correzione di Fabio del 2/12/2026): ANCI, Infratel Italia e Autostrade dello Stato, prima incluse a mano, ora passano per il punto 5 come ogni altro ente;

5. **[analisi dell'ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/)** (0.6; criterio dell'art. 2-bis verificato su fonte primaria; emittenti di obbligazioni secondo la verifica dei titoli; esiti per società dal [rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): degli enti scartati dalle regole automatiche entrano quelli che l'analisi classifica «includere» o «includere-ente-di-appartenenza» (ente-pubblico-economico 30, societa-controllo-pubblico 24, articolazione-pa 9, pa 1 enti: soprattutto consorzi di bonifica, enti pubblici economici dell'art. 2-bis c. 2 lett. a per legge, e le società non più «quotate»: gruppo FS (controllate con catena provata nel bilancio consolidato FS), RAI, Invitalia, società locali (Gruppo FS, RAI, Veritas, SEA, AGSM AIM, TEA ed ESTRA con rischio alto di diniego), e gli uffici con codice fiscale proprio verso l'ufficio che detiene gli atti; gli altri esiti («solo attività di pubblico interesse», «incerto») restano scarti, con l'esito annotato nel motivo in `scarti.csv`.

Enti con almeno una richiesta, per base: IndicePA 7.308, IndicePA, gestore o stazione appaltante in controllo pubblico 442, fuori IndicePA, indicepa-expand public_control_mef 112, ambito soggettivo: includere 64, ricondotto all'ente di appartenenza o al successore 52, fuori IndicePA, indicepa-expand public_administration_category 46, fuori IndicePA e indicepa-expand, controllo pubblico MEF 2023 38, fuori IndicePA, indicepa-expand public_economic_entity_category 4, fuori IndicePA e indicepa-expand, società ICT pubblica 2. Enti che non sono semplici voci di IndicePA (società in controllo pubblico, enti ricondotti, enti fuori da IndicePA): **763** (elenco in `enti-fuori-indicepa-o-societa.csv`); la PEC di 195 enti viene dalla [ricerca delle PEC](#pec-degli-enti-che-ne-sono-privi) (L3-sito [V] 73, L1-indicepa [V] 51, L4-ricerca-web [V] 22, L3-sito [R] 17, L4-ricerca-web [R] 8, recapito successore [R] 6, recapito aoo [V] 5, L1-indicepa [R] 4, recapito aoo [R] 3, recapito ente [R] 3, recapito ente_padre [R] 2, recapito ente [V] 1); per **41** la **PEC manca ancora** (50 richieste).

**Esclusioni (accesso civico non applicabile)**, ciascuna registrata come problema (R93 in [raccomandazioni](/progetto/raccomandazioni/)):

| motivo | voci | CIG distinti (A: iniziative) | enti | importo, M€ (una volta per CIG o iniziativa) |
|---|---|---|---|---|
| società quotata | 319 | 293 | 19 | 269,4 |
| gestore di pubblici servizi senza prova di controllo pubblico | 242 | 237 | 77 | 64,6 |
| nessuna prova di controllo pubblico | 202 | 196 | 37 | 193,9 |
| stazione appaltante di IndicePA senza prova di controllo pubblico | 159 | 150 | 41 | 100,2 |
| partecipazione pubblica di minoranza | 62 | 61 | 14 | 12,1 |
| natura giuridica non determinabile | 15 | 15 | 10 | 1,7 |
| ente cessato senza successore | 12 | 12 | 7 | 0,8 |
| ente di diritto privato senza controllo pubblico | 2 | 2 | 2 | 0,3 |

**Lacune dei dati** (non esclusioni: l'ente esiste ma non si sa dove scrivere):

| motivo | voci | CIG distinti (A: iniziative) | enti | importo, M€ (una volta per CIG o iniziativa) |
|---|---|---|---|---|
| cf non in IndicePA né in indicepa-expand | 343 | 334 | 140 | 116,2 |
| senza codice fiscale | 2 | 1 | 1 | 0,0 |

## PEC degli enti che ne sono privi

Decisione di Fabio del 2/12/2026: per gli enti delle campagne fuori da IndicePA o senza PEC in IndicePA la PEC si cerca con una procedura **riproducibile e ripetibile** (`tools/accesso_civico/pec_enti.py` 0.1), con una prova per ogni indirizzo. Le fonti, in ordine; si scende al livello successivo solo per chi non ha ancora una PEC verificata:

1. **L1, IndicePA** (mirror): codice fiscale dell'ente; codice fiscale di un'unità di fatturazione elettronica o NSO → PEC dell'unità organizzativa (per esempio il Museo archeologico nazionale di Taranto è un'unità del Ministero della cultura con il proprio codice fiscale);
2. **L2, INI-PEC e registro delle imprese**: le ricerche pubbliche richiedono un CAPTCHA, che non si risolve (AGENTS.md § 3); se ne archivia la pagina come evidenza (`https://www.inipec.gov.it/cerca-pec` sha256 `63ae0490cff7…`, `https://www.registroimprese.it/ricerca-libera-imprese` sha256 `61c92e740696…`) e nessuna ricerca per ente;
3. **L3, sito istituzionale** (indicato da indicepa-expand o trovato con la ricerca web): home e fino a 8 pagine dello stesso sito (contatti, chi siamo, note legali, Amministrazione o Società trasparente, accesso civico), con robots.txt rispettato salvo le sezioni Amministrazione trasparente, ≥ 5 s fra richieste, niente login né CAPTCHA;
4. **L4, ricerca web** registrata a mano in `config/accesso-civico/pec-ricerca-web.yaml` (query, data, URL): lo strumento riscarica e archivia l'URL e tiene la PEC solo se compare nella pagina archiviata.

Ogni pagina letta è archiviata (sha256). **[V] verificata**: PEC di IndicePA per il codice fiscale dell'ente o della sua unica unità, oppure letta sul sito ufficiale dell'ente (codice fiscale o partita IVA dell'ente nelle pagine del sito, o sito abbinato per codice fiscale da indicepa-expand) accanto all'etichetta «PEC» o con un dominio di gestore PEC. **[R] riferita**: tutto il resto; si controlla a mano prima dell'invio.

| | enti |
|---|---|
| bersagli (fuori da IndicePA o senza PEC in IndicePA) | 222 |
| PEC trovate | **179** ([V] 148, [R] 31) |
| di cui L3-sito [V] | 74 |
| di cui L1-indicepa [V] | 51 |
| di cui L4-ricerca-web [V] | 23 |
| di cui L3-sito [R] | 18 |
| di cui L4-ricerca-web [R] | 9 |
| di cui L1-indicepa [R] | 4 |
| **ancora mancanti** | **43** (63 richieste) |

Esiti delle visite ai siti: nessuna-pec 40, robots-escluso 9, pec-candidata 166, blocco 10, errore 12. Tabella usata dalle campagne: `dati/accesso-civico/pec-enti.csv` (una riga per ente, con URL, data, sha256, livello, metodo e attendibilità); tutti i bersagli con l'esito: `esiti/2026-12-02/accesso-civico/pec/esiti.csv`. INI-PEC e registro delle imprese non consultabili senza CAPTCHA sono una richiesta in [raccomandazioni](/progetto/raccomandazioni/) (R94).

### Recapiti: unità IndicePA, ente padre, successore

Sopra la ricerca delle PEC, `tools/verifiche/recapiti_pec.py` 0.1 sceglie per ogni ente il **recapito** a cui mandare l'istanza e lo scrive in `config/accesso-civico/recapiti-pec.csv` (codice fiscale, denominazione, PEC, tipo, URL della fonte, sha256, data, livello, note), che le campagne usano quando manca la PEC IndicePA; nella colonna `pec_fonte` delle richieste il recapito compare come «recapito <tipo> [V/R]». Le strade, in ordine:

1. **voci curate** (`config/accesso-civico/recapiti-pec-voci.yaml`), con la PEC riletta da IndicePA o da una pagina archiviata: uffici dello Stato che hanno un proprio codice fiscale ma in IndicePA compaiono solo come AOO del ministero (Scuola nazionale dell'amministrazione, Istituto centrale per gli archivi, Comando interforze cyber), **successori** di enti soppressi (ANPAL → Ministero del lavoro: il dominio `pec.anpal.gov.it` non ha più record MX) ed **enti di appartenenza** (centrale di committenza → Comune);
2. la ricerca delle PEC qui sopra (L1-L4);
3. AOO o UO di IndicePA con denominazione identica [R];
4. indirizzi che IndicePA registra con tipo «Altro» ma su un dominio servito da un gestore PEC [R].

Controlli su ogni indirizzo: sintassi, record MX del dominio, **gestore PEC noto** (il dominio MX serve almeno 3 dei 400 domini PEC più frequenti di IndicePA: actalis.it, aruba.it, it.net, legalmail.it, pec-email.com, postecert.it, sicurezzapostale.it, telecompost.it). Nessuna email di prova.

| | enti |
|---|---|
| bersagli (ricerca delle PEC più scarti «ente di appartenenza» e voci curate) | 231 |
| con recapito | **197** ([V] 154, [R] 43) |
| di cui pec_enti L3-sito, ente [V] | 74 |
| di cui pec_enti L1-indicepa, uo [V] | 43 |
| di cui pec_enti L4-ricerca-web, ente [V] | 22 |
| di cui pec_enti L3-sito, ente [R] | 18 |
| di cui pec_enti L4-ricerca-web, ente [R] | 9 |
| di cui pec_enti L1-indicepa, ente [V] | 8 |
| di cui voce ipa, aoo [V] | 5 |
| di cui pec_enti L1-indicepa, uo [R] | 4 |
| di cui voce ipa, successore [R] | 3 |
| di cui voce url, successore [R] | 3 |
| di cui voce ipa, aoo [R] | 3 |
| di cui voce url, ente [V] | 2 |
| di cui voce ipa, ente_padre [R] | 1 |
| di cui voce url, ente_padre [R] | 1 |
| di cui ipa-altro, ente [R] | 1 |
| **senza recapito** | **34** (43 richieste) |

Gli uffici «includere-ente-di-appartenenza» dell'ambito soggettivo (articolazioni di una PA con codice fiscale proprio) **entrano dalla 0.8**: la richiesta è intestata all'ente di appartenenza e va all'ufficio che detiene gli atti di gara, alla PEC della sua AOO in IndicePA (art. 5 c. 3 lett. a d.lgs. 33/2013; [analisi](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/#uffici)); i recapiti [R] si controllano a mano prima dell'invio. Senza recapito, con il motivo: `esiti/2026-12-02/accesso-civico/recapiti/mancanti.csv`; tutti i candidati con i controlli: `candidati.csv`. In IndicePA 54 amministrazioni su 23.779 non hanno un indirizzo di tipo PEC; 6 di queste hanno una PEC registrata come «Altro» (raccomandazione ad AgID R95).

## Code per ente

8.068 enti; richieste per ente: >10: 40, 4-10: 453, 2-3: 1.971, 1: 5.604. Enti in più campagne per combinazione: DE 892, BD 290, BCD 258, CD 131, BDE 40, CDE 32, BCDE 21, ABCD 10, BC 7, CE 6, AD 3, BE 3, ABD 2, ABCDE 1, ACD 1.

| ente | campagne | richieste | A | B | C | D | E | ultimo invio (minimo) | ultimo invio (prudente) |
|---|---|---|---|---|---|---|---|---|---|
| Trenitalia S.p.A. | AD | 53 | 1 | 0 | 0 | 52 | 0 | 15/1/2028 | 11/6/2030 |
| Azienda Sanitaria dell'Alto Adige - Suedtiroler Sanitaetsbetrieb | BCDE | 28 | 0 | 1 | 1 | 24 | 2 | 19/7/2027 | 10/6/2028 |
| Asst Fatebenefratelli Sacco | BCDE | 26 | 0 | 2 | 1 | 22 | 1 | 5/7/2027 | 4/4/2028 |
| Azienda Tutela della Salute Liguria | BCD | 23 | 0 | 2 | 1 | 20 | 0 | 15/6/2027 | 22/1/2028 |
| Arma dei Carabinieri | BCD | 20 | 0 | 4 | 1 | 15 | 0 | 24/5/2027 | 5/3/2028 |
| Consiglio Nazionale delle Ricerche - CNR | BD | 20 | 0 | 1 | 0 | 19 | 0 | 29/5/2027 | 25/4/2028 |
| STATO MAGGIORE ESERCITO UFFICIO GENERALE DEL CENTRO DI RESPONSABILITA' AMMINISTRATIVA "ESERCITO ITALIANO " | BD | 19 | 0 | 3 | 0 | 16 | 0 | 18/5/2027 | 15/1/2028 |
| Ministero della Difesa | BCD | 17 | 0 | 3 | 1 | 13 | 0 | 3/5/2027 | 15/12/2027 |
| Lepida Scpa | BDE | 17 | 0 | 1 | 0 | 8 | 8 | 3/5/2027 | 1/11/2027 |
| ROMA CAPITALE | BCD | 16 | 0 | 4 | 1 | 11 | 0 | 26/4/2027 | 20/7/2027 |
| Azienda Ospedaliero Universitaria Consorziale Policlinico di Bari | CD | 16 | 0 | 0 | 1 | 15 | 0 | 26/4/2027 | 24/11/2027 |
| ACI Informatica | BD | 15 | 0 | 3 | 0 | 12 | 0 | 19/4/2027 | 19/8/2027 |
| Comune di Milano | BCD | 14 | 0 | 5 | 1 | 8 | 0 | 12/4/2027 | 27/7/2027 |
| MINISTERO INTERNO-DIP.VIGILI FUOCO,SOCC.PUBBL.E DIFESA CIVILE | BCD | 13 | 0 | 3 | 1 | 9 | 0 | 6/4/2027 | 21/7/2027 |
| Consip Spa | ABCD | 12 | 3 | 4 | 1 | 4 | 0 | 29/3/2027 | 21/4/2027 |

Elenco completo (una riga per ente, con codice IPA, dominio PEC e date stimate): `esiti/2026-12-07/accesso-civico/campagne/enti.csv`; una riga per richiesta, con i documenti: `richieste.csv.gz`; scarti con motivo: `scarti.csv`.

## Proposte e dubbi per Fabio

1. **Ordine (da decidere più avanti).** Proposta: A e C per prime (A tocca le centrali di committenza; C il valore PSN di cui non si conosce il servizio), B dopo la risposta di Consip ad A (se Consip consegna ordinativi e transato per marchio, molte richieste B diventano inutili), poi D, ed E a ricerca in rete finita.
2. **Limite per dominio PEC: deciso (Fabio, 2/12/2026), nessun limite.** Fine stimata 15/1/2028 (minimo) / 11/6/2030 (prudente). Il ritmo dipende dalla rampa e dalla casella del richiedente (decisione D-27: 3 caselle economiche di invio, tetto a regime 200 al giorno ciascuna [S], con la taratura all'avvio; [limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html)). Gestore più carico: pec.it riceve 1.251 richieste in tutto, distribuite nel calendario.
3. **Giri allo stesso ente: superato dalla decisione di Fabio del 2/12/2026** (prima richiesta singola, poi una al mese: [programmazione](#programmazione-prima-richiesta-singola-poi-una-al-mese)). Prima la scelta era fra 7 e 37 giorni: per esempio Trenitalia S.p.A. ha 53 richieste (52 in D, già con 10 CIG ciascuna): con 7 giorni l'ultima parte il 15/1/2028, aspettando ogni risposta il 11/6/2030.
4. **Emittenti di obbligazioni: decide la verifica dei titoli (0.4).** Per decisione di Fabio del 2/12 una società è «quotata» solo se ha ancora in circolazione titoli emessi entro il 31/12/2015 (31/12/2021 per il comparto energetico) su un mercato regolamentato ([ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/) 0.2, con ISIN, date e prove). FS Italiane ha rimborsato nel 2020-2021 i titoli del 2013: entrano FS, Trenitalia (506 CIG), RFI (86) e le altre società del gruppo; entrano anche RAI (titolo del 2015 rimborsato nel 2020), Invitalia (primo titolo nel 2017) e 10 società locali. Restano escluse CDP (titoli 2006 e 2013 fino al 2028-2029), SACE (perpetuo del 2015), Alto Garda Servizi, Alperia e Dolomiti Energia. **Rischio:** RAI e Veritas sono state trattate come quotate dal giudice o si dichiarano tali anche dopo il rimborso; il criterio è una lettura da sottoporre agli avvocati (R93). Le sole 53 richieste a Trenitalia (10 CIG ciascuna, una ogni 7 o 37 giorni) portano la fine stimata al 15/1/2028 / 11/6/2030: proposta per Fabio, più CIG per richiesta o un canale concordato con Trenitalia. Infratel Italia e Autostrade dello Stato, prima escluse come «stazioni appaltanti» senza prova di controllo pubblico, entrano per il c. 2 lett. b verificato su fonti primarie (ambito soggettivo 0.3); ANCI resta fuori (c. 3). Herambiente, Iren Energia e Ireti entrano per «controllo congiunto per effetto di norme di legge» dichiarato nel censimento MEF, ma sono controllate da società quotate (Hera, Iren): da confermare con l'analisi dell'ambito soggettivo. Tutte le esclusioni sono registrate come problema (R93).
5. **PEC ancora mancanti e PEC [R].** 41 enti restano in calendario senza PEC; le PEC [R] (riferite: unità IndicePA scelta fra più unità con lo stesso codice fiscale, sito non confermato, atti di terzi) vanno controllate a mano prima dell'invio. Proposta per Fabio: per i residui, una consultazione a mano del registro delle imprese (visura) o una telefonata all'ente, registrata come voce `manuale`.
6. **Campagna E definitiva** (ricerca in rete finita il 4/12/2026). Dei 8.301 CIG PNRR candidati la ricerca L3-L4 ne ha provati 8.049 e trovati in una pagina 2.134, ma solo 29 hanno un documento che cita il CIG ed escono; degli altri 3.063 sono sotto 5.000 € e 17 sono già chiesti in B, 15 hanno un ente fuori dal perimetro o non identificato: restano in E 5.177 CIG (4.119 richieste a 4.102 enti). La fase notturna sugli host AT esclusi da robots.txt (L3 notte) non è stata eseguita: riguarda 40 CIG, già provati in L4 sul loro ente. Residuo completo per L5 (ricerca con modello) e L6 (annotatori), che non partono senza decisione di Fabio: `dati/ingressi/pnrr12/residuo-l5l6.csv.gz`; misura in `esiti/2026-12-07/acquisizione/pnrr12-avanzamento.json`.
7. **Conflitti fra l'ambito soggettivo e indicepa-expand (run 2026-12r2).** Su 408 enti classificati dall'analisi giuridica, 11 hanno un esito diverso da indicepa-expand (includere / expand escluso (minority_stake): 1; escludere / expand incluso (public_control_mef): 3; includere / expand escluso (no_public_control_evidence): 4; includere / expand escluso (listed_company): 1; includere-ente-di-appartenenza / expand escluso (undetermined_category): 1; includere-ente-di-appartenenza / expand escluso (no_public_control_evidence): 1). Prevale l'ambito soggettivo: le schede del Gruppo FS e i consorzi di bonifica entrano anche se indicepa-expand li esclude, SACE, Dolomiti Energia e SET Distribuzione restano fuori anche se indicepa-expand li include. Elenco: `esiti/2026-12-07/accesso-civico/conflitti-indicepa-expand.csv` (`tools/verifiche/conflitti_indicepa_expand.py`); da segnalare a transparency-monitor come conflitto (nessuna modifica ai file altrui).
8. **Ambito soggettivo applicato solo per «includere» [S].** L'analisi giuridica è una proposta: qui entrano soltanto gli enti che classifica «includere» (per esempio 30 consorzi di bonifica, ora per categoria giuridica con le fonti di legge, e ISMEA). Da confermare: ANPAL (soppressa dal 1/3/2024, funzioni al Ministero del lavoro) e il Consorzio industriale di Rieti (fuso nel Consorzio industriale del Lazio) sono «includere» ma andrebbero ricondotti al successore; Infratel si dichiara fuori dal d.lgs. 33/2013 dal 2017 come controllata di Invitalia (emittente di obbligazioni), ma Invitalia non ha mai emesso titoli quotati prima del 2016 (verifica 0.2): entrambe incluse; i «solo pubblico interesse» (91 enti) restano fuori finché non decidi se chiedere solo i contratti strumentali.
9. **Testo e richiedente.** Richiedente: Associazione Hermes nella persona del legale rappresentante. Indirizzo pubblico dell'istanza da decidere (forse sotto hermescenter.org). La lista di 10 CIG per richiesta e il limite per tipo di documento sono stati portati nel modello di Accesso Civico Online.

## Come si rifanno i numeri

```console
.venv/bin/python tools/verifiche/pnrr12_avanzamento.py 2026-12-07                 # residuo PNRR della ricerca in rete (campagna E)
nice .venv/bin/python tools/accesso_civico/pec_enti.py 2026-12-07                  # PEC degli enti che ne sono privi (rete; ripartibile)
nice .venv/bin/python tools/verifiche/recapiti_pec.py 2026-12-07                  # recapiti: unità IndicePA, ente padre, successore, MX
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py 2026-12-07   # numeri, code, calendario
python3 tools/verifiche/conflitti_indicepa_expand.py 2026-12-07                 # ambito soggettivo contro indicepa-expand
nice .venv/bin/python tools/verifiche/programmazione_mensile_aco.py 2026-12-07     # prima singola, poi una al mese
nice .venv/bin/python tools/verifiche/vincolo_4_mesi_aco.py 2026-12-07            # vincolo dei 4 mesi: situazione, scenari, criticità
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py 2026-12-07                       # rendiconti automatici per soggetto
python3 tools/pagina_campagne_ict.py 2026-12-07                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA, indicepa-expand (run 2026-12r2), censimento MEF 2023, società ICT pubbliche e i file BDNCP del mirror (CIG derivati, 12.229 righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.16 | 7/12/2026 | analisi delle risposte (decisioni di Fabio del 7/12/2026, #91): domande, campi e mappatura agli assi dell'imbuto per le campagne A-E (`config/accesso-civico/estrazione/`), dieci KPI, spostamenti proposti con la via L7 (`esiti_accesso_civico.py` 0.1.1, provato su un'esportazione sintetica, nulla applicato); framework in Accesso Civico Online (spec 20) |
| 0.15 | 7/12/2026 | numeri riallineati alla campagna D 0.3 (#78: anche gli incerti da 40.000 € dal 2024 fuori dall'elenco dei mancanti, fonte F; stato finale ufficiale `lavoro/imbuto/stati-finali.csv.gz`, tabella unica 0.3.0, sha256 `dc4d1de9…`): da 12.867 richieste a 8.040 enti a **13.089 richieste a 8.068 enti** (D 7.438 richieste, 20.606 CIG); programmazione mensile da 20.907 a **21.157 PEC** (87.345 → 90.348 documenti), fine invariata 20/5/2031; vincolo dei 4 mesi: fuori 493 enti, 1.621 richieste, 30.112 documenti; rendiconti dei soggetti rigenerati (#86) |
| 0.14 | 7/12/2026 | campagna E **definitiva**: la ricerca in rete L3-L4 sui CIG PNRR 1.1/1.2 mai cercati (`tools/acquisizione/pnrr12.sh`, 2-4/12/2026) è finita; escono solo i CIG con un documento che cita il CIG; indicepa-expand aggiornato al run 2026-12r2 (metodo 0.5.2, lo stesso del rilascio «IndicePA arricchito 2026-12»), con i conflitti verso l'analisi dell'ambito soggettivo, che prevale (`tools/verifiche/conflitti_indicepa_expand.py`); l'esito «escludere» dell'ambito soggettivo prevale anche quando le regole automatiche includerebbero; campagne, programmazione mensile e vincolo dei 4 mesi ricalcolati; `campagne_accesso_civico_ict.py` 0.9 (#86) |
| 0.13 | 3/12/2026 | correzione: la tabella delle esclusioni e quella delle lacune dei dati nella sezione «Perimetro» contavano l'importo una volta per voce (società quotate 939,8 M€ invece di 233,9; l'iniziativa A di Hera contata 8 volte); ora ogni CIG conta una volta (per A ogni iniziativa), con la colonna dei CIG distinti; lo stesso CIG scartato sia in B sia in D (33 CIG) contava due volte anche negli esclusi del [vincolo dei 4 mesi](#vincolo-4-mesi) (quotate da 236,7 a 233,9 M€) e nel [rendiconto di CDP](/rendiconti/soggetti/cassa-depositi-e-prestiti/) (da 29,9 a 28,1 M€); `campagne_accesso_civico_ict.py` 0.8, `vincolo_4_mesi_aco.py` 0.2 (#86) |
| 0.12 | 3/12/2026 | decisioni di Fabio del 3/12/2026: invio 7 giorni su 7 nelle 24 ore (festivi, vigilie e agosto solo come opzioni), 1 casella di sola ricezione + 3 caselle di invio di gestori diversi con la taratura a ritmo costante, **vincolo: tutto inviato entro 4 mesi**; calendario e programmazione ricalcolati (7/7); nuova sezione [vincolo dei 4 mesi](#vincolo-4-mesi) con la situazione attuale, otto scenari (aggregazione, intervallo più corto, tetto per importo, richiesta «elenco» e combinazioni), criticità per gruppo e proposta dei [rendiconti automatici per soggetto](/rendiconti/soggetti/) (prototipi Trenitalia, RAI, CDP); `vincolo_4_mesi_aco.py` 0.1, `programmazione_mensile_aco.py` 0.4, `campagne_accesso_civico_ict.py` 0.7 (#86) |
| 0.11 | 2/12/2026 | decisione di Fabio (D-27 di Accesso Civico Online): niente Legalmail Massiva, troppo costosa; più caselle PEC economiche con i limiti misurati dalla taratura di ACO (da 50 invii al giorno per casella, +25 % dopo ogni giorno provato), 1 casella di ricezione separata, invii nelle 24 ore; programmazione ricalcolata con `programmazione_mensile_aco.py` 0.3 negli scenari con 2, 3 e 5 caselle di invio, con la taratura e a regime (200 al giorno, tetto pubblicato di Postecertifica Base [S]) (#86) |
| 0.10 | 2/12/2026 | limiti della casella dal contratto del gestore invece del default di 100 al giorno, che non aveva fonte ([analisi dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html) di Accesso Civico Online 0.1): proposta una casella Legalmail Massiva/Maxi Essential (60 al minuto e 10.000 al giorno da contratto, configurata a 30/1.000/5.000); programmazione ricalcolata con `programmazione_mensile_aco.py` 0.2 in quattro scenari di casella e calendario con `campagne_accesso_civico_ict.py` (tetto della casella come SCH-R42 di ACO) (#86) |
| 0.9 | 2/12/2026 | decisione di Fabio: per ogni ente la prima richiesta riguarda un solo documento, poi il resto aggregato una volta al mese ([programmazione](#programmazione-prima-richiesta-singola-poi-una-al-mese)); nuovo `tools/verifiche/programmazione_mensile_aco.py` 0.1 con distribuzione degli enti per richieste e per documenti, calendario per mese, coda lunga, caselle necessarie, grafici e CSV per ente; Accesso Civico Online con i limiti `richiesta_singola` e `prima_richiesta_singola` (spec 04 0.12); `campagna_aco.py` 0.4 con `--singola` (#86) |
| 0.8 | 2/12/2026 | analisi giuridica del progetto ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/)): i 9 uffici «includere-ente-di-appartenenza» entrano, con la richiesta all'ufficio che detiene gli atti e intestata all'ente di appartenenza (art. 5 c. 3 lett. a d.lgs. 33/2013); Gruppo FS, RAI, Veritas, SEA, AGSM AIM, TEA ed ESTRA restano dentro con rischio alto di diniego e basi in subordine nel blocco «Ambito di applicazione»; IndicePA aggiornato al 2/12/2026 (10 enti nuovi, 6 tolti, 42 con indirizzi cambiati); `campagne_accesso_civico_ict.py` 0.6 (#86) |
| 0.7 | 2/12/2026 | recapiti PEC (Fabio: «trovale tu queste pec»): ricerca web di 105 enti registrata in `pec-ricerca-web.yaml` e riletta da `pec_enti.py` (179 PEC su 222), nuovo `tools/verifiche/recapiti_pec.py` 0.1 con unità IndicePA, successori ed enti di appartenenza (`recapiti-pec-voci.yaml`) e controllo MX e gestore PEC: 197 recapiti su 231 (154 [V], 43 [R]), enti senza PEC in calendario da 117 a 34; le campagne usano `config/accesso-civico/recapiti-pec.csv` («recapito <tipo>» in `pec_fonte`); raccomandazione ad AgID R95 (#86) |
| 0.6 | 2/12/2026 | decisioni di Fabio: nessun limite per gestore o dominio PEC (scenario unico, calendario ricalcolato; Accesso Civico Online 0.7 con `invii_giorno_dominio` = 0); regola della capogruppo con catena provata (controllate del Gruppo FS dal bilancio consolidato FS 2025) e consorzi di bonifica dentro come enti pubblici economici per legge (ambito soggettivo 0.4); strumento 0.5 (#86) |
| 0.5 | 2/12/2026 | correzioni di Fabio: niente inclusioni a mano (tolte `inclusioni_manuali` e `cf_esclusi`); Infratel Italia e Autostrade dello Stato entrano per c. 2 lett. b verificato su fonti primarie, ANCI esce (c. 3: organo non tutto designato da PA), ambito soggettivo 0.3; il limite di 3 invii al giorno per dominio PEC non è stato deciso (era registrato per errore come decisione): calendario con due scenari, default prudente con limite; strumento 0.4 (#86) |
| 0.4 | 2/12/2026 | decisione di Fabio del 2/12: nessuna società inclusa o esclusa a priori; le emittenti di obbligazioni sono «quotate» solo se hanno ancora in circolazione titoli emessi entro il 31/12/2015 (31/12/2021 per il comparto energetico) su un mercato regolamentato. Con la verifica dei titoli (ambito soggettivo 0.2) entrano FS Italiane, Trenitalia, RFI e il gruppo FS, RAI, Invitalia, ATM, MM, SMAT, CAP, Veritas, TPER, SEA, AGSM AIM, TEA ed ESTRA; restano escluse CDP, SACE, Alto Garda Servizi, Alperia e Dolomiti Energia; la fine stimata si allunga per le 53 richieste a Trenitalia; `ambito_soggettivo.py` 0.2 conserva gli enti già classificati (prima una regenerazione li perdeva) (#86) |
| 0.3 | 2/12/2026 | decisioni del 2/12 notte (il limite per ente e non per dominio PEC era una proposta, corretta nella 0.5): limite di invio per ente e non per dominio PEC (calendario ricalcolato senza limite per dominio, come la politica di invio di Accesso Civico Online), ANCI, Infratel Italia e Autostrade dello Stato incluse con motivo e fonte, ricerca riproducibile delle PEC mancanti (`tools/accesso_civico/pec_enti.py` 0.1, livelli L1-L4, [V]/[R]) e sezione sul metodo; analisi dell'ambito soggettivo 0.1 applicata per gli enti «includere»; `campagne_accesso_civico_ict.py` 0.3 (#86) |
| 0.2 | 2/12/2026 | decisioni di Fabio del 2/12 sera: fino a 10 CIG dello stesso ente per richiesta (limite di 5 documenti letto per tipo), tutti i CIG da 5.000 € (D4 in calendario, niente campione), perimetro dell'accesso civico (società in controllo pubblico anche fuori da IndicePA da indicepa-expand e MEF; esclusioni con motivo e R93), campagna E «PNRR residuo dopo la ricerca» con numeri provvisori, richiedente Associazione Hermes; `campagne_accesso_civico_ict.py` 0.2 (#86) |
| 0.1 | 2/12/2026 | prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di richiesta, numeri e calendario stimato da `campagne_accesso_civico_ict.py` 0.1 (#86) |
