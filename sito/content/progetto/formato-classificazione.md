---
title: "Formato della classificazione e artefatti intermedi"
date: 2026-10-29
description: "Come documentiamo ogni classificazione di un CIG (esito, attendibilità, passaggi, fonti) e i collegamenti CIG → atti, in formati aperti riusabili da terzi."
weight: 24
gruppo: misura
---

Ogni numero che pubblichiamo deriva da una classificazione per contratto (CIG). Per renderla **verificabile, contestabile e riprendibile da terzi con altri software** pubblichiamo, oltre ai risultati, gli **artefatti intermedi** in formato strutturato (JSON Lines, una riga per record) con schema JSON.

| artefatto | file | schema | contenuto |
|---|---|---|---|
| Registro di classificazione | `dati/classificazioni/*.jsonl` | [`schemi/classificazione.schema.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/schemi/classificazione.schema.json) | per ogni CIG: dati di ingresso con provenienza (sha256), esito, attendibilità, **tutti i passaggi** eseguiti, fonti, stato della revisione |
| Collegamenti CIG → atti | `dati/atti/atti.jsonl` | [`schemi/atto.schema.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/schemi/atto.schema.json) | per ogni documento collegato a un CIG (determina, contratto, convenzione): URL, come è stato trovato, sha256, testo estratto, pertinenza |
| Base di conoscenza delle iniziative | `report/metodo/llm/conoscenza-iniziative.yaml` | — | convenzioni e accordi quadro (Consip, PSN, regionali): lotti, aggiudicatari, prodotti, giurisdizione, fonti, stato di verifica |

Il collegamento **CIG → atto** è quello che oggi manca fra la Banca dati nazionale dei contratti pubblici (BDNCP/ANAC) e i documenti pubblicati dagli enti in Amministrazione trasparente: lo ricostruiamo e lo pubblichiamo come dataset a sé (vedi la raccomandazione R17).

## Il registro di classificazione

Un record per CIG e per versione del metodo. Campi principali:

- **`ingresso`** — oggetto, CPV, importo, stazione appaltante, aggiudicatari, con il file di origine e il suo sha256.
- **`esito`** — è cloud (`e_cloud`), tipo di servizio (cloud, licenza, servizi professionali, PSN, in-house, telefonia, connettività, hardware, altro), **provider del prodotto**, **giurisdizione** (IT / UE / EXTRA-UE / ignota), `cloud_sovrano`, `dipendenze_tecnologiche`, via di attribuzione, **confidenza** (alta / media / bassa), `fonte_primaria`, motivazione.
- **`passaggi`** — l'elenco ordinato di *tutto* ciò che è stato fatto: regola scattata (con il testo della regola e la versione del codice), modello linguistico usato (nome e versione delle istruzioni), ricerche web (query), pagine aperte, documenti scaricati, estrazione del testo o OCR, revisione umana, decisione. Ogni passaggio riporta strumento, versione, parametri, risultato, data e chi l'ha eseguito.
- **`fonti`** — URL effettivamente aperti, con tipo e sha256 del documento archiviato.
- **`revisione`** — `da-rivedere` (confidenza non alta o disaccordo fra vie), `campione-controllo`, `confermata`, `corretta`; modalità cieca o assistita.

### Confidenza: definizione operativa

La confidenza dice **quanto è provata** una classificazione. Ha due componenti:

1. **un livello dichiarato per regole**, che chiunque può ricontrollare;
2. **una precisione misurata** per ciascun livello su un campione rivisto da persone alla cieca.

Il livello, da solo, non è una probabilità: lo diventa solo quando la sua precisione è stata misurata.

**Definizioni**

- **Documento archiviato:** un documento scaricato dallo strumento `tools/llm/atti.py` e conservato nell'archivio con il suo sha256, con testo estratto e leggibile (`esito_recupero: ok`).
- **Atto dell'ente:** un documento archiviato emesso dalla stazione appaltante sul contratto (determina, contratto, delibera) il cui testo **contiene il CIG** (`pertinenza: cig-citato`).
- **Fonte primaria** (`fonte_primaria: true`): c'è almeno un atto dell'ente. Lo stabilisce il codice, non chi classifica.
- **Prodotto nominato:** il nome del provider del prodotto compare nell'oggetto del contratto in BDNCP.

**Livelli**

| livello | condizione (tutte verificabili da codice o da persona) |
|---|---|
| **alta** | c'è una fonte primaria che conferma prodotto e servizio; **oppure** il prodotto è nominato e c'è almeno un documento archiviato che lo conferma (scheda della convenzione, catalogo, determina di un'iniziativa di cui il CIG è attuativo) |
| **media** | deduzione forte ma senza documento archiviato che la provi: un fornitore che vende un solo prodotto, una convenzione nota ma non collegata al CIG, l'oggetto che descrive il servizio senza nominare il prodotto |
| **bassa** | indizi deboli o contraddittori, campi essenziali mancanti, oppure classificazione non riuscita |

**Regole applicate dal codice** (`tools/llm/verifica_esiti.py`, a ogni esecuzione):

- **R1:** la fonte primaria dichiarata dal modello vale solo se esiste l'atto dell'ente archiviato che cita il CIG.
- **R2:** «alta» senza i requisiti scende a «media».
- **R3:** confidenza mancante o campi obbligatori assenti diventano «bassa».

Ogni correzione resta registrata nel campo `verifica`, con il valore prima e dopo.

**Precisione misurata.** Per ogni livello e per ciascuna via di attribuzione si rivede alla cieca:

- un campione casuale stratificato: tutte le «bassa» e le «media», più almeno il 10% delle «alta»;
- su quel campione si pubblica la precisione con il suo intervallo di confidenza al 95% (Wilson).

**Uso nei numeri.** Nei numeri pubblicati come fatti entrano solo:

- le classificazioni ad alta confidenza la cui precisione misurata è almeno del 95%;
- le classificazioni confermate in revisione umana.

Il resto si pubblica come intervallo («da… a…») oppure come quota non attribuita.

## Giurisdizione e cloud sovrano

La giurisdizione è quella del **controllo giuridico di chi eroga il servizio** (sede e controllo della capogruppo del provider del prodotto), non del rivenditore. Un servizio con data center in Italia, erogato e gestito da un'azienda italiana a controllo italiano non soggetta a leggi extraterritoriali come il CLOUD Act statunitense (immunità giuridica sul modello di SecNumCloud 3.2) è **cloud sovrano**, anche se usa software di produttori extra-UE: quel software si registra come *dipendenza tecnologica*, in un campo separato, e non cambia la giurisdizione. Esempio: Sistema Cloud Toscana (decisione del 29/10/2026, `DECISIONI.md`).

## Riproducibilità

- `node tools/llm/registro.js` rigenera registro e collegamenti dai file in git (idempotente).
- Le istruzioni date ai modelli sono versionate (`tools/llm/istruzioni.md` p1, `istruzioni-p2.md` p2) e citate in ogni passaggio.
- Le conversazioni di lavoro con gli agenti sono versionate in `sessioni/`.

## Due assi con stato, nel residuo dell'imbuto (via 6, istruzioni p3)

Dal 7/11/2026 (decisione di Fabio, top-5 del rendiconto «Imbuto: dove siamo», punto 4) la via 6 lavora sul residuo S6 dell'imbuto:
tutti i 209 CIG del gruppo G1 «mega» (due per chiamata, uno per uno) e i primi 1.000 CIG per importo del gruppo G3 «incerti rilevanti».
Ogni esito ha **due assi, ciascuno con il suo stato**:

- **asse A, è cloud?** `escluso-certo` / `incluso-certo` / `incerto`;
- **asse B, giurisdizione del prodotto** (non del rivenditore) `incluso-certo` / `incerto` / `non-applicabile`.

Il modello (Claude Sonnet in abbonamento sul server, `tools/llm/giro_imbuto.sh`, istruzioni `tools/llm/istruzioni-p3.md`) apre per primo il
link ai documenti di gara dell'API PVL, poi cerca gli atti dell'ente; ogni documento passa da `tools/llm/atti.py` (sha256, testo, OCR).
`tools/llm/verifica_imbuto.py` ricontrolla gli stati con regole di codice (R1-R4 come sopra, più A1-A2 e B1-B2): uno stato «certo» senza
prova torna «incerto». Tutte le classificazioni sono **proposte da revisionare** (`revisione.stato: da-rivedere`), registrate in
`dati/classificazioni/imbuto-g1g3.jsonl`. La precisione si misura sui CIG che si sovrappongono al campione 611
(`tools/verifiche/imbuto_via6.py`).

**Via L7 (proposta, 7/12/2026, #91).** I documenti ottenuti con l'accesso civico danno proposte sugli stessi due assi: i campi estratti dalle risposte (schemi `config/accesso-civico/estrazione/`) diventano `incluso-certo` / `escluso-certo` sull'asse A e `IT` / `UE` / `EXTRA-UE` sull'asse B, con via «L7 accesso civico», sha256 del documento, citazione e livello di verifica `L7-proposta` o `L7-confermata` (`tools/verifiche/esiti_accesso_civico.py`, [metodo](/progetto/metodo-cloud-provider/#via-l7-documenti-ottenuti-con-laccesso-civico)). Restano proposte e non entrano nell'imbuto ufficiale finché non ci sono risposte vere.

## Riproducibilità su altri modelli: il prompt portabile

Per chi vuole rifare la classificazione **con un altro modello linguistico** (anche open-weight, anche senza accesso alla rete):

| artefatto | file |
|---|---|
| prompt completo, autosufficiente, versionato | `report/metodo/llm/prompt-analisi-documentale-v1.md` (sha256 in `prompt-analisi-documentale-v1.sha256`) |
| schema dell'uscita | `schemi/analisi-documentale.schema.json` (sottoinsieme di `spesaict.classificazione/1`) |
| runner neutro | `tools/llm/analisi_documentale.py` (solo libreria standard): `stampa` (prompt da incollare a mano), `openai` (qualunque endpoint compatibile), `ollama` (modelli locali), `claude-cli`; `importa` per le risposte incollate |
| pacchetto di riproduzione | `report/metodo/llm/riproduzione/v1/`: per 50 CIG i testi d'ingresso con sha256 (`ingressi/`, `SHA256SUMS`), gli esiti di Claude (`esiti-claude-via6/`, `esiti-<modello>/`) |
| confronto | `tools/verifiche/concordanza_llm.py esiti-A esiti-B`: accordo per asse con Wilson 95 % e kappa di Cohen, validità dello schema, citazioni letterali |

Il prompt lavora **solo sui testi forniti**: definizioni dei due assi, tassonomia dei servizi, criteri di esclusione e inclusione certa,
obbligo di prova con citazione letterale, pagina e sha256 del documento, esempi positivi e negativi dal campione 611, cosa fare quando i
documenti mancano (`documento_risolutivo`). Il runner valida l'uscita contro lo schema e cerca ogni citazione, alla lettera, nel testo.

Per rieseguire: `python tools/llm/analisi_documentale.py esegui --fornitore openai --url https://<host>/v1 --chiave-env <VARIABILE> --modello <nome>`
(oppure `--fornitore stampa` e incollare i prompt), poi `python tools/verifiche/concordanza_llm.py esiti-claude-via6 esiti-<nome>`.

## Registro delle revisioni

| data | modifica |
|---|---|
| 2026-10-29 | prima versione: schemi `spesaict.classificazione/1` e `spesaict.atto/1`; registro del campione v3 (611 CIG) con regole v3.1 e giri 1-2 della via 6 |
| 2026-11-06 | via 6 sul residuo S6 (G1 e primi 1.000 G3): istruzioni p3 a due assi con stato, regole A1-A2 e B1-B2 (`tools/llm/verifica_imbuto.py`); prompt portabile v1, schema `analisi-documentale.schema.json`, runner neutro e pacchetto di riproduzione |
| 2026-12-07 | via L7 (proposta): campi estratti dalle risposte di accesso civico come proposte sui due assi, con livello di verifica `L7-proposta` / `L7-confermata` (#91) |
| prossima | R2: «provider nominato nell'oggetto» vuol dire nome intero o almeno una parola distintiva; le parole generiche (cloud, digitale, servizi, web, italia, services, group, spa…) da sole non bastano. Funzione unica `provider_nominato` per `verifica_imbuto.py` (passaggio «verifica» versione 2) e `verifica_esiti.py`. `registro.js` costruisce `campione-v3.jsonl` dagli esiti **verificati** del giro 2 (`giro2/verificati.jsonl`; un verificato con data diversa dal grezzo è stantio: si usa il grezzo e si avvisa), con un passaggio «verifica»; `revisione.stato` si calcola sui valori verificati, il passaggio «modello» riporta i valori del modello prima della verifica e il passaggio «verifica» i documenti archiviati e gli atti che citano il CIG. A2 (`verifica_imbuto.py`): «escluso-certo» con parole cloud nell'oggetto diventa «incerto» anche con confidenza «alta» (prima l'alta saltava il controllo). `atti.py`: solo URL http/https verso host pubblici (controllo ripetuto a ogni redirect); un URL rifiutato o non risolvibile si registra lo stesso, `esito_recupero: non-trovato` con il motivo in `nota`; pagine di blocco servite con 200 → `esito_recupero: bloccato`; ZIP/DOCX, P7M e immagini → `illeggibile` (non contano più come documento archiviato in R2). `normalizza_jsonl.py`: escape non validi riparati; lettura oggetto per oggetto, gli oggetti irrecuperabili in `<file>.scarti` e quelli validi restano. Vale dal giro successivo; gli esiti già pubblicati non si riscrivono |
