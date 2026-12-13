# Pipeline tecnica: fasi, contratto, esecuzione

Versione 0.1 (13/12/2026, #93). Il progetto è una catena di fasi piccole e indipendenti. Ogni fase legge ingressi
dichiarati e scrive uscite dichiarate (file del repository o di `lavoro/`), così chiunque può (a) rifare tutto da zero,
(b) rifare una fase sola, (c) sostituire o aggiungere una fase con un suo script o un suo agente AI.

- Elenco leggibile dalla macchina: [`stages.json`](stages.json) (formato `spesaict.pipeline/1`).
- Esecutore: [`run.py`](run.py). Censimento degli strumenti: [`censisci.py`](censisci.py). Istantanea per lavorare
  senza server: [`istantanea.py`](istantanea.py).
- Prompt per gli agenti: [`AGENT-QUICKSTART.md`](../AGENT-QUICKSTART.md). Coda dei compiti: [`coda/`](../coda/LEGGIMI.md).
- Ricette complete già esistenti (restano valide, `run.py` le incapsula): [`RIPRODURRE.md`](../RIPRODURRE.md),
  `tools/verifica_anac.sh`, `tools/misura_cloud.sh`, `tools/verifiche/ripetibilita.sh`.

```
 fonti ─► 1 mirror (archivio/ content-addressed, ≈120 GB) ─► 2 integrità ANAC (I1-I9, P01-P17)
                │
                └─► 3 imbuto (lavoro/imbuto/ict.csv, ≈ 7 GB RAM) ─► livelli L2-L4, B, PER ─► stati finali per CIG
                         │                                                    │
            4 acquisizione atti L0-L6 (rete, ≥ 5 s/host) ◄──── incerti ◄───────┤
            5 classificazione (LLM, annotazioni) ─────────────────────────────►│
                                                                               ▼
                    6 accesso civico L7: ambito soggettivo, PEC, campagne A-E, programmazione
                                                                               ▼
                    7 pagine generate, dati aperti, coda dei compiti ─► 8 sito (hugo) + link_sito.py
   ─────────── livello «server» ───────────┼──── livello «a-valle» (istantanea) ───┼── livello «leggero» (solo git) ──
```

## Eseguire

```bash
python3 pipeline/run.py --elenco                  # fasi curate: livello, rete, memoria, tempo, ingressi presenti
python3 pipeline/run.py                           # predefinita: livello «leggero», senza rete (11 s in un clone pulito, < 1 GB RAM)
python3 pipeline/istantanea.py scarica            # ingressi delle fasi a valle (≈ 68 MB), sha256 controllati
python3 pipeline/run.py --livello a-valle         # + ambito soggettivo, campagne, spostamenti, risultato parziale…
python3 pipeline/run.py --livello server          # sul server: anche imbuto, verifiche ANAC, fonti (un job pesante alla volta)
python3 pipeline/run.py --rete                    # aggiunge le fasi con rete del livello scelto (sonda, metriche, PEC…)
python3 pipeline/run.py --solo coda sito-hugo     # fasi scelte (anche voci di censimento: --solo censimento.verifiche.cpv_rapporto)
python3 pipeline/run.py --fase 7-pagine           # tutte le fasi curate di una fase
python3 pipeline/run.py --da campagne-ict --livello a-valle   # riparte da una fase
python3 pipeline/run.py --controlla --livello a-valle         # prova a secco: cosa girerebbe e cosa manca, nulla eseguito
```

**Livelli** (campo `livello`): `leggero` = solo file in git, gira ovunque; `a-valle` = serve anche l'istantanea (o il
server), RAM ≤ 2-4 GB; `server` = serve il mirror completo (≈ 120 GB) o più di 4 GB di RAM. Le fasi con `rete: true`
girano solo con `--rete`; quelle con `manuale` (mirror completo, imbuto, LLM, servizi del server) solo con `--solo`.

**Cosa fa run.py per ogni fase:** ordina le fasi sulle dipendenze (`dopo`); controlla gli ingressi (`legge`): se ne
manca uno la fase è **saltata** e il log dice come ottenerlo (copia in git → `tools/ingressi_lavoro.py ripristina`,
istantanea → `istantanea.py scarica`, fase che lo produce, oppure «solo server»); per gli ingressi registrati con
sha256 (`config/ingressi-lavoro.yaml`, `pipeline/istantanea-manifest.json`) controlla l'impronta e segnala se è diversa
(i numeri possono cambiare); le fasi `pesante` prendono `lavoro/pesante.lock`. Una fase saltata non blocca le
successive (decidono i loro ingressi); una fase fallita sì, salvo `non_bloccante`. Log completo in
`lavoro/pipeline/AAAAMMGG-HHMMSS.log`, una riga per fase in `lavoro/pipeline/esecuzioni.jsonl` (esito, secondi,
commit, ingressi mancanti o diversi). Segnaposti nei comandi: `{py}` (.venv o l'interprete corrente), `{data}`,
`{data_ultima:GLOB}` (data dell'esito più recente).

**Prova da un clone pulito (13/12/2026):** `git clone` + `python3 pipeline/run.py` = 11 fasi ok in 10,7 s, sito
identico a quello pubblicato (link e ancore senza errori). Serve un clone **completo** (non `--depth 1`): la pagina delle
raccomandazioni data le voci con `git blame`. `sito/data/` è escluso da git (`.gitignore` «data/»): la fase
`sito-dati-anac` lo ricrea, altrimenti la pagina dei problemi ANAC esce vuota.

## Contratto di fase (regole per ogni fase, scritta da una persona o da un agente)

1. **Ingressi e uscite dichiarati.** Una fase scrive solo le uscite elencate in `stages.json`. I dati nuovi vanno in
   file nuovi datati (`esiti/AAAA-MM-GG/…`) o in uscite rigenerate per intero; i file generati non si modificano a mano.
   Lo stato finale ufficiale per CIG (`lavoro/imbuto/stati-finali.csv.gz`) cambia solo con `tools/ingressi_lavoro.py congela`.
2. **Idempotente e ripartibile.** Stessi ingressi (sha256), stesse uscite. Le raccolte lunghe scrivono il progresso su
   file e riprendono da lì (AGENTS.md § 4).
3. **Provenienza per record.** URL, data di consultazione, metodo, livello ([V] verificato, [R] riferito, [S] stima o
   proposta), sha256 del documento salvato. L'uscita di un modello AI è una pista (`proposto_da`), conta solo dopo la
   verifica nel codice o su fonte primaria (formato `spesaict.classificazione/1` per i CIG).
4. **I fallimenti sono dati.** Pagine illeggibili, timeout, robots.txt, CAPTCHA, documenti assenti si registrano (URL,
   data, risposta); quelli della PA diventano voci di `report/metodo/richieste-e-raccomandazioni.yaml`.
5. **Rete educata.** Sola lettura, ≥ 5 s fra richieste allo stesso host, `Retry-After` rispettato, User-Agent con
   l'URL del progetto; niente CAPTCHA, login, proxy o rotazione di IP (AGENTS.md § 3, eccezione per le sezioni
   «Amministrazione trasparente» compresa).
6. **Dati personali.** Solo quelli già pubblici all'origine per obbligo di legge, con fonte e data (decisione del
   2/12/2026, es. nomi degli RPCT); nient'altro.
7. **Risorse del server.** Un solo job pesante alla volta (duckdb `memory_limit` 6 GB, `nice`, `free -g` prima); file
   di lavoro in `lavoro/`, mai in `/tmp`.
8. **Documentare insieme.** Chi aggiunge o cambia una fase aggiorna nella stessa PR `stages.json` (voce curata),
   questo file, la pagina di metodo interessata e, se gli agenti devono lavorare diversamente, `AGENTS.md`. Una PR che
   cambia il comportamento senza il metodo è incompleta.

## Censimento degli strumenti (13/12/2026)

`python3 pipeline/censisci.py` controlla che ogni script di `tools/` abbia una fase; `--aggiorna` aggiunge quelli nuovi
leggendo il codice (senza eseguirlo). Al 13/12/2026: **287 strumenti, 295 fasi** in `stages.json`:

| | Fasi | Note |
|---|---|---|
| curate (scritte a mano, comandi provati) | 40 | 15 leggere, 15 a valle, 10 solo server; 7 con rete; 5 manuali |
| di censimento (`da_curare: true`) | 255 | lettura statica: ingressi e uscite da verificare; si eseguono solo con `--solo` |
| offline e leggere (né rete né solo server né RAM alta) | 161 | |
| solo server (mirror, `archivio/`, `lavoro/cig_completo` da 11 GB, duckdb su tutti i CIG) | 74 | |
| con rete | 55 | raccolte (harvest), sonde, PEC, mirror |
| **da parametrizzare** (percorsi fissi) | 42 | 30 leggono un `esiti/<data>` scritto nel codice, 16 hanno `~/` del server, 2 `/home/…`, 1 Windows, 1 indirizzo del server; elenco nel campo `da_parametrizzare` e nella coda (tipo `pipeline`) |

Tipi: `harvest` (raccolta in rete), `transform`, `check`, `publish`, più `llm` (modello linguistico, con tetto di spesa)
e `servizio` (cron e guardiani del server). Tempi e memoria sono misurati dove indicato in `misurato` (STATE.md,
pagina [pipeline giornaliera](https://analisi-spesa-ict.mxmap.it/progetto/pipeline-giornaliera/), RIPRODURRE.md); il
resto è «non misurato» finché qualcuno non lo misura (compito della coda `pipeline-cura-<fase>`).

## Lavorare senza il server: l'istantanea

Le fasi a valle leggono cinque file che non stanno in git (misura del 13/12/2026, `python3 pipeline/istantanea.py misura`):

| File | MB | MB compressi | Fasi |
|---|---|---|---|
| `lavoro/imbuto/ict.csv` (imbuto 0.3.4, una riga per CIG ICT) | 229,6 | 56,3 | strati, spostamenti, campagne, incerti, risultato, dati aperti, rendiconti per soggetto |
| `…/partecipazioni_2023/dati_partecipazioni_anno_2023.csv` (MEF) | 35,0 | 7,1 | ambito soggettivo, campagne |
| `…/indicepa…/amministrazioni.txt` (IndicePA) | 8,6 | 1,9 | ambito soggettivo, campagne, PEC, risultato |
| `lavoro/pvl/enti_sistemi.csv` | 9,0 | 1,9 | rendiconti per soggetto |
| `lavoro/campagne-ict/bdncp.csv.gz` | 0,7 | 0,7 | campagne |
| **totale** | **283** | **≈ 68** | |

Gli altri ingressi a valle (stati finali, codici fiscali per CIG, residui, esiti) hanno già una copia in git e si
rimettono con `python3 tools/ingressi_lavoro.py ripristina` (fase `ingressi-ripristina`). Restano solo sul server
`lavoro/cig_completo` (11 GB), `lavoro/pvl/link_cig.csv` (1,2 GB), `lavoro/pvl/cig_link.csv` (406 MB) e il mirror.

Sul server: `python3 pipeline/istantanea.py prepara` (gzip deterministico, sha256 di originale e compresso,
`manifest.json` + `SHA256SUMS`, copia del manifest in `pipeline/istantanea-manifest.json`), commit, poi
`python3 pipeline/istantanea.py pubblica <tag>` (release GitHub; rifiuta oltre 300 MB senza `--forza`). Il contributore:
`python3 pipeline/istantanea.py scarica` e `python3 pipeline/run.py --livello a-valle`. Una nuova istantanea si
pubblica quando cambia l'imbuto o lo stato finale ufficiale (proposta: a ogni `ingressi_lavoro.py congela`).

## Stato delle fasi (13/12/2026)

| Fasi | Da un clone pulito | Nota |
|---|---|---|
| leggere (pagine generate, coda, sito, controlli) | sì | `python3 pipeline/run.py` |
| a valle (ambito, campagne, spostamenti, risultato, rendiconti) | sì, con l'istantanea | `--livello a-valle` |
| mirror, imbuto, verifiche ANAC, fonti | solo server | ricette in RIPRODURRE.md; un job pesante alla volta |
| acquisizione atti L0-L6, PEC, sonde | sì, con `--rete` | lente (≥ 5 s per host), ripartibili |
| classificazione con LLM (L3, L4, revisioni) | manuale | chiave e tetto di spesa; gli esiti versionati si rileggono, non si rigenerano |
| voci di censimento | da curare | compito della coda `pipeline-cura-<fase>` |

## Aggiungere un agente o una fase

1. Prendi un compito in [`coda/CODA.md`](../coda/CODA.md) (o proponi una fase nuova in una issue).
2. Scrivi lo script o l'agente rispettando il contratto; aggiungi la voce curata in `stages.json` (id, strumento,
   comando, fase, tipo, livello, legge, scrive, rete, memoria, tempo, dopo).
3. `python3 pipeline/censisci.py && python3 pipeline/run.py` e PR con uscite, voce di fase e documentazione (regola 8).

## Registro delle revisioni

| Versione | Data | Modifica |
|---|---|---|
| 0.1 | 13/12/2026 | prima versione: 40 fasi curate, censimento di 287 strumenti, run.py, istantanea, coda (#93) |
