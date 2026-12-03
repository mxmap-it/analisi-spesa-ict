---
title: "Pipeline giornaliera e campagna permanente di accesso civico"
date: 2026-12-03
description: "Architettura e piano del sistema che ogni giorno, da solo, aggiorna il mirror ANAC, rifà l'imbuto, cerca i documenti dei contratti incerti (livelli L0-L6, sezione Amministrazione trasparente compresa) e chiede con l'accesso civico, in una campagna permanente di Accesso Civico Online, solo ciò che resta introvabile. Orari, durate misurate, risorse, ripartenza, cosa manca, rischi e metriche."
weight: 48
gruppo: documenti
---

**Stato: progetto, versione 0.1 (3/12/2026), epica [#89](https://github.com/mxmap-it/analisi-spesa-ict/issues/89).** Nessun cron nuovo, nessun invio. Gli orari e i valori sono **proposte per Fabio** [S]; le durate sono misurate dai job esistenti dove indicato [V]. Lato Accesso Civico Online la parte nuova è la [specifica 19, campagna permanente](https://hermescenter.github.io/accessociviconline/spec/19-campagna-permanente.html) (proposta, [hermescenter/accessociviconline#18](https://github.com/hermescenter/accessociviconline/issues/18)).

**Obiettivo di Fabio (3/12/2026).** Un sistema online che ogni giorno, in automatico, riprocessa la pipeline della spesa ICT (mirror e [imbuto](/progetto/imbuto/), [acquisizione dei documenti](/progetto/acquisizione-documenti/) L0-L7, compresa la ricerca nella sezione «Amministrazione trasparente» dell'ente, con fonte canonica AT in [transparency-monitor](https://github.com/mxmap-it/transparency-monitor)) e invia l'accesso civico dove serve tramite [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/), con una **campagna permanente**.

**Due decisioni prese restano in vigore finché Fabio non le cambia:** l'accesso civico parte solo dopo il rendiconto del risultato parziale (19/11/2026, [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78)); ogni campagna è approvata da una persona prima dell'invio (Accesso Civico Online, CAM-R06). La pipeline si può costruire e provare a vuoto senza toccarle.

## In breve

![Flusso della pipeline giornaliera: mirror, imbuto, acquisizione L0-L6, residuo verso la campagna permanente, invio, risposte, atti L7 che tornano all'imbuto e pubblicazione](/img/pipeline-giornaliera/flusso.svg)

1. **01:00, mirror incrementale.** Controllo con HEAD delle 1.801 risorse ANAC censite; si scarica solo ciò che è cambiato, nell'archivio append-only con sha256.
2. **02:00, imbuto**, solo se è cambiato almeno un ingresso: strati S0-S6 sui due assi (è cloud? quale giurisdizione?).
3. **04:00, coda di acquisizione**: contratti incerti nuovi e ripassi; livelli L0-L3 (dati collegati, TED, link della PVL alle piattaforme).
4. **L4 «Amministrazione trasparente»**: ricerca per CIG nella sezione AT dell'ente, con l'indirizzo della sezione preso dal rilascio IndicePA arricchito di transparency-monitor; di notte (21-7) le sezioni escluse da robots.txt.
5. **L5 e L6** solo sul residuo e solo se Fabio li accende per la pipeline (tetto di token al giorno).
6. **07:00, residuo → righe** della campagna permanente via API (chiave ente + CIG + tipo di documento) ed elenco dei **documenti noti**, che fa ritirare le righe il cui documento è comparso online.
7. **Accesso Civico Online** deduplica, applica le regole approvate, invia nei limiti per ente (prima richiesta singola, poi una al mese), segue termini, solleciti e riesame.
8. **Risposte**: ogni documento ottenuto torna qui come atto **L7** con sha256, entra nell'imbuto e sposta il contratto da incerto a certo.
9. **09:00, pubblicazione**: mappa dell'imbuto, cruscotto, sito (`hugo` + `link_sito.py`), push.
10. Ogni fase è ripartibile, scrive il proprio esito in `stato/pipeline/AAAA-MM-GG.json` e non parte se la precedente non ha finito; un solo job pesante alla volta.

## 1. Il flusso, fase per fase

Orari in Europe/Rome [S]. Le durate «misurate» vengono dai log e dagli esiti indicati; le altre sono stime [S].

| fase | orario | cosa fa | durata | peso sul server | strumenti esistenti |
|---|---|---|---|---|---|
| P1 mirror incrementale | 01:00 | HEAD sulle risorse di `config/anac-risorse.jsonl`, scarica le cambiate, scrive l'elenco delle cambiate | sonda di 264 risorse: 4,5 min (3/12, 06:10-06:14) [V]; 1.801 risorse: 15-30 min [S]; nei giorni dei delta mensili fino a qualche ora (OCDS: file fino a 5,2 GB) | rete e disco, RAM bassa | `mirror_anac.py` (ripartibile, salta gli invariati), `sonda.py`, `censisci_anac.py` |
| P2 imbuto | 02:00, se P1 ha cambiato un ingresso | base duckdb su disco, `imbuto.py`, `imbuto_bdncp.py`, spostamenti rispetto alla versione precedente | variante A dell'imbuto 0.3.4: 53 min (9/11, 16:43-17:36), varianti B-D 36-40 min; `imbuto_bdncp.py` 4 min [V] | **job pesante**: RSS 0,8-1,8 GB con duckdb su disco, `memory_limit` 6 GB, nice 19 | `tools/analisi/imbuto.py`, `tools/verifiche/imbuto_prova_034.py` (base duckdb), `imbuto_bdncp.py`, `imbuto_spostamenti.py` |
| P3 coda, L0-L3 | 04:00-12:00 | incerti nuovi e ripassi a 90 giorni; dati collegati, TED, link PVL | L3 sul residuo S6: 11.589 CIG, 33.826 richieste, circa 14 ore reali con 10 host in parallelo [V] (circa 4 s per CIG) | rete, ≥ 5 s per host; RAM bassa | `piattaforme_cig.py`, `ted_l2.py`, `mepa_cig.py`, `residuo_s6_ingresso.py`, `pnrr12_ingresso.py` |
| P4 L4 AT | dopo P3; 21-7 per le sezioni escluse da robots.txt | sezione «Bandi di gara e contratti», ricerca per CIG, browser per le pagine in JavaScript | L4 sul residuo S6: 4.007 enti, 21.885 richieste, 67 ore-ente [V] (circa 1 minuto per ente) | rete; il browser (max 2) è medio | `at_cig.py`, `at_cig_js.py`, `residuo_s6_at.sh`, `visibilita_pa` (`locate.link_at`) |
| L5, L6 | solo se accesi | ricerca con modello sul residuo; segnalazioni dei volontari | token: tetto da decidere | nessuno sul server (abbonamento) | `tools/llm/` (via 6), `tools/annotazioni/` |
| P5 righe | 07:00 | residuo dopo L0-L6 → righe con chiave, provenienza e priorità → `POST /righe` | pochi minuti [S] (le campagne A-E: circa 15 min per il primo giro di estrazione [V]) | leggero | `campagne_accesso_civico_ict.py`, `programmazione_mensile_aco.py`, `campagna_aco.py`, `ambito_soggettivo.py`, `pec_enti.py` |
| P6 documenti noti | 07:00, con P5 | `dati/accesso-civico/documenti-noti.json`: chiave → URL, sha256, livello | minuti [S] | leggero | `dati/atti/` (`spesaict.atto/1`), `tools/llm/registro.js` |
| (Accesso Civico Online) | 0-24, 7 giorni su 7 | coda, invii PEC, ricezione, termini | continuo | processo proprio, SQLite | MVP M1-M6 senza invii reali; spec 19 da scrivere in codice |
| P7 ritorno | 08:00 | esiti e documenti per riga → `dati/atti/` con `trovato_con.livello = L7` → classificazione | minuti + classificazione [S] | leggero | `tools/accesso_civico/interpreta.py` (prima versione locale), API `GET /pratiche`, webhook |
| P8 pubblicazione | 09:00 | mappa dell'imbuto, cruscotto, `hugo --source sito --minify --cleanDestinationDir`, `link_sito.py`, commit e push | misura alla prima esecuzione | leggero | `pagina_mappa_imbuto.py`, `cruscotto_anac.py`, `pubblica_cruscotto.sh`, `sync_server.sh` |

**Volumi attesi [S].** Nel residuo S6 ci sono 48.968 CIG dal 2024 ([mappa dell'imbuto](/progetto/mappa-imbuto/), M1): circa 1.400 incerti nuovi al mese, quasi tutti nel giorno del delta mensile ANAC (le date `Last-Modified` delle 264 risorse sondate: 14 cambiate in ottobre, 11 in novembre, 1 al 3/12 [V]). Con le rese misurate (documento che cita il CIG: L3 3,9 %, L4 82 CIG su 16.127, PNRR 1.2 28 su 4.624 provati al 3/12) quasi tutto il nuovo finisce nel residuo: **circa 45 righe al giorno** in media, a ondate mensili. Il limite proposto di 50 righe nuove al giorno (spec 19, PERM-R14) le assorbe in pochi giorni; l'arretrato delle campagne A-E (12.912 richieste a 8.066 enti) resta nelle campagne già progettate.

## 2. Risorse del server condiviso

- **Server:** 31 GB di RAM, 8 core, 195 GB liberi su 915 (3/12/2026) [V]; lo usano anche transparency-monitor (OONI, hub orario, giri notturni residenziali fino alle 7) e gli altri progetti.
- **Un solo job pesante alla volta** (AGENTS.md § 4, incidenti del 27/10 e del 9/11): l'unico job pesante della pipeline è P2. L'orchestratore controlla `free -g` (almeno 8 GB disponibili) e che non giri un altro job duckdb/pandas su tutti i CIG; altrimenti rinvia di 30 minuti, al massimo 4 volte, poi salta il giorno e lo registra.
- **Memoria:** duckdb su disco con `memory_limit` 6 GB e 2 thread, `RLIMIT_AS` 8 GB, `nice 19` e `ionice -c3`, come `imbuto_prova_034.py`.
- **Disco:** guardia a 40 GB liberi per il mirror (esistente); l'acquisizione scrive nell'archivio content-addressed, la crescita si misura per fase.
- **Rete:** almeno 5 s fra due richieste allo stesso host, User-Agent dichiarato con l'URL del progetto; nessun CAPTCHA, nessun proxy; le sezioni AT escluse da robots.txt solo di notte e con il robots.txt archiviato come evidenza (AGENTS.md § 3).

## 3. Idempotenza e ripartenza

- **Una cartella per giorno**: `lavoro/pipeline/AAAA-MM-GG/`, un marcatore `FASE.FINITO` per fase con lo sha256 degli ingressi; rilanciare il giorno salta le fasi finite con gli stessi ingressi (stesso schema di `pnrr12.sh` e `residuo_s6.sh`).
- **Lock unico** (`flock lavoro/pipeline/lock`): due orchestratori non partono insieme; un guardiano ogni 30 minuti rilancia solo se il lock è libero e il giorno non è finito.
- **Progresso su file**, non nel processo: le code (`lavoro/pipeline/coda.csv`) hanno per ogni CIG livelli provati, data ed esito; una fase interrotta riparte dal primo CIG non fatto.
- **Verso Accesso Civico Online**: ogni riga ha una chiave stabile (`chiave_cliente` = ente + CIG + tipo di documento); ripetere l'invio delle righe non crea doppioni (PERM-R04); la lettura degli esiti è incrementale (`aggiornate_dopo`) con l'ultimo istante salvato su file.
- **Nessun numero pubblicato da `lavoro/`**: ogni numero della pagina e del cruscotto viene da una verifica in `tools/verifiche/` (AGENTS.md § 5, #47).

## 4. Cosa esiste e cosa manca

| passo | esiste oggi | manca | voce dell'epica |
|---|---|---|---|
| orchestratore | `avvia.sh`, `guardiano.sh` (mirror), fasi con FINITO in `pnrr12.sh` | script unico con lock, guardie RAM e disco, stato del giorno, rinvii | P0 |
| mirror incrementale | `mirror_anac.py` ripartibile, sonda e metriche giornaliere in cron | modalità giornaliera con elenco delle risorse cambiate; censimento delle risorse nuove a cadenza; cadenza reale della BDNCP misurata | P1 |
| imbuto | `imbuto.py` 0.3.4, base duckdb, `imbuto_bdncp.py`, spostamenti | rigenerazione condizionata agli sha256 degli ingressi; promozione della versione solo se la verifica di ripetibilità passa; via 6 separata dalla pipeline | P2 |
| coda e L0-L3 | strumenti per livello, ingressi per giro (residuo S6, PNRR 1.2) | coda unica con stato per CIG e ripassi a 90 giorni | P3 |
| L4 AT | `at_cig.py`, `at_cig_js.py`, giro notturno, riuso di `visibilita_pa` | URL della sezione AT dal rilascio IndicePA arricchito (oggi tabella locale del monitor; l'82 % degli URL AT degli enti «in JavaScript» era errato, R82), versione dichiarata in `config/indicepa-arricchito.txt`, giro incrementale per ente | P4 |
| L5, L6 | via 6 con tetto e guardiano, annotazioni | regola per entrare nella pipeline e tetto di token giornaliero (decisione di Fabio) | — |
| righe per la campagna | campagne A-E, programmazione mensile, `campagna_aco.py` fino alla prova a secco, ambito soggettivo, PEC degli enti | righe incrementali con chiave e provenienza; in Accesso Civico Online il tipo `permanente` e `POST /righe` (spec 19) | P5 |
| documenti noti | dataset CIG → atti con sha256 e livello | export giornaliero `documenti-noti.json` pubblicato | P6 |
| ritorno delle risposte | API `GET /pratiche`, webhook, `interpreta.py` | lettore degli esiti per riga, registrazione L7 in `dati/atti/`, classificazione del documento | P7 |
| pubblicazione | generatori delle pagine, `sync_server.sh` orario | build e push automatici con le verifiche come cancello | P8 |
| cruscotto | `stato/sonda`, `stato/metriche` | `stato/pipeline/AAAA-MM-GG.json` e una pagina con fasi, durate, esiti | P9 |
| istanza online | MVP di Accesso Civico Online provato senza invii | deploy sul server, caselle PEC ([ACO#9](https://github.com/hermescenter/accessociviconline/issues/9)), revisione legale ([ACO#1](https://github.com/hermescenter/accessociviconline/issues/1)) | P10 |
| prova a vuoto | — | 14 giorni con la campagna permanente in bozza: durate, righe al giorno, duplicati, ritiri | P11 |

## 5. Rischi

| rischio | effetto | mitigazione |
|---|---|---|
| saturazione della RAM del server condiviso | server irraggiungibile (già successo il 27/10 e il 9/11) | un solo job pesante, duckdb su disco, guardia `free`, rinvio invece di partire |
| errore della pipeline che produce righe sbagliate | richieste inutili o sbagliate agli enti | limite di righe nuove al giorno, campione da rivedere con pausa, regole che scadono, approvazione per lotto finché Fabio non decide (spec 19) |
| documento già pubblicato chiesto lo stesso | richiesta inutile, figura | ricerca L0-L4 prima di ogni riga, ritiro automatico con i documenti noti fino a subito prima dell'invio |
| richieste ripetitive allo stesso ente | rischio di «richiesta massiva» | 1 richiesta ogni N giorni per ente, prima singola poi una al mese, nessuna richiesta ripetuta dopo un diniego, revisione legale |
| URL AT errati o vecchi | L4 che non trova nulla | fonte canonica nel rilascio IndicePA arricchito, segnalazione dei conflitti al progetto che li produce |
| blocchi dei siti (WAF, 403) | residuo più grande | nessun aggiramento; il blocco è evidenza (R16-R20, art. 9 d.lgs. 33/2013) e la riga va all'accesso civico |
| cambi di formato ANAC | imbuto fermo | la fase fallisce in modo visibile, la pubblicazione del giorno non parte, il cruscotto lo mostra |
| contratti delle caselle PEC che vietano l'uso da programma | sospensione della casella | pool di caselle con taratura (D-27 di Accesso Civico Online), scelta dei gestori a Fabio |
| pubblicazione automatica di numeri non verificati | figuracce | numeri solo da `tools/verifiche/`, build e push solo se le verifiche passano |

## 6. Metriche e cruscotto

Il file `stato/pipeline/AAAA-MM-GG.json` (uno al giorno, mai sovrascritto) e una pagina del sito riportano:

- **per fase:** inizio, fine, esito, picco di RAM, spazio su disco consumato, motivo dell'eventuale rinvio;
- **mirror:** risorse controllate, cambiate, scaricate (GB), errori;
- **imbuto:** versione, CIG nuovi, spostamenti fra strati, euro da incerto a certo sui due assi;
- **acquisizione:** per livello, CIG provati, trovati, con un documento che cita il CIG, blocchi per tipo; residuo in CIG e in euro;
- **campagna permanente:** righe mandate per esito (accettata, da approvare, duplicata, già pubblicata, ritirata), richieste inviate, risposte, documenti ottenuti, giorni medi di risposta, età della riga più vecchia in coda;
- **effetto sul risultato:** quota della spesa ICT dal 2024 ancora incerta, in euro, giorno per giorno.

## 7. Decisioni per Fabio

1. **Approvazione per regole della campagna permanente** (cambia la decisione «ogni campagna approvata prima dell'invio»). Esempio: approvi una volta la regola «contratti PNRR Misura 1.2 da 5.000 € in su, Comuni con ambito `includere`, documento: contratto con prodotto e localizzazione dei dati, modello di richiesta 0.4»; da lì ogni mattina le righe che rispettano la regola entrano in coda da sole, al massimo 50 al giorno, e tu ricevi un riepilogo («ieri 38 righe nuove, 2 fuori regola da guardare, 3 nel campione da confermare, 1 ritirata perché il Comune ha pubblicato la determina»). Una riga di un'azienda sanitaria, o di una società con ambito incerto, aspetta il tuo sì. **Alternativa prudente:** il riepilogo ha un pulsante «approva il lotto di oggi» e nulla parte senza quel clic (un'approvazione al giorno). Proposta: la prudente per i primi 30 giorni, poi le regole.
2. **Quando parte l'accesso civico.** Oggi vale la decisione del 19/11 (solo dopo il rendiconto del risultato parziale, #78): la pipeline gira e prepara le righe, ma la campagna resta in bozza.
3. **Cron nuovi** con gli orari della § 1, dopo 14 giorni di prova a vuoto (P11).
4. **L5 nella pipeline giornaliera**: sì o no, e con quale tetto di token al giorno.

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-03 | 0.1 | prima versione (obiettivo di Fabio del 3/12/2026, #89): flusso, orari, durate misurate, risorse, idempotenza, cosa esiste e cosa manca, rischi, metriche, decisioni; specifica 19 della campagna permanente in Accesso Civico Online (proposta) |
