---
title: "Dall'osservatorio a una campagna di accesso civico"
date: 2026-12-02
description: "Come un elenco prodotto dall'osservatorio diventa una campagna su Accesso Civico Online, fermandosi alla prova a secco. Le campagne riguardano solo la spesa ICT (decisione del 2/12/2026). Approvazione e invio spettano a Fabio. Versione 0.3."
weight: 46
gruppo: documenti
---

**Stato: strumento pronto e provato su un'istanza di prova, versione 0.3 (2/12/2026), #86.** Nessuna richiesta è stata inviata.

**Decisione di Fabio del 2/12/2026:** le campagne dell'osservatorio riguardano **solo la spesa ICT**. Niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno. Le quattro campagne in preparazione (convenzioni, acquisti in adesione, progetti PSN, contratti incerti) sono in [Campagne di accesso civico sulla spesa ICT](/progetto/campagne-accesso-civico-ict/). La prova descritta sotto con l'elenco degli enti con «Amministrazione trasparente» non raggiungibile resta solo come **collaudo dello strumento**: non è una campagna.

## Il flusso

| passo | dove | chi |
|---|---|---|
| 1. elenco degli enti | osservatorio: `esiti/<data>/indisponibilita/persistenti.json` ([metodo](/progetto/indisponibilita-persistente/)) o un CSV con `cf` o `codice_ipa` | automatico |
| 2. campagna costruita: oggetto, testo, righe (ente e documenti chiesti) | `tools/accesso_civico/campagna_aco.py` | automatico |
| 3. campagna creata in bozza, righe caricate, prova a secco, PDF di prova | istanza di [Accesso Civico Online](https://hermescenter.github.io/accessociviconline/campagna-via-api.html), via API privata | automatico |
| 4. lettura dei PDF, **approvazione** | interfaccia web dell'istanza o `aco campagna approva` | **Fabio** |
| 5. invio con i limiti (1 richiesta ogni 7 giorni per ente, rampa) ed esiti | Accesso Civico Online | piattaforma, poi lettura via API |

Lo strumento si ferma al passo 3: l'API di Accesso Civico Online non permette di approvare né di inviare con un token, quindi un programma non può far partire richieste agli enti.

## Il collaudo con l'elenco AT (non è una campagna)

Per il collaudo del 2/12 lo strumento ha composto, per la sezione «Amministrazione trasparente» persistentemente non raggiungibile, l'**accesso civico semplice** (art. 5 c. 1 d.lgs. 33/2013): la pubblicazione dei dati obbligatori, in particolare quelli sui contratti pubblici (art. 37), con l'indirizzo provato e il periodo dell'indisponibilità (prima e ultima prova, numero di prove). Per gli enti senza URL AT in IndicePA il testo dice che il sito istituzionale non risponde e la sezione non è individuabile. Ente, codice IPA e PEC vengono da IndicePA (mirror); gli enti senza PEC o con codice fiscale assente da IndicePA si scartano con il motivo.

## Prova del 2/12/2026

Istanza locale di prova (anagrafica fittizia del richiedente, casella PEC finta, IndicePA dal mirror, 23.775 enti), primi 20 enti utilizzabili di `persistenti.json` del 30/11/2026 (giro del 3/11):

- 25 codici fiscali letti, **5 scartati** perché assenti dall'IndicePA del mirror (da capire: ente cessato o codice fiscale diverso), 20 righe accettate dall'istanza, nessuno scarto lato piattaforma;
- prova a secco con esito ok, nessuno slot, nessuna pratica, nessun messaggio creato;
- **20 PDF di prova su 20 corretti** (controllo automatico): ente e PEC di IndicePA, oggetto «accesso civico semplice», documento chiesto con URL e periodo, firma, documento d'identità allegato (2 pagine).
- una seconda campagna `prova-home-2026-12` (enti con il sito istituzionale che non risponde): 3 righe, prova ok, **1 solo PDF** perché lanciata apposta con `--pdf 1`.

Dalla revisione 0.10 della specifica di Accesso Civico Online i PDF di prova sono un **fac-simile**: stesso testo, ma senza firma e senza copia del documento d'identità (riquadro «FAC-SIMILE»), e si scaricano solo con la campagna in prova a secco. Il PDF completo si vede solo nell'interfaccia web al momento dell'approvazione.

## Uso

Campagne sulla spesa ICT (dalla 0.3): `--campagna` e `--sotto` prendono le richieste di un giro da `tools/verifiche/campagne_accesso_civico_ict.py`, le stesse dei numeri pubblicati, e caricano come variabili della pratica categoria, documenti esclusi, ripiego e periodo del modello di richiesta.

```console
ACO_URL=https://istanza ACO_TOKEN=aco_… ACO_CASELLA=ricerca@pec.… \
  .venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --giro 1 --pdf 5
```

Uso con un elenco di enti (collaudo):

Lo strumento si chiama `campagna_aco.py` e non `campagna.py` perché `tools/accesso_civico/campagna.py` esiste già (#58, formato interno delle campagne) ed è un'altra cosa. Usa un piccolo client su `requests` invece di `aco.client` di Accesso Civico Online, perché i due progetti hanno ambienti Python separati; gli indirizzi dell'API sono gli stessi. Senza `persistenti.csv` accanto al json mancano periodo e URL: lo strumento lo avvisa e, senza `--documento`, scarta ogni ente con il motivo (il riepilogo stampa gli scarti per motivo). Test: `tests/test_accesso_civico_campagna_aco.py`.

```console
ACO_URL=https://istanza ACO_TOKEN=aco_… ACO_CASELLA=ricerca@pec.… \
  .venv/bin/python tools/accesso_civico/campagna_aco.py esiti/2026-11-30/indisponibilita/persistenti.json \
  --oggetto "sezione AT" --limite 20 --codice at-irraggiungibili-2026-12 --pdf 5
```

Uscite (non versionate, contengono il PDF con i dati del richiedente) in `lavoro/accesso-civico/aco/<codice>/`: `campagna.json`, `risposta-enti.json`, `prova.json`, `pdf/`. Rilanciarlo è sicuro: se la campagna è ancora in bozza o in prova a secco ricarica le righe e rifà la prova; altrimenti non la tocca.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.3 | 2/12/2026 | decisione di Fabio: campagne solo sulla spesa ICT; la proposta AT non è più la prima campagna (resta il collaudo); `--campagna`/`--sotto` per le campagne ICT |
| 0.2 | 2/12/2026 | revisione: PDF di prova in fac-simile, nome dello strumento, `--pdf 1` della seconda prova, scarti spiegati, test |
| 0.1 | 2/12/2026 | prima versione: strumento, flusso e prova su 20 enti (#86) |
