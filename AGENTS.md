# AGENTS.md — regole per chi lavora su questo progetto (persone e agenti AI)

Questo file vale per qualunque agente (Claude Code, Codex, Cursor, Copilot, Gemini…).
`CLAUDE.md` rimanda qui. Se una regola cambia, cambiala **qui** e annota il perché in `DECISIONI.md`.

## 1. Prima di iniziare

1. Leggi `STATE.md` (punto di ripresa: cosa gira, prossimi passi, blocchi), poi `DECISIONI.md` (le decisioni prese e il perché).
2. Guarda la board: <https://github.com/orgs/mxmap-it/projects/1> e le issue aperte.
3. **Prendi un ticket prima di lavorare**: assegnatelo e spostalo in *In Progress* (`tools/stato_ticket.sh <n> "In Progress"`). Se il lavoro non ha un ticket, crealo. Non lavorare su un ticket già *In Progress* di altri senza coordinarti nel ticket stesso.
4. Non ri-derivare ciò che è già accertato in `STATE.md`, `DECISIONI.md` o nei rendiconti: richiamalo.
5. Per il quadro d'insieme leggi la **Mappa dell'imbuto** (`sito/content/progetto/mappa-imbuto.md`): dataset e relazioni, livelli, limiti, mancanze con gravità.
6. Contributore esterno con un agente AI: parti da `AGENT-QUICKSTART.md` e dal § 9.

## 2. Obiettivo e perimetro

- **Obiettivo finale (consegnato per ultimo):** misurare la spesa ICT della PA italiana in servizi cloud esterni e datacenter/infrastrutture interne, per giurisdizione (IT / UE / extra-UE, i 4 bucket di mxmap.it), come processo ripetibile ogni anno. **Non ci sono altri obiettivi di analisi.**
- **Obiettivi intermedi, in ordine:** 1) mirror dei dataset; 2) disponibilità e integrità, incluse le discrepanze fra ciò che l'ente dichiara e ciò che pubblica; 3) rendiconto per ente nel tempo; 4) report e presentazioni con evidenze empiriche; 5) analisi degli strumenti (massimo riuso, poco codice nostro); 6) spesa ICT cloud.
- **Fase attuale:** ANAC è il macro-obiettivo. Si chiude ANAC per intero (mirror in tutti i formati, OCDS bulk compreso; criteri di chiusura in `sito/content/progetto/roadmap.md` §8quater), poi gli altri dataset nell'ordine della roadmap (§8ter).
- **Perimetro delle fonti:** solo ciò che serve alla spesa ICT (`sito/content/progetto/perimetro-fonti.md`). Escluse: RNA, INPS, AIFA, DAIT, NoiPA, ministero_salute, OpenCivitas, mef_irpef, pagopa. Le entrate non entrano; la sanità entra solo per il suo ICT. Wayback Machine: abbandonata.
- **Metodo:** la giurisdizione si attribuisce al **prodotto** (dalla descrizione della gara), non al fornitore/rivenditore. Due lenti (prodotto primaria, fornitore secondaria); i rivenditori sono un tema a sé. Sottoinsieme prioritario: fondi PNRR cloud (Misure 1.1 e 1.2) e Polo Strategico Nazionale. Cruscotto Italia (AgID): solo per controvalidare, a fine percorso.

## 3. Regole sulle affermazioni (evitare figuracce)

- Ogni affermazione pubblicata è **verificata da noi e controvalidata** (seconda via indipendente), oppure marcata esplicitamente come *riferita da* (fonte) e *da verificare* con un ticket.
- Mai presentare come fatto ciò che dice un terzo (AgID, DataCivicLab, ecc.) senza averlo riprodotto.
- Ogni problema comunicato a un ente ha: evidenza riproducibile (con sha256), **azione correttiva** e **metrica** che misura che non si ripresenti (metriche I1–I9 in `tools/metriche_anac.py`).
- Citare che AgID conosce e ha reso pubblici i problemi ANAC.
- **Ogni richiesta o raccomandazione** che emerge dal lavoro (ad ANAC, Consip, PSN, Sogei, DTD, ACN…) per rendere questa analisi più facile e manutenibile si annota subito in `report/metodo/richieste-e-raccomandazioni.yaml`, con evidenza, stato (verificato / da verificare / proposta) e riferimenti.
- Niente toni assoluti ("unico al mondo", "morto"): numeri, date, fonti.
- Materiali riservati non si pubblicano: il PDF Proteggimi è una bozza interna (nessuna sua cifra in pubblico). Ad AppaltIntel (commerciale) non si comunica nulla.
- Rispetta robots.txt; non aggirare WAF, Cloudflare o CAPTCHA. Per ANAC serve uno User-Agent da browser (più l'URL del progetto): è documentato come problema, non è un aggiramento.
- **Eccezione: sezioni «Amministrazione trasparente» e atti obbligatori da pubblicare** (Fabio, 3/11/2026). L'art. 9 c. 1 del d.lgs. 33/2013 vieta alle amministrazioni «filtri e altre soluzioni tecniche» che impediscano ai motori di ricerca di indicizzare e cercare nella sezione. Quindi:
  - un robots.txt che esclude quelle sezioni non vincola la raccolta;
  - contro le protezioni anti-bot e i WAF sono ammessi User-Agent da browser con l'URL del progetto e un browser reale (headless), a ritmo basso (≥ 5 s fra richieste) e con orari di poco carico;
  - **mai** risolvere CAPTCHA, ruotare IP o proxy per eludere blocchi, falsificare credenziali o forzare aree riservate. In quei casi si consulta il sito a mano o si registra il blocco;
  - ogni blocco incontrato si registra come **evidenza di violazione** (URL, data, risposta, robots.txt archiviato) e diventa raccomandazione in `richieste-e-raccomandazioni.yaml`. Solo dopo, se il dato manca, si passa all'accesso civico.
  - Fuori dalle sezioni obbligatorie (es. siti istituzionali generici, partecipate non soggette) vale la regola generale.

## 4. Dati e archivio

- Il lavoro lungo gira **sul server**, non sul portatile: `mxmap.it@51.158.36.151`, cartella `~/analisi-spesa-ict` (accesso diretto come `mxmap.it`, mai via `ubuntu`+sudo). Push da lì con l'alias ssh `github-spesaict`.
- Archivio **append-only e content-addressed** (`archivio/blobs/sha256/…`, vista `archivio/mirror/<host>/<path>` via hardlink, `manifest.jsonl` riga per tentativo). Mai sovrascrivere o cancellare blob; mai rigenerare ciò che è costoso se si può ripristinare.
- I dati non vanno in git (`.gitignore`); in git vanno codice, configurazione, rendiconti ed evidenze piccole (`report/**/prove-*`, con `.gitattributes -text` per non alterare gli sha256).
- File di lavoro in `lavoro/`, **mai in `/tmp`** (server condiviso con altri progetti).
- Non usare `pkill -f` con pattern che colpiscono la tua sessione; usa `tools/avvia.sh` e pattern `[t]ools/...`.
- Guardia disco: il mirror si ferma sotto 40 GB liberi.
- **Incidente 9/11/2026:** tre processi paralleli imbuto_prova_034.py (A/B/C, ~7 GB ciascuno) hanno saturato la RAM e reso il server irraggiungibile ~1 h. Regola: **un solo job pesante (duckdb/pandas su tutti i CIG) alla volta**, mai varianti in parallelo; controlla `free -g` prima di lanciare.
- **Il server è condiviso con altri progetti** (carico alto, 31 GB di RAM): i job pesanti girano con `nice`, duckdb su disco con `memory_limit` (6 GB) e pochi thread. Il 27/10/2026 un caricamento di tutti i CIG in memoria ha reso il server irraggiungibile.
- Cron sul server: guardiano ogni 15 minuti, sonda 06:10, metriche 06:40. Esiti in `stato/` (giornalieri, mai sovrascritti).
- Ogni job dev'essere ripartibile e idempotente; il progresso si scrive su file, non solo nel contesto dell'agente.
- **Dati per ente e IndicePA arricchito** (Fabio, 2/12/2026; regola completa in AGENTS.md di transparency-monitor, issue mxmap-it/transparency-monitor#4): chi cambia un dato per ente (ambito soggettivo, PEC, destinatari, indisponibilità, SIOPE…) aggiorna il **file pubblicato** e la versione del metodo, mai i file degli altri progetti; chi consuma un dato altrui dichiara la versione usata in `config/` (es. `indicepa_expand.run` in `config/accesso-civico/campagne-ict.yaml`); `tools/indicepa_enriched/check_consumers.py` di transparency-monitor segnala chi è indietro. Il rilascio mensile `indicepa-arricchito-AAAA-MM` lo rigenera transparency-monitor leggendo i nostri file.

## 5. Codice

- Riuso massimo degli strumenti esistenti (DataCivicLab source-observatory, anac-pl-pp-cli di aborruso, ecc.; vedi `sito/content/progetto/strumenti.md`); scrivere poco codice.
- Python nella `.venv` del server (requests, ijson, DuckDB). Su Windows: I/O sempre in UTF-8.
- Registro delle risorse: `config/risorse.yaml` (formato compatibile con source-observatory).
- Licenze: va bene qualunque licenza libera; tutto viene rilasciato.
- **Ripetibilità da zero:** ogni numero pubblicato dev'essere prodotto da una verifica in `tools/verifiche/` eseguibile da un clone pulito con un solo comando, dal vivo o dallo snapshot (sha256). Niente risultati da script lasciati in `lavoro/` (#47).
- **Attribuzione del cloud provider:** si usano le vie documentate in `sito/content/progetto/metodo-cloud-provider.md`; ogni contratto registra la via che lo ha attribuito; le tabelle curate a mano (lotti, marchi, capogruppo) stanno in `config/` con la fonte di ogni riga. Una via nuova si documenta lì prima di usarla.

## 6. Sito

- Hugo in `sito/`, build in `docs/` (GitHub Pages da `main`), dominio analisi-spesa-ict.mxmap.it. Stesso tema di osservatorio.mxmap.it (Bootstrap Italia, Titillium).
- Comando di build: `hugo --source sito --minify --cleanDestinationDir`, poi `python3 tools/verifiche/link_sito.py` (nessun link interno o ancora rotta); committa insieme sorgente e `docs/`.
- Stile: conciso, in italiano, home centrata sulla spesa ICT. I rendiconti hanno versione e registro delle revisioni.
- **Mappa dell'imbuto sempre aggiornata** (Fabio, 19/11/2026): a ogni avanzamento si aggiorna `config/mappa-imbuto.yaml` (dataset nuovo, relazione, limite, livello, mancanza che cambia stato) e si rigenera con `python3 tools/pagina_mappa_imbuto.py`; a ogni traguardo si scrive un **punto nave** datato in `sito/content/rendiconti/punto-nave-AAAA-MM-GG.md`, che non si modifica dopo.
- **Tutto pubblicato e sempre aggiornato** (Fabio, 18/11/2026): rendiconti e pagine di progetto sono pubblici e elencati, niente bozze nascoste (`build.list: never`, `sitemap.disable`). A ogni avanzamento si aggiornano pagina, versione e registro delle revisioni, si ricostruisce il sito e si pusha subito. Ciò che è stima o proposta resta marcato come tale nel testo ([S], «proposta per Fabio»). Restano fuori solo i materiali riservati del § 3 (Proteggimi, AppaltIntel) e i dati personali che non sono già pubblici all'origine. **Nomi di persone fisiche** (Fabio, 2/12/2026): si pubblicano per intero quando la fonte d'origine è già pubblica (es. RPCT indicato dall'ente in Amministrazione trasparente), sempre con fonte e data.

## 7. Coordinamento e budget

- **Tutto il lavoro è legato a un ticket.** Aggiorna i ticket mentre lavori (commenti con risultati e numeri), chiudili con l'esito, crea ticket nuovi per ogni voce di roadmap emersa. Stati della board: Todo / In Progress / Done.
- Commit piccoli e frequenti, push subito, messaggi in italiano con il riferimento al ticket (`#n`). Fai `git pull --rebase` prima di pushare.
- Aggiorna `STATE.md` a fine sessione; le decisioni nuove vanno in `DECISIONI.md` (data, chi, perché).
- Le decisioni di perimetro, metodo e comunicazione verso gli enti spettano a Fabio Pietrosanti (etichetta `decisione-fabio`): proponi, non decidere.
- Budget token (dopo la chiusura di ANAC): ≤ 20 % del limite settimanale su 7 giorni (`config/budget.yaml`).
- Nessuna comunicazione verso enti o terzi (email, PR su repo altrui, post) senza approvazione di Fabio.

## 8. Classificazione e artefatti intermedi (29/10/2026)

- Ogni classificazione di CIG si registra nel formato `spesaict.classificazione/1` (`schemi/`, `dati/classificazioni/`) con **tutti i passaggi** (regole, modello e versione delle istruzioni, ricerche, pagine aperte, scaricamenti, estrazioni, revisioni) e i collegamenti CIG → atti in `spesaict.atto/1` (`dati/atti/`). Rigenera con `node tools/llm/registro.js`.
- La metodologia (`sito/content/progetto/formato-classificazione.md`, `metodo-cloud-provider.md`) si aggiorna **insieme** a ogni cambio di metodo, con riga nel registro delle revisioni.
- Le conversazioni di lavoro con gli agenti si versionano in `sessioni/`.
- Ogni ostacolo incontrato nel classificare diventa una voce in `report/metodo/richieste-e-raccomandazioni.yaml` (policy, norme, procedure).
- **Ogni esito è versionato in git** (29/10/2026, Fabio): esiti delle analisi (`esiti/`), classificazioni (`report/metodo/llm/`, `dati/classificazioni/`), atti e testi estratti (`dati/atti/`), annotazioni dei volontari (`dati/annotazioni/`, esportate ogni ora dal server), registro dei consumi di Claude (`stato/claude-consumi.jsonl`). Sul server `tools/sync_server.sh` (cron orario) li committa e pusha. Restano fuori solo i dati grezzi scaricati (archivio content-addressed, ripristinabile dagli sha256 e dagli URL).
- **Acquisizione dei documenti a livelli L0-L7** (`sito/content/progetto/acquisizione-documenti.md`): si passa al livello successivo solo per il residuo; ogni atto registra il livello che l'ha trovato; la pagina si aggiorna con le misure di copertura e costo di ogni livello. L7 (accesso civico massivo) è un progetto a parte.
- **Principio a imbuto** (Fabio, 29/10/2026): 1) massimizzare ciò che si può **escludere con certezza** (non cloud, non ICT); 2) massimizzare ciò che si può **includere con certezza** (cloud e giurisdizione provati); 3) concentrare lo sforzo intenso solo sull'**incerto**, su due assi distinti: è cloud? e quale giurisdizione/sovranità? Ogni contratto ha uno stato per ciascun asse (escluso certo / incluso certo / incerto).

## 9. Contribuire con un agente (13/12/2026)

Decisione di Fabio del 13/12/2026: il progetto è aperto a chiunque abbia un agente AI. Prompt unico in
`AGENT-QUICKSTART.md`; pipeline in `pipeline/PIPELINE.md` + `pipeline/stages.json` + `pipeline/run.py`; compiti in
`coda/CODA.md` (generata da `coda/build_queue.py`, prenotazione in `coda/prenotazioni/<id>.md`, scade dopo 14 giorni
senza PR). Pagina pubblica: `/progetto/contribuire/`. Per i contributori esterni valgono le regole sopra tranne ciò che
riguarda il server (§ 4: lavorano sul proprio computer, con l'istantanea) e la board (§ 1.3: al posto della board, la
prenotazione nella coda). Contratto di fase:

- **Ingressi e uscite dichiarati** in `stages.json`; dati nuovi in file nuovi datati o uscite rigenerate per intero;
  mai a mano un file generato; lo stato finale ufficiale si cambia solo con `tools/ingressi_lavoro.py congela`.
- **Idempotente e ripartibile**: stessi ingressi (sha256), stesse uscite; progresso su file.
- **Provenienza per record**: URL aperto, data, metodo, livello [V]/[R]/[S], sha256 del documento salvato. Le risposte
  di un modello AI sono piste: contano solo verificate su fonte primaria.
- **I fallimenti sono dati**: ciò che non si legge si registra (URL, data, risposta); gli ostacoli della PA vanno in
  `report/metodo/richieste-e-raccomandazioni.yaml`.
- **Rete educata**: sola lettura, ≥ 5 s fra richieste allo stesso host, User-Agent con l'URL del progetto; mai CAPTCHA,
  login, proxy o rotazione di IP (§ 3).
- **Dati personali**: solo quelli già pubblici all'origine, con fonte e data (i nomi già pubblici, es. RPCT, si
  pubblicano: decisione del 2/12/2026); nessun altro dato personale.
- **Nessun contatto** con enti o terzi (email, PEC, issue o PR su repository altrui): si propone nella PR, decide Fabio.
- **Metodo nella stessa PR**: chi migliora il modo di lavorare (fonte, script, controllo, istruzione) aggiorna
  `AGENTS.md`, `pipeline/PIPELINE.md`, `pipeline/stages.json` e la pagina di metodo interessata nella stessa PR; una PR
  che cambia il comportamento senza il metodo è incompleta. Un agente che trova una regola sbagliata o mancante la
  corregge qui.
- **Prima della PR**: `python3 pipeline/run.py` senza fasi fallite (o `--livello a-valle` se il compito tocca imbuto o
  campagne); nella PR modello AI usato, fonti lette, cosa non è stato verificato (modello in
  `.github/pull_request_template.md`). Le PR le unisce una persona, mai l'agente che le ha scritte.
