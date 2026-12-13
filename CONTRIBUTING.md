# Contribuire

Benvenuto. Il modo più semplice: dai al tuo agente AI il prompt di [AGENT-QUICKSTART.md](AGENT-QUICKSTART.md) e
lascialo lavorare su un compito della [coda](coda/CODA.md). Funziona anche a mano, senza agente.

1. **Leggi** [AGENTS.md](AGENTS.md) (regole: § 3 sulle affermazioni, § 9 per chi contribuisce con un agente) e
   [pipeline/PIPELINE.md](pipeline/PIPELINE.md) (fasi e contratto).
2. **Scegli e prenota** un compito: [coda/LEGGIMI.md](coda/LEGGIMI.md). Una prenotazione dura 14 giorni senza PR.
3. **Lavora su un fork**, in un ramo; ogni fatto con fonte primaria aperta (URL, data, sha256), ciò che non hai potuto
   leggere registrato, nessun contatto con enti o terzi.
4. **Controlla**: `python3 pipeline/run.py` (modalità leggera, solo file in git); se il compito tocca imbuto o campagne,
   `python3 pipeline/istantanea.py scarica` e `python3 pipeline/run.py --livello a-valle`.
5. **Apri la PR** con il modello proposto (modello AI usato, fonti, cosa resta da verificare). Se hai migliorato il
   metodo, aggiorna nella stessa PR `AGENTS.md`, `pipeline/PIPELINE.md`, `pipeline/stages.json`.

Una persona del progetto rivede e unisce le PR; le decisioni di perimetro, metodo e comunicazione verso gli enti
spettano a Fabio Pietrosanti (etichetta `decisione-fabio`). Tutto ciò che contribuisci viene rilasciato
pubblicamente (AGENTS.md § 5: qualunque licenza libera; i dati aperti del progetto sono CC BY-SA 4.0).

Domande e proposte: [issue](https://github.com/mxmap-it/analisi-spesa-ict/issues) (modello «Compito della coda» per un
compito che vuoi discutere prima di prenotarlo).
