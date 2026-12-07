---
title: "Risultato parziale: spesa ICT e cloud per giurisdizione prima dell'accesso civico"
subtitle: "Quanto è attribuito con certezza a Italia, UE ed extra-UE, quanto resta incerto e perché, con quale forbice, e che cosa dovrebbe sbloccare l'accesso civico"
date: 2026-12-07
lastmod: 2026-12-07
datiAl: 2026-12-07
description: "Rendiconto del risultato parziale (#78): contratti ANAC dal 2024 dopo tutti i livelli di raffinamento, certo e incerto per giurisdizione, forbice, precisione, campagne di accesso civico A-E con l'incerto che coprono, confronto con fonti terze, comandi e sha256 per rifare i numeri, stato della lista di controllo."
---

**Versione 1.0 del 2026-12-07** · ticket [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78) · [registro delle revisioni](#registro-delle-revisioni) · fotografia del giorno: [punto nave del 7/12/2026](/rendiconti/punto-nave-2026-12-07/)

Legenda: **[V]** misurato da noi, con il comando per rifarlo (§ 8); **[R]** riferito da terzi, non riprodotto; **[S]** stima. Tutti gli importi sono **valori dei contratti (CIG) al netto dei massimali di accordo quadro**, non spesa pagata in un anno (§ 5.4).

Questo rendiconto è il traguardo che Fabio ha chiesto il 19/11/2026 **prima** dell'accesso civico massivo ([DECISIONI](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md), [#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58)). Spetta a lui decidere se basta per autorizzare gli invii (§ 9).

## 1. In breve

Contratti ICT dal 2024 (strati S3-S6 dell'[imbuto](/progetto/imbuto/), dopo tutti i livelli di raffinamento): **287.563 CIG per 55,74 miliardi** [V]. Di questi, 40,42 miliardi sono ICT che non è cloud né infrastruttura (postazioni, software applicativo, servizi, reti). Il resto si divide così:

| giurisdizione del prodotto | **certo** | di cui cloud esterno | di cui datacenter dell'ente | di cui società ICT pubbliche | **incerto con marchio** di questa giurisdizione |
|---|---:|---:|---:|---:|---:|
| extra-UE | **0,96 mld** | 0,96 | — | — | 1,56 |
| UE | **0,24 mld** | 0,24 | — | — | 0,08 |
| Italia | **2,17 mld** | 0,08 | 1,94 | 0,14 | 0,01 |
| non determinata | 0,002 | 0,002 | — | — | — |
| **totale** | **3,37 mld** (13.648 CIG) | 1,29 (5.068) | 1,94 (7.849) | 0,14 (731) | 1,66 (1.765) |
| **incerto di giurisdizione ignota** | | | | | **10,29 mld** (47.329 CIG), di cui PSN 3,30 |

- **Certo:** 3,37 miliardi [V]. Nel solo **cloud esterno** (1,29 miliardi) la giurisdizione del prodotto è **extra-UE per il 74,8 %**, UE per il 18,6 % e Italia per il 6,4 %. Il datacenter dell'ente e le società ICT pubbliche sono italiani per costruzione (decisione di Fabio del 20/11/2026, [cloud in proprio](/rendiconti/cloud-in-proprio/)).
- **Incerto:** 11,94 miliardi, **3,5 volte il certo** [V]. 1,66 miliardi hanno un marchio noto: la giurisdizione si sa, ma non se il contratto è cloud, per esempio un Enterprise Agreement Microsoft. 10,29 miliardi sono residuo senza prodotto noto, di cui 3,30 miliardi di adesioni al Polo Strategico Nazionale (PSN) con servizio non noto.
- **Forbice:** l'incerto pesa tanto che oggi **non si può dire quale giurisdizione prevalga** nella spesa cloud e infrastruttura della PA (§ 3). Si può dire che **nel cloud comprato all'esterno e riconosciuto** prevale l'extra-UE.
- **Accesso civico:** le cinque campagne preparate (A-E) chiedono gli atti di **7,61 dei 11,94 miliardi incerti (63,7 %)** dal 2024 [V]. Restano fuori 4,33 miliardi: 0,49 miliardi sono la coda sotto 40.000 €, stimata a campione. **3,57 miliardi sono contratti da 40.000 € in su che non sono né nell'elenco dei mancanti né in una campagna** (1.730 CIG, § 6.3): va capito perché prima degli invii.

## 2. Che cosa si misura

- **Unità:** il contratto (CIG) della Banca dati nazionale dei contratti pubblici (ANAC). Periodo principale: **dal 2024**, perché solo da lì valgono le regole dei massimali e delle licenze ([imbuto § 2.7](/rendiconti/imbuto-dove-siamo/)). Il 2020-2023 è nel § 3.2, con le sue cautele.
- **Due assi per ogni contratto** (principio a imbuto, AGENTS § 8): *è cloud o infrastruttura?* e *di quale giurisdizione è il prodotto?* Ogni asse ha tre stati: escluso certo, incluso certo, incerto.
- **Giurisdizione del prodotto, non del fornitore.** Microsoft 365 rivenduto da un'azienda italiana è extra-UE ([metodo](/progetto/metodo-cloud-provider/), [criteri di sovranità](/progetto/criteri-sovranita/)).
- **Livelli di raffinamento** uniti in una sola tabella per CIG ([raffinamento](/progetto/raffinamento-imbuto/)): L2 regole sul testo, B1-B2 dataset BDNCP, L3 Claude Opus sul testo, L4 Claude Opus con gli atti (**finito: 977 CIG su 977 letti**), via 6 controvalidata, regole delle licenze, datacenter dell'ente (DC), verifiche a mano. Se due livelli non concordano vince la prova più forte. **14.547 CIG toccati**, 248 con disaccordo fra livelli ([esito](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-12-07/imbuto/spostamenti/riepilogo.md)).

## 3. Certo, incerto e forbice per giurisdizione

### 3.1 Dal 2024 [V]

![Forbice per giurisdizione dal 2024](/img/risultato-parziale/forbice.svg)

| giurisdizione | minimo (certo) | + incerto con marchio di questa giurisdizione | massimo (tutto l'incerto ignoto attribuito qui) |
|---|---:|---:|---:|
| extra-UE | 0,96 mld | 1,56 | 12,81 |
| UE | 0,24 | 0,08 | 10,61 |
| Italia | 2,17 | 0,01 | 12,46 |

**Come leggerla.**
- Il **minimo** è ciò che è provato.
- Il **massimo** è un limite logico, non una stima: è ciò che si avrebbe se tutto l'incerto di giurisdizione ignota (10,29 mld) fosse cloud di quella giurisdizione. Non succede, perché buona parte del residuo non è cloud: dei 977 CIG incerti che L4 ha letto con gli atti, solo 35 (3,6 %) sono risultati cloud e 578 (59 %) sono usciti come ICT non cloud o non ICT (§ 5.3).
- La differenza fra minimo e massimo è la misura di quanto non sappiamo. Per l'extra-UE va da 0,96 a 12,81 miliardi.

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

### 5.3 Residuo senza prodotto noto (6,99 mld, M1)

L'oggetto del CIG è troppo breve per dire il prodotto, e per la maggior parte di questi contratti **l'atto di gara non si trova da fonti aperte**. L'acquisizione per livelli (L0-L6: PVL, piattaforme, sezioni «Amministrazione trasparente», [acquisizione dei documenti](/progetto/acquisizione-documenti/)) ha trovato un documento che cita il CIG per pochi punti percentuali dei contratti cercati. Quando gli atti ci sono, spostano poco verso il cloud. **L4** ha letto con gli atti 977 CIG: 35 sono diventati cloud certo (per la sola quota cloud scritta negli atti: 2,0 M€), 503 ICT non cloud e 75 non ICT; gli altri restano incerti anche con l'atto. Il residuo è largo per scelta: contiene anche contratti che non sono ICT e che le regole non hanno tolto (§ 6.3).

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

Le cinque campagne sono in preparazione, **nessuna richiesta è stata inviata** ([pagina](/progetto/campagne-accesso-civico-ict/), versione del 7/12/2026) [V]:

| | campagna | richieste | enti | documenti | CIG | che cosa sblocca |
|---|---|---:|---:|---:|---:|---|
| A | documenti delle convenzioni e degli accordi quadro ICT (centrali di committenza) | 19 | 17 | 73 | — | listini e offerte delle convenzioni cloud e licenze: che cosa si può comprare con ciascun lotto, di quale produttore |
| B | acquisti fatti con le convenzioni cloud e licenze | 1.002 | 660 | 3.480 | 2.606 | quanta parte di ciascun derivato è cloud, e di quale giurisdizione |
| C | PSN: piani dei fabbisogni, progetti, contratti di utenza | 511 | 506 | 2.044 | 961 | quale parte della spesa PSN è housing/IaaS italiano e quale cloud degli hyperscaler |
| D | contratti ICT incerti senza atto dopo L0-L6 | 7.240 | 4.855 | 21.720 | 19.677 | il prodotto comprato nel residuo |
| E | residuo PNRR Misure 1.1 e 1.2 dopo la ricerca in rete | 4.119 | 4.102 | 12.357 | 5.177 | il servizio comprato con i fondi PNRR cloud |
| | **totale** (enti contati una volta) | **12.891** | **8.053** | **39.674** | **28.421** | |

### 6.2 Quanto dell'incerto coprono, dal 2024 [V]

Ogni CIG incerto è assegnato alla campagna che lo chiede. Gli importi sono euro netti.

| incerto | in campagna | quale | fuori da tutte |
|---|---:|---|---:|
| marchio noto, cloud da accertare | 1,07 mld (551 CIG) | B 1,07 | 0,59 mld (1.214) |
| PSN | 3,29 mld (833) | C 3,07; D 0,22 | 0,01 (14) |
| residuo senza prodotto | 3,25 mld (11.314) | D 2,44; B 0,76; E 0,05 | 3,73 (35.168) |
| **totale** | **7,61 mld (63,7 %)** | | **4,33 mld** |

La campagna A non ha CIG: chiede i documenti delle convenzioni, che valgono per tutte le adesioni. Il suo effetto si somma a quello di B.

**Che cosa ci si può aspettare [S].** Se le risposte arrivassero tutte, il PSN (C) e il marchio (A+B) diventerebbero in gran parte attribuibili. Sono 4,36 mld, cioè più del certo di oggi. Il residuo coperto da D ed E (2,49 mld) si sposterebbe soprattutto verso «ICT non cloud», come già è successo con L4. Quanto risponderanno gli enti non è misurato: lo dirà la prima ondata.

### 6.3 Che cosa resta fuori, e perché [V]

| motivo | CIG | mld netti |
|---|---:|---:|
| sotto i 5.000 € (soglia delle campagne, decisione di Fabio del 2/12) | 2.353 | 0,01 |
| coda da 5.000 a 40.000 € non cercata CIG per CIG (stimata a campione) | 31.727 | 0,50 |
| nell'elenco dei mancanti ma escluse dalle campagne (ambito soggettivo, recapito, regole) | 586 | 0,26 |
| **da 40.000 € in su, né nell'elenco dei mancanti né in campagna** | **1.730** | **3,57** |

Il blocco più grande sono **1.730 CIG per 3,57 mld**: residuo G1 (oltre 5 milioni) 129 CIG / 1,81 mld, residuo G3 1.126 / 1,18 mld, marchio 474 / 0,58 mld, PSN 1 / 0,001. Questi contratti non entrano nell'elenco dei mancanti del 20/11, che è l'ingresso della campagna D. Le ragioni possibili, **da verificare** prima degli invii:
- per il G1 la via 6 ha già letto un documento che però non decide;
- la ricerca L0-L6 non li ha coperti;
- il contratto non è ICT. Fra i G1 ci sono, per esempio, la gestione degli impianti termici dell'ASP di Catanzaro (B22A58B285, 134,8 M€), il welfare aziendale di Azienda Zero (BC7C312D60) e degli autobus ibridi della Regione Calabria (BB57EC9F45). Questi vanno tolti dall'incerto, non chiesti.

Si possono cercare per CIG nel [cruscotto dei contratti](/progetto/cruscotto-contratti/).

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
# 1. tabella unica degli spostamenti (pochi secondi; legge l'ultimo esito di ogni livello)
IMBUTO_STATI_FINALI=lavoro/rendiconto-78/stati-finali.csv.gz \
  python3 tools/verifiche/imbuto_spostamenti.py 2026-12-07
# 2. certo / incerto / forbice / campagne, e il grafico del § 3
IMBUTO_STATI_FINALI=lavoro/rendiconto-78/stati-finali.csv.gz \
  python3 tools/verifiche/risultato_parziale.py 2026-12-07
```

Esiti: [`esiti/2026-12-07/imbuto/spostamenti/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/esiti/2026-12-07/imbuto/spostamenti) e [`esiti/2026-12-07/risultato-parziale/`](https://github.com/mxmap-it/analisi-spesa-ict/tree/main/esiti/2026-12-07/risultato-parziale) (`riepilogo.json`, `riepilogo.md`). Lo stato finale per CIG si scrive in una cartella a parte (`IMBUTO_STATI_FINALI`), per non cambiare l'ingresso registrato che usano le campagne. Lo si congela nel registro con `tools/ingressi_lavoro.py congela` quando si ricalcolano anche le campagne.

### 8.2 Gli ingressi, con sha256

| ingresso | sha256 |
|---|---|
| `lavoro/imbuto/ict.csv` (imbuto 0.3.4, ripristinabile: `tools/ingressi_lavoro.py ripristina`) | `9604940172cd6f80b52617cf302fcaa7c7002fd06a1162ea93c782c9f8a2fd5c` |
| stato finale per CIG del 7/12 (uscita del passo 1) | `40765b3f49bc6a2f080e70ee7fcd9999690aad8907eacd51dae1becb36216d00` |
| `esiti/2026-12-07/imbuto/spostamenti/riepilogo.json` | `0cae4cd868f18bb9e05ebd5ab4619b4e5eef59c420f7c0dd3ef1e16025213465` |
| `esiti/2026-11-18/imbuto/tetti-cig-v2.csv` (massimali) | `9c90ebbcf32248f01be7d1474a4494e63f981444091787bac57f1f6a02239987` |
| `esiti/2026-11-18/imbuto/raffinamento-l2.csv` | `536cef26752663e344a6c7e0ef9ca48fb0584dab15fada3c0af9b6af36e06018` |
| `esiti/2026-11-18/imbuto/raffinamento-l3.csv` | `d1d5d5657ccd752c7c2a83753cfeaf90872f3e7fd43b6d6aaf0128bd6f0f3bd8` |
| `esiti/2026-11-19/imbuto/bdncp/v0.2/segnali.csv.gz` (B1-B2) | `4143155146ca0d39c9366a1a66ad0542e6a1179f6e70740110f73ef325f07659` |
| `esiti/2026-11-18/imbuto/licenze-cig.csv` | `1cc5cc5e569bc731b0a33a83ece5fcec9eb2016b82e4a72c4436e86447fae3a7` |
| `esiti/2026-11-20/imbuto/datacenter/datacenter-cig.csv.gz` (DC) | `6773f03cd5bb20a2b907ea3f0f818a30199993d178e4fb3cec96b95013e09cc3` |
| `esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `1ffa1feacd9d9f935facd85d90bf758bfc7c14a37c8384201622d671dd652b62` |
| `esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz` | `d8065b7cbeec120e458db15f72264ace7b708ae5c93ba240627ea85f8400a754` |

L4 (489 file in `report/metodo/llm/raffinamento-l4/esiti/`), via 6 (`dati/classificazioni/imbuto-revisione.jsonl`) e le verifiche a mano sono versionati in git. L'elenco completo con lo sha256 di ogni file sta in `riepilogo.json`.

### 8.3 Ripetibilità e riproducibilità

- **Ripetibilità dell'imbuto** [V]: il 19/11 tutti i passi deterministici sono stati rifatti da zero (69 minuti). Dei 22 file, 14 sono identici byte per byte, 3 uguali con le righe in ordine diverso e 5 uguali nei numeri. Esito in [`esiti/2026-11-19/ripetibilita/`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-11-19/ripetibilita/esito.md).
- **Clone pulito delle fonti** [V]: il 20/11 tutti i 28 ingressi di lavoro sono stati ripristinati dal registro, identici per sha256. Lo stato finale e la tabella unica si sono riprodotti. Il `riepilogo.json` è diverso solo nei metadati (`esiti/2026-11-20/fonti/`).
- **Non ripetibili per natura:** L3, L4 e la via 6 sono letture di un modello linguistico. Si rileggono dagli esiti versionati, non si rifanno.
- **Ogni anno:** stessi comandi su un mirror nuovo. Il progetto della pipeline giornaliera, che rifà mirror, imbuto, livelli e residuo, è in [pipeline giornaliera](/progetto/pipeline-giornaliera/) (proposta, non attiva).

## 9. Stato della lista di controllo di #78

| voce del ticket | stato | dove | che cosa manca |
|---|---|---|---|
| livelli completati e uniti in una tabella per CIG | **fatto** | tabella unica 0.2.0 rieseguita il 7/12; L4 finito (977/977) | — |
| risultati intermedi documentati | **fatto** | [imbuto](/rendiconti/imbuto-dove-siamo/) 0.21, [mappa](/progetto/mappa-imbuto/), punti nave [19/11](/rendiconti/punto-nave-2026-11-19/) e [7/12](/rendiconti/punto-nave-2026-12-07/), questo rendiconto | il § 2.10 del rendiconto imbuto ha ancora le cifre del 19/11 |
| metodologia ripetibile e riproducibile | **quasi** | § 8 | rifare `tools/verifiche/ripetibilita.sh` sulla versione attuale (M12: l'ultimo giro completo è del 19/11, prima di DC e della tabella 0.2.0) |
| mancanze con peso, gravità e piano | **fatto** | [mappa § 4](/progetto/mappa-imbuto/) (M1-M14) | — |
| grafici | **fatto in parte** | mappa (imbuto, relazioni, mancanze, giurisdizione), forbice (§ 3) | il grafico «giurisdizione» della pagina [imbuto](/progetto/imbuto/) mostra gli inclusi certi **prima** dei livelli (47/14/39 %): va affiancato da quello dopo i livelli |
| pubblicazioni | **fatto in parte** | sito | documento per gli enti (#34/#35): decide Fabio |
| integrazioni | **fatto in parte** | [fonti e dataset](/progetto/fonti-e-dataset/) (92 strumenti), Accesso Civico Online, transparency-monitor | manca una pagina che dica che cosa possono riusare altri progetti, e come |
| dashboard dei contratti | **fatto** (19/11) | [cruscotto](/progetto/cruscotto-contratti/) | lo stato finale per CIG della tabella unica non è ancora una colonna dell'indice |
| open data definitivo | **da fare** | — | tabella per CIG con stato sui due assi, giurisdizione, livello decisivo, euro netti, licenza CC BY-SA 4.0 e dizionario dei campi in `/dati/`. La base esiste (stato finale per CIG, 667.303 righe), manca la pubblicazione |
| processo annuale | **fatto in parte** | § 8.3, [pipeline giornaliera](/progetto/pipeline-giornaliera/) 0.1 | è un progetto: nessun giro completo provato su un mirror nuovo |
| revisione umana della comunicazione (commento del 21/11) | **da fare** | — | revisore esterno al gruppo, lista di controllo proposta nel ticket |

**In più, prima degli invii:** capire i 1.730 CIG da 40.000 € in su fuori dalle campagne (§ 6.3).

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-07 | 1.0 | Prima versione (#78): tabella unica rieseguita il 7/12 con L4 finito; certo, incerto e forbice per giurisdizione dal nuovo strumento `tools/verifiche/risultato_parziale.py` 0.1; precisione dei certi; copertura dell'incerto da parte delle campagne A-E (versione del 7/12); confronto con fonti terze; comandi e sha256; stato della lista di controllo. |
