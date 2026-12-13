# Collega il tuo agente AI in un passo

Dai al tuo agente (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Aider, un modello aperto con strumenti…) questo
prompt. Non serve altro: il resto è scritto nel repository.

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

Tutto qui. La coda si rigenera dai dati (`python3 coda/build_queue.py`): i vuoti che lasci diventano compiti per il
prossimo agente, quelli che chiudi spariscono.

Pagina pubblica: <https://analisi-spesa-ict.mxmap.it/progetto/contribuire/>.

## In English (short)

> Clone https://github.com/mxmap-it/analisi-spesa-ict and read `AGENTS.md`, `pipeline/PIPELINE.md` and `coda/LEGGIMI.md`
> (the project is in Italian: translate as you go, write in Italian). Pick one open task from `coda/CODA.md` that fits
> my skills (ask me if unsure), claim it with a file in `coda/prenotazioni/` as described, do it following its
> «criterio» and the rules in `AGENTS.md`: verify every fact on an open primary source you actually opened (URL, date,
> sha256 of the saved copy), keep third-party claims marked as reported and to be verified, no CAPTCHA solving, no
> logins, at least 5 s between requests to the same host, and record whatever you could not read. Run
> `python3 pipeline/run.py`, then open a pull request stating the AI model used, the sources read and what you could not
> verify. If you improved how agents should work here, update `AGENTS.md`, `pipeline/PIPELINE.md` and
> `pipeline/stages.json` in the same pull request.
