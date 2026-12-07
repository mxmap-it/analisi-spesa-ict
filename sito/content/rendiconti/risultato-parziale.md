---
title: "Risultato parziale: spesa ICT e cloud per giurisdizione prima dell'accesso civico"
subtitle: "Quanto è attribuito con certezza a Italia, UE ed extra-UE, quanto resta incerto e perché, con quale forbice, e che cosa dovrebbe sbloccare l'accesso civico"
date: 2026-12-07
lastmod: 2026-12-07T13:00:00Z
datiAl: 2026-12-07
description: "Rendiconto del risultato parziale (#78), versione 1.1: contratti ANAC dal 2024 dopo tutti i livelli di raffinamento, certo e incerto per giurisdizione, forbice, precisione, campagne di accesso civico A-E con l'incerto che coprono (90 %), perché il resto è fuori, dati aperti per contratto, prova da clone pulito, comandi e sha256, lista di controllo."
---

**Versione 1.1 del 2026-12-07** · ticket [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78) · [registro delle revisioni](#registro-delle-revisioni) · fotografia del giorno: [punto nave del 7/12/2026](/rendiconti/punto-nave-2026-12-07/)

Legenda: **[V]** misurato da noi, con il comando per rifarlo (§ 8); **[R]** riferito da terzi, non riprodotto; **[S]** stima. Tutti gli importi sono **valori dei contratti (CIG) al netto dei massimali di accordo quadro**, non spesa pagata in un anno (§ 5.4).

Questo rendiconto è il traguardo che Fabio ha chiesto il 19/11/2026 **prima** dell'accesso civico massivo ([DECISIONI](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md), [#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58)). Spetta a lui decidere se basta per autorizzare gli invii (§ 9).

## 1. In breve

Contratti ICT dal 2024 (strati S3-S6 dell'[imbuto](/progetto/imbuto/), dopo tutti i livelli di raffinamento): **287.255 CIG per 54,11 miliardi** [V]. Di questi, 40,42 miliardi sono ICT che non è cloud né infrastruttura (postazioni, software applicativo, servizi, reti). Il resto si divide così:

| giurisdizione del prodotto | **certo** | di cui cloud esterno | di cui datacenter dell'ente | di cui società ICT pubbliche | **incerto con marchio** di questa giurisdizione |
|---|---:|---:|---:|---:|---:|
| extra-UE | **0,96 mld** | 0,96 | — | — | 1,56 |
| UE | **0,24 mld** | 0,24 | — | — | 0,08 |
| Italia | **2,17 mld** | 0,08 | 1,94 | 0,14 | 0,01 |
| non determinata | 0,002 | 0,002 | — | — | — |
| **totale** | **3,37 mld** (13.648 CIG) | 1,29 (5.068) | 1,94 (7.849) | 0,14 (731) | 1,66 (1.765) |
| **incerto di giurisdizione ignota** | | | | | **8,66 mld** (47.018 CIG), di cui PSN 3,30 |

- **Certo:** 3,37 miliardi [V], invariato rispetto alla versione 1.0. Nel solo **cloud esterno** (1,29 miliardi) la giurisdizione del prodotto è **extra-UE per il 74,8 %**, UE per il 18,6 % e Italia per il 6,5 %. Il datacenter dell'ente e le società ICT pubbliche sono italiani per costruzione (decisione di Fabio del 20/11/2026, [cloud in proprio](/rendiconti/cloud-in-proprio/)).
- **Incerto:** **10,31 miliardi**, **3,1 volte il certo** [V]. Erano 11,94 nella 1.0: 1,63 miliardi erano contratti non ICT (impianti termici, autobus, welfare aziendale) rimasti nel residuo, ora tolti da una regola di perimetro documentata (§ 6.3). 1,66 miliardi hanno un marchio noto: la giurisdizione si sa, ma non se il contratto è cloud (per esempio un Enterprise Agreement Microsoft). 8,66 miliardi sono residuo senza prodotto noto, di cui 3,30 di adesioni al Polo Strategico Nazionale (PSN) con servizio non noto.
- **Forbice:** l'incerto pesa ancora tanto che oggi **non si può dire quale giurisdizione prevalga** nella spesa cloud e infrastruttura della PA (§ 3). Si può dire che **nel cloud comprato all'esterno e riconosciuto** prevale l'extra-UE.
- **Accesso civico:** le cinque campagne preparate (A-E) chiedono gli atti di **9,30 dei 10,31 miliardi incerti (90,2 %)** dal 2024 [V]; nella 1.0 erano 7,61 (63,7 %). Restano fuori 1,01 miliardi, ciascuno con un motivo (§ 6.3):
  - 0,50: coda sotto i 40.000 €, stimata a campione;
  - 0,45: enti fuori dall'ambito dell'accesso civico o senza recapito;
  - 0,05: atti già trovati, da leggere.
  
  **Non resta nessun contratto da 40.000 € in su fuori senza motivo**: i 1.730 della 1.0 sono spiegati uno per uno.
- **Dati aperti:** lo stato finale di ogni contratto è pubblicato in [/dati/risultato-parziale/](/dati/risultato-parziale/): 667.303 CIG, licenza CC BY-SA 4.0, dizionario dei campi, sha256.

## 2. Che cosa si misura

- **Unità:** il contratto (CIG) della Banca dati nazionale dei contratti pubblici (ANAC). Periodo principale: **dal 2024**, perché solo da lì valgono le regole dei massimali e delle licenze ([imbuto § 2.7](/rendiconti/imbuto-dove-siamo/)). Il 2020-2023 è nel § 3.2, con le sue cautele.
- **Due assi per ogni contratto** (principio a imbuto, AGENTS § 8): *è cloud o infrastruttura?* e *di quale giurisdizione è il prodotto?* Ogni asse ha tre stati: escluso certo, incluso certo, incerto.
- **Giurisdizione del prodotto, non del fornitore.** Microsoft 365 rivenduto da un'azienda italiana è extra-UE ([metodo](/progetto/metodo-cloud-provider/), [criteri di sovranità](/progetto/criteri-sovranita/)).
- **Livelli di raffinamento** uniti in una sola tabella per CIG ([raffinamento](/progetto/raffinamento-imbuto/)): L2 regole sul testo, B1-B2 dataset BDNCP, L3 Claude Opus sul testo, L4 Claude Opus con gli atti (**finito: 977 CIG su 977 letti**), via 6 controvalidata, regole delle licenze, datacenter dell'ente (DC), verifiche a mano e, dal 7/12, la regola di perimetro via 6 + CPV (PER, § 6.3), che decide solo dove nessun altro livello ha deciso. Se due livelli non concordano vince la prova più forte. **14.855 CIG toccati**, 292 con disaccordo fra livelli, nessuno sull'asse cloud ([esito](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-12-07/imbuto/spostamenti/riepilogo.md)).

## 3. Certo, incerto e forbice per giurisdizione

### 3.1 Dal 2024 [V]

![Forbice per giurisdizione dal 2024](/img/risultato-parziale/forbice.svg)

| giurisdizione | minimo (certo) | + incerto con marchio di questa giurisdizione | massimo (tutto l'incerto ignoto attribuito qui) |
|---|---:|---:|---:|
| extra-UE | 0,96 mld | 1,56 | 11,18 |
| UE | 0,24 | 0,08 | 8,98 |
| Italia | 2,17 | 0,01 | 10,83 |

**Come leggerla.**
- Il **minimo** è ciò che è provato.
- Il **massimo** è un limite logico, non una stima: è ciò che si avrebbe se tutto l'incerto di giurisdizione ignota (8,66 mld) fosse cloud di quella giurisdizione. Non succede, perché buona parte del residuo non è cloud: dei 977 CIG incerti che L4 ha letto con gli atti, solo 35 (3,6 %) sono risultati cloud e 578 (59 %) sono usciti come ICT non cloud o non ICT (§ 5.3).
- La differenza fra minimo e massimo è la misura di quanto non sappiamo. Per l'extra-UE va da 0,96 a 11,18 miliardi (12,81 nella 1.0).

**Che cosa si può dire senza forzare** [V]:
- il cloud comprato all'esterno e riconosciuto vale 1,29 mld, ed è per tre quarti extra-UE;
- l'incerto con marchio è quasi tutto extra-UE (1,56 su 1,66 mld: Microsoft e Oracle, [tabellone big tech](/rendiconti/tabellone-bigtech/)). Se fosse tutto cloud, l'extra-UE certo passerebbe da 0,96 a 2,53 mld;
- la spesa per far girare i sistemi in casa (datacenter dell'ente, 1,94 mld) supera quella per il cloud esterno riconosciuto.

### 3.2 Dal 2020 al 2023 [V, con cautela]

| giurisdizione | certo | di cui cloud esterno | incerto con marchio |
|---|---:|---:|---:|
| extra-UE | 0,66 mld | 0,66 | 1,54 |
| UE | 0,03 | 0,03 | 0,17 |
| Italia | 1,72 | 0,07 | 0,37 |
| incerto ignoto | | | 8,20 (di cui PSN 1,03) |

Per questi anni **i massimali non sono tolti** (gli importi sono lordi) e la verifica delle licenze non è stata fatta. Per questo i numeri non si sommano a quelli dal 2024 e non si confrontano anno per anno.

## 4. Quanto sono affidabili i certi

| componente | come è misurata | precisione |
|---|---|---|
| cloud esterno: prodotto e giurisdizione (lente prodotto, regole v4.5) | settimo campione a cieco, 210 CIG nuovi, etichette committate prima del confronto ([obiettivo 6 § 1.4](/rendiconti/obiettivo-6/)) | big tech 89,1 % dei CIG (Wilson 81,9-93,6 %), **97,3 % degli euro**; pesata sull'universo 98,9 % degli euro; richiamo 99,0 % [V] |
| datacenter dell'ente (DC, regole 0.4) | terzo campione a cieco ([cloud in proprio § 3](/rendiconti/cloud-in-proprio/)) | 74,7 % dei CIG, **85,7 % degli euro** (73,3-92,9 %). Stima corretta **[S]: circa 1,66 mld (1,42-1,80)** invece di 1,94 |
| società ICT pubbliche | codice fiscale dell'aggiudicatario dal censimento MEF, più verifica a mano dei grandi affidamenti (Cloud Toscana, CINECA) | 84,0 % sul campione dei servizi in-house [V] |
| esclusione non ICT (S1) | campione a cieco di 399 CIG ([imbuto § 2.11](/rendiconti/imbuto-dove-siamo/)) | 98,7 % dei CIG; nessun contratto cloud perso nel campione (limite 1,7 %) [V] |

Il «certo» è dunque certo nel senso del metodo: ogni contratto ha una prova registrata (via, livello, fonte), e la precisione di ogni via è misurata a cieco. Il datacenter dell'ente è la parte meno precisa.

## 5. Perché l'incerto resta incerto

### 5.1 Marchio noto, cloud da accertare (1,66 mld, M3)

Sono licenze ed Enterprise Agreement Microsoft (1,85 mld incerti dal 2020, [tabellone § 2](/rendiconti/tabellone-bigtech/)), licenze Oracle e simili. L'oggetto del CIG dice il marchio ma non il carrello: Microsoft 365 e Azure sono cloud, Windows e Office installati no. Il carrello sta negli ordinativi e nei listini delle convenzioni Consip, che non sono pubblicati (campagne A e B).

### 5.2 Polo Strategico Nazionale (3,30 mld, M2)

Il CIG dice «adesione al PSN», non il servizio: housing e IaaS su infrastruttura italiana, oppure Secure Public Cloud su Azure, Google o AWS. Il bilancio 2025 di PSN dice che il Secure Public Cloud vale il 15 % dei canoni dei contratti firmati [R] ([imbuto § 4.1](/rendiconti/imbuto-dove-siamo/)). È un dato aggregato e non è riprodotto da noi, quindi non entra nei numeri. Solo il 3,2 % delle PA aderenti pubblica il piano dei fabbisogni [V].

### 5.3 Residuo senza prodotto noto (5,36 mld, M1)

L'oggetto del CIG è troppo breve per dire il prodotto, e per la maggior parte di questi contratti **l'atto di gara non si trova da fonti aperte**. L'acquisizione per livelli (L0-L6: PVL, piattaforme, sezioni «Amministrazione trasparente», [acquisizione dei documenti](/progetto/acquisizione-documenti/)) ha trovato un documento che cita il CIG per pochi punti percentuali dei contratti cercati. Quando gli atti ci sono, spostano poco verso il cloud. **L4** ha letto con gli atti 977 CIG: 35 sono diventati cloud certo (per la sola quota cloud scritta negli atti: 2,0 M€), 503 ICT non cloud e 75 non ICT; gli altri restano incerti anche con l'atto. Il residuo è largo per scelta. Contiene ancora contratti non ICT che nessuna regola ha potuto togliere con due prove concordi. Quelli che la via 6 aveva già letto come non ICT, con CPV non ICT e senza segnali cloud, sono usciti con la regola di perimetro del 7/12 (§ 6.3).

### 5.4 Limiti che valgono per tutto

- **Valore, non spesa (M8).** Il valore dei CIG ICT è circa 3,5 volte il pagato ICT. Pagato 2024 da SIOPE e BDAP: circa 5,1 mld [V, imbuto § 4.13]. I numeri di questo rendiconto sono valori di contratti pluriennali, non uscite di un anno.
- **Massimali (M4).** Dal 2024 sono tolti per regola (tetti T1-T4). Restano da verificare 14,4 mld dichiarati in 80 CIG (misura 0.3.1 dell'imbuto).
- **Hyperscaler dentro un servizio italiano (M9).** Un SaaS italiano su AWS conta come IT. Sulla Misura PNRR 1.2, l'hosting è provato per l'85,6 % del valore dei SaaS dei fornitori. Lì gli hyperscaler pesano 28,3 M€ su 128,6 ([obiettivo 6 § 3.3](/rendiconti/obiettivo-6/)). Non è misurato sul resto.
- **Spesa senza CIG (M7).** Gli affidamenti alle in-house senza gara non hanno CIG, per esempio Regione Lombardia verso ARIA e MEF verso Sogei.
- **Copertura temporale.** Il mirror ANAC arriva al delta del 1/10/2026, e il 4° trimestre 2026 manca ([tabellone § 4](/rendiconti/tabellone-bigtech/)).
- **SmartCIG (M6).** Sono misurati a parte e pesano meno di 0,06 mld di cloud dal 2024.

Tutte le mancanze, con peso, gravità e piano: [Mappa dell'imbuto § 4](/progetto/mappa-imbuto/).

## 6. Che cosa dovrebbe sbloccare l'accesso civico

### 6.1 Le campagne

Le cinque campagne sono in preparazione, **nessuna richiesta è stata inviata** ([pagina](/progetto/campagne-accesso-civico-ict/); esito ricalcolato il 7/12/2026 con lo stato finale ufficiale e la campagna D 0.3) [V]:

| | campagna | richieste | enti | documenti | CIG | che cosa sblocca |
|---|---|---:|---:|---:|---:|---|
| A | documenti delle convenzioni e degli accordi quadro ICT (centrali di committenza) | 19 | 17 | 73 | — | listini e offerte delle convenzioni cloud e licenze: che cosa si può comprare con ciascun lotto, di quale produttore |
| B | acquisti fatti con le convenzioni cloud e licenze | 1.002 | 660 | 3.480 | 2.606 | quanta parte di ciascun derivato è cloud, e di quale giurisdizione |
| C | PSN: piani dei fabbisogni, progetti, contratti di utenza | 511 | 506 | 2.044 | 961 | quale parte della spesa PSN è housing/IaaS italiano e quale cloud degli hyperscaler |
| D | contratti ICT incerti senza atto (0.3: anche gli incerti da 40.000 € dal 2024 fuori dall'elenco, § 6.3) | 7.438 | 4.878 | 22.314 | 20.606 | il prodotto comprato nel residuo e nel marchio comprato fuori dalle convenzioni |
| E | residuo PNRR Misure 1.1 e 1.2 dopo la ricerca in rete | 4.119 | 4.102 | 12.357 | 5.177 | il servizio comprato con i fondi PNRR cloud |
| | **totale** (enti contati una volta) | **13.089** | **8.068** | **40.268** | **29.350** | |

Rispetto alla 1.0 (12.891 richieste, 8.053 enti) cambia solo la D: +198 richieste, +929 CIG.

### 6.2 Quanto dell'incerto coprono, dal 2024 [V]

Ogni CIG incerto è assegnato alla campagna che lo chiede. Gli importi sono euro netti.

| incerto | in campagna | quale | fuori da tutte |
|---|---:|---|---:|
| marchio noto, cloud da accertare | 1,55 mld (972 CIG) | B 1,07; D 0,48 | 0,11 mld (793) |
| PSN | 3,29 mld (833) | C 3,07; D 0,22 | 0,01 (14) |
| residuo senza prodotto | 4,46 mld (11.885) | D 3,65; B 0,76; E 0,05 | 0,89 (34.289) |
| **totale** | **9,30 mld (90,2 %)** | | **1,01 mld** |

La campagna A non ha CIG: chiede i documenti delle convenzioni, che valgono per tutte le adesioni. Il suo effetto si somma a quello di B.

**Che cosa ci si può aspettare [S].** Se le risposte arrivassero tutte:
- il PSN (C) e il marchio (A, B e D) diventerebbero in gran parte attribuibili. Sono 4,84 mld, più del certo di oggi;
- il residuo coperto da D ed E (3,70 mld) si sposterebbe soprattutto verso «ICT non cloud», come già è successo con L4.

Quanto risponderanno gli enti non è misurato: lo dirà la prima ondata.

### 6.3 Che cosa resta fuori, e perché [V]

**Dal 2024, incerti fuori da tutte le campagne** (`esiti/2026-12-07/risultato-parziale/riepilogo.md`):

| motivo | CIG | mld netti |
|---|---:|---:|
| coda da 5.000 a 40.000 € non cercata CIG per CIG (stimata a campione) | 31.702 | 0,50 |
| ente fuori dall'ambito dell'accesso civico o senza recapito (quotate, partecipate di minoranza, gestori senza controllo pubblico; `scarti.csv` delle campagne) | 691 | 0,45 |
| documento che cita il CIG già trovato (L0-L6): si legge, non si chiede | 324 | 0,05 |
| sotto i 5.000 € (soglia delle campagne, decisione di Fabio del 2/12) | 2.353 | 0,01 |
| PNRR 1.1/1.2 non nella campagna E | 26 | 0,002 |
| **da 40.000 € in su senza motivo** | **0** | **0** |

**I 1.730 CIG della 1.0 (3,57 mld).** Erano incerti, da 40.000 € in su, né nell'elenco dei mancanti del 20/11 né in una campagna. L'elenco prendeva il residuo da due fonti: l'ingresso della ricerca L0-L6 (G3 fuori dai lotti della via 6, G2, il campione G4) e la via 6 ferma a C1. Restavano fuori tre gruppi: i contratti letti dalla via 6 con proposta non controvalidata o senza esito, il marchio comprato fuori dalle convenzioni e i contratti entrati nel residuo dopo. Ora ogni CIG ha un motivo. Esito per CIG in `esiti/2026-12-07/accesso-civico/incerti-fuori-elenco.csv.gz`; tabella rifatta da `risultato_parziale.py` 0.2, con le campagne della 1.0 lette da git:

| motivo | CIG | mld netti | che cosa si è fatto |
|---|---:|---:|---|
| letti dalla via 6 senza esito sull'asse cloud, atto non trovato | 448 | 1,30 | **campagna D** (412 CIG, 1,21 mld); 36 enti fuori ambito |
| **non ICT**: la via 6 li ha letti come non ICT, CPV non ICT, testo senza segnali cloud | 298 | 1,20 | **tolti dall'incerto** con la regola di perimetro (sotto) |
| marchio noto comprato fuori dalle convenzioni, mai cercato contratto per contratto | 474 | 0,58 | **campagna D** (421, 0,48); 53 fuori ambito |
| via 6 «ICT non cloud» non controvalidata (la revisione C1-C4 non li aveva presi) | 95 | 0,32 | **campagna D** (90, 0,31) |
| documento che cita il CIG già trovato | 324 | 0,05 | si legge (L4), non si chiede |
| via 6 «non ICT», ma con CPV ICT o segnali cloud nel testo | 29 | 0,09 | **campagna D** (27): la regola non li toglie, per prudenza |
| entrati nel residuo dopo l'ingresso L0-L6 (imbuto 0.3.4) | 54 | 0,02 | **campagna D** (47) |
| via 6 «cloud» non controvalidata | 4 | 0,005 | **campagna D** |
| PNRR 1.1/1.2 | 4 | 0,002 | campagna E (dopo la ricerca in rete) |

In sintesi: 1.001 CIG (2,11 mld) entrano nella D, 298 (1,20 mld) escono come non ICT, 324 (0,05 mld) hanno già l'atto, 103 (0,21 mld) sono di enti fuori ambito e 4 sono PNRR.

**Regola di perimetro via 6 + CPV** (`config/perimetro_via6.yaml`, `tools/verifiche/perimetro_via6.py`; livello PER della tabella unica 0.3.0). Un CIG esce come non ICT se valgono insieme tre condizioni:
- la via 6 (Claude con ricerca degli atti, esito già passato per le regole deterministiche) dice «non ICT»;
- **nessun** CPV del contratto è nella lista bianca ICT (Reg. 213/2008);
- il testo non ha segnali di cloud o infrastruttura (cloud, hosting, data center, server, backup, storage…).

Sono due vie indipendenti che concordano. PER decide **solo dove nessun altro livello ha deciso**: se L2 dice «ICT non cloud» (44 casi: materiale di consumo, cablaggio) vince L2. In tutto escono **308 CIG dal 2024, 1,63 mld netti**: impianti termici dell'ASP di Catanzaro (B22A58B285, 134,8 M€), autobus ibridi della Regione Calabria (BB57EC9F45), welfare aziendale, missioni spaziali dell'ASI, social housing, analizzatori di laboratorio. **Verifica a campione** prima dell'applicazione: tutti i 18 CIG da 20 M€ in su più 30 estratti con sha256, letti uno per uno. Esito: 46 non ICT, 2 ICT non cloud (materiale di consumo per PC e stampanti), **0 cloud** (`esiti/2026-12-07/imbuto/perimetro-via6/campione-verifica.csv`). Sull'asse cloud la regola non ha perso nulla nel campione (limite superiore al 95 % circa 6 %, regola del tre). Sull'asse ICT sbaglia 2 volte su 48, sempre verso «ICT non cloud».

**Regola della campagna D 0.3** (`config/accesso-civico/campagne/cmp-ict-d-contratti-incerti.yaml`). Entrano anche i CIG con queste caratteristiche:
- incerti dal 2024, da 40.000 € in su;
- assenti dall'elenco dei mancanti;
- non PNRR 1.1/1.2, che vanno nella E.

Restano fuori quelli con un documento già trovato, che si legge invece di chiederlo. Restano fuori anche gli incerti del 2020-2023 (2.303 CIG da 40.000 €, 5,20 mld lordi): i loro importi contengono ancora i massimali e le licenze non sono verificate, quindi si chiederebbero atti su numeri non puliti. **Proposta per Fabio:** chiederli in un secondo momento, dopo i tetti 2020-2023.

Si possono cercare per CIG nel [cruscotto dei contratti](/progetto/cruscotto-contratti/) e nei [dati aperti](/dati/risultato-parziale/).

## 7. Confronto con fonti terze (solo come ordine di grandezza)

| fonte | che cosa dice | come si confronta |
|---|---|---|
| sovranita-digitale.it, dashboard contratti ICT (`kpi_report.json` del 19/9/2026, archiviato con sha256) [R] | Microsoft 1.857 M€ in 765 contratti, Oracle 173,5, Google 30,0, Amazon 16,1 (OCDS gen 2024-mar 2026, CPV 48/72, lordi) | noi, dal 2024, cloud + licenze + incerto: Microsoft 1.324,5 M€ in 3.759 CIG, Oracle 538,9, Google 58,7, Amazon 82,2 (netti). Le differenze si spiegano con copertura OCDS, massimali e filtro CPV ([tabellone § 6](/rendiconti/tabellone-bigtech/)) |
| bilanci PSN 2024 e 2025 [R] | portafoglio ordini 3,8 mld a fine 2025; ricavi 2023-2025 0,79 mld; Secure Public Cloud 15 % dei canoni | impegni ANAC sui CIG PSN 4,38 mld al netto del tetto certo, 15 % sopra il portafoglio ([imbuto § 4.1](/rendiconti/imbuto-dove-siamo/)) |
| SIOPE e BDAP (pagato ICT) [V, seconda via nostra] | 4,5 / 5,1 / 5,9 mld pagati nel 2023 / 2024 / 2025 | i CIG ICT pubblicati nel 2024 valgono 14,0 mld: il valore dei contratti è circa 3,5 volte il pagato ([imbuto § 4.13](/rendiconti/imbuto-dove-siamo/)) |
| posta degli enti (mxmap.it) [V, seconda via nostra] | 1.854 enti con posta Microsoft | il 70 % non ha nessun CIG Microsoft riconosciuto: il tabellone è un minimo ([tabellone § 5](/rendiconti/tabellone-bigtech/)) |

Il confronto con il Cruscotto Italia di AgID si fa solo alla fine (AGENTS § 2). Il censimento del patrimonio ICT 2026 di AgID non è pubblicato (M14).

## 8. Metodo e riproducibilità

### 8.1 I comandi

```
# 1. regola di perimetro via 6 + CPV (non ICT nel residuo)
python3 tools/verifiche/perimetro_via6.py 2026-12-07
# 2. tabella unica e STATO FINALE UFFICIALE per CIG (lavoro/imbuto/stati-finali.csv.gz)
python3 tools/verifiche/imbuto_spostamenti.py 2026-12-07
# 3. incerti da 40.000 € dal 2024 fuori dall'elenco dei mancanti, con motivo (fonte F della campagna D)
python3 tools/verifiche/incerti_fuori_elenco.py 2026-12-07
# 4. campagne di accesso civico (poi programmazione_mensile_aco.py e vincolo_4_mesi_aco.py)
.venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py 2026-12-07
# 5. certo / incerto / forbice / campagne / perché fuori, e il grafico del § 3
python3 tools/verifiche/risultato_parziale.py 2026-12-07
# 6. dati aperti per contratto e loro pagina
python3 tools/verifiche/dati_aperti_risultato.py 2026-12-07
```

Esiti: [`esiti/2026-12-07/imbuto/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/esiti/2026-12-07/imbuto) (`perimetro-via6/`, `spostamenti/`), [`esiti/2026-12-07/accesso-civico/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/esiti/2026-12-07/accesso-civico) e [`esiti/2026-12-07/risultato-parziale/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/esiti/2026-12-07/risultato-parziale) (`riepilogo.json`, `riepilogo.md`). I dati aperti sono in [/dati/risultato-parziale/](/dati/risultato-parziale/).

**Un solo stato finale.** Nella 1.0 lo stato finale usato dal rendiconto (`lavoro/rendiconto-78/`) e quello delle campagne (`lavoro/imbuto/stati-finali.csv.gz`, 21/11) differivano per 114 CIG. Erano tutti CIG letti da L4 dopo il 21/11 (91 ICT non cloud, 12 non ICT, 8 cloud, 3 cambi di livello su CIG già esclusi): la differenza veniva dall'avanzamento di L4, non da un errore. Ora c'è un solo file, `lavoro/imbuto/stati-finali.csv.gz` (sha256 `dc4d1de9…`). Lo scrive `imbuto_spostamenti.py` 0.3.0 con L4 finito e il livello PER, e lo legge chi viene dopo:
- questo rendiconto;
- le campagne;
- i dati aperti;
- le viste sulle società ICT pubbliche.

È congelato nel registro degli ingressi (`config/ingressi-lavoro.yaml`, copia in `dati/ingressi/imbuto/`).

### 8.2 Gli ingressi, con sha256

| ingresso | sha256 |
|---|---|
| `lavoro/imbuto/ict.csv` (imbuto 0.3.4, ripristinabile: `tools/ingressi_lavoro.py ripristina`) | `9604940172cd6f80b52617cf302fcaa7c7002fd06a1162ea93c782c9f8a2fd5c` |
| `report/metodo/llm/imbuto-g1g3/verificati.jsonl` (via 6) | `9ddb5487b6ba1af3c855ddc8481dc6a066427dd45d5f934f04b9f2aa9d88630c` |
| `config/perimetro_via6.yaml` (regola PER) | `a85e2957b19d791ddeb8816d16a61df6fdc7810964aa94c6e1bb04fdb2e83e28` |
| `esiti/2026-12-07/imbuto/perimetro-via6/perimetro-cig.csv` | `7e0eafe9ca2b885d6879db7cc58f0ac88f52120e06f15f627e1dff95f234c7d0` |
| stato finale per CIG, `lavoro/imbuto/stati-finali.csv.gz` (uscita del passo 2) | `dc4d1de9690845aee17466f55da36a5ec9ecafdd0acf37dd0587534b950fa07e` |
| `esiti/2026-12-07/imbuto/spostamenti/riepilogo.json` | `3d8cfea9a36dc0e007058dd737cf9c04c4132898a5aea1c68802de9dd022aa34` |
| `esiti/2026-11-18/imbuto/tetti-cig-v2.csv` (massimali) | `9c90ebbcf32248f01be7d1474a4494e63f981444091787bac57f1f6a02239987` |
| `esiti/2026-11-18/imbuto/raffinamento-l2.csv` | `536cef26752663e344a6c7e0ef9ca48fb0584dab15fada3c0af9b6af36e06018` |
| `esiti/2026-11-18/imbuto/raffinamento-l3.csv` | `d1d5d5657ccd752c7c2a83753cfeaf90872f3e7fd43b6d6aaf0128bd6f0f3bd8` |
| `esiti/2026-11-19/imbuto/bdncp/v0.2/segnali.csv.gz` (B1-B2) | `4143155146ca0d39c9366a1a66ad0542e6a1179f6e70740110f73ef325f07659` |
| `esiti/2026-11-18/imbuto/licenze-cig.csv` | `1cc5cc5e569bc731b0a33a83ece5fcec9eb2016b82e4a72c4436e86447fae3a7` |
| `esiti/2026-11-20/imbuto/datacenter/datacenter-cig.csv.gz` (DC) | `6773f03cd5bb20a2b907ea3f0f818a30199993d178e4fb3cec96b95013e09cc3` |
| `esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz` | `d8065b7cbeec120e458db15f72264ace7b708ae5c93ba240627ea85f8400a754` |
| `esiti/2026-12-07/accesso-civico/incerti-fuori-elenco.csv.gz` (fonte F) | `0a9ca4fea100f6f0499c81c62c15ec7433e9aca3cd43b9d6e932e88f5b44a870` |
| `esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `672570a7c8b78ed267db62c4c376337bce5b02c61b3640fe3be56195bbdf3766` |
| `/dati/risultato-parziale/contratti.csv.gz` (dati aperti) | `c26defa6fb5063620aa27ceea910ff859289e43b61b6a01f6fa8de267a40d781` |

L4 (489 file in `report/metodo/llm/raffinamento-l4/esiti/`), via 6 e le verifiche a mano sono versionati in git. L'elenco completo con lo sha256 di ogni file sta nei `riepilogo.json`.

### 8.3 Ripetibilità e riproducibilità

- **Prova da clone pulito della versione 1.1** [V]: `tools/verifiche/ripetibilita_risultato.sh`, esito in [`esiti/2026-12-07/ripetibilita-risultato/esito.txt`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-12-07/ripetibilita-risultato/esito.txt). Lo script fa tre cose:
  - clona il repository al commit corrente;
  - ripristina gli ingressi dal registro, con verifica degli sha256;
  - rifà i sei passi del § 8.1 e confronta lo sha256 di ogni uscita con quello pubblicato.
  
  **Esito del 7/12/2026:** tutti i **18 file confrontati sono identici byte per byte** (stesso sha256), in circa 5 minuti, al commit d7d90157: stato finale, tabella unica, regola PER, fonte F, richieste e scarti delle campagne, riepilogo e grafico del risultato, i cinque file dei dati aperti e la loro pagina. Tutti gli ingressi ripristinati hanno lo sha256 del registro. `lavoro/cig_completo` (11 GB) non serve a questa catena e non si rigenera.
- **Ripetibilità dell'imbuto fino a `ict.csv`** [V]: il 19/11 tutti i passi deterministici dal mirror ANAC sono stati rifatti da zero in 69 minuti. Dei 22 file:
  - 14 sono identici byte per byte;
  - 3 sono uguali con le righe in ordine diverso;
  - 5 sono uguali nei numeri.
  
  Esito in [`esiti/2026-11-19/ripetibilita/`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-11-19/ripetibilita/esito.md). `ict.csv` non è cambiato da allora (stesso sha256). Il giro completo richiede 12 GB di memoria libera: si rifà alla prossima versione dell'imbuto.
- **Non ripetibili per natura:** L3, L4 e la via 6 sono letture di un modello linguistico. Si rileggono dagli esiti versionati, non si rifanno.
- **Ogni anno:** stessi comandi su un mirror nuovo. Il progetto della pipeline giornaliera, che rifà mirror, imbuto, livelli e residuo, è in [pipeline giornaliera](/progetto/pipeline-giornaliera/) (proposta, non attiva).

## 9. Stato della lista di controllo di #78

| voce del ticket | stato | dove | che cosa manca |
|---|---|---|---|
| livelli completati e uniti in una tabella per CIG | **fatto** | tabella unica 0.3.0 (7/12), L4 finito (977/977), regola PER | — |
| risultati intermedi documentati | **fatto** | [imbuto](/rendiconti/imbuto-dove-siamo/) 0.22 (§ 2.10 aggiornato), [mappa](/progetto/mappa-imbuto/) 0.18, punti nave [19/11](/rendiconti/punto-nave-2026-11-19/) e [7/12](/rendiconti/punto-nave-2026-12-07/), questo rendiconto | — |
| un solo stato finale per contratto | **fatto** | § 8.1 | — |
| metodologia ripetibile e riproducibile | **fatto** | § 8.3: prova da clone pulito della 1.1 | giro completo dal mirror alla prossima versione dell'imbuto |
| mancanze con peso, gravità e piano | **fatto** | [mappa § 4](/progetto/mappa-imbuto/) (M1-M14) | — |
| grafici | **fatto** | forbice (§ 3), giurisdizione **dopo i livelli** nella pagina [imbuto](/progetto/imbuto/#dopo-i-livelli-di-raffinamento-un-contratto-un-esito), mappa | — |
| pubblicazioni | **fatto in parte** | sito | documento per gli enti (#34/#35): decide Fabio |
| integrazioni | **fatto** | [integrazioni riusabili](/progetto/integrazioni/), Accesso Civico Online, transparency-monitor | — |
| dashboard dei contratti | **fatto** (19/11) | [cruscotto](/progetto/cruscotto-contratti/) | lo stato finale per CIG non è ancora una colonna dell'indice: c'è nei dati aperti |
| open data definitivo | **fatto** | [/dati/risultato-parziale/](/dati/risultato-parziale/): 667.303 CIG, due assi, livello, via, importo, ente, campagna, dizionario, CC BY-SA 4.0, SHA256SUMS | — |
| i 1.730 CIG da 40.000 € fuori dalle campagne | **fatto** | § 6.3 | — |
| processo annuale | **fatto in parte** | § 8.3, [pipeline giornaliera](/progetto/pipeline-giornaliera/) 0.1 | è un progetto: nessun giro completo provato su un mirror nuovo |
| revisione umana della comunicazione (commento del 21/11) | **da fare** | — | revisore esterno al gruppo, lista di controllo proposta nel ticket |

**Resta a persone:** la revisione esterna della comunicazione e la decisione di Fabio sugli invii. Fabio deve anche dire se gli incerti 2020-2023 si chiedono dopo i tetti (§ 6.3).

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-07 | 1.0 | Prima versione (#78): tabella unica rieseguita il 7/12 con L4 finito; certo, incerto e forbice per giurisdizione dal nuovo strumento `tools/verifiche/risultato_parziale.py` 0.1; precisione dei certi; copertura dell'incerto da parte delle campagne A-E (versione del 7/12); confronto con fonti terze; comandi e sha256; stato della lista di controllo. |
| 2026-12-07 | 1.1 | Chiuse le mancanze tecniche (#78). (1) I 1.730 CIG fuori dalle campagne spiegati uno per uno (§ 6.3). 298 non ICT tolti con la regola di perimetro via 6 + CPV (308 CIG in tutto, 1,63 mld; campione di 48, 0 cloud). 1.001 entrano nella campagna D 0.3. 324 hanno già l'atto. 103 sono di enti fuori ambito. Incerto 10,31 mld (era 11,94), coperto dalle campagne per il 90,2 % (era 63,7 %). Certo invariato. (2) Un solo stato finale ufficiale: le 114 differenze erano CIG letti da L4 dopo il 21/11. (3) Dati aperti per contratto in /dati/risultato-parziale/. (4) Prova da clone pulito della catena (§ 8.3). (5) Grafico della giurisdizione dopo i livelli; § 2.10 del rendiconto imbuto; pagina sulle integrazioni. La versione 1.0 resta nel registro git (commit d9160921). |
