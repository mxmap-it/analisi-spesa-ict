---
title: "Acquisizione dei documenti: modalità a complessità crescente"
date: 2026-10-29
description: "Come troviamo il documento che chiarisce che cosa compra un contratto pubblico: dai dati strutturati al crawling di Amministrazione trasparente fino all'accesso civico generalizzato, in ordine di costo e complessità."
weight: 40
gruppo: documenti
---

Spesso il testo di un contratto in BDNCP non basta a dire **quale prodotto** si compra e **sotto quale giurisdizione** (esempio: «adesione alla convenzione PSN, piano dei fabbisogni …»: il PSN vende servizi italiani ed extra-UE). Serve un documento: la determina, il contratto, il piano dei fabbisogni, la scheda del prodotto.

Usiamo **più modalità di acquisizione**, in ordine di complessità e costo crescenti. Si passa alla modalità successiva solo per i contratti che quella precedente non ha chiuso. Ogni documento trovato è archiviato con il suo sha256, il testo estratto (anche con OCR) e la **modalità che lo ha trovato** (`trovato_con.livello` nel [dataset CIG → atti](/progetto/formato-classificazione/)). Così si misura, modalità per modalità, quanto copre e quanto costa.

| livello | modalità | cosa usa | costo | stato |
|---|---|---|---|---|
| **L0** | Testo del contratto | oggetto, CPV, aggiudicatari, importo in BDNCP/ANAC | nullo | in uso |
| **L1** | Dati strutturati collegati | collegamento all'accordo quadro (`cig_accordo_quadro`), base di conoscenza delle iniziative (Consip, PSN, regionali), dati aperti PNRR (CUP), catalogo ACN | nullo, deterministico | in uso; dipende dalla qualità dei collegamenti ANAC (R01) |
| **L2** | Avvisi europei (TED) | per le gare sopra soglia, gli avvisi eForms contengono l'indirizzo dei documenti di gara (BT-15) | basso, deterministico | sperimentato (`tools/acquisizione/ted_l2.py`, #27) |
| **L3** | Piattaforme di e-procurement | dal 2024 ogni gara passa da una piattaforma certificata (MePA, Sintel, START, piattaforme commerciali) che pubblica la documentazione | basso-medio; il link per CIG viene dalla PVL (campo `documenti_di_gara_link`, dal 2024; vedi `report/metodo/acquisizione/dettaglio-cig.md`) | residuo S6 finito il 7/11 (#57, misure sotto) |
| **L4** | Crawling mirato di Amministrazione trasparente | sito dell'ente da IndicePA → sezione «Bandi di gara e contratti» → riconoscimento del software di trasparenza (pochi fornitori coprono la maggior parte degli enti) → ricerca per CIG → scaricamento | medio, deterministico e ripetibile | in uso: residuo S6 finito il 9/11 (#68), ripassi in #73 (misure sotto) |
| **L5** | Ricerca assistita da modello linguistico | per i casi che L1-L4 non chiudono: l'agente cerca sul web e nei siti degli enti, scarica con lo strumento di archiviazione, legge il testo estratto | alto (token) | in uso sul residuo (via 6; livello L4 del [raffinamento](/progetto/raffinamento-imbuto/)) |
| **L6** | Segnalazione umana | gli annotatori indicano quale documento esterno servirebbe (determina, piano dei fabbisogni, contratto, convenzione, scheda prodotto); le richieste alimentano una coda (`dati/annotazioni/documenti-da-cercare.jsonl`) per L2-L5 | tempo dei volontari | in uso ([annotazioni](/annotazioni/)) |
| **L7** | Accesso civico generalizzato (FOIA) | richiesta formale all'ente per i documenti non pubblicati | molto alto: richiede un sistema dedicato per richieste massive, scadenze, solleciti e ricorsi; è un **progetto a parte** | ultima istanza: elenco preparato, nulla inviato; si fa **solo alla fine**, dopo il rendiconto del risultato parziale (decisione di Fabio del 19/11/2026, #78); a regime in una campagna permanente alimentata ogni giorno dalla [pipeline giornaliera](/progetto/pipeline-giornaliera/) (progetto 0.1, #89) |

## Principi

- **Prima il deterministico.** L1-L4 sono codice ripetibile: lo stesso input dà lo stesso documento, senza token. L5 e L7 servono solo per il residuo.
- **Priorità per importo.** Si cercano prima i documenti dei contratti che pesano di più nella spesa e di quelli con giurisdizione «non determinabile».
- **Una volta per sempre.** Un documento trovato resta nel dataset CIG → atti, con sha256: non si cerca più ed è riutilizzabile da chiunque.
- **Ogni modalità è misurata.** Per ciascun livello pubblichiamo la quota di contratti chiusi, il costo e i blocchi incontrati (siti irraggiungibili, scansioni, CAPTCHA che non aggiriamo).
- **Ogni ostacolo diventa una richiesta di policy.** Se un documento dovuto non è raggiungibile, lo segnaliamo (R16-R20): il link CIG → atto in BDNCP renderebbe superflui i livelli L4-L7.

## Contratti PNRR cloud mai cercati in rete (in corso dal 2/12/2026, #86)

Decisione di Fabio del 2/12/2026: prima di chiederli con l'accesso civico (campagna E delle [campagne sulla spesa ICT](/progetto/campagne-accesso-civico-ict/)), i CIG PNRR delle Misure 1.1 e 1.2 ancora incerti nell'imbuto e mai passati per L0-L6 si cercano con gli stessi livelli. Sono **8.301 CIG per 137,2 M€** (8.300 della Misura 1.2; 8.281 non ancora chiesti in B o C), quasi tutti dei Comuni, 6.371 del 2023. L0-L1 non si rifanno: sono incerti dopo i passaggi deterministici dell'imbuto. Solo 1.115 hanno un link PVL (L3); gli altri vanno a L4.

- Ingresso: `tools/acquisizione/pnrr12_ingresso.py` → `lavoro/pnrr12/ingresso.csv` (per importo decrescente).
- Giro ripartibile e idempotente: `tools/acquisizione/pnrr12.sh` (L3 → MePA → L4 → L4-js, fasi con FINITO, guardia disco, ≥ 5 s per host, sezioni AT escluse da robots.txt solo di notte con il robots.txt archiviato). Stima 1,5-2 giorni.
- Misura: `tools/verifiche/pnrr12_avanzamento.py` → `esiti/<data>/acquisizione/pnrr12-avanzamento.json`, `lavoro/pnrr12/STATO.md`; il residuo (`lavoro/pnrr12/residuo.csv`) è l'ingresso della campagna E quando L3-L4 sono finiti. L5 e L6 non partono da soli.

## Residuo S6: misure finali (9/11/2026, #57)

Giro L3 + MePA finito il 7/11 (37.780 righe di esito, 28.583 CIG); L4 fermato dalla guardia disco il 7/11, ripreso e **finito il 9/11 alle 19:45**: 4.007 enti su 4.352 elaborati (16.127 dei 16.403 CIG senza link); 345 enti con robots.txt che esclude la sezione sono rinviati alla fascia notturna (ORE_AT 21-7). Dal 9/11 sera è in corso il **ripasso dei 436 enti in errore di rete** con lo stesso strumento (#73). Verifica ripetibile: `tools/verifiche/residuo_s6_riepilogo.py 2026-11-09` → `esiti/2026-11-09/acquisizione/residuo-s6-riepilogo.json`, `residuo-s6-piattaforme.csv`, blocchi in `residuo-s6-blocchi.csv` (`residuo_s6_copertura.py`). Ogni atto registra il livello che l'ha trovato (`dati/atti/atti-server.jsonl`, `trovato_con.livello`).

| livello | CIG provati | CIG trovati | con documento | con documento che cita il CIG | euro (doc. che cita) | atti registrati |
|---|---:|---:|---:|---:|---:|---:|
| L3 link PVL | 11.589 | 2.483 (21,4 %) | 1.076 (9,3 %) | **453 (3,9 %)** | 262,1 M€ | 453 CIG |
| MePA (vetrina pubblica) | 591 | 0 | 0 | 0 | 0 | — |
| L4 «Bandi di gara e contratti» | 16.127 (4.007 enti) | 4.430 (7,37 mld) | 844 (981 prima del filtro, vedi sotto) | **82** | 42,6 M€ | 82 CIG |
| L4-js (pagine AT rese con browser, #73) | 1.266 (152 enti) | 187 (230,3 M€) | 19 (3,1 M€) | **1** | 0,07 M€ | 1 CIG |

- **Costo:** zero token. L3 33.826 richieste, 68 ore-CIG di orologio (10 host in parallelo, ≥ 5 s per host: circa 14 ore reali); MePA 2 ore con Playwright; L4 21.885 richieste, 67 ore-ente.
- **Esiti degli enti L4 (4.007):** CIG trovati 1.319, sezione raggiunta senza CIG 520, sezione non trovata 901, errore di rete 436 (di cui 41 della Difesa: difesa.it ed esercito.difesa.it in timeout), sito ignoto 394, blocco 261 (HTTP 403 237, anti-bot 15, login 5, HTTP 401 3, HTTP 429 1), pagina in JavaScript quasi vuota 176.
- **L4-js, fase 1 finita (9/11 21:42, #73):** dei 176 enti L4 «pagina in JavaScript quasi vuota», 152 hanno CIG senza link nel residuo e sono stati ripassati con Chromium headless (`tools/acquisizione/at_cig_js.py`, max 2 browser, ≥ 5 s per host; se la pagina AT è povera si riparte dal sito IndicePA). Esiti degli enti: CIG trovati 46, sezione raggiunta senza CIG 25, sezione non trovata 48, ancora quasi vuota 32, errore 1. **187 CIG trovati (230,3 M€), 19 con documento (81 documenti), 1 solo con documento che cita il CIG** (8824052E0E, 70.000 €, atto registrato livello L4-js). Livello separato nel riepilogo: nessun CIG L4-js aveva già una riga L4 (0 sovrapposti). Costo: 1.229 richieste, 6,6 ore-ente, zero token.
- **«JavaScript» che erano URL AT errati (#73, R82):** rilettura una per una degli URL AT dichiarati dei 152 enti (`tools/verifiche/l4js_url_at.py` → `esiti/2026-11-09/acquisizione/l4js-url-at.csv`, ente, URL dichiarato, HTTP, sha256 della risposta): **125 su 152 (82 %) sono URL errati**: 53 radici di piattaforma condivise da più enti (datitrasparenti.it, sitod.regione.sardegna.it…), 15 cartelle di file statici (`/sites/default/files/`, `/content/dam/`, `/images/stories/`), 57 risposte d'errore (HTTP 404, 500, 503, 400, 403, errore di rete); sui 142 con URL, HTTP 404 41, 500 20, 503 5. Altri 15 rispondono 200 ma sono quasi vuoti anche senza JavaScript, 10 non hanno URL AT dichiarato, **solo 2 sono pagine davvero scritte in JavaScript**. Dei 125, 31 hanno comunque dato CIG nel ripasso (ripartendo dal sito IndicePA o seguendo il redirect).
- **Filtro dei non-documenti (#73):** `at_cig.py` contava come «documenti» anche fogli di stile, script, font e immagini raccolti dai link della pagina (es. `href` dei `<link>`). Ora `filtra_documenti` li scarta per estensione, tipo MIME o primi byte (test `tests/test_at_cig_documenti.py`). Rimisurato su L4: 217 righe CIG cambiano, 356 file scartati (soprattutto `.css`), **139 CIG passano da «con documento» a «solo pagina» (983 → 844)**; nessun CIG perde un documento che cita il CIG (82 restano 82). L4-js: 12 file scartati, 19 CIG con documento invariati.
- **Residui L4 (#73):** ripasso dei 436 errori di rete (in corso), 345 enti rinviati per robots.txt (fascia notturna, stesso giro), fase 2 L4-js: Difesa (48 enti, 41 in errore: candidati ad altra origine o all'accesso civico; dal server curl va in timeout TCP anche il 9/11 sera, nuovo tentativo con browser nelle ore 1-5 a 30 s per host, poi blocco/indisponibilità registrato).
- **Blocchi L3 (CIG / host):** robots.txt 1.126 / 381, HTTP 403 641 / 197, anti-bot 115 / 30, login 115 / 36, HTTP 429 2 / 1. Errori di rete 1.445.
- **Per piattaforma (L3):** generico 7.092 CIG su 2.447 host, 402 con documento che cita il CIG; PortaleAppalti (Maggioli) 1.180 CIG, 681 bloccati (quasi tutti robots.txt), 51 con documento che cita; link alla sola home 3.292 CIG, nessun esito; esop 25, nessun esito; 234 link PVL puntano al cruscotto ANAC stesso (`dati.anticorruzione.it`). Migliori: urp.cnr.it 22, trasparenza.aci.it 17, piattaforma.asmecomm.it 12, montedoro.traspare.com 11 CIG con documento che cita il CIG. Peggiore: Intercent-ER, 109 CIG su 119 esclusi da robots.txt.
- **Cosa sposta nell'imbuto** (input per #66, `esiti/2026-11-09/imbuto/residuo-s6-per-66.csv`, un CIG per riga): con un documento che cita il CIG, leggibile dalla via 6, **536 CIG per 304,8 M€** (535 prima di L4-js); di questi **S6/G3 455 CIG su 21.525 (2,1 %), 81,6 M€ su 3,84 mld (2,1 %)**; ICT incerti 2 su 70 (191,7 M€); G2 11 (24,3 M€); nuovi da RX 55 (6,8 M€); G4 13. Materiale più debole (documento senza il CIG, o solo pagina che cita il CIG): G3 1.214 + 3.687 CIG (997 M€). Il ricalcolo non è fatto qui: spetta a #66.
- **Raccomandazioni nuove:** R66 (link PVL generici), R67 (atti AT senza CIG), R68 (robots.txt delle piattaforme certificate), R82 (URL della sezione AT in IndicePA e nel registro L.190).
- **Elenco unico accesso civico rigenerato (9/11 notte, dopo L4-js):** 28.902 voci (756 convenzioni + 28.047 CIG residuo + 99 C1), `verifica_elenco.py` ok.

## Misure L3 sul residuo S6 (7/11/2026, parziali)

Sul residuo S6 dell'imbuto che la via 6 non copre (28.583 CIG: 70 ICT con importo incerto, 21.525 G3 oltre i primi 1.000, 2.395 G2, 3.593 entrati con «sw»/«connettività», 1.000 G4 a campione) lo strumento per famiglia di piattaforma (`tools/acquisizione/piattaforme_cig.py`, lanciato da `residuo_s6.sh`) segue il link PVL, cerca il CIG e scarica i documenti collegati. Misura: `tools/verifiche/residuo_s6_copertura.py`, esito in `esiti/2026-11-07/acquisizione/`.

- **Senza link PVL: 16.403 CIG su 28.583 (57 %)**, quasi tutti precedenti al 2024: per loro L3 non si applica (servono L4-L5). Fra questi 55 dei 70 ICT incerti (11,3 mld) e 2.222 dei 2.395 G2.
- **Con link: 12.180 CIG.** Famiglie: generico 7.092, home della piattaforma 3.292, PortaleAppalti 1.180, MePA (JavaScript, non tentato) 591, esop 25. 4.217 host diversi.
- **Primi 2.093 CIG con link elaborati** (circa 35 minuti di orologio, 10 host in parallelo, 5 s per host, zero token): CIG citato in una pagina pubblica 137 (6,5 %), CIG con documenti scaricati 62 (201 + 21 documenti), **CIG con almeno un documento che cita il CIG 20** (1,0 %); robots.txt che esclude 317, blocchi 19 (anti-bot ANAC, 403), link alla sola home 314. Costo medio circa 8 s di lavoro per host e 1,3 richieste per CIG.
- Il link PVL porta raramente all'atto: è il limite di L3 (R30). Il residuo va a L4 (sezioni «Bandi di gara e contratti») e L5.
- **Host AT esclusi da robots.txt** (trasparenza-pa.net, cloud.urbi.it, sicopat2: `config/at_robots_esenti.txt`): per AGENTS.md §3 robots.txt non vincola le sezioni AT (art. 9 d.lgs. 33/2013). Si ripassano di notte (21-7, `residuo_s6_at.sh`) con robots.txt archiviato come evidenza di violazione. Per le piattaforme di e-procurement (SATER, Sintel) robots.txt resta vincolante. Blocchi in `esiti/2026-11-07/acquisizione/residuo-s6-blocchi.csv`, da validare nel monitoraggio PVL/AT.
- **MePA con browser reale** (`tools/acquisizione/mepa_cig.py`, Playwright, 6 s fra richieste): l'unica ricerca pubblica è la vetrina dei bandi. La ricerca funziona (controllo: il numero bando 6666984 restituisce Microsoft EA 3048), ma i CIG di ordini, trattative e RDO chiuse delle amministrazioni non hanno pagina pubblica: 85 su 85 provati finora senza esito. **R: Consip pubblichi la pagina per CIG degli acquisti MePA.**
- **L4 per i 16.403 CIG senza link** (`tools/acquisizione/at_cig.py`): un giro per ente, dagli importi maggiori. URL AT dalla tabella del monitor AT; ricerca della sezione e browser riusati dal monitoraggio PVL/AT (`visibilita_pa`). Poi la **ricerca interna per CIG**: moduli GET della sezione bandi, WordPress e Drupal, e in mancanza i campi di ricerca con Chromium headless; 25 CIG per ente. **Primi 66 enti (2.018 CIG): CIG trovati 338 per 6,2 mld, CIG con documenti 117, con un documento che cita il CIG 24.** Esiti degli enti: CIG trovati 16, sezione raggiunta senza CIG 10, blocco 10, errore 12, pagina in JavaScript 6, sezione non trovata 6, sito ignoto 6. Con la ricerca interna i CIG trovati passano da 3 su 79 enti a 338 su 66.
- **L3 con la ricerca interna:** su 3.358 CIG con link elaborati, 23 trovati in più con la ricerca del portale; CIG con un documento che cita il CIG 57.
- **Aggiornamento 7/11, notte:**
  - **L4**, 181 enti (4.094 CIG): **735 CIG trovati per 6,7 mld**, 242 con documenti, 32 con un documento che cita il CIG. Quasi tutto viene dai moduli di ricerca GET (695 CIG in 65 enti). Il ripiego con browser (ricerca di visibilita-pa) è stato provato su 22 enti con 30 ricerche e ha trovato 6 CIG in 2 enti.
  - **L3**, 4.075 CIG con link elaborati: 117 CIG con un documento che cita il CIG, 73 trovati con la ricerca del portale. **MePA**: 582 CIG provati, nessuno con una pagina pubblica (R62).
  - **ariaspa** ripassato in https: 43 dei 45 errori diventano «link alla sola home».
  - **Regole dei blocchi sostituite con visibilita-pa**, confronto su 2.160 pagine già scaricate (`tools/verifiche/blocchi_vpa_confronto.py`): concordano 2.116. Le 44 diverse sono tutte falsi blocchi delle regole vecchie: un CAPTCHA in un modulo (sardegnacat), un dominio captcha nella CSP (tuttogare), la parola «Imperva» nel testo di una gara (ACI). Questi CIG sono stati ripassati. robots.txt: 59 host su 59 concordi.
- Esiti: `esiti/2026-11-07/acquisizione/residuo-s6*.{json,csv}` (`tools/verifiche/residuo_s6_copertura.py`).

## Misure finora (29/10/2026)

- **L0-L1:** dati aperti ANAC verificati: né l'OCDS bulk né il dataset delle pubblicazioni contengono link ai documenti. Il dataset delle pubblicazioni ha solo CIG e date.
- **L5 (giro 2 della via 6):** con la ricerca web generica un atto dell'ente che cita il CIG si trova in circa 1 contratto su 10. Lo strumento web dell'agente non legge i PDF; da qui lo strumento di archiviazione con estrazione del testo.
- **L6:** prime annotazioni in corso.

## Prima e dopo il 2024

Con il nuovo Codice dei contratti (d.lgs. 36/2023) dal 2024 ogni fase dell'acquisto passa da piattaforme certificate, che trasmettono le schede alla BDNCP. I documenti di gara dovrebbero essere raggiungibili da un puntatore nei dati. Prima, i documenti stavano solo sui siti degli enti, senza un collegamento leggibile da una macchina tra CIG e documento.

Copertura misurata del link ai documenti per CIG e mappa delle piattaforme: [Dove sono i documenti di gara](/progetto/sistemi-documenti/) (65,1 % dei CIG 2024-2026).

Per il periodo dal 2024 contano quindi soprattutto i livelli L1-L3, che leggono il puntatore; per il periodo precedente servono scraping e accesso civico (L4-L7). In entrambi i casi non c'è un campo che dica quale prodotto si compra né sotto quale giurisdizione.

Il quadro normativo è **riferito, da verificare** sulle delibere ANAC 261, 263 e 264/2023.

**Misura avviata** nella settimana del 2 novembre 2026 (primi esiti nella pagina [Dove sono i documenti di gara](/progetto/sistemi-documenti/)):
- quota di contratti con il puntatore ai documenti;
- quota di puntatori funzionanti;
- quota di documenti coerenti con il CIG e leggibili;
- completezza delle fasi di esecuzione;
- confronto con il 2022-2023.

Dettaglio e percorso multi-livello in [prima-e-dopo-2024.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/acquisizione/prima-e-dopo-2024.md) (#57).

## Registro delle revisioni

| data | modifica |
|---|---|
| 2026-12-03 | L7: rimando alla pipeline giornaliera e alla campagna permanente di accesso civico (progetto, #89) |
| 2026-12-02 | contratti PNRR cloud mai cercati in rete: giro L3-L4 avviato, residuo per la campagna E di accesso civico (#86) |
| 2026-11-19 | revisione di coerenza: stati dei livelli L2, L4, L5, L7 aggiornati (L7 solo alla fine, #78), cella in più nella riga L3 |
| 2026-11-09 | L4 finito (4.007 enti, residui in #73); misure finali L3, MePA e L4 sul residuo S6, input per l'imbuto (#57, #66) |
| 2026-11-07 | misure L3 sul residuo S6 della via 6 (#57) |
| 2026-10-31 | prima e dopo il 2024: puntatori ai documenti nella BDNCP, misura in programma, percorso multi-livello |
| 2026-10-29 | prima versione: livelli L0-L7, principi, prime misure |
