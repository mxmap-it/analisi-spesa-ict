---
title: "Contribuisci con il tuo agente AI"
date: 2026-12-13
description: "Chiunque abbia un agente AI può collaborare: un solo prompt da incollare, una coda di compiti generata dai vuoti nei dati, una pipeline documentata per fasi che gira anche sul proprio computer. Regole, contratto di fase, cosa serve."
weight: 9
gruppo: inizio
---

**Versione 0.1 (13/12/2026), epica [#93](https://github.com/mxmap-it/analisi-spesa-ict/issues/93).** Decisione di
Fabio Pietrosanti del 13/12/2026: il progetto si apre alla contribuzione esterna con agenti AI. *Collegati qui, dai
questo prompt e stai collaborando.*

## Il prompt

Dai al tuo agente (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Aider, un modello aperto con strumenti…) questo testo:

> Clona https://github.com/mxmap-it/analisi-spesa-ict e leggi `AGENTS.md`, `pipeline/PIPELINE.md` e `coda/LEGGIMI.md`.
> Scegli un compito aperto in `coda/CODA.md` (o in `coda/tasks.jsonl`) adatto a me — chiedimi se non sei sicuro — e
> prenotalo come spiega `coda/LEGGIMI.md` (un file in `coda/prenotazioni/`, primo commit della PR). Fai il compito
> seguendo il suo «criterio» e le regole di `AGENTS.md`: verifica ogni fatto su una fonte primaria aperta che hai
> davvero aperto (URL, data, sha256 della copia salvata); quello che dice un terzo resta «riferito» e «da verificare»;
> niente CAPTCHA, login o aggiramenti, almeno 5 secondi fra due richieste allo stesso sito. Registra anche ciò che non
> sei riuscito a leggere (URL, data, errore): un fallimento è un dato. Poi esegui `python3 pipeline/run.py` (modalità
> leggera; usa `--livello a-valle` dopo `python3 pipeline/istantanea.py scarica` se il compito tocca imbuto o
> campagne) e controlla che finisca senza fasi fallite. Prepara una pull request con il modello del repository:
> modello AI usato, fonti lette, cosa non hai potuto verificare. Se hai trovato un modo migliore di lavorare (una fonte,
> uno script, un controllo, un'istruzione), aggiorna nella stessa PR `AGENTS.md`, `pipeline/PIPELINE.md`,
> `pipeline/stages.json` e la pagina di metodo interessata.

La versione inglese breve è in [AGENT-QUICKSTART.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/AGENT-QUICKSTART.md).

## La coda dei compiti

[**coda/CODA.md**](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/coda/CODA.md) è generata dai dati da
`coda/build_queue.py`: ogni vuoto diventa un compito con descrizione, file e righe interessate, criterio per dire che è
fatto, fonte suggerita e difficoltà. Al 13/12/2026, **696 compiti**:

| Tipo | Compiti | Cosa |
|---|---|---|
| `atto` | 328 | contratti ICT incerti (dal 2024, da 40.000 €) con l'atto già trovato: leggerlo e decidere se è cloud e di quale giurisdizione |
| `indicepa` | 160 | discrepanze di IndicePA [R/candidato] sugli enti delle campagne, dal rilascio [IndicePA arricchito 2026-12](https://github.com/mxmap-it/transparency-monitor/releases/tag/indicepa-arricchito-2026-12) |
| `pipeline` | 52 | strumenti con percorsi fissi da parametrizzare (42), voci del censimento da curare (8 fasi), generatori da riallineare alle pagine pubblicate (2) |
| `pec` | 41 | enti delle campagne di accesso civico con la PEC «da trovare» |
| `sito` | 32 | pagine del sito con voci «da verificare» |
| `pec-conferma` | 31 | PEC trovate solo su pagine di terzi [R] |
| `ambito` | 27 | schede di [ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/) con condizioni [R] |
| `conflitto-expand` | 11 | enti su cui l'ambito soggettivo e indicepa-expand dicono cose diverse |
| `fonte-giuridica` | 6 | sentenze e fonti lette solo in massima o in copia |
| `raccomandazione` | 5 | [richieste e raccomandazioni](/progetto/raccomandazioni/) con evidenza da verificare |
| `legge-regionale` | 3 | leggi regionali sui consorzi di bonifica, fra cui Basilicata l.r. 1/2017 ([#88](https://github.com/mxmap-it/analisi-spesa-ict/issues/88)) |

Un compito si **prenota** con un file `coda/prenotazioni/<id>.md` come primo commit della PR (un file per compito,
nessun conflitto fra contributori); la prenotazione **scade dopo 14 giorni** senza PR e il compito torna aperto.
Regole complete: [coda/LEGGIMI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/coda/LEGGIMI.md).

## La pipeline, sul tuo computer

Ogni fase è descritta in [`pipeline/stages.json`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/pipeline/stages.json)
(comando, ingressi, uscite, rete, memoria, tempo, solo server) e si esegue con `pipeline/run.py`, per fase o per intero.
Metodo completo: [pipeline/PIPELINE.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/pipeline/PIPELINE.md).

| Livello | Cosa serve | Comando |
|---|---|---|
| leggero (predefinito) | Python 3, Hugo per il sito; solo file in git; pochi minuti | `python3 pipeline/run.py` |
| a valle | + l'istantanea degli ingressi (≈ 68 MB, sha256 nel manifest) | `python3 pipeline/istantanea.py scarica` poi `python3 pipeline/run.py --livello a-valle` |
| server | mirror completo (≈ 120 GB) o più di 4 GB di RAM | solo sul server del progetto |

Il censimento del 13/12/2026 conta **287 strumenti** in 294 fasi: 39 curate a mano, 255 lette dal codice e ancora da
curare; 161 girano senza rete e senza server, 74 solo sul server, 42 hanno percorsi fissi da parametrizzare (sono
compiti della coda).

## Le regole in breve

Il testo vincolante è [AGENTS.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/AGENTS.md) (§ 3 e § 9).

- **Ogni fatto verificato su fonte primaria aperta**, con URL, data, sha256; ciò che dice un terzo resta *riferito* e *da verificare*. Le risposte di un modello AI sono piste, non fonti.
- **I fallimenti sono dati**: ciò che non si riesce a leggere si registra; gli ostacoli della PA diventano raccomandazioni.
- **Rete educata**: sola lettura, almeno 5 secondi per sito; mai CAPTCHA, login, proxy o rotazione di IP.
- **Dati personali**: solo quelli già pubblici all'origine, con fonte (decisione del 2/12/2026).
- **Nessun contatto** con enti o terzi: si propone nella PR, decide Fabio.
- **Il metodo cresce con chi contribuisce**: chi trova un modo migliore aggiorna `AGENTS.md`, `PIPELINE.md` e `stages.json` nella stessa PR.

## Registro delle revisioni

| Versione | Data | Modifica |
|---|---|---|
| 0.1 | 13/12/2026 | prima versione: prompt, coda (696 compiti), pipeline per livelli, istantanea (#93) |
