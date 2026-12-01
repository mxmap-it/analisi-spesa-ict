---
title: "Open data «accesso civico»: uffici, recapiti, moduli e registri degli enti"
description: "Specifica dell'open data prodotto dal monitoraggio della trasparenza: per ogni ente, ufficio e recapiti per l'accesso civico, moduli, RPCT, potere sostitutivo e registro degli accessi. È la fonte arricchita usata da Accesso Civico Online."
---

**Stato: specifica, versione 0.1 (1/12/2026), #87.** Nessun dato pubblicato ancora.

## 1. A cosa serve

Per ogni ente pubblico (IndicePA) l'open data dice **a chi** e **come** presentare una richiesta di accesso civico, e se l'ente rispetta gli obblighi di pubblicazione di Amministrazione trasparente > Altri contenuti > Accesso civico.

Lo usano:
- il **monitoraggio della trasparenza** di questo progetto: violazioni e raccomandazioni non seguite;
- **[Accesso Civico Online](https://hermescenter.github.io/accessociviconline/)**, come **arricchimento facoltativo** («versione enhanced»): instrada le richieste all'ufficio giusto e, dove c'è, usa il modulo dell'ente. Senza questo open data, Accesso Civico Online funziona lo stesso con la sola PEC istituzionale di IndicePA.

## 2. Natura degli elementi rilevati

| elemento | fonte | natura | se manca |
|---|---|---|---|
| ufficio competente, modalità, recapiti (PEC/email) | art. 5 c. 3 d.lgs. 33/2013; delibera ANAC 1310/2016, all. 1 | obbligo di pubblicazione | **violazione** |
| titolare del potere sostitutivo e recapiti (accesso civico semplice) | delibera ANAC 1310/2016, all. 1 | obbligo | **violazione** |
| registro degli accessi | Linee guida ANAC 1309/2016 § 9; Circolari FOIA 2/2017 e 1/2019 | raccomandazione | **raccomandazione non seguita** (non è violazione di legge) |
| modulo dell'ente | prassi | facoltativo | nessuna conseguenza |

[da verificare] il testo esatto delle righe dell'allegato 1 della delibera 1310/2016 prima di pubblicare i conteggi.

## 3. File pubblicati

URL stabile: `https://analisi-spesa-ict.mxmap.it/dati/accesso-civico/` con:

| file | contenuto |
|---|---|
| `ultimo/enti.csv` · `enti.json` · `enti.parquet` | una riga per ente (campi § 4) |
| `ultimo/moduli/<sha256>.<ext>` | copia dei moduli trovati (PDF/DOCX/ODT), content-addressed |
| `ultimo/moduli.csv` | un modulo per riga: ente, URL, sha256, formato, campi riconosciuti |
| `ultimo/schema.json` | JSON Schema dei file (Frictionless Data Package: `datapackage.json`) |
| `ultimo/LEGGIMI.md` | metodo, versione, limiti |
| `giri/AAAA-MM-GG/…` | ogni giro conservato, mai sovrascritto |
| `cambiamenti.csv` | differenze fra giri (nuovo ufficio, PEC cambiata, modulo nuovo) |

Licenza **CC BY 4.0**. Cadenza: **mensile** (proposta). Versione semantica dello schema (`schema_versione`): una modifica che rompe la compatibilità alza la versione principale e viene annunciata un giro prima.

## 4. Campi per ente (schema 1.0, proposta)

| campo | tipo | esempio | note |
|---|---|---|---|
| `cf`, `codice_ipa`, `denominazione`, `categoria`, `regione` | testo | `00123450789`, `c_a123` | da IndicePA |
| `pec_ipa` | testo | `protocollo@pec.comune.x.it` | ripiego sempre presente |
| `pagina_accesso_civico` | URL | | pagina trovata in AT, o vuoto |
| `ufficio_nome` | testo | «Ufficio Relazioni con il Pubblico» | |
| `ufficio_tipo` | enum | `dedicato` · `urp` · `protocollo` · `rpct` · `non_indicato` | |
| `ufficio_pec`, `ufficio_email`, `ufficio_telefono` | testo | | recapiti dichiarati dall'ente |
| `canale_online` | URL | | eventuale modulo web / sportello telematico |
| `rpct_nome`, `rpct_recapito` | testo | | |
| `potere_sostitutivo_nome`, `potere_sostitutivo_recapito` | testo | | |
| `modulo_generalizzato_sha256`, `modulo_semplice_sha256` | testo | | rimando a `moduli.csv` |
| `registro_presente` | bool | | |
| `registro_ultima_voce` | data | `2026-10-15` | data più recente leggibile nel registro |
| `registro_formato` | enum | `pdf` · `xlsx` · `csv` · `html` · `altro` | |
| `esito_obbligo_ufficio` | enum | `conforme` · `violazione` · `non_verificabile` | |
| `esito_registro` | enum | `presente` · `fermo_oltre_6_mesi` · `assente` · `non_verificabile` | |
| `instradamento_consigliato` | enum + testo | `ufficio_pec` | regola: ufficio dedicato > ufficio indicato > URP > PEC IndicePA |
| `confidenza` | 0-1 | `0.92` | affidabilità dell'estrazione |
| `prova_sha256`, `prova_url`, `rilevato_il` | testo/data | | pagina archiviata da cui viene il dato |
| `metodo_versione`, `schema_versione` | testo | `1.0.0` | |

## 5. Come si raccoglie

Il crawler riusa il censimento art. 9 (`tools/trasparenza/`): stesso ritmo (≥ 5 s fra richieste allo stesso host), stesse regole e stessa archiviazione content-addressed.
1. Si parte dalla sezione AT dell'ente e si cerca «Altri contenuti» > «Accesso civico».
2. Si estraggono ufficio, recapiti, RPCT, potere sostitutivo, link a moduli e registro: prima con regole, poi con un modello linguistico sul testo della pagina. Ogni estrazione registra la via usata.
3. Si scaricano moduli e registri e si leggono le date.
4. Una verifica a campione (≥ 200 enti) misura la precisione per campo; la `confidenza` deriva da lì.

Lo strumento sarà `tools/verifiche/accesso_civico.py` (rifacibile da clone pulito, § 5 AGENTS.md).

## 6. Contratto con Accesso Civico Online

- Accesso Civico Online scarica `ultimo/enti.json` e i moduli; ne verifica lo sha256; registra in ogni pratica la versione dell'open data usata.
- Se l'open data manca, è vecchio (> 90 giorni) o un campo ha `confidenza` < 0,7, usa il ripiego `pec_ipa`.
- Le correzioni segnalate dagli utenti di Accesso Civico Online (es. «questa PEC rimbalza») tornano a questo progetto come segnalazioni, non come modifiche dirette.
- Le PEC che rimbalzano sono un dato utile anche qui: diventano `cambiamenti` e raccomandazioni ad AgID su IndicePA.

## Registro delle revisioni

| versione | data | cambiamento |
|---|---|---|
| 0.1 | 2026-12-01 | prima specifica (#87), su richiesta di Fabio: open data fatto bene, dipendenza facoltativa di Accesso Civico Online |
