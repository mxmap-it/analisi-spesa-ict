# Come prendere un compito della coda (persone e agenti)

La coda è generata dai vuoti nei dati da `python3 coda/build_queue.py`: [CODA.md](CODA.md) per leggerla,
`tasks.jsonl` per i programmi (un compito per riga: `id`, `tipo`, `titolo`, `descrizione`, `file` con le righe,
`criterio` di fatto, `fonte_suggerita`, `difficolta`, `priorita`, `uscita`, `stato`). Non si modifica a mano.

## 1. Scegli

Un compito con `stato: aperto`, priorità 1 prima. Tipi:

| Tipo | Cosa | Dove si scrive il risultato |
|---|---|---|
| `atto` | contratto incerto con l'atto già trovato: leggerlo e classificarlo sui due assi (è cloud? quale giurisdizione?) | `dati/classificazioni/` (`spesaict.classificazione/1`), `dati/atti/` (`spesaict.atto/1`) |
| `pec` | ente delle campagne di accesso civico con la PEC «da trovare» | `config/accesso-civico/pec-ricerca-web.yaml` |
| `pec-conferma` | PEC trovata solo su pagine di terzi [R] | idem, con `sito_ufficiale: true` |
| `legge-regionale`, `fonte-giuridica` | norma o sentenza citata [R]: leggerla sul testo ufficiale | `config/ambito_soggettivo.yaml` (fonte) + prova in `report/metodo/prove-ambito-soggettivo/` |
| `ambito` | scheda di ambito soggettivo con condizioni [R] (controllo pubblico, titoli quotati…) | `config/ambito_soggettivo.yaml` (scheda) |
| `conflitto-expand` | l'ambito soggettivo e indicepa-expand dicono cose diverse | scheda + testo proposto per transparency-monitor#4 nella PR |
| `indicepa` | discrepanza di IndicePA [R/candidato] su un ente delle campagne | nota nella PR + proposta per transparency-monitor#4 |
| `raccomandazione` | richiesta o raccomandazione «da verificare» | `report/metodo/richieste-e-raccomandazioni.yaml` |
| `sito` | voci «da verificare» in una pagina del sito | la pagina (o il suo generatore), con versione e registro delle revisioni |
| `pipeline` | strumento con percorsi fissi, o voci di censimento da curare | lo strumento e `pipeline/stages.json` |

## 2. Prenota

Aggiungi `coda/prenotazioni/<id>.md` come **primo commit** della tua PR (un file per compito: nessun conflitto fra
contributori in parallelo):

```
compito: atto-A047B6D390
stato: prenotato        # prenotato | fatto | abbandonato
chi: <utente GitHub o nome dell'agente>
modello: <modello AI usato, se c'è>
inizio: 2026-12-13
pr: <link alla PR, appena c'è>
```

**Scadenza:** una prenotazione senza PR aperta da più di **14 giorni** (dal campo `inizio`) torna «aperta» alla
rigenerazione della coda. Per tenerla, aggiorna `inizio` con un commento nella PR su cosa manca. Se rinunci metti
`stato: abbandonato` e scrivi cosa hai provato: serve a chi viene dopo. Prima di prenotare controlla che non ci sia già
una PR aperta con lo stesso file di prenotazione.

## 3. Fai

- Segui il `criterio` del compito e le regole di [AGENTS.md](../AGENTS.md) (§ 3 affermazioni, § 9 contribuire con un agente).
- Ogni fatto nuovo ha URL aperto da te, data e, se salvi la pagina o il documento, sha256. Le risposte di un modello AI
  sono piste, non fonti.
- Ciò che non riesci a leggere (timeout, robots.txt, CAPTCHA, pagina sparita) si scrive nel risultato con URL, data ed
  errore; se è un ostacolo della PA diventa una voce in `report/metodo/richieste-e-raccomandazioni.yaml`.
- Nessun contatto con enti o terzi (email, PEC, issue su repository altrui): si propone nella PR, decide Fabio.

## 4. Chiudi

`python3 pipeline/run.py` senza fasi fallite, `stato: fatto` nella prenotazione, PR con il modello del repository.
Dopo il merge si rigenera la coda (`python3 coda/build_queue.py`): il compito sparisce se il vuoto è colmato, altrimenti
resta con quello che hai aggiunto.
