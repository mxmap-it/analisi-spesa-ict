# STATE — punto di ripresa

Per chiunque riprenda il lavoro, umano o Claude. Si aggiorna a ogni avanzamento.

**Ultimo aggiornamento:** 2026-12-14

## 14/12/2026 — #97 bandi aperti dalla PVL ogni giorno (agente, per Preferiamo Software Libero)

- **Ok di Fabio del 14/12** al cron giornaliero (richiesta di hermescenter/preferiamosoftwarelibero#7, che usa questi dati senza scaricarli di nuovo).
- `tools/acquisizione/pvl_avvisi.py estrai-bandi`: una riga per lotto dei BANDI e delle INDAGINI_DI_MERCATO degli ultimi 120 giorni, con termine delle offerte, CF e nome della stazione appaltante, importo, link ai documenti di gara, CPV in codice (dalle coppie `cod_cpv`/`descrizione_cpv` del dataset «cig» nel mirror: 7.737 lotti su 7.740 mappati nella prova) e segnale `software` (`cpv` = 48*/72*, forte; `testo` = parole del software, debole). Uscite in `lavoro/pvl/bandi/` (LEGGIMI.md, `bandi-software-aperti.csv`, `stato.json`).
- `tools/pvl_giornaliero.sh`, cron mxmap.it **5:20**: scarica la PVL fino a ieri (il giorno in corso non si chiude) e rigenera l'estratto. Recupero fatto: PVL ora fino al 13/12/2026 (i sabati e le domeniche hanno sempre 0 avvisi). Al 14/12: 22.242 lotti dal 16/8, **122 lotti di software con termine aperto** (100 per CPV, 22 per testo).
- Fase `censimento.pvl_giornaliero` in `pipeline/stages.json` (solo la voce nuova: `censisci.py --aggiorna` rinfrescherebbe anche altre voci non toccate qui).

## 13/12/2026 — #93 contribuzione esterna con agenti AI (agente)

- **Decisione di Fabio del 13/12** (DECISIONI.md): progetto aperto a chiunque abbia un agente AI, con un prompt solo; pipeline documentata e ripetibile per fase e per intero; il metodo cresce nella stessa PR. Epica #93 (collegata a #89 e transparency-monitor#4).
- **Prompt:** `AGENT-QUICKSTART.md` (it + en); pagina `/progetto/contribuire/` 0.1, voce «Contribuisci» nel menu e paragrafo in home; `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/compito-coda.md` (etichetta `coda`); AGENTS.md § 9 (contratto di fase).
- **Pipeline:** `pipeline/stages.json` (295 fasi: 40 curate + 255 voci di censimento di 287 strumenti), `pipeline/run.py` (livelli leggero / a-valle / server, `--rete`, `--solo`, `--fase`, `--da`, `--controlla`; log in `lavoro/pipeline/`), `pipeline/censisci.py` (controllo che ogni strumento abbia una fase), `pipeline/PIPELINE.md`. 161 fasi offline e leggere, 74 solo server, 42 da parametrizzare. `imbuto-spostamenti` da run.py scrive lo stato finale in `lavoro/pipeline/`, mai l'ufficiale.
- **Istantanea** (`pipeline/istantanea.py`): 5 file non in git letti a valle (ict.csv, IndicePA, MEF 2023, enti_sistemi, bdncp derivati), 283 MB → 67,8 MB compressi; manifest in `pipeline/istantanea-manifest.json`, release `istantanea-2026-12-13`.
- **Coda:** `coda/build_queue.py` → `coda/tasks.jsonl` + `coda/CODA.md`, 696 compiti (atto 328, indicepa 160, pipeline 52, pec 41, sito 32, pec-conferma 31, ambito 27, conflitto-expand 11, fonte-giuridica 6, raccomandazione 5, legge-regionale 3). Discrepanze IndicePA copiate in `dati/ingressi/indicepa-arricchito/2026-12/` (sha256 del manifest del rilascio).
- **Prima esecuzione di `run.py` (leggero, sul server) ha trovato:** `tools/pagina_campagne_ict.py` è indietro rispetto alla pagina pubblicata (rigenerata torna alla 0.15 e perde «Analisi delle risposte» del #91, scritta a mano): fase marcata manuale, compito `pipeline-allinea-pagina-campagne`; `pagina_societa_quotate.py` rigenerata passa da `ambito_soggettivo.yaml` 0.6 a 0.7 (pagina e dati aperti non ripubblicati dopo il 7/12; compito `pipeline-allinea-pagina-societa-quotate`); `lavoro/trasparenza/stato.sqlite` ha uno sha256 diverso dal registro degli ingressi; `ingressi_lavoro.py ripristina` sul server impiega 276 s (sha256 di ≈ 13 GB); hugo come `ubuntu` fallisce (`chtimes docs`): il sito si costruisce come `mxmap.it`. Le uscite rigenerate non mie sono state riportate allo stato del commit. **Da un clone pulito** `run.py` gira in 10,7 s e ridà il sito identico, ma solo con la nuova fase `sito-dati-anac`: `sito/data/` è escluso da git (`.gitignore` «data/») e senza la copia di `report/anac/problemi.yaml` la pagina dei problemi ANAC esce con «0 problemi»; serve un clone completo (le date delle raccomandazioni vengono da `git blame`). Istantanea provata con `scarica` + `verifica` da una copia minima: 5/5 file, 7,6 s.
- **Prossimo:** proposte per Fabio (LICENSE del repository, istantanea a ogni `congela`, chi unisce le PR esterne); curare le voci di censimento e parametrizzare i 42 strumenti (compiti `pipeline-*`); prima PR esterna di prova.

## 7/12/2026 — #91 analisi delle risposte di accesso civico (agente)

- **Decisioni di Fabio del 7/12:** interpretazione delle risposte solo via LLM all'inizio; domande, metadati e KPI dichiarati per campagna (DECISIONI.md).
- **Accesso Civico Online** (hermescenter/accessociviconline#19): estrazione completa del testo, motore «solo LLM», classificazione di ogni documento, schemi di estrazione e KPI (spec 20).
- **Qui:** schemi `config/accesso-civico/estrazione/cmp-ict-{a..e}.yaml`; via L7 nel metodo; `tools/verifiche/esiti_accesso_civico.py` 0.1 (spostamenti proposti, nulla applicato; `--esempio` su dati sintetici); pagina campagne 0.16 § «Analisi delle risposte»; mappa 0.19 (livello L7, dataset «risposte di accesso civico»).
- **Prossimo passo:** con le prime risposte vere, esportazione da ACO (`GET /api/v1/campagne/{codice}/estrazioni`) e prima corsa dello strumento; decisioni di Fabio su housing PSN e su `L7-confermata` come soglia per i numeri pubblicati.

## 7/12/2026 — #78 risultato parziale 1.1: mancanze tecniche chiuse (agente)

- **I 1.730 CIG fuori dalle campagne (3,57 mld) sono spiegati uno per uno** (rendiconto § 6.3; `tools/verifiche/incerti_fuori_elenco.py` 0.1 e `risultato_parziale.py` 0.2):
  - 298 non ICT, tolti con la nuova regola di perimetro **PER**;
  - 1.001 entrano nella **campagna D 0.3** (fonte F);
  - 324 hanno già l'atto, da leggere;
  - 103 sono di enti fuori ambito;
  - 4 sono PNRR.
- **PER** (`config/perimetro_via6.yaml`, `tools/verifiche/perimetro_via6.py` 0.1): via 6 «non ICT», CPV non ICT e testo senza segnali cloud. È l'ultimo livello di `imbuto_spostamenti.py` 0.3.0. Ha tolto 308 CIG dal 2024 (1,63 mld netti); sul campione di 48 nessun cloud.
- **Stato finale unico:** `lavoro/imbuto/stati-finali.csv.gz` (sha256 `dc4d1de9…`), congelato nel registro. Lo usano rendiconto, campagne e dati aperti. Le 114 differenze della 1.0 erano letture L4 successive al 21/11. Nel registro è entrato anche `lavoro/residuo-s6/ingresso.csv`.
- **Numeri dal 2024:**
  - certo 3,37 mld (invariato);
  - incerto 10,31 (era 11,94);
  - campagne sul 90,2 % dell'incerto (era 63,7 %);
  - fuori 1,01 mld, tutti con motivo;
  - campagne: 13.089 richieste a 8.068 enti, con D a 7.438 richieste e 20.606 CIG. La pagina campagne 0.14 è da aggiornare a cura di #86 (commento su #86).
- **Dati aperti** `/dati/risultato-parziale/` (`tools/verifiche/dati_aperti_risultato.py` 0.1): 667.303 CIG, dizionario, CC BY-SA 4.0, SHA256SUMS.
- **Ripetibilità:** `tools/verifiche/ripetibilita_risultato.sh`, da clone pulito, esito in `esiti/2026-12-07/ripetibilita-risultato/`.
- **Pagine:**
  - rendiconto risultato parziale 1.1;
  - imbuto (grafico della giurisdizione dopo i livelli);
  - rendiconto imbuto 0.22 (§ 2.10);
  - mappa 0.18;
  - nuova pagina `/progetto/integrazioni/`.
- `tools/stato_ticket.sh` ora aggiunge alla board i ticket mancanti: #78 non c'era.
- **Resta a persone:** la revisione esterna della comunicazione e la decisione di Fabio sugli invii. Fabio deve anche decidere se chiedere gli incerti 2020-2023 dopo i tetti.

## 7/12/2026 — #86 campagna E definitiva, indicepa-expand 2026-12r2, #88 Abruzzo [V] (agente)

- **PNRR 1.1/1.2 mai cercati (pnrr12.sh, finito il 4/12 10:07):** 8.301 CIG, 8.049 provati, 2.134 trovati in una pagina, **29 con documento che cita il CIG**; residuo 8.272 CIG / 129,6 M€ (`esiti/2026-12-07/acquisizione/pnrr12-avanzamento.json`; residuo congelato in `dati/ingressi/pnrr12/`, registro `config/ingressi-lavoro.yaml`). Fase 6 «L3 notte» **non eseguita** (il giro è finito fuori dall'orario 21-7): 40 CIG su host AT esclusi da robots.txt, tutti già provati in L4; ora misurata in `fase_6_l3_notte`. Per farla: `bash tools/acquisizione/pnrr12.sh` come mxmap.it fra le 21 e le 7 (aggiorna residuo e residuo-l5l6). L5/L6 sul residuo: decisione di Fabio.
- **Campagna E definitiva:** 4.119 richieste a 4.102 enti, 5.177 CIG, 118,2 M€ (3.063 CIG sotto 5.000 €, 17 già in B, 15 con ente fuori perimetro). `campagne_accesso_civico_ict.py` 0.9: i CIG già chiesti restano a precedenza_cig (prima finivano fra i «trovati»).
- **indicepa-expand 2026-12r2** (metodo 0.5.2, quello del rilascio IndicePA arricchito 2026-12) in `dati/ingressi/indicepa-expand/2026-12r2/` con sha256; `indicepa_expand.run` aggiornato in `campagne-ict.yaml`. `tools/verifiche/conflitti_indicepa_expand.py`: 11 conflitti con l'ambito soggettivo (8 dentro qui/fuori là: Gruppo FS, consorzio Tronto-Tordino-Vomano, 2 uffici MiC; 3 fuori qui/dentro là: SACE, Dolomiti Energia, SET), prevale l'ambito; nessun cambio di esito r1→r2 sui nostri enti. Da segnalare a transparency-monitor (conflitto, non modifica).
- **Totali (con gli stati finali rigenerati dall'altro agente il 7/12):** 12.867 richieste a 8.040 enti (28.349 CIG), fine 15/1/2028 / 11/6/2030; programmazione mensile 20.907 PEC, fine 20/5/2031 (mese 54); vincolo dei 4 mesi: 474 enti, 1.510 richieste, 27.631 documenti fuori (S7/S5 da decidere). Pagina campagne 0.14, ambito soggettivo 0.7, mappa dell'imbuto 0.16, rendiconti per soggetto rigenerati.
- **#88:** l.r. Abruzzo 45/2019 art. 1 c. 2 verificata sul BURA 167/2019 (pp. 34-35, OCR) → [V]. Basilicata l.r. 1/2017 resta [R]: regione.basilicata.it in timeout, testi del Consiglio solo via `/consiglio-api` (Disallow in robots.txt), assente dalla GU 3a serie 2017; proposta di raccomandazione in R93 (domanda_avvocati_consorzi).

## 7/12/2026 — #78 rendiconto del risultato parziale 1.0 (agente)

- Tabella unica rieseguita (`IMBUTO_STATI_FINALI=lavoro/rendiconto-78/stati-finali.csv.gz python3 tools/verifiche/imbuto_spostamenti.py 2026-12-07`; L4 finito 977/977). Lo stato finale ufficiale `lavoro/imbuto/stati-finali.csv.gz` (21/11, usato dalle campagne) NON è stato sovrascritto: differisce per 114 CIG; congelarlo con `tools/ingressi_lavoro.py congela` al prossimo ricalcolo delle campagne.
- Nuovo `tools/verifiche/risultato_parziale.py` 0.1 → `esiti/2026-12-07/risultato-parziale/` + `sito/static/img/risultato-parziale/forbice.svg`: dal 2024 certo 3,37 mld (cloud esterno 1,29: extra-UE 0,96 / UE 0,24 / IT 0,08; datacenter dell'ente 1,94; in-house 0,14), incerto 11,94 (marchio 1,66 di cui extra-UE 1,56; PSN 3,30; residuo 6,99). Campagne A-E (7/12) coprono 7,61 mld dell'incerto (63,7 %); fuori 1.730 CIG da 40.000 € (3,57 mld) né in elenco mancanti né in campagna (G1 129 / 1,81 mld, alcuni non ICT): da capire prima degli invii.
- Pagine: `/rendiconti/risultato-parziale/` 1.0, punto nave `/rendiconti/punto-nave-2026-12-07/`, mappa 0.17 (M1, M3, M10). Lista di controllo #78 nel § 9: mancano open data per CIG, ripetibilità rifatta sulla versione attuale (M12), revisione umana, grafico giurisdizione «dopo i livelli» sulla pagina imbuto, pagina integrazioni, prova del processo annuale. Decide Fabio.

## 3/12/2026 — #86 invio 7/7, caselle 1+3, vincolo dei 4 mesi (agente)

- Decisioni di Fabio del 3/12 (DECISIONI.md; ACO D-29): invio 7 giorni su 7 nelle 24 ore (festivi, vigilie, agosto solo opzioni), prima campagna con 1 casella di ricezione + 3 di invio di gestori diversi e taratura a ritmo costante (ACO SCH-R02.6, commit 123112d), **tutto inviato entro 4 mesi**.
- Programma 0.10 (`giorni_invio` 0-6, `vincolo_mesi: 4`); `campagne_accesso_civico_ict.py` 0.7 (`giorno_valido` con esclusioni opzionali, `importi_cig`), `programmazione_mensile_aco.py` 0.4 (`gap_ente`), nuovo `tools/verifiche/vincolo_4_mesi_aco.py` 0.1: oggi 476 enti, 1.517 richieste, 27.748 documenti oltre il mese 4 (fine mese 54); otto scenari, proposta S7 (15 giorni + «elenco» + contratti maggiori), alternativa S5.
- Rendiconti automatici per soggetto: `tools/verifiche/rendiconti_soggetti.py` 0.1 + `config/rendiconti-soggetti.yaml` (Trenitalia, RAI, CDP) in `/rendiconti/soggetti/`; estensione #90. R97 inventario dei servizi cloud.
- Pagina campagne 0.12 con la sezione «Vincolo dei 4 mesi: scenari e criticità». Prossimo passo: scelta di Fabio fra S7 e S5 e per i gruppi anomali, poi la regola entra in `programmazione_mensile` e in `campagna_aco.py`.

## 3/12/2026 — #89 progetto della pipeline giornaliera e della campagna permanente (agente)

- Obiettivo di Fabio: sistema online che ogni giorno rifà mirror, imbuto, acquisizione L0-L7 (sezione AT da transparency-monitor) e manda il residuo all'accesso civico in una campagna permanente di Accesso Civico Online. Solo progetto: nessun cron, nessun invio.
- Pagina `/progetto/pipeline-giornaliera/` 0.1 (diagramma `sito/static/img/pipeline-giornaliera/flusso.svg`): orari proposti 01:00 mirror, 02:00 imbuto (solo se cambiano gli ingressi, unico job pesante), 04:00 L0-L4, 07:00 righe + documenti noti, 09:00 pubblicazione; durate misurate (sonda 4,5 min, imbuto 0.3.4 36-53 min, L4 ~1 min per ente); stima ~45 righe al giorno a ondate mensili.
- Accesso Civico Online: spec 19 «Campagna permanente» 0.2 (PERM-R01..R28, proposta), issue hermescenter/accessociviconline#18, indice 0.29, roadmap 0.5, D-28 aperta (approvazione per regole, cambia CAM-R06).
- Epica #89 (P0-P11) collegata a #86, #87, transparency-monitor#4, ACO#18. Proposte per Fabio in DECISIONI.md; mappa dell'imbuto 0.15 (M1), roadmap 1.4 § 7, acquisizione-documenti (L7).
- Prossimo: decisioni di Fabio (approvazione per regole, #78, cron, L5), poi P0 orchestratore e P1 mirror giornaliero.


## 2/12/2026 (notte, tardi) — #86 limiti reali della casella PEC (agente)

- Il «100 al giorno» della casella era il default prudente di Accesso Civico Online (metà dei «circa 200 di Poste» riferiti da un forum), senza fonte. Analisi dei gestori: https://accessociviconline.it/analisi/limiti-gestori-pec.html (ACO #6). Poste/Postel e Legalmail ordinaria vietano per contratto l'invio da programma.
- Proposta per Fabio: 1 casella Legalmail Massiva/Maxi Essential (450 € + IVA, 60/min e 10.000/giorno da contratto) configurata a 30/1.000/5.000 (`casella` in campagne-ict.yaml 0.8, scenari in `scenari_casella`). `programmazione_mensile_aco.py` 0.2: tutte le 8.066 prime richieste nel mese 1 (ultima 1/2/2027), giorno più carico 1.000 PEC, fine invariata 27/6/2031; calendario precedente 11/2/2028 / 26/8/2030. Raccomandazione R96 (AgID e gestori: pubblicare i limiti).

## 2/12/2026 (notte) — #86 programmazione mensile: prima richiesta singola, poi una al mese (agente)
- Decisione di Fabio (DECISIONI.md): per ogni ente prima richiesta = 1 documento, poi il resto aggregato ogni 30 giorni (dall'invio). Parametri in `programmazione_mensile` di `config/accesso-civico/campagne-ict.yaml` 0.7; regola del primo documento dichiarata (campagna A,C,B,D,E → sotto-campagna → CIG di importo maggiore → documento più critico).
- `tools/verifiche/programmazione_mensile_aco.py` 0.1 → `esiti/2026-12-02/accesso-civico/programmazione-mensile/` (+ SVG in `sito/static/img/programmazione-mensile/`, CSV per ente in `/dati/accesso-civico/`): 8.066 enti, 20.978 PEC (8.066 singole), 87.642 documenti; mediana 2 richieste per ente, nessuno con 1 sola; prime richieste tutte entro il mese 6 con 1 casella (5 caselle per il mese 1); fine 27/6/2031 (Trenitalia, 54 richieste).
- `campagne_accesso_civico_ict.py`: ogni richiesta ha `n_doc_cig`, `singola`, `resto_documenti` (uscite invariate). `campagna_aco.py` 0.4 `--singola`; limiti ACO `richiesta_singola`/`prima_richiesta_singola` + `giorni_fra_richieste_per_ente` 30 (ACO 8b5eb51, spec 04 0.12). Pagina campagne 0.9.

## 2/12/2026 (sera, tardi) — #86 analisi giuridica dell'ambito soggettivo: Gruppo FS ed emittenti (agente)
- Rendiconto 1.0 `/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/` (analisi del progetto, da revisione legale): lettura «fatto storico» della lett. p più probabile in giudizio (RAI: TAR 7333/2021 su istanza del 29/10/2020, dopo il rimborso; CdS 2655/2022 [R, massima]). FS e controllate, RAI, Veritas, SEA, AGSM AIM, TEA, ESTRA: incluse con rischio alto + basi in subordine nel blocco «Ambito di applicazione» (art. 2-bis c. 3; art. 35 c. 1 e 141 c. 3 lett. c d.lgs. 36/2023). Prove in `report/metodo/prove-ambito-soggettivo/analisi-giuridica/`.
- `config/ambito_soggettivo.yaml` 0.6 (`analisi_giuridica` per scheda), `pagina_societa_quotate.py` 0.3, campagne 0.6 (9 uffici «ente di appartenenza» dentro verso l'ufficio che detiene gli atti), `recapiti_pec.py` legge gli uffici da `dati/ambito-soggettivo/enti.csv`. IndicePA aggiornato (archivia.py, 23 risorse nuove): 12.912 richieste a 8.066 enti (28.448 CIG), fine invariata.
- Da fare: testo integrale CdS 2655/2022 (serve il numero di ricorso); PEC dei 34 enti senza recapito a mano su INI-PEC; DECISIONI.md: esiti per società non sono più «di Fabio».

## 2/12/2026 (sera) — #86 decisioni di Fabio: capogruppo, consorzi, nessun limite per dominio PEC (agente)
- Ambito soggettivo 0.4: controllate FS dentro solo con catena dal bilancio consolidato FS 2025 + cf da GLEIF (Ferservizi e ANAS [R]); Trenord joint venture (c. 3); nome FS senza scheda → «incerto». Consorzi di bonifica [V] per legge (r.d. 215/1933 art. 59, c.c. 862, leggi regionali; Cassazione [R]), identità da IndicePA (1 non confermato: 00971670674, segnalato). Da fare: Basilicata, testo integrale Cass. 17489/2025, cf Ferservizi, emissioni ANAS 2015.
- Nessun limite per dominio PEC (ACO 2320de9, `INVII_GIORNO_DOMINIO` = 0); campagne 0.6: 12.891 richieste a 8.058 enti, fine 10/3/2028 / 11/10/2030. Pagine indice `/dati/`, `/dati/ambito-soggettivo/`, `/dati/accesso-civico/`.

## 2/12/2026 (notte) — #86 ambito soggettivo dell'accesso civico (agente)
- Pagina `/progetto/ambito-soggettivo-accesso-civico/` 0.1, regole `config/ambito_soggettivo.yaml` 0.1, tabella `dati/ambito-soggettivo/enti.csv` da `tools/verifiche/ambito_soggettivo.py` (legge `scarti.csv` più recente, pochi secondi; rieseguire dopo ogni ricalcolo delle campagne), prove in `report/metodo/prove-ambito-soggettivo/`, R93 aggiornata, DECISIONI.md.
- **FS, Trenitalia, RFI, ANAS escluse per legge** (FS emittente quotata dal 2013 → art. 2-bis c. 2 lett. b + TUSP art. 2 lett. p; ANAC 3/2020) [V]; RAI e CDP idem [V]. Invitalia incerta (emissione 2017) e da trattare come Infratel. Proposte per Fabio in DECISIONI.md: consorzi di bonifica/ISMEA dentro, c. 3 «solo pubblico interesse», 16 emittenti da verificare, prova pilota art. 35 d.lgs. 36/2023. La pipeline delle campagne non usa ancora le regole (decisione di Fabio).

## 2/12/2026 (notte) — #86 limite per ente, inclusioni manuali, PEC mancanti (agente)
- Decisioni di Fabio in DECISIONI.md: limite di invio per ente e non per dominio PEC (ACO: limite per dominio disattivo di default); ANCI, Infratel, Autostrade dello Stato incluse a mano (`perimetro_foia.inclusioni_manuali`, fonti archiviate); pipeline riproducibile delle PEC mancanti.
- `tools/accesso_civico/pec_enti.py` 0.1 (L1 IndicePA, L2 INI-PEC/registro imprese = CAPTCHA, solo evidenza, L3 sito, L4 ricerca web registrata in `config/accesso-civico/pec-ricerca-web.yaml`): 205 bersagli, 105 PEC (88 [V], 17 [R]), 100 mancanti. Tabella `dati/accesso-civico/pec-enti.csv`, esiti in `esiti/2026-12-02/accesso-civico/pec/`, progresso `lavoro/accesso-civico-pec/visite.jsonl`. Ripresa: `nice .venv/bin/python tools/accesso_civico/pec_enti.py DATA` (RIPASSA=1 per rifare le visite; 18 errori di rete e 12 blocchi da ripassare).
- Campagne 0.3 (`campagne_accesso_civico_ict.py`): 12.754 richieste a 8.037 enti, fine 9/9/2027 (minimo) / 28/7/2028 (prudente) contro 27/9/2028 / 27/10/2028 della 0.2; 100 enti ancora senza PEC (132 richieste). R94 (INI-PEC senza open data). Ambito soggettivo 0.1 (altro agente) applicato solo per l'esito «includere» (+34 enti, soprattutto consorzi di bonifica); gli altri esiti restano scarti annotati.
- **Per Fabio:** PEC [R] da controllare; ANPAL soppressa e Consorzio industriale di Rieti fuso (da ricondurre al successore); Herambiente, Iren Energia, Ireti controllate da quotate; 100 enti senza PEC (visura a mano?).

## 2/12/2026 (sera) — #86 campagne ICT 0.2 dopo le decisioni di Fabio (agente)
- **Decisioni di Fabio** in DECISIONI.md: ordine dopo; fino a 10 CIG per richiesta (limite ACO di 5 documenti per tipo); escluse con motivo le stazioni appaltanti fuori dall'art. 2-bis (R93), dentro tutte le società in controllo pubblico; tutti i CIG da 5.000 €; PNRR mai cercati prima in rete, residuo = campagna E; richiedente Associazione Hermes (legale rappresentante); indirizzo pubblico dell'istanza da decidere.
- `campagne_accesso_civico_ict.py` 0.2: perimetro da IndicePA + indicepa-expand 0.5.1 (copia in `dati/ingressi/indicepa-expand/2026-12r1/`, da `~mxmap.it/visibilita-pa/data/runs/`) + censimento MEF 2023 (quota a catena) + `dati/inhouse`; articolazioni ricondotte al padre; `enti-fuori-indicepa-o-societa.csv`; campagna E `cmp-ict-e-pnrr-residuo.yaml` (provvisoria finché non esiste `lavoro/pnrr12/residuo-l5l6.csv`).
- Numeri: **12.700 richieste a 8.000 enti** (A 18/16, C 502/497, B 983/648, D 7.056/4.788, E 4.141/4.124 provvisoria); fine 27/9/2028 (minimo) / 27/10/2028 (prudente). Collo di bottiglia: 3 invii/giorno per dominio PEC su pec.it (1.187) e legalmail.it (1.059); contato per casella: 9/9/2027 [S] (proposta per Fabio/ACO). Esclusioni art. 2-bis 2.020 CIG / 259 enti; 201 enti con PEC da trovare.
- **Job in corso:** `tools/acquisizione/pnrr12.sh` (come mxmap.it, avviato 2/12 13:1x, L3 → L4-js, stima 1,5-2 giorni; senza cron: se si ferma rilanciare `setsid nohup bash tools/acquisizione/pnrr12.sh >> lavoro/pnrr12/pnrr12.log 2>&1 &`). Misura: `tools/verifiche/pnrr12_avanzamento.py`. A fine L3-L4 rieseguire `campagne_accesso_civico_ict.py` e `pagina_campagne_ict.py` (E diventa definitiva).

## 2/12/2026 (pomeriggio) — #86 campagne di accesso civico sulla spesa ICT (agente)
- **Decisione di Fabio:** campagne solo sulla spesa ICT; niente AT/PVL/FOIA (DECISIONI.md). La proposta AT resta solo collaudo dello strumento (`accesso-civico-campagne.md` 0.3).
- Programma `config/accesso-civico/campagne-ict.yaml` + campagne `config/accesso-civico/campagne/cmp-ict-{a,b,c,d}-*.yaml` (sotto-campagne, blocco di categoria del modello di richiesta). Numeri: `tools/verifiche/campagne_accesso_civico_ict.py` (primo giro ~15 min per estrarre i derivati BDNCP in `lavoro/campagne-ict/bdncp.csv.gz`, poi ~10 s) -> `esiti/2026-12-02/accesso-civico/campagne/`; pagina generata da `tools/pagina_campagne_ict.py` (`/progetto/campagne-accesso-civico-ict/`).
- Risultato: 8.321 richieste a 4.334 enti (A 17/15, C 444/439, B 869/590, D 6.991/4.248 di cui 4.219 sotto 140 k€ fuori calendario); 4.102 in calendario, fine 23/6/2027 (giri a 7 gg) o 4/9/2028 (37 gg) da un inizio ipotetico l'11/1/2027.
- `campagna_aco.py` 0.3 `--campagna/--sotto/--giro`: prova a secco ok sull'istanza di prova (`/home/ubuntu/accessociviconline-prove`, porta 18997, spenta), 4 campagne, 7 PDF fac-simile. Nessun invio.
- **Per Fabio** (#86, decisione-fabio): ordine; giri 7/37 gg; società e gestori (art. 2-bis); D4 a campione; 8.281 CIG PNRR incerti senza L0-L6; modello ACO v2 per «documenti non richiesti» e «ripiego»; casella e richiedente. Invio comunque dopo #78.

## 2/12/2026 — #86 campagne su Accesso Civico Online (agente)
- `tools/accesso_civico/campagna_aco.py` (0.1): da `persistenti.json` (o CSV con cf/codice_ipa) costruisce la campagna e la crea su un'istanza di Accesso Civico Online via API (`ACO_URL`, `ACO_TOKEN`, `ACO_CASELLA`), **fermandosi alla prova a secco** + PDF di prova. Pagina `/progetto/accesso-civico-campagne/`. Il vecchio `campagna.py` (#58, entità campagna interna) resta com'è (per questo il nome nuovo). 0.2 dopo le revisioni: date validate, avviso senza `persistenti.csv`, scarti per motivo, test `tests/test_accesso_civico_campagna_aco.py`; i PDF di prova ora sono fac-simile senza firma né documento (ACO spec 0.10). Mappa dell'imbuto 0.12 (M1).
- Prova su istanza locale (`/home/ubuntu/accessociviconline-prove`, dati fittizi): 20 enti, 20/20 PDF corretti, nessun invio. 5 cf su 25 di `persistenti.json` assenti dall'IndicePA del mirror: da capire.
- **Per Fabio:** testo (accesso civico semplice, art. 37) e perimetro della prima campagna; approvazione e invio solo suoi.

## 20/11/2026 — #52 cloud in proprio, #82 società ICT pubbliche, #81 riproducibilità di tutte le fonti (agente)
- **#82:** dataset `dati/inhouse/societa-ict-pa.csv` dal censimento MEF 2023 (mirror 2012-2023, `tools/acquisizione/mef_partecipazioni.sh`): 214 società ICT, classi in-house / controllata / controllo-pubblico-congiunto (quota pubblica ≥ 50 % a catena, decisione di Fabio) / partecipata; soci verificati a mano in `config/inhouse_soci.yaml`, siti in `config/inhouse_siti.yaml`; open source e riuso (Developers Italia + home page). Nei CIG si riconoscono per codice fiscale o partita IVA (`tools/verifiche/inhouse_cf.py` → `lavoro/inhouse/cig-cf.csv.gz`); `datacenter_proprio.py` 0.5 e `inhouse_vista.py` 0.2. Pagina `/rendiconti/societa-ict-pubbliche/`.
- **Aperto per Fabio:** PSN (30 % pubblico certo, 55 % con Leonardo): parere giuridico in corso (`lavoro/inhouse/parere-psn.md`).
- **#81:** inventario `config/fonti-verifiche.yaml` (92 strumenti), registro degli ingressi a 22 voci (git, archivio, archivio-tar, impronta), `tools/fonti.py verifica|pagina` (pagina `/progetto/fonti-e-dataset/`), prova `tools/verifiche/clone_pulito_fonti.sh` superata. Dopo nuovi esiti L4: `tools/ingressi_lavoro.py congela lavoro/imbuto/stati-finali.csv.gz`.

## 19/11/2026 sera — #74 chiuso, M12 mitigata, #73 quasi finito (agente)
- **#74 chiuso:** B1 0.2 (`imbuto_bdncp.py`, esiti `esiti/2026-11-19/imbuto/bdncp/v0.2/`): 1.274 CIG / 130,6 M€ esclusi; campione a cieco 34/40 (Wilson 71-93 %); regola 0.3 in #80. SAL misto (5,06-19,17 mld, stima 10,71 [S]) e quadro economico (35,4 vs 38,2 mld, 373 CIG impossibili): `bdncp_sal_qe.py`, R87, rendiconto bdncp 0.3.
- **M12 mitigata** (mappa 0.7): ict.csv ordinato per CIG in `imbuto.py` (produzione non rigenerata), euro al centesimo in `imbuto_strati.py`, ingressi fuori dal mirror in `config/ingressi-lavoro.yaml` + `tools/ingressi_lavoro.py` (git `dati/ingressi/`, cig_link.csv come blob). Resta il test completo alla prossima versione.
- **#73:** ripasso L4 e Difesa finiti (Difesa tutta in timeout); riepilogo ed elenco unico del 19/11 (28.900 voci, verifica ok). **Stasera 21:05** `lavoro/residuo-s6/notte-20261119.sh` fa L4-js sui 133 enti rinviati per robots.txt, poi riepilogo/elenco del 20/11 (`FINITO-notte-20261120.txt`): poi aggiornare `acquisizione-documenti.md`, committare `esiti/2026-11-20/` e chiudere #73.

## PUNTO DI RIPRESA 19/11/2026 sera («completa tutti i ticket aperti», Fabio)

Sei filoni in parallelo (sottoagenti), tutti finiti; tabella della board con le domande per Fabio in `lavoro/triage/BOARD.md` (29 ticket aperti).
- **#71 tabella unica degli spostamenti** (`tools/verifiche/imbuto_spostamenti.py`, esiti `esiti/2026-11-19/imbuto/spostamenti/`): unisce L2, L3, L4, B1 (v0.2), B2, licenze, via 6 controvalidata e verifiche a mano (`esiti/*/imbuto/*/spostamenti-*.csv`). Dal 2024 netti massimali: cloud certo **1,29 mld** (5.035 CIG; extra-UE 74,8 %, UE 18,6 %, IT 6,4 %), in-house certo 0,08, marchio da attribuire 1,80, residuo S6 10,67. **Rieseguirla a ogni avanzamento di L4** (pochi secondi), poi aggiornare a mano le cifre del § 2.10 del rendiconto imbuto e rigenerare la mappa.
- Chiusi oggi: #11 #12 #13 #27 #28 #29 (mirror), #40 #41 #43 #45 #72 (prodotto), #53 (cruscotto dei contratti su https://annotazioni.51-158-36-151.sslip.io/contratti, indice `tools/cruscotto/indice_contratti.py`, ricostruzione a mano ~70 s), #74 (B1 0.2), #76 (SmartCIG), #77 (precisione S1 98,7 %), #23 #48 #59 #60 #61 #63 #64 #66. Nuovi: #79 (diagnostica regole per CIG), #80 (B1 0.3: «stanza server», «canone siti»).
- In corso da soli: L4 sotto tetto giornaliero (guardiano */30); coda BDAP PDF/XLS fino al 20/11 mattina (`lavoro/mirror-completamento/STATO.md`, poi rilanciare una volta e `tools/verifiche/mirror_fonti.py`); giro notturno #73 alle 21:05 (`lavoro/residuo-s6/notte-20261119.sh`, poi chiudere #73).
- M12 mitigata: rifare `tools/verifiche/ripetibilita.sh` alla prossima versione dell'imbuto.
- Decisioni per Fabio (nuove): BDAP CSV vietati dal robots.txt (#25); 51 acquisti delle in-house per i propri DC (50,5 M€) come in-house; P2 CPV 64221 e telefonia/centralini (#77); marchio «Nuvola»; cron notturno dell'indice, dominio stabile e oscuramento persone fisiche (#53); più quelle in BOARD.md (#17 #20 #44 #54 #55 #56 #62 e comunicazioni #19 #21 #34-#37 #49 #69).

## PUNTO DI RIPRESA 18/11/2026

**Server:** sd-172212 (migrazione del 17/11). Il progetto resta in `/home/mxmap.it/analisi-spesa-ict`, utente `mxmap.it`; Claude gira come `ubuntu` con ACL e fa git/processi lunghi con `sudo -u mxmap.it -H bash -lc '...'`. **Cron tutti sospesi** (`#MIGRAZIONE-SOSPESO#` in `crontab -u mxmap.it`): guardiano, sonda 06:10, metriche 06:40, `sync_server.sh`, guardiani via 6: si riattivano solo con l'ok di Fabio. Il `gh` di ubuntu ha lo scope `project` dal 18/11: `tools/stato_ticket.sh` funziona. 365 GB liberi, 24 GB RAM disponibili.

**Fatto il 18/11:**
- **#71 imbuto 0.3.4 applicato** (d2dcb2d8): `lavoro/imbuto/ict.csv` = variante A della prova del 9/11 (lente v4.5); 0.3.1 conservata in `lavoro/imbuto/versioni/0.3.1-20261103/` con SHA256SUMS. 0 CIG ripetuti; S3-S6 dal 2024 netti tetti **56,06 mld**; `IMBUTO_VERSIONE=0.3.4` per `imbuto_strati.py`, `imbuto_tetti.py`, `imbuto_revisione.py` (esiti in `esiti/2026-11-18/imbuto/`), `IMBUTO_ESITI` per `imbuto_cig_ripetuti.py`. P1 non applicata.
- **#55 via 6 finita il 13/11** (G1 196, G3 999/1.000). Revisione C1-C4 su 265 proposte (r038-r046 letti il 18/11): entrano 22 CIG / 403,6 M€ verso S5, 9 CIG / 27,2 M€ cloud certo (extra-UE 1,6 M€); coda per Fabio 50 casi.
- **Rendiconto imbuto 0.17** (§ 1, § 2, § 2.1, § 2.7, § 4.3.1, § 4.3.2, limiti). Restano sulla 0.3.1: § 2.2-2.5, § 4.5, § 4.11.
- Committati gli strumenti rimasti fuori da git dopo il 10/11: `bdncp_inventario.py`, `l190_campione.py` (#74, esiti 2026-11-10 già in git).
- Uccisi 10 vecchi cicli `while pgrep -f ...` di inizio novembre che si tenevano vivi a vicenda (nessun lavoro perso).
- **#73 ripasso L4 rilanciato** (si era fermato il 9/11 22:05 a 4.174 enti su ~4.790): stesso comando della tabella sotto, log `lavoro/residuo-s6/l4-ripasso.log`.

**Pomeriggio 18/11 («riattiva tutto e sistema tutto», Fabio):**
- **Cron riattivati tutti** (copie in `lavoro/crontab-prima-20261118.txt` e `-dopo-`), dopo una prova a mano di ognuno (sync con push, guardiano, venv, ollama, ooni).
- Rendiconto imbuto 0.17 completato sulla 0.3.4: tetti (12 CIG da S1 a S6: 8 tetti SPC e 4 incerti ASI), licenze (`imbuto_licenze.py` con `IMBUTO_VERSIONE`, cloud 159,9 M€), copertura del residuo S6 (fuori da ingresso e via 6 solo 3 G1 e 56 G3).
- **P1 su tutto S6** (`tools/verifiche/imbuto_p1_misura.py`): 267 CIG / 0,494 mld, 8 ICT veri su 40 nel campione; **P1r** (CPV 33/38/73) 189 / 0,474, 2 su 26. Proposta P1r in #71 (etichetta decisione-fabio).
- **Via 6: 32 G1 nuovi in coda** (g1-099..g1-114, `imbuto_lotti.py --aggiungi-g1`): li prende il guardiano via 6 (cron */30). A fine giro: `verifica_imbuto.py`, `prepara_nuove.py`, `giro_revisione_guardiano.sh`, poi § 4.3.1-4.3.2.
- **#73:** il ripasso L4 di mezzogiorno ha finito subito rinviando gli enti con robots.txt restrittivo (orario 21-7): rilancio programmato stasera alle 21:05 (processo `sleep` di mxmap.it). L4-js rilanciato (fase 2 Difesa nelle ore 1-5).
- **#74:** rendiconto `report/metodo/bdncp-e-l190-inventario.md` 0.2 (f252123e). Le due verifiche contavano i padri AQ S0 come ICT (661.633 invece di 443.331 CIG): corrette e rieseguite sull'imbuto 0.3.4 (`esiti/2026-11-18/bdncp`, `l190`). Aperti: somme SAL forse progressive, somme del quadro economico non calcolate.
- `sync_server.sh` ora fa `pull --rebase --autostash`: prima falliva se un job scriveva durante il sync.
- Via 6 G1 nuovi: partiti dal guardiano alle 16:30; g1-107 da ripetere (permesso di scrittura negato, il guardiano lo riprova). Catena in attesa: a fine giro `verifica_imbuto.py`, `prepara_nuove.py`, `giro_revisione_guardiano.sh` (log `lavoro/imbuto-revisione/log/catena-g1-nuovi.log`); poi aggiornare il rendiconto § 4.3.1-4.3.2.

**Sera 18/11 — decisione di Fabio: niente P1, imbuto largo con raffinamento a livelli** (DECISIONI.md, rendiconto imbuto 0.18 § 2.8):
- `tools/llm/raffinamento.py`: L2 regole (stampanti, consumabili, cablaggio: 6.980 CIG / 470 M€ fuori dal cloud), L3 Opus sul testo (G3 843 CIG, poi G4), L4 via 6 con Opus (`GIRO_DIR=report/metodo/llm/raffinamento-l4`). Catena automatica `tools/llm/raffinamento_catena.sh` (log `lavoro/raffinamento/log/catena.log`). A fine catena: aggiornare § 2.8 con gli esiti `esiti/<data>/imbuto/raffinamento-l3.*` e gli esiti L4.
- Revisione C1-C4 su 273 proposte; 57 discordi, di cui 52 non cloud per entrambe le letture; 5 all'arbitro L4.

**Prossimi passi (senza decisioni di Fabio):** rifare sulla 0.3.4 § 2.2-2.5 (tetti per CIG), § 4.5 (licenze), § 4.11 (residuo S6 con documenti); mettere in coda via 6 i 29 G1 nuovi della 0.3.4; misura P1 su tutto S6 (job pesante, uno alla volta); #74 BDNCP/L.190 (esiti del 10/11 da scrivere in pagina); #73 a fine ripasso `residuo_s6_riepilogo.py` + `elenco_mancanti.py`; L4-js fase 2 Difesa (ore 1-5).

**Decisioni attese da Fabio (nuove):** P1 o P1r (#71); coda dei 50 discordi via 6 (#66); pubblicazione del rendiconto imbuto 0.17. Le altre restano quelle elencate sotto (9/11).

**Come è fatto questo file:** 1) *Punto di ripresa* (questa sezione, breve); 2) sezioni per ticket, dalla più recente; 3) *Riferimenti* (dove sta cosa, vincoli); 4) *Storico* (sezioni superate fino al 4/11, conservate senza tagli). Le righe superate restano nello storico, non si cancellano.

## #12 SIOPE + #67 BDAP: DENOMINATORE PAGATO PER ENTE — 10/11/2026

- **Fatto** [V]: `tools/verifiche/siope_ict_enti.py` 0.1.1 (≈10 min, streaming, nice/ionice), esiti `esiti/2026-11-10/siope/` (`ict-enti.json`, `ict-enti.csv` per CF, `ict-enti-scarti.csv`). Pagina nuova `sito/content/progetto/siope.md`, `bdap.md` 0.4, sezione per il rendiconto imbuto `report/imbuto/sezione-siope-copertura.md` (§ 4.13, da inserire), **R83**.
- **Mirror:** SIOPE diretto completo (USCITE 2017-2026 + anagrafiche, 702 MB). BDAP: archiviati 10/11 i CE SSN annuali 2022 e 2024 e IV trim. 2025 (prima solo 2023).
- **Numeri:** pagato ICT enti non statali 2,99/3,30/3,97/4,62 mld (2022-25, senza telefonia 0,3-0,4); + Stato BDAP → **5,1 mld nel 2024**. CIG ICT S3-S6 pubblicati 2024 14,02 mld (6,71 enti SIOPE, 1,69 Stato, 5,62 fuori SIOPE). Stessi enti: CIG/pagato 1,68, quota annua/pagato 2,2. Enti con pagato ICT e zero CIG 2024: 740/10.180, 16,8 M€ (0,4 %). Lombardia GSA ≈300 M€/anno pagati vs quota CIG 0,03 (in-house, da verificare). Sanità: 3212 674 M€ vs CE BA1620 720 M€ (2024).
- **Giro 2 (10/11):** § 4.13 inserito nel rendiconto imbuto 0.16 + sintesi («valore dei contratti ~3,5× il pagato; 5,1 mld pagati 2024»). In-house (`siope_inhouse_4enti.py`, `inhouse-4enti.json`): Venezia/Venis, ARPAL/PuntoZero, ARPEA/CSI con CIG in-house solo dal 2024-25 [V]; Regione Lombardia → ARIA nessun CIG 2020-26 [V]. R83 aggiornata.
- **Giro 3 (10/11), Lombardia/GSA:** `siope_lombardia_gsa.py` → `esiti/2026-11-10/siope/lombardia-gsa.*`. Il CF somma GSA (164-257 M€ ICT) e Regione ordinaria (99-138) [V]; nessun CIG verso ARIA [V]; ARIA ~189 M€/anno di ICT dalla Regione su incarichi in-house (DGR XI/7409/2022, bilancio 2023 archiviato) [R]; CIG ICT SA=ARIA 2,4 mld 2022-25 [V]. Nell'imbuto: CIG ARIA collegati alla Regione nello strato R, pagato non sommato. Rendiconto imbuto 0.16.1, siope.md 0.3, R83. Accesso civico: 3 voci manuali (config/accesso-civico/voci-manuali.csv, fonte C), entrano al prossimo `elenco_mancanti.py`. Difetto `archivia.py`: NotADirectoryError quando un URL è prefisso di un altro (pagine AT Regione Lombardia non archiviate).
- **Giro 3bis (10/11), due correzioni:** (1) `archivia.py`: collisioni di prefisso risolte senza spostare nulla, componente occupato da file → `<nome>__d/`, foglia occupata da cartella → `<nome>/__index__`; il manifest registra `mirror` (percorso effettivo) anche per gli URL scaricati; 3 test nuovi in `tests/test_archivia.py`. Archiviate le 2 pagine AT Lombardia (art. 41 c.1-bis, sha256 21d9c74e…; dati-pagamenti 6b745876…), lombardia-gsa.md [R]→[V]. (2) `siope_inhouse_4enti.py` 0.2: in-house per CF/P.IVA (ARIA 05017630152, Venis 02396850279, PuntoZero 02915750547, CSI 01995120019), non per nome. Venezia e ARPEA invariati (ARPEA +1,1 M€ di CIG da altri enti nel 2025, CF CSI scritto senza zeri); ARPAL: colonne ente e SA invariate, tolte le omonime «puntozero» dai CIG di altri enti; Lombardia: tolte IM.I.S.C.A./onlus dai CIG di altri enti, ma `c_cig_sa_inhouse` (22 mld 2022) NON cambia: la causa era il perimetro (strati S1-S2), non la regex; vale S3-S6 di lombardia-gsa.md.
- **Prossimi passi:** strato di riscontro R per ente nell'imbuto; quota annua dei CIG ARIA per la Regione (strato R); bilancio ARIA 2024; verificare in-house e Venezia (Venis) sui bilanci; codici sanitari 6103/6104 per l'hardware.

## PUNTO DI RIPRESA (9/11/2026, sera)

### Cosa gira sul server e come rilanciarlo

Tutto in `mxmap.it@51.158.36.151:~/analisi-spesa-ict`, ripartibile e idempotente. **Nota:** alle 9/11 sera il server non rispondeva in ssh (timeout sul banner): al ritorno controllare prima i job qui sotto con `pgrep -af '[t]ools/'` e `df -h ~`.

| Job | Ticket | Stato al 9/11 | Rilancio |
|---|---|---|---|
| Coda dei mirror | #11 #25 #26 #29 | ripresa il 9/11 (398 GB liberi), log `lavoro/coda-mirror-ripresa-20261109.log` | `bash tools/acquisizione/coda_mirror.sh config/coda-mirror-2026-11.txt` e `tools/archivia.py --lista lavoro/consip/riprova.txt` (BDAP `start=1000` in orari di poco carico) |
| Ripasso L4 residuo S6: 436 enti in errore di rete + 345 rinviati per robots.txt (notte) | #73 | avviato 9/11 sera (#68 chiuso: L4 finito 4.007/4.352 enti) | `(HOST_PARALLELI=4 ORE_AT=21-7 SPESAICT_BASE=$PWD setsid nohup nice -n 15 .venv/bin/python tools/acquisizione/at_cig.py lavoro/residuo-s6/ingresso.csv lavoro/residuo-s6/l4 >> lavoro/residuo-s6/l4-ripasso.log 2>&1 &)`; a fine giro `tools/verifiche/residuo_s6_riepilogo.py <data>` e `tools/accesso_civico/elenco_mancanti.py <data>` |
| L4-js: 176 enti con pagina AT quasi vuota resi con browser headless (max 2), poi 41 enti Difesa in ore 1-5 a 30 s/host | #73 | **fase 1 FINITA 9/11 21:42**: 152 enti, 187 CIG trovati (230,3 M€), 19 con documento, 1 con documento che cita il CIG (70 k€); 125/152 «JS» erano URL AT errati (R82, `esiti/2026-11-09/acquisizione/l4js-url-at.csv`); fase 2 Difesa in attesa delle ore 1-5 (non toccare); progresso in lavoro/residuo-s6/l4-js/STATO.md | ripresa: `(HOST_PARALLELI=4 SPESAICT_BASE=$PWD setsid nohup nice -n 15 .venv/bin/python tools/acquisizione/at_cig_js.py >> lavoro/residuo-s6/l4-js/giro.log 2>&1 &)` (enti fatti saltati); a fine giro FINITO-2-difesa.txt |
| RPCT e destinatari accesso civico (`rpct_destinatari.py`) | #58 | FINITO 9/11 17:55 (6.626/6.626); residui da ripassare: 525 errori, 490 rinviati robots (stesso comando, togliendo le righe) | `lavoro/accesso-civico-rpct/STATO.md` |
| Via 6 su G1+G3 (`tools/llm/giro_imbuto.sh`, Sonnet) | #55 #66 | G1 196/196, G3 514/1.000; «ad oltranza» (decisione 7/11) | cron `tools/llm/giro_imbuto_guardiano.sh` ogni 30 min; stop con `IMBUTO_STOP=1` |
| Cron fissi | — | guardiano 15 min, sonda 06:10, metriche 06:40, `sync_server.sh` orario | — |

Residuo S6 L3/MePA (`residuo_s6.sh`): finiti il 7/11. Rilancio completo (L3+MePA+L4+ripasso AT notturno) nella sezione #57 sotto.

### Prossimi passi (in ordine)

1. **12/11, consegna #66:** rendiconto «Imbuto: dove siamo» (oggi 0.12 bozza) con: chiusura L4 (#68), cifre finali G3 via 6, revisione delle proposte via 6, **rigenerazione imbuto 0.3.4 con DEDUP_CPV** (#71: solo a via 6 finita; prova a secco FATTA 9/11: 56,06 mld, sezione pronta in esiti/2026-11-09/imbuto-prova/), top-5.
2. **#40/#72:** regole v4.5 fatte (cieco 6 ora di sviluppo: big tech 110/20/6 -> 113/4/3, 99,8 % in euro; ciechi 1-5 e top-20 invariati; 162/162 casi). **Mappa rivenditori v4.5 FATTA 9/11 sera** (obiettivo-6 v0.11 § 2.1: 61,2 %/79,3 %, 57,5 % col capogruppo, 2.205 enti). Precisione in euro pesata ~99 % già con v4.4: **il settimo cieco si fa una sola volta, prima della pubblicazione del rendiconto finale**, non a ogni ritocco.
3. **#70:** infrastruttura sottostante — PPdF PSN di Veneto/Lombardia/Puglia/Toscana, Comuni Maggioli public/private.
4. **#41:** atti per i 60 CIG del top-20, capogruppo Eurolink/Arslogica e delle 6 righe [R].
5. **#67:** codice IPA dell'Università (`m_ur`); corrispettivi Sogei per committente (R65/R71).
6. **#58/#69:** adattatore PEC — firma S/MIME delle ricevute, prova su casella reale dopo la decisione 1.
7. **#62:** ricerca fuori piattaforma per i criticità 3; copie START/Sintel in `archivio/`.
8. Allineamento del server a origin (mai `stash -u`/`clean`).

### Decisioni attese da Fabio

1. **#58 accesso civico (L7):** richiedente, casella PEC e suoi limiti, tetto per richiesta, cadenza delle ondate, approvazione dell'ondata 0 (30 enti, 501 voci, 4,15 mld) e dei 6 modelli, Froide o registro nostro (rapporto `accesso-civico-piattaforma.md` 0.3 § 4). Destinatario già deciso il 9/11: PEC istituzionale.
2. **#34 #35 #36 ANAC:** formulazione e invio del documento v1.1 e della presentazione (18/18 problemi pronti, P15 compresa); aggiornamento del sito a chiusura.
3. **#66:** pubblicazione del rendiconto imbuto (oggi non elencato) e chi fa la revisione umana delle proposte via 6 (tutte le «certo» di G1, 10 % di G3).
4. **#44 CPV 3224:** sottoclasse «videosorveglianza» in S5 (scheda `report/cpv/decisione-3224-videosorveglianza.md`, proposta A).
5. **#67 BDAP:** entra come denominatore/controvalidazione (riga annuale «pagato ICT per ministero»), non come strato dell'imbuto.
6. **#17 mirror pubblico:** hosting (proposta: bucket S3 UE + nginx su mxmap.it, Zenodo per gli snapshot).
7. **#62 convenzioni:** dove ospitare le copie (~4,3 GB); invio delle 19 istanze; giro assistito per i login (acquistinretepa, SAP PAT, HERA).
8. **#43/#70:** estendere il pilota infrastruttura ai primi 30 fornitori S2.
9. **#55:** chiave per un modello cloud gratuito (riproducibilità).
10. **Cron:** riga di ripresa `residuo_s6.sh` (Fabio il 7/11: niente cron) e cruscotto ANAC `55 6 * * *`.
11. **Annotazione cieca** del campione v3 (#48): chi la fa.
12. **ReGiS/Italia Domani (R57) e catalogo ACN (R55):** 403, come procedere.
13. **#64:** approvazione della specifica «Visibilità PA» 0.2 (§ 10).
14. **#54:** richieste ad ANAC per la capacità analitica (nessun invio fatto).

### Ticket nuovi del 9/11 (consolidamento)
#69 adattatore PEC (sotto #58), #70 infrastruttura sottostante SaaS/PSN (da #43/#45), #71 rigenerazione imbuto 0.3.4 (R53), #72 quinto cieco (da #40). Chiusi il 9/11: #30, #46, #50, #57.


# SEZIONI PER TICKET (dalla più recente)

- **Ricerca mirata atti C1 (9/11 sera, #55 #66):** 100 CIG via 6 fermi a C1 (41 concordi, 59 non confermati >= 1 M€; 1.263 M€). Ingresso `tools/acquisizione/c1_mirata_ingresso.py`, giro `tools/acquisizione/c1_mirata.sh` (piattaforme_cig L3 su 17 link PVL; TED L2: pagine anti-bot, API v3 `c1_ted_documenti.py` -> BT-15 solo 2/12; at_cig L4 su 83 CIG/55 enti: CIG nella pagina 9, documenti 4 ma solo «contesto»). **Trovato 1 atto che cita il CIG** (B8863BC1C8, non confermato: non entra). **€ entrati in più: 0** (entra C1-C4 resta 21 CIG / 422,0 M€). Residuo 99 CIG / 1.262,9 M€ -> `esiti/2026-11-09/imbuto/c1-senza-atto.csv` (priorità alta accesso civico, da passare all elenco unico). Lavoro in `lavoro/c1-mirata/`. **Seguito (9/11 notte):** verificati a mano i 4 CIG con documenti L4 «contesto» (programmazione Regione Lazio DGR 162/712 2026, piano comunicazione ASL TO4, CSS BIM Porlezza): nessuno cita il CIG né identifica la procedura, nessun atto registrato, riconoscimento CIG di at_cig corretto. c1-senza-atto.csv unito all elenco unico come fonte C (criticità 3, `elenco_mancanti.py`, `verifica_elenco.py` V2c ok): elenco 28.903 voci. Rendiconto imbuto 0.15 § 4.3.3 riempito.

## PAGINA «RACCOMANDAZIONI» — 9/11/2026

- Generatore `tools/raccomandazioni_pagina.py` (legge `report/metodo/richieste-e-raccomandazioni.yaml`, non lo modifica): pagina `sito/content/progetto/raccomandazioni.md` (/progetto/raccomandazioni/) raggruppata per destinatario e per tema, con schede, conteggi, link a prove e ticket, CSV/JSON in `sito/static/dati/raccomandazioni.{csv,json}`. Dopo ogni nuova voce: `.venv/bin/python tools/raccomandazioni_pagina.py` e build Hugo.
- Verifica ripetibile: `.venv/bin/python tools/raccomandazioni_pagina.py --verifica` (exit 1 se id duplicati, campi obbligatori assenti, stato non riconosciuto, voce verificata/da verificare senza evidenza né prova); test `tests/test_raccomandazioni.py`.
- Registro al 9/11: 81 voci (R01-R82, **R52 non usato**: buco, non si rinumera), 0 errori bloccanti; 43 verificate, 5 da verificare, 33 proposte; nessuna inviata. Da completare: nessuna voce ha sha256 (serve prima di comunicarla, AGENTS §3); R04 senza prova né perche_serve; R03 prova senza file; R17 cita un intervallo di file (`g2-001..009.jsonl`). Il registro non ha un campo `data`: la pagina usa l'ultima data citata nella voce o la data git di annotazione.
- CSS: `overflow-wrap:anywhere` esteso a h2-h4 (il titolo di R55 sforava a 375 px). Controllo a 375 px: nessun overflow su raccomandazioni, roadmap, obiettivo-6, home.

## #66 IMBUTO: DOVE SIAMO — punto di ripresa 6/11/2026 (consegna del 12/11)
- **0.12 (9/11):** § 2.6 R53: S3-S6 dal 2024 da 55,3 a circa 55,7 mld (stima fino alla rigenerazione 0.3.4, imbuto_cig_ripetuti.py); limiti aggiornati.
- **0.11 (9/11):** § 4.12 BDAP fase 2 inserito da report/imbuto/sezione-4.12-bdap-fase2.md (CF: Giustizia 0,96 artefatto del nome, MEF 0,25 = buco ~0,3 mld/anno; R69-R71; SIOPE 5 regioni). § 4.11 #57 riempito, L4 parziale (#68). Per il 12/11 restano: chiusura L4, cifre finali G3 via 6, ricalcolo sintesi/top-5, revisione proposte via 6, decisione di Fabio sulla pubblicazione.
- **0.10 (9/11):** § 4.3.1 via 6 al 9/11 (G1 196/196, G3 514/1.000, PARZIALE, proposte da revisionare; esito congelato `esiti/2026-11-09/imbuto/via6-g1g3.json`); § 4.9 #50 (0,82 % / 734 M€ CIG ICT derivati non collegabili; conteggi di lavoro/aq_pmod.py portati in `tools/verifiche/cig_aq_tipo.py`, campi modalita_padre_per_anno e forma_padre_inesistente_per_anno); § 4.10 BDAP 0.1 (1.141 M€ 2024, controvalidazione 979 M€, rapporti CIG/pagato = stima); **§ 4.11 #57 riempito (L4 parziale 1.901/4.352 enti); segnaposto § 4.12 (BDAP fase 2)** da riempire. Per il 12/11 mancano: chiusura L4 (#68), aggiornamento finale via 6 G3, top-5 e sintesi ricalcolate, revisione delle proposte via 6, decisione di Fabio sulla pubblicazione.
- **0.9:** § 4.8, vincitori TED (`ted-vincitori.csv`, altro agente) come seconda fonte degli aggiudicatari: 72 CIG nell'imbuto, precisione P.IVA 89 % (riferita da #27); strati invariati (integratori, non produttori).
- **0.8:**
  - `tools/acquisizione/piattaforme_cig.py`: adattatori portaleappalti/esop/generico; CINECA Oracle B90DB64041 scaricato da anonimo (ULA, nessun cloud); Banca d'Italia non in elenco pubblico; Terna = login (rimando JS non riconosciuto: da correggere); Calabria, CSI, Hera non trovati.
  - Oracle: 5 atti (CINECA, ISTAT, MAECI, Giustizia DIT, Lepida), 0 con cloud (Wilson 0-43 %). EA: 3 ricerche in più, 0 atti.
  - **Rigenerazione imbuto 0.3.2 da fare a mano** a fine via 6 (`pgrep -f giro_imbuto.sh` vuoto e guardiano senza pacchetti mancanti): `nice .venv/bin/python tools/analisi/imbuto.py 2020`, poi copiare `lavoro/imbuto/riepilogo.json` in `esiti/…/riepilogo-0.3.2.json`. La regola cron automatica non è stata autorizzata.
- **0.7:**
  - `ea_censimento.py`: 8 atti EA con prodotti (MAECI fra i primi 50, 9,4 M€), quota cloud pesata 92 %, 8/8 a prevalenza cloud (Wilson 68-100 %); forbice sul residuo MS 819 M€: 0,55-0,81 mld cloud; `ea-quota-cloud-elaborazione.md` § 4 aggiornato.
  - Oracle: i primi 20 incerti (261 M€) sono supporto e rinnovi, on premises probabile (nessun atto letto).
  - `imbuto.py` 0.3.2: dedup per fonte (CIG ripetuti nello stesso file annuale); NON rigenerato finché gira la via 6 (`tools/llm/giro_imbuto.sh`).
  - Da fare: ricerca del CIG dentro le piattaforme di e-procurement da anonimo (per i primi 30 link PVL), 49 EA C1 senza atto.
- **0.6:**
  - `imbuto_doppioni.py`: 11.043 righe duplicate nei file annuali 2024/2025 (conti che tornano: 5.713.798 righe − 11.043 = 5.702.755 CIG); correzione sui totali, `ict.csv` non toccato (via 6 in corso). S3-S6 dal 2024 a 55,3 mld.
  - `imbuto_licenze.py`: 3.508 CIG di licenze/marchi, 2,76 mld netti; cloud 168 M€ (extra-UE 141), non cloud 892 M€, incerto 1,68 mld (MS 799, Oracle 401, ? 396, SAP 83).
  - Prossimo: censimento SKU dei primi 50 EA (atti), correzione dei doppioni in `imbuto.py` alla prossima rigenerazione, dopo la via 6 (patch 0.3.4 pronta, vedi R53 9/11).
- **0.5 (chiusura del giro tetti/PNRR):**
  - visita AT dei 79 CIG ICT incerti (`fuori_piattaforma_at.py`, ingresso `lavoro/imbuto/at79/`): 40 enti, 0 atti, fermata per resa zero; 4 blocchi aggiunti a `report/convenzioni/blocchi-accesso.csv` (SOGEI, CINECA 403; UniBa Radware; ASL Pescara → reCAPTCHA ANAC), da validare in R45/R46;
  - E4: dichiarato errato 14/15 (70-99 %), quadro economico plausibile 9/15 (36-80 %), 46/115 rapporti potenza di 10;
  - PNRR chiuso a 16 decreti, 537,6 M€.
  - **Chiuso per ora:** 79 CIG / 14,4 mld incerti, solo accesso agli atti (non autorizzato).
- **0.4, parte tetti/PNRR (6/11 notte):**
  - secondo campione T4 concessione: 9/15, totale 20/30 (67 %, 49-81); con la regola I6 (concessioni energia/TPL/impianti → incerto) 17/18 (94 %, 74-99);
  - `imbuto_qe_sal.py`: quadro economico e SAL ANAC per 442 e 41 dei 2.130 CIG; regola E4; gli 8 errori d'importo con QE valgono 70.150 €; SAL 0,40 mld (ICT 0,15);
  - atti degli incerti: 0 su 10 ricerche, ricerca fermata → R54;
  - PNRR: decreto fin 3.1 (iss.it), 16 decreti per 537,6 M€; `pnrr11_cup_cig.py`: 238/312 CUP con CIG; 431 M€ finanziati contro 2,20 mld di contratti PSN collegati;
  - S3-S6 58,3 mld, 14,4 incerti in 79 CIG.
- **0.3 (6/11 notte):**
  - `tools/verifiche/imbuto_revisione.py`: precisione sul campione stratificato (15 per gruppo, giudizi sugli atti in `esiti/2026-11-06/imbuto/campione-tetti-giudizi.csv`): T3 tondo 8/15 (53 %, 30-75), T3 non tondo 15/15 (80-100), T4 AQ 15/15 (80-100), T4 concessione 11/15 (73 %, 48-89); T4 su PVL 191/192.
  - Regole v2: T3 tondo solo se discendente; T5 e E2 dal PVL (`pvl-percig.csv`); revisione degli incerti ICT con 10 errori d'importo (14,1 mld) e 9 tetti. S3-S6 dal 2024 scende a **58,2 mld** (incerti 14,4 mld in 80 CIG).
  - `tools/verifiche/pnrr11_decreti.py`: 15 decreti PNRR 1.1 archiviati, 15/15 coerenti al loro interno, 524,2 M€ su 298 CUP e 274 enti (75 % dei ~700 M€ [R]). Nuova R51.
  - Prossimo: atti degli 80 incerti ICT; decreti PNRR mancanti; CUP → CIG.
- **0.2 (6/11 sera), top-5 punti 2 e 3 fatti:**
  - `tools/verifiche/imbuto_tetti.py`: i 2.160 «da verificare» sono 2.130 CIG distinti (30 righe duplicate nei file annuali). Esito: 781 tetti per 178,0 mld (vie T1 padre copiato 78, T2 oltre l'ordinato Consip 14, T3 importo ripetuto 187, T4 modalità AQ/concessione 502); 32 spesa effettiva (E1, aggiudicato); 1.317 incerti per 612,8 mld. S3-S6 dal 2024 da 113,3 a 76,5 mld (incerti ancora dentro 33,6). Esiti in `esiti/2026-11-06/imbuto/tetti*`.
  - `tools/verifiche/imbuto_psn.py`: impegni ANAC PSN 5,10 → 4,38 mld (tetto Taranto 723 M€), contro un portafoglio di 3,8 mld [R] e ricavi 2023-25 di 0,79 mld [R] (Libro PSN 2025 e bilancio 2024 archiviati, sha256 in `esiti/2026-11-06/psn/bilanci-psn.json`); PPdF pubblicati da 20 PA su 617. Nuove R49 (ordinato per CIG) e R50 (contratti di utenza PSN e PNRR 1.1 per ente).
  - Prossimi passi: controllo a campione di T3/T4; importo dell'ordinativo dagli atti per i ~114 CIG ICT incerti; spoglio dei decreti PNRR 1.1 (presidenza.governo.it, PDF).
- **Fatto:** rendiconto bozza `sito/content/rendiconti/imbuto-dove-siamo.md` v0.1 (non elencato, non in sitemap; pubblicazione da decidere con Fabio). Verifiche `tools/verifiche/imbuto_strati.py` (strati, assi, soglia, gruppi, link PVL per strato; `--rigenera` sul server) e `tools/verifiche/zenodo_test.py`; esiti in `esiti/2026-11-06/{imbuto,zenodo}/`. R48 (censimento AgID) nuova.
- **Numeri dal 2024 (imbuto-0.3.1):** 3.745.883 CIG; S1 escluso certo 3.216.533 (85,9 %); incluso certo cloud 4.537 CIG/1,21 mld + in-house 894/0,72 mld (asse B: extra-UE 45 %, IT 41 %, UE 14 %); incerto con marchio/lotto 3.515/6,51 mld; residuo S6 55.946/12,50 mld (G1 209/4,88; G2 884/4,08 di cui PSN 864/4,07; G3 12.615/2,94; G4 42.238/0,61). Link PVL: S3 0,1 %, G2 19,6 %, G3 73,1 %.
- **#59:** Zenodo fuori (+245 CIG S6, 0,44 %, stessa fonte ANAC); EuroTender non testato (installazione del pacchetto negata dal permesso), fuori per ora; clone in `lavoro/eurotender/repo`.
- **#60:** ricerca fatta (§7 del rendiconto), nessun contatto. **Prossimo:** top-5 del rendiconto §8 (primo: precisione di S1 su campione casuale).

## #66 #55 VIA 6 SU G1 + PRIMI 1.000 G3 (top-5 punto 4) — punto di ripresa 6/11/2026 (decisione di Fabio)
- **Gira sul server, da solo:** `tools/llm/giro_imbuto.sh` (Sonnet in abbonamento, istruzioni `tools/llm/istruzioni-p3.md`, due assi con stato; PAR 4; ordine g1 → ctl → g3), rilanciato ogni 30 min dal cron `tools/llm/giro_imbuto_guardiano.sh`, che a ogni passaggio rifà la verifica (`tools/llm/verifica_imbuto.py`) e i numeri (`esiti/imbuto-via6/via6-g1g3.json`, da `tools/verifiche/imbuto_via6.py`). Il tetto di 100 USD-eq al giorno ferma e riprende da sé (codice 75).
- **Selezione:** `report/metodo/llm/imbuto-g1g3/selezione.json`: G1 196 CIG unici (4,70 mld), G3 1.000 (1,55 mld), CTL 15 dal campione 611. ict.csv ha CIG ripetuti (G1 13, G3 52): R53.
- **Budget G3:** stima 360, guardia a 432 USD-eq (`tools/llm/imbuto_budget.py`, etichetta `imbuto-g3` in `stato/claude-consumi.jsonl`). Se scatta, scrive `stato/imbuto-g1g3-STOP.txt`, che ferma solo g3: chiedere a Fabio. Misurato: G3 0,32 per CIG (proiezione 320), G1 circa 0,70 per CIG.
- **Uscite:** proposte da revisionare in `dati/classificazioni/imbuto-g1g3.jsonl` (`spesaict.classificazione/1`) e `report/metodo/llm/imbuto-g1g3/verificati.jsonl`. Rendiconto imbuto 0.4 § 4.3 e § 9.1.
- **Riproducibilità (richiesta di Fabio):**
  - prompt portabile `report/metodo/llm/prompt-analisi-documentale-v1.md` (sha256 accanto), schema `schemi/analisi-documentale.schema.json`;
  - runner neutro `tools/llm/analisi_documentale.py` (stampa / openai / ollama / claude-cli / importa), confronto `tools/verifiche/concordanza_llm.py`;
  - `tools/llm/riproduzione.sh`, lanciato dal guardiano, congela il pacchetto da 50 CIG, fa girare Haiku e qwen3-vl:8b (Ollama già installato, solo CPU, lento) e scrive le concordanze in `esiti/imbuto-via6/`;
  - pilota su 12 CIG: asse B 10/12, asse A 6/12.
- **Al termine:**
  - rivedere i numeri del § 4.3 dal JSON e aggiornare il rendiconto;
  - revisione umana a campione delle proposte (tutte le «certo» di G1 e un 10 % di G3);
  - deduplicare per CIG in `tools/analisi/imbuto.py`;
  - chiave per un modello cloud gratuito: decide Fabio.

## R53 CIG RIPETUTI NELL IMBUTO — 9/11/2026
- Causa: nei file ANAC 2024 e 2025 c'è una riga per ogni CPV (7.862 CIG, 510 con CPV ICT e non ICT insieme). In `ict.csv` 1.016 CIG sono ripetuti e 152 stanno insieme in S5 e S6. Il 55,3 mld S3-S6 dal 2024 è sottostimato di circa 0,43 mld (circa 55,7), perché `imbuto_doppioni.py` ha tolto anche righe che stavano in S1. Dettagli in `report/metodo/imbuto.md` § Criticità, verifica in `tools/verifiche/imbuto_cig_ripetuti.py`.
- Patch pronta in `imbuto.py` 0.3.4 (`DEDUP_CPV`): **NON applicata**, `ict.csv` resta quello del 3/11 fino alla rigenerazione dopo la via 6. Alla rigenerazione: rifare `imbuto_cig_ripetuti.py` (dovrà dare 0 CIG ripetuti), rivedere le priorità P2/P5 delle 32 voci segnalate nell'elenco #58 e aggiornare il 55,3 nel rendiconto.
- `elenco_mancanti.py` prende uno strato coerente per CIG (regola 0.3.4). Elenco `esiti/2026-11-09/accesso-civico/` rigenerato: 28.807 voci, invariate, V1-V7 ok.

## #71 PROVA A SECCO IMBUTO 0.3.4 — fatta 9/11/2026 (non applicata)
- **Revisione a mano G1 nuovi multiutility (9/11 sera):** 11 CIG (`tools/verifiche/imbuto_g1_segnali_deboli.py` -> `esiti/2026-11-09/imbuto-prova/g1-revisione.{csv,json}`). ICT veri 7: E-Distribuzione 6 (connettività IP/M2M, servizi TLC; due coppie di CIG gemelli lotto 1/lotto 4, possibili doppioni), A2A Smart City 1 (apparati di rete Cisco). **Falsi 4 = 29,2 M€**: Padania Acque 2 (contatori smart NB-IoT), Sorical 2 (lavori perdite rete idrica CPV 41110000; contatori intelligenti). Proposta **P1 (NON applicata all'imbuto ufficiale)**: se RX_ICT trova solo segnali deboli («connettività», «sw») e il CPV è 33/38/41-45/73, il CIG resta fuori. Misura sui 59 G1 nuovi: escono **13 CIG / 0,467 mld** (dal 2024 11 / 0,438 mld): i 4 falsi multiutility (4/4, 0 ICT veri persi), ASI 6 (programmi spaziali «HW/SW», 0,420 mld), autoclavi ASST Bergamo Est, G.A.I.A. lotto 1 (contatori). G.A.I.A. lotto 2 resta (testo troncato senza segnale nel csv). Da decidere con Fabio alla rigenerazione (#71), misura su tutto S6 da fare allora (job pesante).
- **Esito** (`esiti/2026-11-09/imbuto-prova/sezione-per-66.md`, pronta per il § 2.6 di #66; rendiconto NON toccato, `lavoro/imbuto/ict.csv` NON toccato):
  - S3-S6 dal 2024 netti tetti **56,06 mld** con 0.3.4 (base 0.3.1 una riga per CIG 55,70 = la stima 0.12 «circa 55,7» era giusta);
  - effetti: R53 +0,064 (161 CIG S1->S5), perimetro 0.3.3 +0,479 (S6 G1 +32 CIG/+3,84 mld dichiarati), lente v4.3 +0,004 (354 CIG S5->S4);
  - CIG ripetuti 1.016 -> **0**; 29 G1 nuovi dal 2024 (3,82 mld: 8 Consip SPC, 6 ASI, 11 multiutility probabili falsi ICT) da mettere in coda via 6;
  - selezione via 6 (1.196): cambiano strato solo 5 CIG (S6->S5, 27 M€).
- **Come** (dopo l incidente 9/11): `tools/verifiche/imbuto_prova_034.py tutto` = una variante alla volta (A,B,C,D), duckdb su disco per aggiudicatari/delta/padri (`lavoro/imbuto-prova-0.3.4/base.duckdb`), RSS ~0,8-1,8 GB invece di ~7 GB, nice 19 + ionice -c3, RLIMIT_AS 8 GB, guardia RAM/carico; ~40-55 min a variante. Confronto: `tools/verifiche/imbuto_prova_034_confronto.py 2026-11-09`. `imbuto.py`: `basi()` estratta, uscita e DEDUP_CPV da ambiente (default invariati).
- **Alla rigenerazione vera** (dopo la via 6): usare lo stesso schema a basso consumo (o `imbuto_prova_034.py A` e copiare A/ in lavoro/imbuto/), poi `imbuto_cig_ripetuti.py` (0 attesi).

## #57 RESIDUO S6: RIEPILOGO FINALE 9/11/2026
- **L3+MePA finiti il 7/11**; L4 si era fermato per la guardia disco (7/11 06:29, 1.854/4.352 enti) ed è **ripreso il 9/11** (at_cig.py in background, ripartibile; ticket per il residuo L4).
- **L4-js fase 1 + filtro non-documenti (9/11 notte, #73):** riepilogo con livello L4-js separato (0 CIG sovrapposti a L4): 187 CIG trovati, 19 con documento, 1 che cita il CIG (8824052E0E). `at_cig.py` ora scarta css/js/font/immagini (`filtra_documenti`, test `tests/test_at_cig_documenti.py`): su L4 217 righe cambiano, 356 file scartati, CIG con documento 983 -> 844, che citano il CIG invariati (82). URL AT errati: `tools/verifiche/l4js_url_at.py` 125/152 (53 radici di piattaforma, 15 cartelle di file, 57 HTTP errore), R82. per-66: documento che cita il CIG 536 CIG / 304,8 M€; elenco unico rigenerato 28.902 voci (B 28.047), verifica ok.
- **Misure** (`tools/verifiche/residuo_s6_riepilogo.py 2026-11-09`): L3 11.589 CIG, trovati 2.483, con documento 1.076, documento che cita il CIG 453 (262 M€); MePA 591, 0; L4 parziale 3.487 trovati, 869 con documento, 79 che citano (42 M€). Atti già tutti registrati (L3/L4). Zero token.
- **Per #66** (consegna 12/11, NON ricalcolato): `esiti/2026-11-09/imbuto/residuo-s6-per-66.csv`: 532 CIG / 304,5 M€ con documento che cita il CIG; S6/G3 451 su 21.525 (81,4 M€, 2,1 %). Nuove R66-R68. Pagina acquisizione-documenti aggiornata.
- Nota: `residuo_s6_copertura.py` non conta «cig-con-ricerca» fra i trovati; il riepilogo sì.

## #57 DOCUMENTI L3 PER IL RESIDUO S6 FUORI DALLA VIA 6 — punto di ripresa 7/11/2026
- **7/11 notte:** L4 181 enti, 735 CIG trovati (6,7 mld); L3 4.075/12.180; MePA finito (582, 0 pagine pubbliche); blocchi/robots/piattaforme da visibilita_pa (confronto: 44 differenze, tutte falsi blocchi delle regole vecchie, ripassati); ariaspa ripassato. Proposta per visibilita-pa: CAPTCHA nell'URL (pagina-cancello ANAC /superset/recaptcha/) in riconosci_blocco; host cloud.urbi.it e sicopat2 nelle REGOLE delle piattaforme.
- **Stato 7/11 sera e RIPRESA A MANO (Fabio: niente cron).** In corso sul server: L3 (`piattaforme_cig.py`, 3.358 su 12.180 CIG con link), MePA (`mepa_cig.py`, 315 su 591: 0 pagine pubbliche), L4 (`at_cig.py`, 66 enti, 338 CIG trovati per 6,2 mld) e il ripasso AT notturno (`residuo_s6_at.sh`).
  - Rilancio, ripartibile: `cd ~/analisi-spesa-ict && (HOST_PARALLELI=5 setsid nohup bash tools/acquisizione/residuo_s6.sh >/dev/null 2>&1 &) ; (HOST_PARALLELI=4 SPESAICT_BASE=$PWD setsid nohup nice -n 15 .venv/bin/python tools/acquisizione/at_cig.py lavoro/residuo-s6/ingresso.csv lavoro/residuo-s6/l4 >> lavoro/residuo-s6/l4.log 2>&1 &) ; (setsid nohup bash tools/acquisizione/residuo_s6_at.sh >/dev/null 2>&1 &)`.
  - Ripassi mirati: `RIPASSA=errore SOLO_HOST=ariaspa` (ariaspa: la porta 80 non risponde, ora si passa in https); `RIPASSA=cig-non-trovato` per riprovare con la ricerca interna.
  - www.difesa.it ed esercito.difesa.it non rispondono dal server (timeout): vanno provati da un'altra origine, con il monitoraggio AT.
  - Misura: `.venv/bin/python tools/verifiche/residuo_s6_copertura.py <data>`.
- **Riuso di visibilita-pa (indicazione di Fabio).** at_cig.py importa `visibilita_pa.core.probes`: `locate.link_at` (sezione AT), `extended._cerca` (ricerca con browser), `checks.browser_playwright`.
  - Doppioni da sostituire in analisi-spesa-ict: `piattaforme_cig.blocco/SEGNI_BLOCCO` → `extended.riconosci_blocco` e `basic.firme`; `robots_ok` → `visibilita_pa.core.robots` (doppio parser); `config/at_robots_esenti.txt` → `platforms.riconosci` più la tabella enti AT.
  - **Proposte per visibilita-pa (da fare là, non qui):**
    - rendere pubbliche `_cerca` e `CAMPI_RICERCA`;
    - aggiungere una ricerca senza browser sui moduli GET (oggi `piattaforme_cig.modelli_ricerca/cerca_cig`), da far importare a noi;
    - aggiungere una funzione che restituisca la sezione «Bandi di gara e contratti», oltre alla AT.
- **In corso sul server** (`lavoro/residuo-s6/`, `giro.log`, stato in `out/esiti.jsonl`): `bash tools/acquisizione/residuo_s6.sh` (lock, ripartibile; `FINITO.txt` a fine giro, `STOP-disco.txt` se il disco scende sotto 15 GB, guardia decisa da Fabio il 7/11).
- **Ripresa automatica, RIGA DA METTERE NEL CRONTAB (Fabio):** `*/30 * * * * cd ~/analisi-spesa-ict && bash tools/acquisizione/residuo_s6.sh >/dev/null 2>&1`
- **Ingresso** `tools/acquisizione/residuo_s6_ingresso.py`: 28.583 CIG (P1 70 ICT incerti, P2 21.525 G3 oltre la via 6, P3 2.395 G2, P4 3.593 nuovi «sw»/«connettività», P5 1.000 G4 a campione); 16.403 senza link PVL (pre-2024).
- **Misure parziali** (2.093 CIG con link su 12.180): CIG citato 137, con documenti 62, con documento che cita il CIG 20; robots 317, blocchi 19. Documenti che citano il CIG in `dati/atti/atti-server.jsonl` (livello L3): la via 6 li trova per CIG. Rimisurare con `tools/verifiche/residuo_s6_copertura.py <data>` e aggiornare `acquisizione-documenti.md`.
- **Aggiornamento 7/11 (decisioni già in AGENTS §3):** host AT esclusi da robots.txt ripassati di notte (`tools/acquisizione/residuo_s6_at.sh` in attesa delle 21, `config/at_robots_esenti.txt`, robots.txt archiviato come evidenza). MePA con Playwright (`mepa_cig.py`): 0 su 85 CIG con pagina pubblica, R62. L4 avviato (`at_cig.py`, `lavoro/residuo-s6/l4/`): 79 enti e 3 CIG trovati. `residuo_s6.sh` concatena L3, poi MePA, poi L4 (la riga cron è sopra). **Prossimo:** adattatori per i software AT (ricerca interna per CIG o elenchi per anno), poi Playwright per le pagine AT in JavaScript.

## #58 ACCESSO CIVICO MASSIVO (L7): PREPARAZIONE — punto di ripresa 9/11/2026
- **Elenco unico rigenerato dopo L4 finito (9/11 sera):** 28.804 voci (756 convenzioni + 28.048 CIG residuo; esclusi 535 CIG con documento che cita il CIG, erano 532), 6.624 enti, 775 senza PEC, euro B 25,33 mld. Si rigenera di nuovo a fine ripasso #73.
- **Fatto:** elenco unico dei mancanti (`tools/accesso_civico/elenco_mancanti.py`, verifica `verifica_elenco.py` V1-V7 ok): 28.807 voci (756 convenzioni + 28.051 CIG residuo, esclusi 532 con documento che cita il CIG), 6.626 enti, 775 senza PEC. Esiti `esiti/2026-11-09/accesso-civico/` (CSV in chiaro solo sul server, versionato il .gz). Rapporto `report/metodo/accesso-civico-piattaforma.md` 0.1 bozza: Froide raccomandata + adattatore PEC; norme verificate (fonti in `prove-normativa/`).
- **Modelli, registro, ondata 0 (9/11, rapporto 0.2 § 3bis):** 6 modelli in `config/accesso-civico/modelli/` (istanza, sollecito, chiarimento, riesame diniego/silenzio, difensore civico; norme verificate su `prove-normativa/`); parametri PROPOSTI in `config/accesso-civico/parametri.yaml`; schemi `schemi/accesso-civico-{richiesta,evento}.schema.json`; macchina a stati e scadenze `tools/accesso_civico/stati.py` (16 test: `.venv/bin/python -m unittest tests/test_accesso_civico_stati.py`); generatore `tools/accesso_civico/bozze.py 2026-11-09 --ondata ondata-0` -> testi in `lavoro/accesso-civico/ondata-0-bozze/` (non in git, registro eventi.jsonl), riepilogo `esiti/2026-11-09/accesso-civico/ondata-0/` (30 enti, 501 voci, 4,15 mld). **Da Fabio:** richiedente, casella PEC (e suoi limiti), tetto, cadenza, approvazione dei 30 enti e dei modelli. Poi: evento «approvazione» per richiesta, invio a mano o adattatore PEC (da scrivere).
- **Norme chiuse + adattatore PEC (9/11, rapporto 0.3 § 3ter):** proroga festivi (art. 2963 c.c., 155 c.p.c., 52 c.p.a. [V]; per L. 241 principio giurisprudenziale), 4 ottobre festivo dal 1/1/2026 (L. 151/2025, GU 236/2025 [V]), art. 116 c.p.a. 30 gg [V]: 9 testi in `prove-normativa/` + SHA256SUMS + archivia.py. `stati.py` 0.2 (`termine_tar`, 19 test). `tools/accesso_civico/pec.py` 0.1 (solo stdlib, **secca di default**, reale solo con `--reale` + `PEC_REALE=1`, credenziali da ambiente): `invia` (solo «approvata», allegato `<id>.pdf.p7m`/`.pdf` obbligatorio, tetto giornaliero e intervallo in `parametri.yaml` `pec`), `leggi` (IMAP sola lettura; ricevute X-Ricevuta/daticert.xml -> eventi consegna/mancata-consegna; risposte enti -> coda da-esaminare, mai esito automatico; .eml archiviati con sha256). 8 test su .eml a mano in `tests/dati/pec/`. Firma S/MIME delle ricevute non verificata.
- **Specifica e workflow (9/11, 0.1 bozza):** `report/metodo/accesso-civico-specifica.md` (operatività pubblica, campagne, blob LLM, dataset/mirror, template, richiedente/firma, code, GDPR, rischi, repo dedicato `mxmap-it/accesso-civico`; 16 decisioni aperte § 15; piano § 16 ~18 g, minimo per primo invio tracciato ~6,5 g). Da rileggere con Fabio.
- **Campagna, redazione, generatore pubblico (9/11, specifica 0.2 § 2):** schema `spesaict.accesso-civico-campagna/1` + `tools/accesso_civico/campagna.py`, campagna 0 `config/accesso-civico/campagne/cmp-spesa-ict-2026.json` in stato **proposta** (sha256 dei 6 modelli registrati); campo `campagna` in richiesta/evento (retrocompatibile); `bozze.py` 0.2 `--campagna`. `redazione.py` (richiedente, CF persona, IBAN, email, telefoni; `residui()`); `pubblica.py` genera SOLO anteprima (pagine Hugo, dashboard.json, dataset con manifest/SHA256SUMS, licenza segnaposto; vieta uscita in docs/ e sito/). Anteprima con dati SINTETICI: server `~/analisi-spesa-ict/lavoro/accesso-civico/anteprima-pubblico/` (`pubblica.py --sintetico`). 23 test `tests/test_accesso_civico_pubblico.py`. Bloccati su Fabio: licenza, PEC del richiedente pubblica sì/no, integrazione nel sito e pubblicazione, approvazione della campagna 0.
- **Interpretazione delle risposte (9/11, specifica 0.3 § 10.5):** `tools/accesso_civico/interpreta.py` 0.1: regole di prima passata + LLM sul resto (istruzioni `report/metodo/llm/accesso-civico-interpreta/istruzioni-v1.md`, wrapper col tetto, etichetta «accesso-civico-interpreta»), record `spesaict.classificazione/1` (`esito.accesso_civico`, schema esteso con anyOf), evento proposto MAI applicato -> coda `lavoro/accesso-civico/code/da-rivedere.jsonl`, revisione 100 % non-accolte + ≥10 % accolte (deterministico), `accordo()` (kappa). 19 test `tests/test_accesso_civico_interpreta.py`. Set sintetico 28 casi: regole 23/28 coperti, 0 errori; Haiku 5/5 sui residui (Jaccard motivi 0,625); esito `esiti/2026-11-09/accesso-civico/interpreta-valutazione-haiku.json`. **Da fare:** `interpreta.py valuta <set> --llm-tutti --uscita …` (~1,5 USD-eq) quando il tetto giornaliero lo consente; set di controllo nuovo (le regole sono state scritte sul set v1).
- **NESSUN INVIO.** Decisioni per Fabio nel § 4 del rapporto (tetto per richiesta, cadenza ondate, ondata 0, Froide o registro nostro, limiti casella PEC).
- **RPCT e destinatari (9/11, FINITO 17:55):** `tools/accesso_civico/rpct_destinatari.py 2026-11-09` su **6.626 enti**: pagina «Accesso civico» trovata 2.784 (42 %); email/PEC dedicata all'accesso 1.164 (di cui PEC 745); registro degli accessi 1.339; modulo online sì 648 (no 2.136, ignoto 3.842); RPCT citato 2.283, nome RPCT (attendibilità C) 256; sezione AT raggiunta 5.207. Esiti: accesso-civico-trovato 2.784, at-raggiunta 1.611, errore 525, at-non-trovata 496, rinviato-robots-orario 490, sito-ignoto 394, blocco 326. **Blocchi 326** (HTTP 403 293, anti-bot 20, login 9, HTTP 401 3, HTTP 429 1; evidenze URL/data/HTTP/sha256 in `lavoro/accesso-civico-rpct/blocchi.jsonl`) -> R72 aggiornata. **Senza PEC IndicePA: 775 enti** (772 senza codice IPA: società e enti fuori IndicePA), **risolti 347** (338 via CF delle unità IndicePA [B], 7 dalla pagina AT [B], 2 per nome [C]), 3 in più con sola email dedicata; restano 428. Nota: DECISIONI 9/11 cita «434 enti senza PEC», la misura sul file finale dà 775 (stesso numero di `stima-ondate.json`): il 434 non è riproducibile. **Uso (decisione di Fabio 9/11):** invio via PEC istituzionale IndicePA; questi dati servono per riesame (RPCT), enti senza PEC e contesto (registro, moduli). **Privacy:** in git solo `destinatari.csv.gz`; `destinatari.csv` in .gitignore e tolto dall'indice (contiene nomi RPCT ed email di uffici): **decisione finale su cosa versionare/pubblicare spetta a Fabio**.

## #67 BDAP NELL IMBUTO — giro 0.2 fatto 9/11/2026 (pagina v0.2)
- **Verifiche nuove** [V]: `tools/verifiche/bdap_cig_ministeri_cf.py` (SA→ministero per CF IndicePA, quota annua, Sogei) e `tools/verifiche/siope_bdap_vs_diretto.py 2024|2025` (#30); `bdap_ict_stato.py` 0.2 con PG 2019-2024 (archiviati con archivia.py). Esiti `esiti/2026-11-09/bdap/` e `esiti/2026-11-09/siope/`.
- **Per CF:** CIG ICT ministeriali 10.758 → 23.644 (5,0 → 8,2 mld 2020-26). **Giustizia** 2024 quota CIG attivi/pagato **0,96** (era 0,03: artefatto del nome); **MEF 0,25** (97 vs 388 M€), resta il solo buco (~0,3 mld/anno).
- **Sogei:** CIG in-house con SA MEF ~26 M€/anno [stima] (DF 77 M€ triennio, Giustizia tributaria 47); agenzie fiscali 981/381/298 M€ (fuori dai gestionali MEF); Sogei come SA ~0,69 mld di quota 2024 (non attribuibile, doppio conteggio). R71.
- **Durata ANAC** vuota nel 90 % dei CIG dal 2024 (R69). **Seconda via PG** 492/740/675/452/1.007/979 M€ 2019-24, discontinuità 2023 (MEF 18→297).
- **#30 SIOPE CHIUSO** (giro 0.3, 9/11): BDAP vs diretto su 20 regioni 2023-2025 (60 file archiviati, `siope_bdap_vs_diretto.py` 0.2, abbinamento a 3 livelli, 2025: 11.362/11.432 enti). **Difetto AgID riprodotto** [V]: 2025 Lombardia + FVG fermi a marzo = 1.717 comuni (BDAP 19,5 vs 92,7 mld Lombardia; ICT −412 M€), 84 comuni di Trento assenti; risorse caricate 6/3/2026, ancora così. 2023/2024 completi; ICT uguali 100 % / 99,5 % (2025 senza LOM/FVG 99,8 %). R70, **R75**.
- **Rendiconto #66:** sezione § 4.12 pronta in `report/imbuto/sezione-4.12-bdap-fase2.md` (non inserita nel rendiconto).
- **Prossimi:** codice IPA dell'Università (manca `m_ur`); corrispettivi Sogei per committente (fonte da trovare, R65/R71).

## #67 BDAP NELL IMBUTO — punto di ripresa giro 0.1, 9/11/2026
- **Pagina** `/progetto/bdap/` (v0.1): famiglie, campi, difetti (R61, R63-R65), cosa usiamo e cosa no. Ripresa: `lavoro/bdap-imbuto/STATO.md`.
- **Verifica** `tools/verifiche/bdap_ict_stato.py` -> `esiti/2026-11-09/bdap/` [V]: pagato ICT Stato per gestionali ICT 987 / 1.199 / 1.141 / 1.286 M€ (2022-2025); seconda via CE3 rendiconto PG 2024: 415 PG, 979 M€ (scarto 14 %). Regola sul nome: rumorosa (7/20 acquisti ICT veri), solo per trovare capitoli.
- **Copertura CIG/pagato 2024** (indicatore, non percentuale): MEF 0,17, Giustizia 0,03, Salute 0,07, Lavoro 0; Interno 2,0, Difesa 3,5. Imbuto cieco su in-house Sogei e stazioni appaltanti non riconosciute (criticità 9 di imbuto.md).
- **Sanità:** CE SSN 2023 BA1620 servizi di assistenza informatica 604 M€ = denominatore minimo. **SIOPE via BDAP:** stessa base per ente + anagrafica; importi da confrontare (#30).
- **Proposta per Fabio:** BDAP entra come denominatore/controvalidazione (non come strato): riga annuale «pagato ICT per ministero» accanto all imbuto; nessuna modifica a imbuto.py.

## #50 P15: NORMA E ANOMALIA DEI PADRI «CONTRATTO D'APPALTO» — 9/11/2026
- **Norma:** scheda PCP AD4 (adesione AQ/convenzione) con «CIG accordo quadro» OBBLIGATORIO (copia secondaria schede-anac.pdf sha256 d0712b89…; manca l'originale ANAC); comunicato del Presidente 5/6/2024 (CIG derivato per ogni contratto applicativo); adesioni con bando entro il 31/12/2023 restano su SIMOG.
- **Anomalia spiegata** (`tools/verifiche/cig_aq_padre_appalto.py`, `esiti/2026-11-09/cig-aq/padre-appalto.json`): 169.705 derivati 2025 con padre «contratto d'appalto» = convenzioni/AQ (Consip 44.105, ARIA 39.152, Sicilia 21.107; padre aperta/ristretta, SDA 8); dal 2024 «CONVENZIONE» sparisce dall'open data (22.970 -> 0) e STRUMENTO_SVOLGIMENTO è vuoto al 98,7 %. P15 aggiornata (norma_9_11, anomalia_padre_appalto_9_11), **R81** nuova. P15 resta interna: mancano l'originale ANAC delle schede e il campione dei 3.944 vuoti 2025.
- **Chiusura (9/11, seconda parte):** originali ANAC archiviati: comunicato 5/6/2024 (anticorruzione.it, sha256 bd47852c…) e modello dati AD4 su github.com/anticorruzione/npa (cig in required ma solo type: string). Campione `tools/verifiche/cig_aq_vuoti_campione.py` (`esiti/2026-11-09/cig-aq/vuoti-2025-campione.*`): i 3.950 vuoti 2025 sono tutti CIG PCP serie B, nessuno SIMOG; su 30: 12 adesioni esplicite, 13 probabili, 5 non determinabili. **P15 pronto_per_anac: true** (nel merito; formulazione e invio solo su decisione di Fabio, nessun invio fatto). R81 aggiornata.

## #43/#45 INFRASTRUTTURA SOTTOSTANTE MISURA 1.2 — v0.3, integrata in obiettivo-6 § 3.3 (v0.9), 9/11/2026
- Verifiche `tools/verifiche/infrastruttura_sottostante.py --data 2026-11-09` (v0.3) e `tools/verifiche/saas_infra_fornitori.py` (DNS/AS) -> `esiti/2026-11-09/infrastruttura-sottostante/`. Tabelle `config/saas_infrastruttura.yaml` v0.3, `config/saas_host.yaml`, `psn-ppdf.csv` (9 enti sanitari, 6 regioni; colonna conta=1 = un ente; ARES come totale).
- PSN [V]: Libro PSN 2025 SPC+Managed 5,4 % ricavi; PPdF: 23,3 % canoni ASL per produttore/gestione (Oracle C@C nei DC PSN), 7,4 % per localizzazione (solo Azure AIC3 Piemonte).
- SaaS: prove per 122,9/150,2 M€; AWS Datamanagement (A), Azure Deda Next (A), AWS Parsec/Almaviva (B), Maggioli misto (12/33 varianti ACN su hyperscaler; atti comunali: 1 Lepida, 3 non indicati). Quota media 34,3 % ai 83 M€ senza prove.
- Misura 1.2 terzo asse: produttore/gestione 6,3 / 30,6 / 62,2 %; localizzazione 3,0 / 21,5 / 51,0 %. R78.
- archivia.py corretto (--url da solo; HTML legittime), test `tests/test_archivia.py`.
- Prossimo: PPdF PSN di Veneto/Lombardia/Puglia/Toscana (AULSS 9 non scaricabile, Puglia 404); scelta public/private dei Comuni Maggioli (serve offerta o asseverazione PA Digitale 2026); ASL VCO non archiviabile (ConnectTimeout).

## #43 PNRR 1.2 PER PRODOTTO — punto di ripresa 9/11/2026 (rendiconto obiettivo 6 v0.6, § 3.1)

- **Fatto:** `tools/verifiche/pnrr12_prodotto.py --data 2026-11-09` → `esiti/2026-11-09/pnrr12/` (json, dettaglio per CIG, campione S2). Nessun LLM.
- **Universo:** 20.855 CUP 1.2, 1.263,4 M€ (Comuni 10.122/920,3; ASL 225/195,8; altri 102/90,5; scuole 10.406/56,8); 11.566 CUP con CIG (55,5 %); 17.973 CIG, 12.501 contati per 818,9 M€.
- **Big tech USA:** 13,6 M€ (1,7 %), 73 CIG (0,6 %); con il residuo alla stessa quota circa 2,1 %; caso peggiore 21,5 % (25,0 % con S5). IT prodotto (S1 IT + S2 SaaS qualificato ACN) 558,8 M€ (68,2 %); IT fornitore (S3+S4) 55,7 M€; fornitore extra-UE senza marchio 28,5 M€; ignoto 162,3 M€ (19,8 %, 7.672 CIG senza aggiudicatario).
- **Precisione:** S2 abbinamento nome 60/60; S4 (fornitore nel testo) 86/89 sulla metà prova. Precisione per CIG della scheda ACN comprata NON misurata.
- **Nuovo ingresso:** CSV ACN delle schede qualificate (`archivio/mirror/www.acn.gov.it/portale/documents/d/guest/schede_qualificate_tipo_servizi_cloud_csv`, 2.342 schede). R73 (infrastruttura sotto i SaaS), R74 (servizi migrati e CIG senza aggiudicatario).
- **v0.7 (§ 3.2):** S6 NON riducibile con le fonti archiviate: OCDS bulk (`tools/verifiche/pnrr12_ocds.py` → `lavoro/pnrr12/ocds-1.2.jsonl`) ha 3.445 CIG S6 ma senza award; partecipanti 5; L3/L4 0 aggiudicatari. S6 = affidamenti diretti 2023 dei Comuni (mediana 6.100 €). Imputazione per tipologia/anno: big tech 2,0 %. OCDS vs ANAC 92,4 % (1.269/1.374). Scheda ACN nell'oggetto: 84 CIG, 2,2 M€, 40/40 a campione. Pilota infrastruttura `tools/verifiche/saas_infra_pilota.py`: 4 domini su 10 su hyperscaler USA (DigitalPA e portaletrasparenza.net Oracle, Dedagroup Azure, traspare.com AWS); Maggioli (37,9 M€ in 1.2) su AS proprio IT; evidenza aggiunta a R73.
- **Prossimo (da decidere con Fabio):** pilota infrastruttura esteso ai primi 30 fornitori S2 (host per ente + pagine sub-processor archiviate); S6 solo con atti nuovi o accesso civico.

## #41 RIVENDITORI v4 — 9/11/2026 (sezione a parte, da integrare nel rendiconto obiettivo 6)
- **Verifica** `nice .venv/bin/python tools/verifiche/rivenditori_mappa.py` -> `esiti/2026-11-09/rivenditori/` (mappa-v4.json/csv, cig-rivenditore.csv, campione-precisione.csv); testo in `esiti/2026-11-09/rivenditori/sezione-41.md` (NON ancora nel rendiconto: lo integra chi chiude la versione dopo #43). Cache GLEIF `lavoro/rivenditori/gleif-it.json` (rigenerabile dal mirror).
- **Numeri [V]:** prodotti extra-UE 2,949 mld; via rivenditore 1,824; con CF italiano 1,797 = **60,9 % del totale, 78,9 % del noto** (lente fornitore = IT a torto); anche col capogruppo resta IT/ignoto 1,658 (56,2 %); CH 124 M (Fastweb->Swisscom, SoftwareOne), UE 11,5 M, extra-UE 3,9 M. 1.375 rivenditori, 6.470 CIG, 2.121 enti.
- **Fonti nuove:** CF dal nome per i 1.530 CIG senza righe ANAC (405 M extra-UE); TED 0 CIG utili; GLEIF capogruppo su 1,54/1,82 mld; `config/rivenditori_capogruppo.yaml` 6 righe [R]; lotti Consip 48/48 coincidenti; atti #57: 45 CIG, 8 pertinenti.
- **Precisione** (45 CIG con atto, etichette `report/metodo/rivenditori-v4/etichette-campione.csv`): prodotto giusto 30/39 = 77 % (Wilson 62-87), 88 % in euro; 9 falsi positivi in gare non ICT -> casi di test per #40. R76, R77.
- **v4.1 (pomeriggio):** `rivenditori_mappa.py v4.1` riclassifica con le regole correnti. 9 falsi positivi -> casi di test (76/76); correzioni via 2 «2746» e esclusioni (Azure S DR, hardware rete PSN, affiancamento); campioni a cieco invariati prima/dopo. Extra-UE 3,065 mld, CF IT 1,884 = **61,5 % / 79,3 % del noto**. Campione casuale top-20 (60 CIG, seme 20261109): **58/60 = 96,7 %** (Wilson 88,6-99,1), 76 % in euro (CRUI 16 M€ Cisco/IBM multi-lotto). **«IMPRESA INESISTENTE» 02102821002 = Italware** (VIES + 398/473 padri AQ Italware): unita al CF 08619670584, 74,5 M€. Eurolink e Arslogica: P.IVA valide (VIES), nessun LEI, capogruppo non trovato. Testo in `sezione-41.md` § 2bis.
- **v4.2 + rendiconto 0.8 (sera):** regole multi-lotto (`RX_MULTILOTTO` in `marchio()`), prodotti di terzi (Office365 Protection), formazione AWS non esclude se compra servizi cloud; 81/81 casi; cieco invariato; top-20 2 errori tolti, 0 giusti persi (`tools/verifiche/lente_top20.py`). Mappa v4.2: extra-UE 3,024 mld, CF IT 1,844 = **61,0 % / 78,9 % del noto**, 57,2 % col capogruppo; Italware 2° rivenditore (74,5 M€). R56 aggiornata. § 2 di `obiettivo-6.md` integrato (v0.8), docs/ ricostruito.
- **Prossimo:** atti per i 60 CIG del top-20; capogruppo Eurolink/Arslogica e 6 righe [R] da fonti gratuite; campione a cieco nuovo per le regole del 9/11.
- **#40 quarto campione a cieco (9/11, sera):** regole del 9/11 misurate su 150 CIG nuovi (`tools/verifiche/lente_cieco4_campione.py` + `lente_cieco4.py`, `report/metodo/lente-cieco-4/`, etichette committate prima del confronto in 0818f6fb, sha256 23738e20). Big tech P **94/102 = 92,2 %** (Wilson 85,3-96,0), 99,0 % in euro; R **94/95 = 98,9 %**. Per strato: rivenditore P 88 %, diretto 96 %, multilotto 2/2 (solo 7 CIG nello strato), N 0 big tech mancati su 43. 8 FP tutti «marchio senza prodotto» (formazione/supporto Microsoft e Google 4, prodotti di terzi per M365 Veeam/Commvault 2, connettività verso OCI 1, IaaS per ambienti VMware 1), 2 mancati (Adobe lotto 3, PEC Aruba). Regole NON corrette: casi da trattare in `esiti/2026-11-09/lente-cieco-4/errori.csv`. metodo-cloud-provider.md aggiornato (docs/ da ricostruire).
- **#40 regole v4.3 (9/11, sera):** corrette le 5 classi del cieco 4 in `config/marchi_cloud.yaml` (formazione/supporto Microsoft e Google salvo acquisto, prodotti di terzi per M365, connettività verso un cloud, «ambienti VMware», licenze Adobe); 101/101 casi. Prima/dopo (`tools/verifiche/regole_v43_confronto.py`, `esiti/2026-11-09/regole-v4.3/`): cieco 4 big tech 94/8/1 -> 95/0/0, ciechi 2-3 e top-20 invariati, cieco 1 64/0/3 (2 corsi: cambio di criterio, non regressione). **Cieco 4 ora campione di sviluppo**: serve un quinto cieco. Mappa v4.3: +427 Adobe, −87 Microsoft, −17 Google, −7 Oracle; CF IT 1,863 mld = 61,2 % dell'extra-UE (79,1 % del noto). obiettivo-6.md NON aggiornato (altro agente).
- **#40 quinto campione a cieco (9/11, notte):** regole v4.3 misurate su 238 CIG nuovi (`tools/verifiche/lente_cieco5_campione.py` + `lente_cieco5.py`, `report/metodo/lente-cieco-5/`, etichette committate prima del confronto in 9bb18871, sha256 284ef7c6). Big tech P **125/145 = 86,2 %** (Wilson 79,7-90,9), 80,8 % in euro, pesata sull'universo 93,9 % (82,0 % in euro); R **125/125** (97,0-100), N 0 mancati su 80. Per strato P: R 97 %, E 94 %, M 81 %, F (servizi accessori) 73 % / 28,6 % in euro. 31 errori tutti «marchio senza prodotto»: omonimia Medtronic «Azure» (pacemaker) 7 + Aruba HPE 1, servizi professionali su piattaforma 10 (Deloitte/Almaviva Salesforce 8,6 M€), formazione/gare 3, connettività/hardware 4, vocabolario SPC Cloud e dubbi 6. Regole NON corrette: `esiti/2026-11-09/lente-cieco-5/errori.csv`; correggendole il cieco 5 diventa di sviluppo.
- **#40 regole v4.4 (9/11, notte):** corrette le classi del cieco 5 (criterio «prodotto comprato»): omonimie Medtronic Azure e Aruba HPE, servizi professionali su piattaforma (anche consulenza licenze, servizio gestito su AWS = servizio), formazione/POC/gara per tutti i marchi, connettività e hardware verso data center (niente via 5 per collegamenti), alias SPC Cloud nel confronto. 129/129 casi. Prima/dopo (`tools/verifiche/regole_v44_confronto.py`, `esiti/2026-11-09/regole-v4.4/`): cieco 5 big tech 125/17/0 -> 125/0/0 (24 CIG corretti), ciechi 2-3 invariati, 3 cambi di criterio (cieco 1 IP transit, cieco 4 BD26C6E412 e top-20 BAC86C865B servizi su piattaforma). **Cieco 5 ora di sviluppo**: serve un sesto cieco. **DA FARE: rigenerare la mappa rivenditori v4.4** (`rivenditori_mappa.py`, job pesante) solo quando la prova imbuto (#71) è finita.
- **#40/#72 sesto campione a cieco (9/11, notte):** regole v4.4 misurate su 250 CIG nuovi (`tools/verifiche/lente_cieco6_campione.py` + `lente_cieco6_etichette.py` + `lente_cieco6.py`, `report/metodo/lente-cieco-6/`, etichette committate prima del confronto in 799f2ecc, sha256 eba03237). Strati P (servizi su piattaforma, nuovo) 50, F 40, R 40, E 40, N 80; M vuoto. Big tech P **113/140 = 80,7 %** (Wilson 73,4-86,4), **98,1 % in euro**, pesata 89,4 % (99,0 % in euro); R **113/116 = 97,4 %** (92,7-99,1): 3 mancati in N (ServiceNow staccato, «MS SQLSRV2022», «Google Suite»), 3/80 = 3,8 % (1,3-10,5) -> richiamo pesato 37,6 % in numero, 84,9 % in euro, molto incerto. Per strato P: R 95 %, E 97,5 %, P 62 %, F 58 % (in euro 94-98 %). Errori: servizi su piattaforma 20 big tech + 12 altri (assistenza/supporto/migrazione davanti al marchio non coperti dalla v4.4), hosting incluso 3, omonimie 2 (GCP, Next Cloud Deda), formazione 1, IaaS «(VMware)» 1, backup di terzi per G Suite 1, vocabolario in-house 5. Regole NON corrette: `esiti/2026-11-09/lente-cieco-6/{errori,classi-errori}.csv`.
- **#40/#72 regole v4.5 (9/11, notte):** classi del cieco 6 corrette in `classifica.py` e `marchi_cloud.yaml`: servizio (assistenza/supporto/migrazione/configurazione…) davanti al marchio = servizi professionali salvo licenze/sottoscrizioni/crediti/servizi cloud/canone annuale; per licenze e VMware solo lavoro sistemistico di terzi (cambio di criterio dichiarato: il supporto del produttore Oracle/VMware resta prodotto, la prima versione senza questa distinzione peggiorava 9 CIG dei ciechi 4-6); migrazione di terzi verso DC in-house = servizio; omonimie GCP auditor, Next Cloud Deda, backup AFI G Suite; corso «per l'utilizzo di licenze»; mancati SERVICE NOW / MS SQLSRV / Google Suite; alias in-house (`altro:csi-piemonte` ecc. = In-house pubblico) solo nel confronto. 162/162 casi (+33). Prima/dopo `tools/verifiche/regole_v45_confronto.py` -> `esiti/2026-11-09/regole-v4.5/`: cieco 6 big tech 110/20/6 -> **113/4/3** (P 84,6 -> 96,6 %; euro 98,3 -> 99,8 %), tutti i provider 125/29/7 -> 128/7/4; ciechi 1-5 e top-20 invariati, 0 regressioni, 25 CIG corretti. Confine dichiarato: hosting AWS/Azure dentro il servizio di un terzo (#70). **Cieco 6 ora di sviluppo.** Conclusione nel metodo: precisione in euro pesata ~99 % già con v4.4; settimo cieco una sola volta prima del rendiconto finale. **DA FARE dopo la prova imbuto: mappa rivenditori v4.5** (non rigenerata).
- **#41 mappa v4.5 (9/11, sera):** `nice -n 19 ionice -c3 rivenditori_mappa.py v4.5` (~7 min, un solo job pesante) -> `esiti/2026-11-09/rivenditori/*-v4.5.*`; confronto `tools/verifiche/rivenditori_confronto.py v4.3 v4.5 esiti/2026-11-09/rivenditori v4.2` -> `confronto-v4.3-v4.5.json`. Extra-UE 3,023 mld (v4.3 3,046), CF IT 1,851 = **61,2 % / 79,3 % del noto**, 57,5 % col capogruppo; 1.348 rivenditori, 6.723 CIG (−227/+18); **enti 2.205** (v4.3 2.230; il 2.182 era v4.2, riprodotto). Marchi: PSN −8,0 M€, Salesforce −7,0, SAP −5,1, Microsoft −4,7, Oracle −2,7, Google +4,2. Top-20 59/59 decisi giusti. obiettivo-6 v0.11 § 2.1 aggiornato, docs/ ricostruito.

## #44 #59 #46 #50 #52 PERIMETRO, CPV, OCDS, AQ, IN-HOUSE — punto di ripresa 6/11/2026
- **#44 perimetro ICT:**
  - lista bianca in `config/perimetro_cpv.yaml` (13 prefissi, uguale a `CPV_ICT`, la verifica lo controlla);
  - verifica `tools/verifiche/perimetro_cpv.py` (campioni da `perimetro_cpv_campiona.py`, etichette in `report/cpv/campione-*/`) → `esiti/2026-11-06/cpv/perimetro-cpv.json`;
  - precisione **83 %** (93 % con i dubbi) su 200; falsi esclusi in S1 **1,0 %** (2/200, 3,5 % con i dubbi);
  - **proposte per Fabio:** togliere 79342 marketing (0/5 ICT, 5.859 CIG e 567 M€ dal 2024); rivedere 3224; aggiungere `\bsw\b` e `connettivit` a `RX_ICT`. Non applicate.
- **#44 #59, 9/11/2026 (rapporto CPV 0.3, verifica `tools/verifiche/cpv_rapporto.py` → `esiti/2026-11-09/cpv/rapporto-cpv.json`):**
  - CPV ICT su oggetto non ICT 6,5 % (46/705; scuole 32 %); oggetto ICT con CPV non ICT 9,2 % (50/543; 2024 20 %); universo dal 2024: 130.678 CIG entrano solo per testo;
  - cloud: 26/171 (15 %) con codice di servizio erogato; lacune in `config/perimetro_cpv.yaml` (0.3), R79 e R80 nuove;
  - riclassificazione `dati/classificazioni/cpv-riclassificazione.csv` (611);
  - effetto 0.3.3 vs 0.3.2 con R53: 385.249 → 383.148 CIG (−5.694 di 79342, +3.593 RX), 502,5 → 506,0 mld dichiarati;
  - **ATTESA Fabio:** scheda `report/cpv/decisione-3224-videosorveglianza.md` (996/1.218 videosorveglianza, 35,9 M€ senza B139F77033; proposta A sottoclasse in S5);
  - pagina `sito/content/progetto/perimetro-ict.md` (0.3, registro revisioni); rendiconto bozza `perimetro-cpv.md` 0.3 non annunciato.
- **#44, decisione di Fabio del 7/11:**
  - 79342 tolto da CPV_ICT e dal yaml, dopo la review di 177 CIG (3,0 % ICT veri stimati, 0 sopra 1 M€): 5.706 CIG e 539 M€ dal 2024 passano in S1;
  - 3224 resta in lista: la review dice 79 % videosorveglianza, 2,4 % ICT stretto; una sottoclasse videosorveglianza da decidere. Il CIG B139F77033 ha un importo errato di 4,7 mld;
  - RX_ICT con sw e connettività (imbuto 0.3.3): 3.593 CIG in più nel residuo S6, di cui G1 29 per 3,8 mld (SPC Connettività, ASI);
  - prove: tools/verifiche/perimetro_cpv_effetto.py, report/cpv/review-79342-3224/;
  - **DA FARE a via 6 finita:** rigenerare ict.csv con imbuto 0.3.3 (python tools/analisi/imbuto.py sul server), poi rifare imbuto_strati e perimetro_cpv. Non è stato rigenerato perché la via 6 legge ict.csv.
- **#59 CPV:**
  - sui 543 ICT del campione 611: 74 % specifico, 17 % generico, 9 % fuori lista (25 con il segnaposto 99999999);
  - cloud con codice di servizio erogato: 30 % (contro l'11 % dei non cloud);
  - base dal 2024: 99999999 o vuoto 8,3 %, codice di gruppo 16,2 %;
  - ECA SR 28/2023 aperta e archiviata: **il 49,8 % non c'è** (valori mancanti circa 30 %);
  - Ramboll/BME 2012 trovato: 405 avvisi, 23 % di codici inesatti;
  - rendiconto bozza `sito/content/rendiconti/perimetro-cpv.md` (non elencato); R21 aggiornata, R60 nuova (segnaposto).
  - **Prossimo:** uscita di riclassificazione `dati/classificazioni/cpv-riclassificazione.csv`; etichette umane su L e S1; includere `lente-cieco-3` quando sarà versionato.
- **#46 OCDS release.date** (`tools/verifiche/ocds_release_date.py`, `esiti/2026-11-06/ocds/`, 96 mesi):
  - le due vie concordano su 4.751.105 date;
  - conformi solo 2018/01-2019/11; **da 2019/12 zero conformi** (la scheda P04 diceva «fra il 2021 e il 2023»: corretta);
  - 3.594.570 release senza data. P04 aggiornata con sha256 e metrica.
- **#50 cig_accordo_quadro** (`tools/verifiche/cig_aq_modalita.py`, `esiti/2026-11-06/cig-aq/`):
  - con modalità «discendente» il campo è compilato nel 98,6-100 %: mancano 4.130 CIG nel 2024 e 3.946 nel 2025;
  - il «20 % vuoto» era l'espressione sul testo: precisione 3/60 (5 %), quasi tutti appalti specifici di SDA;
  - **decisione:** P15 resta interno (esito nella scheda) e R01 è ridimensionata. Se Fabio vuole, il difetto piccolo («discendente senza CIG padre», circa 4.000 l'anno) può diventare una scheda pronta: è verificato su campo strutturato.
- **#50, terza misura 9/11 (chiusa la verifica)** (`tools/verifiche/cig_aq_tipo.py`, `esiti/2026-11-09/cig-aq/tipo.json`): discendenti con padre esistente 99,9 % nel 2023, **92,4 % 2024, 94,9 % 2025**, 96,8 % 2026 (2025: 3.944 vuoti, 14.267 padri inesistenti, di cui 882 solo minuscoli e 289 smartcig); tipo 2025: Consip 70.238, aggregatori 90.749, consorzi 3.551, altri 173.563; 170.759 derivati 2025 puntano a un padre «contratto d'appalto» (SDA?). Imbuto: 734 M€ su 89,2 mld ICT discendente (0,82 %) non collegabile. P15 resta interno (manca la norma sull'obbligo); R01 aggiornata.
- **#46 chiuso il 9/11** (misura del 6/11 completa: P04 pronta, metrica I11).
- **#52 in-house/datacenter** (`tools/verifiche/inhouse_datacenter.py`, `esiti/2026-11-06/inhouse/`), punto aperto:
  - in-house dal 2024: 943 CIG, 774 M€, 446 enti. La classe è **contaminata da privati** (Accenture 91 M€, HTDI 48, TAI 31, DGS, TIM, Fastweb): va ristretta alle società pubbliche;
  - SAL su 17 CIG su 943;
  - infrastruttura propria: hardware 31.677 CIG e 4,5 mld; consulenza su infrastruttura 3.527 e 2,7 mld; software di infrastruttura 663 e 0,8 mld (VMware 651); testo datacenter/CED 10.991 e 3,1 mld (importi del lotto, con i tetti).

## ANAC (macro-obiettivo §8quater) — punto di ripresa 6/11/2026
- **Chiusi:** #31 (riconfermato), #32, #33, #18, #16, #47. **Aperti in attesa di Fabio:** #34 documento, #35 presentazione, #36 sito.
- **Registro (9/11):** 18 problemi, **18 pronti** (P15 pronta il 9/11, commit 137fc230, #50 chiuso; prova ora su `cig_aq_tipo.py`, prima formulazione in `storia`, rif. R81). P17 controvalidato (`tools/verifiche/cf_segnaposto.py`: 1.282 segnaposto CFAVCP-).
- **Pipeline da clone pulito** (server, `lavoro/clone-pulito-2026-11-06`): snapshot 349/349 identici, **335 numeri uguali, 0 diversi** (i 3 «MANCA cloud/*» sono di `misura_cloud.sh`, #48).
- **PDF per ANAC v1.1 (9/11)** con typst (in .venv sul server: typst 0.15.2): `.venv/bin/python tools/documento_anac/genera.py` → `sito/static/pdf/anac-problemi-e-rimedi-2026-10.pdf` (14 pagine, 18 schede, appendice vuota, registro delle revisioni; controlla che script ed esito di ogni scheda esistano). Presentazione: `npm install` in tools/presentazione, poi `node tools/presentazione/build.js` (P15 in sezione «Da valutare insieme»). Bozze, NESSUN INVIO.
- **Cruscotto:** `/enti/anac-cruscotto/` da `tools/cruscotto_anac.py` (sul server, dopo le metriche). Cron `55 6 * * *` da aggiungere (non aggiunto: permessi).
- **Build:** errore da `sito/content/rendiconti/imbuto-dove-siamo.md` non committato (altro lavoro, `_build` → `build`).

## #62 DOCUMENTI MANCANTI PER FILE — punto di ripresa 6/11/2026
- **Fatto (6/11 sera, rapporto 0.10 bozza):** pagine ufficiali delle 7 iniziative Consip/PSN mai cercate tutte trovate (la ricerca del 5/11 per CIG padre dava pagine sbagliate; ora per ID Sigef/titolo su consip.it/imprese/bandi, CIG o ID verificati nell'HTML): consip-2556 PEC-REM 2, consip-2453 SaaS ITSM, cig-8898059E90 Sicurezza on premises (ID 2367), cig-B0DA5C472C Tecnologie Server 5 (ID 2714), cig-5133642F61 SPC Connettività, cig-91881762B3 Sanità digitale gestionali (ID 2366), psn = AT Presidenza del Consiglio (bando, disciplinare, allegati). 196 documenti linkati, **195 archiviati** (130 nuovi, 65 già presenti; 1 errore: zip «ID 2453 DOC RIPUBBLICATI NON UFF»); CSV `report/convenzioni/aggregatori/aggregatori-ricerca-consip-2026-11-06.csv` da `tools/convenzioni/zip_aggregatori/ricerca_consip_psn.py`; lavoro sul server in `lavoro/convenzioni/aggregatori/r1109/`. Schede acquistinretepa (8898059E90, 2556, 2453) aperte da anonimo: nessun «VAI AL CATALOGO», nessun login. Inventario: righe **782 → 757**, dietro_login **ignoto 234 → 155**, no 480 → 534, sì 68; nuova bozza accesso civico per la Presidenza (PSN, 31 istanze preparate, nessuna inviata). Residuo ignoto = le 15 iniziative senza pagina. `docs/` NON rigenerato.
- **Fatto (9/11, release copie):** i documenti archiviati fuori da `archivia_documenti.py` (archivia.py --da-file, ricerche per altre vie: Azienda Zero, ricerca Consip, ricontrollo 7/11, WebRT18) non entravano nelle release perché registrati solo in `report/convenzioni/aggregatori/aggregatori-*.csv`, che `release_documenti.py piano` non leggeva e `base_dati.py` leggeva solo per il file del 6/11. Ora entrambi leggono tutti i registri `aggregatori-*.csv`. Release mxmap-it/convenzioni-ict-documenti: **1.782 → 2.260 asset, 75 → 76 release** (+478); 4 asset senza digest coincidente (nomi DisplayAttach.ASP/auctionDetail.xhtml di cig-97219284C8, 9845010742, 989984280E, A008DB40BA: da ricaricare). `documenti-release.csv`, base dati, inventario mancanti (757 → 756), pagine e `docs/` rigenerati. Passi: piano → carica → manifest → copia manifest.csv in documenti-release.csv → base_dati → documenti_mancanti → pagine → hugo.
- **Fatto (6/11 pomeriggio, rapporto 0.9 bozza):** (1) «Allegato 6 WebRT18» di cig-94252656BA riscaricato da START (allegato 690934, `lavoro/convenzioni/aggregatori/start_dl_uno.py`), sha256 7c7b3567… verificato, archiviato; CSV 7/11 «scaricato-perso» → «archiviato»; corretto `archivia.py --da-file` (perdeva `--url`) e pausa configurabile `ARCHIVIA_PAUSA_S`. (2) 17 iniziative senza pagina: **2 trovate** su Azienda Zero via API jsonws pubblica (cig-949554539F GIP 2^ ed., CIG nel disciplinare e nella delibera di aggiudicazione 641/2023; cig-B736423C63 = CIG master Arsenàl.IT, citato nel DDG 370/2026), 25 documenti archiviati; 15 negative con vie provate (web, TED, PVL, portali) in `report/convenzioni/aggregatori/aggregatori-ricerca-2026-11-06.csv` (`tools/convenzioni/zip_aggregatori/ricerca_senza_pagina.py`); 4 documenti collegati per oggetto archiviati (capitolato ECM Marche, comunicato ANAS SHM, decreto CR Toscana 266/2022, ATS Bergamo del. 643); blocchi CAPTCHA SUAM Marche e AT Provincia di Brescia in `blocchi-accesso.csv`. (3) dietro_login: **ignoto 308 → 234**, sì 36 → 68, no 444 → 480 (782 righe): 25 schede acquistinretepa aperte da anonimo (`r1108/cat_*`): 15 con «VAI AL CATALOGO» → login SPID/CNS [V] (listini/offerte sì), 10 AQ senza catalogo né login (no); transato = sì [R] (residuo vuoto da anonimo); file `report/convenzioni/database/dietro-login-verifiche.csv` letto da `documenti_mancanti.py`. Residuo ignoto: 15 iniziative senza pagina + 7 Consip/PSN senza pagina individuata (cig-8898059E90, 91881762B3, B0DA5C472C, 5133642F61, consip-2556, 2453, psn). Registro accesso civico: riga anac-incaricati-bdncp riparata (virgola non quotata). **Da provare con Fabio:** CAPTCHA SUAM e Brescia, filtro Jaggaer ANAS, login SAP PAT e HERA, catalogo acquistinretepa. `docs/` NON rigenerato (lavoro release).
- **Fatto:** inventario analitico `report/convenzioni/database/documenti-mancanti.csv` (886 righe, 86 iniziative; criticità 3: 431, 2: 167, 1: 288; [V] 272, [R] 614) da `tools/convenzioni/documenti_mancanti.py` (metodi numerazione / rimando / atteso; righe a mano in `documenti-mancanti-curati.yaml`). Ingressi nuovi: `rimandi.jsonl` (1.555 rimandi estratti pagina per pagina dai PDF archiviati, `tools/convenzioni/rimandi_documenti.py`, gira sul server in `lavoro/convenzioni`, cache `lavoro/rimandi-cache/`), `ricontrollo-pagine.json` (44 pagine consip.it riscaricate dal vivo il 6/11, tutte 200, nessun blocco: `blocchi-accesso.csv` vuoto). Verifica: `python tools/verifiche/convenzioni_mancanti.py`.
- **Allegato 12 della 2928:** pubblicato solo come facsimile vuoto; l'Appendice 3 al CT (Listino Open Source) rinvia ai prodotti «presentati … conformemente all'allegato 12»: manca l'Allegato 12 compilato da Converge (criticità 3, [V]).
- **Sito:** pagine per convenzione con sintesi, documenti presenti, mancanti, accesso civico, invito a contribuire (Telegram/issue), JSON-LD Dataset+BreadcrumbList, breadcrumb; indice con presenti/mancanti/FOIA; metodo `/progetto/metodo-convenzioni-trasparenza/`; rapporto **0.6 bozza** (§ 5bis). Nessuna release pubblica.
- **Accesso civico:** nuova bozza raggruppata `bozze/mancanti-consip-s-p-a.{md,json}` (41 iniziative, solo criticità 2-3 [V] o da numerazione/rimando, non coperte), NON inviata.
- **Aperti:** (1) copie scaricabili: ~4,3 GB di documenti archiviati, troppo per Pages: **decisione di Fabio** (server mxmap.it con nginx, release GitHub, o solo i file < 5 MB ≈ 0,9 GB); (2) giro assistito con Fabio per i 53 mancanti Consip probabilmente dietro login su acquistinretepa (offerte economiche/listini/flussi, 26 iniziative); (3) aggregatori: pagine non ricontrollate (righe [R], dietro_login «ignoto»); (4) criticità per regole sul titolo: rivedere a mano prima di inviare; (5) overflow orizzontale di 13 px su mobile in tutto il sito (`.row`), preesistente.

- **Fatto (7/11, rapporto 0.8 bozza):** inventario 797 → **788** righe (criticità 3: 415, 2: 133, 1: 240; [V] 403, [R] 385; dietro_login ignoto 308, no 444, sì 36). Zip del 7/11 letti (`report/convenzioni/aggregatori/zip-letti-2026-11-07.csv`, 111 file; listini Intercent-ER con prezzi offerti e marchi; nessuna offerta dell'aggiudicatario), strumenti spostati in `tools/convenzioni/zip_aggregatori/` (#47); 119/120 copie START/Sintel in `archivio/` (`tools/archivia.py --da-file`; perso «Allegato 6 WebRT18» di cig-94252656BA, da riscaricare). Ricerca fuori piattaforma (`report/convenzioni/fuori-piattaforma/`): 5 parziali (determine di adesione Min. Giustizia 2483, Comune di Trieste 2610, …), 411 non trovati; sezioni AT di 60 enti aderenti visitate (IndicePA CKAN), resa 1/20, 1/20, 0/20 → stop, 12 blocchi (403/428/perfdrive) in `blocchi-accesso.csv`, R46. Conclusione: i criticità 3 non sono pubblicati in rete; resta l'accesso civico (bozze preparate, NESSUN INVIO). `docs/` ricostruito con la versione committata di `pagine.py` e del metodo (sezione «Copie» lasciata all'agente delle release).
- **Fatto (6/11, revisione, rapporto 0.7 bozza):** inventario 886 → **797** righe; criticità 3: 431 → 415, 2: 167 → 139, 1: 288 → 243; [V] 272 → 412, [R] 614 → 385; dietro_login: ignoto 557 → 308, no 329 → 453, sì 0 → 36. 89 righe scartate con motivazione in `documenti-mancanti-scartati.csv`: 28 dalla revisione a mano delle 175 righe rimando/numerazione (`revisione-mancanti.yaml`, criteri R1-R7 nel metodo §«Revisione delle righe»), 61 «attesi» trovati dal vivo sulle piattaforme degli aggregatori (`report/convenzioni/aggregatori/aggregatori-2026-11-0{6,7}.csv`; ricontrollo del 7/11: 14 pagine trovate su 31, 17 non trovate; listini Intercent-ER archiviati). `tools/convenzioni/allegati_nei_contratti.py` (server, cache `lavoro/allegati-contratti-cache/` nella copia `lavoro/convenzioni/rev/tree`): offerte tecniche/economiche e corrispettivi **dentro gli AQ firmati dell'ID 2296** (L1 Accenture, L2 Deloitte e Intellera, es. Security Strategy 250 €/gg); in nessun altro contratto stipulato. Gare su delega (AGEA 1774, INAIL 2748): instradamento proposto in DECISIONI.md (procedura → Consip, esecuzione → ente), bozze rigenerate (29 preparate, NESSUN INVIO). Commit 1dc2884f.
- **Da fare dopo la revisione:** ricerca fuori piattaforma (AT degli enti aderenti, delibere di adesione con listini, albi) per i criticità 3 delle 17 iniziative senza pagina; estrarre e leggere gli zip archiviati nel giro del 7/11; portare in `archivio/` le copie START/Sintel (`lavoro/convenzioni/aggregatori/r0711/`); giro assistito con Fabio: login SAP PAT (cig-95643027B0), portale HERA, acquistinretepa (righe dietro_login «ignoto» delle schede con prezzi), NECA residuo; ricostruire `docs/` (non ricostruito: altre modifiche non committate di un agente parallelo).
- **Fatto (6/11):** 36 allegati «flussi dati» letti per intero (`report/convenzioni/database/flussi-dati-letti.yaml`, applicato da `leggi_flussi.py`, anche `--solo-letti`; testi sul server in `lavoro/convenzioni/flussi/`): 35 sono solo commissioni (fattura, ID ordine o appalto specifico, imponibile; nessun ente, prodotto, marchio, CIG); solo l'ID 2275 (monitoraggio «Erogato», v1.4 del 15/5/2019) ha sede/ente, prodotto, marchio, lotto e quantità. Quantità fatturata anche in 2213 (secondo tracciato, senza prodotto) e 2638 (kWh, non ICT). Correzioni alle parole chiave: lotto falso positivo in 16, marchio e ordine nel 2275, ordine nel 2174.

## #62 CONVENZIONI ICT — punto di ripresa 5/11/2026
- **Fatto:** sezione `/convenzioni/` (indice con filtro per tipo di soggetto + 86 mini-pagine) generata da `tools/convenzioni/pagine.py` dalla base dati `report/convenzioni/database/iniziative.json` (README, schema.json, PROGRESSO.md lì). 86 iniziative (82 attive, 4 storiche; 45 Consip, 1 PSN, 25 aggregatori regionali, 4 consorzi/unioni, 11 altro), 295 lotti. Criterio nel README (derivati ICT 2024-2025; quote per tipo). PRINCO 2928 archiviato (16 file, copertura 69 %). Pagine Consip trovate per 44 iniziative (1.503 documenti linkati). Raccomandazioni R37-R40. Verifica: `python tools/verifiche/convenzioni_copertura.py`.
- **Gira sul server (riavviato alle 16:40 del 5/11 dopo la correzione del manifest):** archiviazione dei 1.503 documenti Consip, ripartibile: `cd ~/analisi-spesa-ict/lavoro/convenzioni && nohup nice -n 15 ../../.venv/bin/python tools/convenzioni/archivia_documenti.py --max-mb 20000 > archivia-documenti.log 2>&1 &` (5 s fra richieste, ~2,5 h; idempotente, si rilancia uguale). Archivio = `~/analisi-spesa-ict/archivio` (symlink). Disco: 54 GB liberi al 5/11, guardia a 40 GB.
- **Al termine:** `scp` di `lavoro/convenzioni/report/convenzioni/database/archiviati.jsonl` nel clone, poi `base_dati.py`, `pagine.py`, `bash tools/costruisci_sito.sh`, verifica, commit (solo file della sezione).
- **Fatto (2° giro, 5/11):** carenze di trasparenza C1-C8 (`report/convenzioni/database/carenze.yaml`) in evidenza nell'indice e in ogni mini-pagina; 127 bozze di accesso civico generalizzato (NON inviate) in `report/convenzioni/accesso-civico/` con `analisi-dinieghi.md` e `registro.csv`, pagina `/convenzioni/accesso-civico/`; R08 e R37-R40 aggiornate, R41-R42 nuove; DECISIONI 5/11; atti PRINCO riletti (tetto ~62 M€ per Brand, art. 68 CAD, QC1, trasferimenti extra-UE con autorizzazione: ora V).
- **Fatto (3° giro, 5/11):** cruscotto `/convenzioni/griglia/` (dati `sito/static/dati/convenzioni-griglia.json` da `base_dati.py`; pagina da `tools/convenzioni/griglia_pagina.py`), link da indice e home; ricerca online complementare con documenti «fonte non ufficiale» in `curate.yaml` (`ufficiale: false`), mostrati nelle pagine senza cambiare la carenza.
- **Fatto (4° giro, 5/11):** job sul server finito (1.360 documenti nell'indice); estratti per parole chiave (`estrai_documenti.py`, sul server); open data Consip degli ordini come seconda misura (`consip_opendata.py`, `consip-ordinato.csv`); rapporto `sito/content/rendiconti/convenzioni-trasparenza.md` v0.1 (generato da `tools/convenzioni/rapporto.py VERSIONE DATA NOTA`, verifica `tools/verifiche/convenzioni_rapporto.py`, storico `report/convenzioni/rapporto/versioni.jsonl`), dopo revisione avversariale. **Bozza: da presentare a Fabio prima di ogni diffusione.**
- **Fatto (5° giro, 5/11):** fonti online prima dell'accesso civico: campione di 48 righe di enti aderenti (`report/convenzioni/enti-campione/`, formato riusabile dal monitor AT), centrali e aggregatori (`centrali-2026-11-05.csv`), ricerca web non ufficiale (`report/convenzioni/fonti-non-ufficiali/`, tutto [R]); AT di Consip consultata; allegato 4E «flussi dati» di EA8 letto; abbinamenti open data confermati per testo (V-testo); bozze ridotte a 19 (114 ritirate con motivo per istanza); R43-R44; rapporto v0.2 dopo revisione avversariale (12 punti); tabelle Markdown, `lastmod`/`datiAl` nel front matter.
- **Fatto (5/11, sera):** archivio locale copiato sul server in modo append-only: 89 blob (67 MB) con `tar --skip-old-files` verso `~/analisi-spesa-ict/archivio/blobs`, **sha256 verificati 89/89**; 119 righe del manifest locale aggiunte al manifest del server (copia del manifest precedente in `lavoro/convenzioni/sync/manifest-server-prima.jsonl`), 58 viste `mirror/` create come hardlink. Script: `lavoro/convenzioni/sync/unisci_manifest.py`.
- **Fatto (6/11, notte):** acquistinretepa con browser reale (Playwright + Chrome headless sul server): vetrina 663 iniziative via `publicservices/vetrineservices/getIniziative` (chiamate in `report/convenzioni/aretepa/chiamate.jsonl` con sha256, risposte in `lavoro/convenzioni/aretepa/risposte/`), schede pubbliche di 26 iniziative del censimento, 259 documenti `getDocument` archiviati sul server (indice 1.612); sezione «Massimale residuo» vuota per utente anonimo (resa forse incompleta, da riverificare); 36 allegati flussi dati analizzati (`flussi-dati.csv`, `leggi_flussi.py`); open data Consip 2026; siti AT e R44 in browser (`siti-browser-2026-11-05.csv`); `report/convenzioni/blocchi-accesso.csv` (32 righe) per le prove a mano di Fabio; rapporto v0.3 con consumato per convenzione, revisione avversariale 10 punti. Script: `tools/convenzioni/aretepa_browser.py`, `verifica_siti_browser.py`. Non serve cron: job brevi, ripartibili (saltano le schede già scritte).
- **Fatto (6/11, notte):** massimale residuo riprovato (attesa esplicita XHR + browser visibile con Xvfb all'01:00): 26/26 vuoti, `getDettaglioLotti` con payload null per utente anonimo (`report/convenzioni/aretepa/residuo-*.jsonl`); allegato 18 dell'ID 2275 letto per intero (flusso di monitoraggio «Erogato» mensile per ordine, lotto, sede, prodotto); piattaforme degli aggregatori (Intercent-ER, EmPULIA, Sintel/NECA, START) in `report/convenzioni/aggregatori/`; blob locali copiati sul server (147/147 sha256 OK); rapporto v0.4.
- **Fatto (6/11):** allegati di monitoraggio letti per intero: ID 2452 (All. B Telefonia mobile 9, flusso «Erogato» come l'ID 2275, versione non indicata) e ID 2648 (solo commissioni, non monitoraggio); rapporto v0.5 dopo revisione avversariale (10 punti: obbligo contrattuale con allegato e versione, nessuna generalizzazione ai 35 allegati non letti, residuo «causa non accertata», ID non formattati, date 5-6/11).
- **In attesa di Fabio:** invio delle 19 istanze e ripresa di acquistinretepa con browser reale (non avviare senza sua decisione).
- **Da fare:** acquistinretepa con browser reale (su decisione di Fabio) (schede in JS, listini; prima di inviare C1/C3); ripetere e documentare i blocchi AT (R44) prima di ogni rilievo; aggregatori regionali e consorzi via mappa piattaforme #57 (inventario oggi «da verificare»); controvalidare `config/tipi_soggetto.yaml` con l'elenco ANAC dei soggetti aggregatori (la pagina anticorruzione.it/-/soggetti-aggregatori non espone un file scaricabile: cercarlo fra i documenti ANAC); curare aggiudicatari/massimali/durata in `curate.yaml` partendo dai rendiconti; rileggere gli atti PRINCO archiviati per passare da R a V; ricostruire tutto `docs/` per il menu «Convenzioni» (le altre pagine di docs/ hanno modifiche non nostre, non committate).

## #40 #41 #43 #45 #11 #27 #12 #13 #25 #26 #28 #29 OBIETTIVO 6 E MIRROR — punto di ripresa 6/11/2026 (rendiconto 0.5)
- **Aggiornamento 0.5.1 (6/11, sera):**
  - **OpenCUP:** il bulk sta su `/portale/web/opencup/accesso-agli-open-data` e `dettaglio-opendata-complessivo`. Archiviati metadati, decodifiche e file CUP PNRR; `OpendataComplessivo.zip` (3,4 GB) in coda con `tools/acquisizione/scarica_ripresa.sh` dopo i file grandi di Consip. La guardia a 45 GB può fermarlo: con circa 50 GB liberi e circa 3 GB di Consip prima, controllare `lavoro/opencup-grande.log`.
  - **CPT:** 36 file di spesa del catalogo Open CPT archiviati.
  - **ISTAT COFOG:** coperto da Eurostat.
  - **Consip:** il server taglia i file sopra circa 350 MB, quindi curl con ripresa e poi `archivia.py --da-file`. `cataloghi2024.json` è archiviato, gli altri 6 sono in corso (`lavoro/consip/grandi.log`).
  - **BDAP:** la pagina `package_search start=1000` cade sempre (il server chiude dopo 120 s), anche in pagine da 250: da riprovare in orari di poco carico.
  - **Vincitori TED per l'imbuto (#66):** `esiti/2026-11-06/imbuto/ted-vincitori.csv` (`tools/verifiche/ted_imbuto.py`). 84 CIG con vincitore TED e senza aggiudicatari ANAC; 72 nell'imbuto, di cui 7 in S6 (19 M€) e 55 in S5. Da integrare a cura di chi gestisce l'imbuto: il rendiconto imbuto-dove-siamo non è stato toccato.
- **Rendiconto** bozza non elencata `sito/content/rendiconti/obiettivo-6.md` v0.5.
- **#40:** tre campioni a cieco (`report/metodo/lente-cieco{,-2,-3}/`; `tools/verifiche/lente_cieco.py CARTELLA`). Misure indipendenti big tech: R 81 % → 89 % → 89 %, P 100 % / 95 % / 100 %. Regole v0.5 in `config/marchi_cloud.yaml`; il terzo campione le misura. La lente testuale è al limite: non aggiungere regole senza un quarto campione.
- **#41 / #43:** invariati rispetto a 0.4 (rivenditori v3.1; FLAG_PNRR_PNC 90 %; R57, R58).
- **#11 Consip:** 151 risorse, 94 nuove, 50 invariate, 7 errori (JSON e TTL grandi, connessione interrotta). Nuovo tentativo in coda: `lavoro/consip/riprova.txt` (più BDAP start=1000), parte da solo dopo IndicePA.
- **#27:** TED v2 di 34 mesi, 5.348 avvisi; TED → CIG 6,6 %; TED come fonte di esiti: 112 righe senza aggiudicatari ANAC, 88 con vincitore e P.IVA TED, 298 M€ (`esiti/2026-11-06/mirror/ted-esiti.csv`). R59.
- **Coda mirror** (`config/coda-mirror-2026-11.txt`, `tools/acquisizione/coda_mirror.sh`, guardia 45 GB). Archiviati: PA Digitale 2026, SIOPE uscite 2017-2026 e anagrafiche, BDAP (4/5 pagine del catalogo), Eurostat COFOG, GLEIF (LEI2, RR, REPEX), OpenCoesione. IndicePA: 54 risorse in corso (`lavoro/indicepa/mirror.log`).
- **Da fare:** OpenCUP (URL 404, da ritrovare), CPT e ISTAT (URL), ItaliaDomani (R57). Registrazioni in `config/risorse.yaml`. Disco 52 GB liberi.

## #40 #41 #43 #45 #11 #27 OBIETTIVO 6 — punto di ripresa 6/11/2026 (rendiconto 0.4)
- **Rendiconto** bozza non elencata `sito/content/rendiconti/obiettivo-6.md` v0.4. Verifiche in `tools/verifiche/` (lente_prodotto, lente_cieco [arg: cartella del campione], rivenditori_esteri, pnrr_bigtech locali; rivenditori_cf, pnrr11_prodotto, pnrr_flag, ted_cig, fts_piva sul server).
- **#40:** il secondo campione a cieco (`report/metodo/lente-cieco-2/`, 120 CIG S2-S4) misura le regole v0.3: big tech P 56/59 = 95 %, R 56/63 = 89 %. Falsi positivi: backup di M365, collocation AWS, corso AWS. Mancati: Microsoft senza le parole chiave (EA9, CP-PILOT, Windows XP…). Regole nuove NON applicate: andrebbero misurate su un terzo campione.
- **#41:** v3.1 con RTI ripartiti (1,824 mld), CF italiani 99,9 %.
- **#43:** FLAG_PNRR_PNC sul 90 % dei CIG 1.2. Dei 1.064 senza flag, 627 nominano il PNRR nell'oggetto → R58. ReGiS 403 → R57.
- **#11:** Consip in tutti i formati, `lavoro/consip/specchia-tutti.sh` sul server (in corso al commit, circa 90/151, ripartibile, guardia 45 GB): alla fine contare nuovo/invariato in `lavoro/consip/specchia-tutti.log` e aggiornare il rendiconto § 5.
- **#27:** filtro TED verificato (classification-cpv = tutti i CPV, 143 contro 132 del solo principale sul marzo 2024). TED v2 (`lavoro/ted-v2/`): 34 mesi, 5.348 avvisi (la v0.3 diceva 33/5.254: corretto). TED → CIG 355/5.348 (6,6 %), P.IVA coincidente 157/177 → R59. FTS: 90 aggiudicatari cloud su 1.018 ricevono fondi UE diretti.
- **Prossimo:** terzo campione a cieco per esclusioni e regole Microsoft; chiusura del mirror Consip; TED come fonte di esiti per i CIG ANAC senza aggiudicazione; catalogo ACN (Fabio).

## #17 #9 MIRROR PUBBLICO ANAC — punto di ripresa 6/11/2026 (indicazione di Fabio del 7/11)
- **Stato [V]:** ANAC 1.796/1.800 risorse del catalogo con sha256 (128,7 GB; OCDS 96 file 73,8 GB); le 4 mancanti sono 404 alla fonte (P10). Totale mirror fonti di risorse.yaml 2.024 risorse, 134,1 GB. Nessuna risorsa ha ancora cambiato sha256 dal 26/10. 13 file > 2 GiB (max OCDS 2025/10, 5,25 GB). Server: 51 GB liberi.
- **Indice:** `tools/indice_mirror.py` (manifest → `report/mirror/indice.{json,csv}`, `sintesi.json`; sul server con `ARCHIVIO_ROOT`), `tools/pagine_mirror.py` (rigenera le tabelle fra i marcatori GEN e copia in `sito/static/dati/mirror/`; serve PyYAML → .venv del server).
- **Bozze non elencate:** `/progetto/mirror-pubblico/` (requisiti, 7 opzioni di hosting, proposta), `/progetto/perche-un-mirror/` (evidenze [V]/[R]; Consip ordini-mepa 2022 e 2023 → 404 il 6/11), `/progetto/usi-dei-dataset/` (dati in `config/usi-dataset.yaml`, 25 schede × 5 progetti).
- **DECISIONE A FABIO (#17):** hosting. Proposta: bucket S3-compatibile UE (Hetzner/Scaleway, ~5-10 €/mese [R]) con percorsi originali + frontale nginx su mxmap.it per le risposte CKAN statiche, dominio mirror.mxmap.it; Zenodo per snapshot annuali con DOI; GitHub solo indice/manifest. Nessun GB caricato in pubblico.
- **Prossimi passi:** archiviare con sha256 la prova Consip 404 nella sonda; confronto sha256 fra versioni come metrica quando ci saranno cambi; SIOPE «last» e IndicePA: verificare la sovrascrittura [R].

## MIRROR RIPRESI il 9/11/2026 (spazio liberato da Fabio: 398 GB liberi): `coda_mirror.sh config/coda-mirror-2026-11.txt` rilanciato, log `lavoro/coda-mirror-ripresa-20261109.log`

## (storico) MIRROR CONGELATI il 7/11/2026 (Fabio): punto di ripresa
Si fermano per il disco: 44 GB liberi, sotto la soglia di 45 della guardia. Le scelte sullo storage (object storage UE, pulizia degli altri progetti) spettano a Fabio. Tutto il resto del lavoro va avanti.
- **ANAC:** completo, 1.796 risorse su 1.800 (le altre 4 rispondono 404 alla fonte). Il mirror quotidiano (cron) resta attivo, ma senza spazio la guardia lo ferma.
- **Consip (#11):** completo, 151 risorse in tutti i formati. I 7 file grandi sono archiviati con scaricamento a riprese (`tools/acquisizione/scarica_ripresa.sh`, log `lavoro/consip/grandi.log`).
- **OpenCUP (#26):** completo, compreso `OpendataComplessivo.zip` da 3,4 GB (`lavoro/opencup-grande.log`).
- **TED (#27):** 34 mesi, da 2024-01 a 2026-10. FTS dal 2007 al 2025.
- **SIOPE (#12), IndicePA e PA Digitale (#13), GLEIF (#28), OpenCoesione (#26), CPT ed Eurostat COFOG (#29):** archiviati.
- **Da riprendere:**
  1. BDAP (#25): circa 750 righe di metadati CKAN, `package_search?rows=1000&start=1000`, che cadono sempre. È l'ultima riga di `lavoro/consip/riprova.txt` e va riprovata in orari di poco carico.
  2. Italia Domani/ReGiS (403, R57) e catalogo ACN (403 Akamai, R55): bloccati, decide Fabio.
  3. Gli scaricamenti delle prossime annualità.
- **Come riprendere:** liberare spazio, cioè avere almeno 45 GB liberi, poi `bash tools/acquisizione/coda_mirror.sh config/coda-mirror-2026-11.txt` (ripartibile: `archivia.py` salta ciò che è invariato) e `tools/archivia.py --lista lavoro/consip/riprova.txt`.
- **Scaricamenti propedeutici all'analisi** (atti, documenti dietro i link PVL, pagine AT): continuano, piccoli e con una guardia propria a 40 GB.

## Aggiornamento 4/11/2026 — Monitor trasparenza 1.1.0-beta (#61) — verso la beta

**Aggiornamento 4/11, 15:00 UTC — beta completa pubblicata.** Fase 2 finita sul server (giro 2 di conferma su 3.459 enti, 12:52 UTC); pacchetto desktop b importato (3.213 tentativi); export finale con `--forza`. Numeri: 30.701 enti; violazioni art. 9: 5.546 (robots 4.592, WAF/anti-bot 759, noindex 195); accessibili 14.327; accesso negato a tutti 439; blocchi confermati in due giri 1.786. Il cron `riprendi-fase2.sh` non ha più nulla da fare (fase 2 finita) e si può togliere. Open data ~150 MB (prove 73 MB): da spostare in un repository dati per la stabile.

**Stato esatto (4/11, 11:30 UTC):**
- FATTO: giro 2026-11 (sonda 1.0.0) su 30.701 enti; diagnosi estesa giro 1 su 6.543 dubbi (max 25 per host); caratterizzazione di 300 enti; controllo falsi positivi (53 enti); **beta pubblicata** (commit 3e989b9: open data in `sito/static/dati/trasparenza/`, pagina `/progetto/trasparenza-accessibilita/`).
- IN CORSO sul server: `lavoro/trasparenza/fase2-dopo-giro.sh` (log `log/trasparenza-fase2-2026-11.log`) sta facendo la **diagnosi giro 2** (conferma), poi farà da solo `esporta --run 2026-11 --forza` e scriverà «fase 2 finita».
- IN CORSO sul portatile: diagnosi desktop dei WAF restanti (`lavoro/trasparenza-desktop-waf-b.log`, pacchetto `lavoro/trasparenza-fp/pacchetto-waf-b`).
- PROSSIMO PASSO: a «fase 2 finita» → (facoltativo) `tar czf` del pacchetto desktop, copia sul server, `TRASPARENZA_RADICE=$PWD .venv/bin/python lavoro/trasparenza/fase2-codice/censimento.py importa --pacchetto <dir>` ed `esporta --run 2026-11 --forza`; poi dal portatile: `rm -rf sito/static/dati/trasparenza; ssh mxmap.it@51.158.36.151 'cd ~/analisi-spesa-ict && tar czf - sito/static/dati/trasparenza esiti/2026-11-03/trasparenza' | tar xzf -`, `hugo --source sito --minify --cleanDestinationDir` (con il server di anteprima Hugo fermo), commit solo di `tools/trasparenza sito/content/progetto/trasparenza-accessibilita.md esiti/2026-11-03/trasparenza sito/static/dati/trasparenza docs/dati/trasparenza docs/progetto/trasparenza-accessibilita`, push.
- RIPRESA se il job sul server si ferma: rilanciare `nohup lavoro/trasparenza/fase2-dopo-giro.sh >> log/trasparenza-fase2-2026-11.log 2>&1 &` (ripartibile: salta ciò che è nel database, il sorvegliante esce con codice 3 sugli enti bloccati e il ciclo riparte); un cron ogni 30 minuti lo rilancia se non gira e non è finito (`lavoro/trasparenza/riprendi-fase2.sh`).
- Allineamento del server a origin: NON fatto. Il rebase si ferma su un conflitto in `esiti/pvl-link-cig/2026-11-04/verifica-link.csv` (file della sessione #57: commit locale del server contro origin). Va risolto da chi segue #57; i file PSN/PVL sono salvati in `lavoro/backup-psn/<data>/`.
- Da fare per la stabile: repository dati dedicato (l'open data pesa ~100 MB a giro, raddoppiato in docs/), desktop su tutti i dubbi, caratterizzazione su tutti, PEC da preparare dopo il giro 2 (`pec-prepara --giro 2026-11-03`).
- Codice 1.1.0-beta in `tools/trasparenza/` (commit 1eca969 e successivi): identità oneste, tassonomia, due giri di conferma, curl, origine desktop, schede, cambiamenti, catalogo con test, aggancio PVL (#57: `lavoro/pvl/*.csv`, non nostri).
- Sul server il giro 2026-11 gira ancora con il codice 1.0.0 (`tools/trasparenza/giro.sh`, non toccare). La fase 2 gira da una copia: `lavoro/trasparenza/fase2-codice/` con `TRASPARENZA_RADICE=$PWD`, stesso database.
  - diagnosi giro 1 sui dubbi già sondati: `log/trasparenza-diagnosi-2026-11-g1a.log` (`--solo-host-completati`); da rilanciare a sonda finita per gli host mancanti, poi giro 2 a ≥ 60 min (`--giro-conferma 2`), poi `caratterizza --campione 300`, poi `esporta --run 2026-11 --forza` (correzione documentata: aggiunta della diagnostica 1.1.0-beta sul giro pubblicato dalla 1.0.0).
  - desktop: `lavoro/trasparenza-desktop/` sul portatile (pilota2 in corso); per il giro: `elenco` sul server → `diagnosi --origine desktop` sul portatile → rsync del pacchetto → `importa`.
- A giro finito: backup `tools/psn_*.py` in `lavoro/backup-psn/`, spostarli, `git pull --rebase` (mai stash -u/clean); `lavoro/trasparenza/fase2-codice/` allora non serve più.
- Controllo dei falsi positivi FATTO (53 enti dal portatile): `report/metodo/trasparenza-falsi-positivi.md` (robots 15/15, noindex 8/8, WAF 13/30 → regole corrette).
- **Catena automatica sul server:** `lavoro/trasparenza/fase2-dopo-giro.sh` (log `log/trasparenza-fase2-2026-11.log`) aspetta la fine di `giro.sh`, poi diagnosi giro 1 (solo WAF, irraggiungibili, TLS), elenco per il desktop, caratterizzazione di 300 enti, giro 2 di conferma, `esporta --forza`. Se si interrompe: rilanciarlo (è ripartibile).
- Poi: dal portatile `diagnosi --origine desktop --elenco elenco-2026-11.json` (attenzione: Bitdefender intercetta HTTPS), `importa`, `esporta --forza`; copia dell'open data dal server, build Hugo, commit e push.

## Aggiornamento 3/11/2026 — Monitor «Amministrazione trasparente» (#61)

Modulo autonomo `tools/trasparenza/` (README, METODO 1.0.0, schema, test, EUPL-1.2). Fonte degli URL: registro ANAC L.190 art. 1 c. 32 (API `dati.anticorruzione.it/rest/legge190`, anni 2015-2023) + IndicePA (CKAN JSON) + anagrafica ANAC; 30.701 enti, 27.045 con URL L.190.

- **Giro completo 2026-11 in corso sul server** (lanciato 3/11 20:44 UTC): `tools/trasparenza/giro.sh 2026-11` → fonti, sonda (24 host in parallelo, 1 richiesta/host ogni 5 s), browser (Chromium headless sui bloccati), esporta. Log: `log/trasparenza-giro-2026-11.log`. Stima 8-12 h, collo di bottiglia avcp.trasparenza-pa.net (2.834 enti in serie).
- **Ripresa:** se si interrompe, rilanciare `nohup tools/trasparenza/giro.sh 2026-11 > log/trasparenza-giro-2026-11.log 2>&1 &`: riprende dagli enti mancanti (stato in `lavoro/trasparenza/stato.sqlite`).
- **Dopo il giro:** (il clone sul server è indietro e ha file non tracciati di altre sessioni — tools/psn_*.py — quindi non fare git pull lì finché non sono sistemati; pubblicare dal portatile: `rsync -a mxmap.it@51.158.36.151:analisi-spesa-ict/sito/static/dati/trasparenza/ sito/static/dati/trasparenza/` e `rsync -a ...:analisi-spesa-ict/esiti/<data>/trasparenza/ esiti/<data>/trasparenza/`). l'open data finisce in `sito/static/dati/trasparenza/giri/<data>/` + `ultimo/`, `indice.json`, `storico.json`, `invii.json`; aggregati in `esiti/<data>/trasparenza/`. Poi `hugo --source sito --minify --cleanDestinationDir`, commit, push. La pagina `/progetto/trasparenza-accessibilita/` legge i JSON (senza dati mostra «primo giro in corso»).
- **Pilota:** `lavoro/trasparenza/pilota/pilota2-2026-11-03/` (200 enti: 99 accessibili, 18 robots, 4 WAF, 29 sezione non individuata, 25 irraggiungibili, 22 URL non validi, 3 TLS).
- **PEC:** `censimento.py pec-prepara --run 2026-11 --giro <data>` → `lavoro/trasparenza/pec/<giro>/<cf>/`; invii registrati con `pec-registra` in `dati/trasparenza/invii.csv`. **Nessun invio fatto; li fa Fabio.**
- **Cron proposto (da attivare):** mensile, `0 1 2 * * cd ~/analisi-spesa-ict && tools/trasparenza/giro.sh >> log/trasparenza-giro-$(date +\%Y-\%m).log 2>&1`.
- **Fase 2 sospesa (3/11, priorità a #57):** requisiti futuri di Fabio elencati in `tools/trasparenza/README.md` §«Requisiti futuri» (progetto e repo autonomi con GitHub Pages, giri mensili o quotidiani con log dei cambiamenti, resilienza con backoff e conferma dei blocchi in momenti diversi, tassonomia dei blocchi per identità del client, due origini server/desktop, diagnostica estesa con log grezzi, doppio accesso ANAC/home, test di ricerca CIG, catalogo delle problematiche, mirror opzionale). Codice sperimentale già scritto (`diagnosi.py`, comandi `diagnosi/elenco/importa/caratterizza/indice-cig`), non usato nel giro. Lasciati in esecuzione sul pilota: diagnosi server (`log/trasparenza-diagnosi-pilota2.log`, copia del codice in `lavoro/trasparenza/fase2-codice/`), indice CIG (`log/trasparenza-indice-cig.log`), diagnosi desktop sul portatile (`lavoro/trasparenza-desktop.log`, pacchetto `lavoro/trasparenza-desktop/pacchetto-pilota2` da importare con `importa`).
- **Allineamento del server a origin solo a giro finito:** prima copiare `tools/psn_configuratore.py` e `tools/psn_documenti.py` in `lavoro/backup-psn/`, poi spostarli e `git pull --rebase`; mai `git stash -u` né `git clean`.

# RIFERIMENTI

## Dove sta cosa

| Cosa | Dove |
|---|---|
| Repository | `mxmap-it/analisi-spesa-ict`, pubblico |
| Sito | https://analisi-spesa-ict.mxmap.it/ — sorgenti Hugo in `sito/`, build in `docs/`: `hugo --source sito --minify --cleanDestinationDir` |
| Server | `mxmap.it@51.158.36.151`, cartella `~/analisi-spesa-ict` (clone del repo, push con la deploy key `~/.ssh/id_ed25519_spesaict`, alias `github-spesaict`) |
| Archivio | `~/analisi-spesa-ict/archivio/` sul server, fuori da git: `blobs/` per contenuto, `mirror/` con i percorsi originali, `manifest.jsonl` |
| Clone locale | `C:\Users\admin\Claude\analisi-spesa-ict` |
| Decisioni | [DECISIONI.md](DECISIONI.md) |
| Analisi tecnica | [sito/content/progetto/analisi-tecnica.md](sito/content/progetto/analisi-tecnica.md) |
| Ticket | https://github.com/mxmap-it/analisi-spesa-ict/issues |

## Vincoli da ricordare

- **ANAC respinge gli user-agent non-browser** rispondendo 200 con una pagina HTML: `archivia.py`
  lo riconosce e non lo salva come file. Il blocco degli IP cloud è riferito da altri, non verificato.
- **Il catalogo dichiara dimensioni 4,1 volte quelle vere**: per lo spazio contano gli `HEAD`.
- **I delta ANAC spariscono** senza regola; il file annuale dell'anno in corso non esiste.
- **Consip cancella oltre i tre anni**: il 2023 è già perso.
- **BDAP** in manutenzione straordinaria, segnalata con HTTP 200.
- Importi **SIOPE** in centesimi e mensili puri; join per codice fiscale.
- Sul server **non usare `/tmp`** per file di lavoro: è condiviso con altri progetti. E un `pkill -f`
  con un pattern presente nel proprio comando uccide la propria sessione: usare `tools/avvia.sh`.
- Distinguere sempre **verificato da noi** e **riferito da altri**.

# STORICO (sezioni superate fino al 4/11/2026, conservate integralmente)

## PUNTO DI RIPRESA 4/11/2026 (sessione principale; scritto prima di un possibile stop per i limiti dei token)
Per riprendere: leggi questa sezione, poi i ticket citati. Nulla gira in locale; i job lunghi sono sul server.
- **Fatto oggi:**
  - #57 chiuso nella sostanza: link PVL per il 65,1 % dei CIG, esiti in `esiti/pvl-link-cig/2026-11-04/`; P18 nel registro ANAC, presentazione e rendiconto rigenerati; R30 aggiornata.
  - #62 convenzioni (prima PRINCO 2928).
  - #63 accessibilità link per link: pagina del sito `/progetto/normativa-documenti-gara/`, generata da `report/metodo/accessibilita-documenti-normativa.md`, con giurisprudenza §6.
  - #64 specifica «Visibilità PA» 0.2 in `progetti/visibilita-pa/SPECIFICA.md`.
- **In corso:** monitor trasparenza beta (#61). Lo porta avanti un agente; il suo stato è nella sezione «Monitor trasparenza» qui sotto.
- **Prossimi passi:**
  - fare approvare a Fabio la specifica #64 (decisioni aperte nel §10);
  - #63: verificare gli estremi delle pronunce riferite e scaricare la delibera ANAC 968/2019;
  - #62: database delle convenzioni;
  - aggiungere il cron giornaliero PVL;
  - riallineare il server a origin quando finisce il censimento della trasparenza.
- **Regola:** nessun `git stash` sul clone locale mentre il monitor scrive file. Il 4/11 uno stash accidentale è stato ripristinato; backup in `scratchpad/bk-1793784376`.

## Aggiornamento 4/11/2026 — link ai documenti di gara (#57) e convenzioni (#62)
- **Il link ai documenti di gara è un ingresso obbligato dell'imbuto** (Fabio, 4/11). Sta solo nell'API PVL (`documenti_di_gara_link`), dal 1/1/2024. Non è in nessun dataset bulk.
- Statistiche sull'universo 2024-2026 (`esiti/pvl-link-cig/2026-11-04/`):
  - CIG: 3.734.845; il 69,9 % ha un avviso PVL, il 65,1 % ha il link (43,7 % dell'importo, che contiene anomalie);
  - **0 link per le adesioni a convenzioni e accordi quadro** (93.485 CIG, nessun avviso) e per gli in house (30.214 CIG);
  - gennaio-febbraio 2024: link nell'1,5-3,2 % dei CIG;
  - affidamenti diretti AD3: 96 %; bandi P1_16: 99 %;
  - 174.834 CIG PVL assenti da BDNCP;
  - 36.888 domini, 16 famiglie di piattaforme attribuite.

  Metodo in `report/metodo/acquisizione/dettaglio-cig.md`, pagina `sito/content/progetto/sistemi-documenti.md`. Per rifare tutto: `pvl_avvisi.py scarica` + `pvl_dopo.sh`. Manca il cron giornaliero.
- Il problema è nel registro ANAC come **P18** (gravità alta, pronto) e quindi nella presentazione e nel rendiconto «problemi e rimedi». **R30** è aggiornata con i numeri definitivi.
  - Obiettivo: con un dataset bulk cig -> link completo non servirebbero accessi civici per trovare gli atti.
  - R30 resta una proposta fino al sistema di invii massivi.
- **Accessibilità dei documenti di gara, link per link (#63)**, sotto-progetto a priorità medio-bassa (Fabio, 4/11). È una misura diversa dal monitor #61: un campione e poi il censimento dei 2,4 milioni di link PVL, con la tassonomia degli esiti (login, JS, errori, nessun documento…), una doppia via, open data e cruscotto, e una campagna di azione dedicata con PEC ed esposti ad ANAC preparati e inviati da Fabio. Primo campione su 400 domini: documenti visibili solo su 44.
- **Convenzioni (#62):** database delle principali convenzioni, documenti mancanti tramite accesso civico, una mini-sezione con l'analisi di ogni documento.
  - Prima convenzione: Consip **PRINCO** ID 2928 (CIG BAFCF54A81, 105 M€). Listini: Microsoft/Postel, Google/TIM, Open Source/Converge.
  - Tetto di ~62 M€ per marchio; requisito ACN QC1; trasferimenti fuori SEE ammessi.

## Aggiornamento 29/10/2026 — via 6, classificazione con modello e fonti (#55) — PUNTO DI RIPRESA

Indicazione di Fabio (29/10): la classificazione va portata avanti **costi quel che costi**, con metodo scientifico, attendibilità, ripetibilità, basi dati; ogni ostacolo va registrato come raccomandazione di policy (`report/metodo/richieste-e-raccomandazioni.yaml`, nuove R16-R18).

- **Giro 1 (p1, Opus, 611 contratti):** `report/metodo/llm/esiti/`. Quasi solo dal testo: 404 alta / 161 media / 46 bassa, 204 disaccordi con regole v3.1, 0 atti dell'ente. Istruzioni `tools/llm/istruzioni.md`.
- **Giro 2 (p2, Haiku, 337 contratti in 68 pacchetti da 5):** `report/metodo/llm/giro2/`. Fatti g2-001..009 (45): 1 solo atto dell'ente, quasi tutto declassato. Causa: WebFetch non legge i PDF delle determine; siti degli enti 403/404/502. **Sospeso** fino allo strumento server di scaricamento + estrazione testo. Istruzioni `tools/llm/istruzioni-p2.md`.
- **Architettura proposta (da decidere):** `report/metodo/via6-architettura.md` — deterministico (regole, tabelle iniziative, scaricamento + pdftotext/tesseract con sha256) + modello solo per trovare l'URL e leggere il testo estratto + revisione umana sui dubbi e a campione.
- **Base di conoscenza iniziative:** `report/metodo/llm/conoscenza-iniziative.yaml` (21 voci, 15 controvalidate) e pagina in bozza `sito/content/progetto/iniziative-consip-cloud.md` (draft). In corso: SPC Cloud lotti 2-4 e Sistema Cloud Toscana (mandataria TIM o Accenture: fonti discordanti).
- **Errori delle regole dal giro 1, da trasformare in test (v3.2):** falsi positivi lessicali ("AWS" stazioni meteo, "Azure S DR" pacemaker, "lotto N" fuori AQ); "PSN" nel testo ≠ servizio PSN; rivenditore ≠ provider (TIM/Fastweb su Pure Storage, Oracle, Microsoft EA); committente ≠ fornitore (ARIA, Sogei, CINECA marcati in-house); Cloud Toscana non in-house; "Google Suite"/Workspace; consumo Azure in Enrollment; Oracle Fusion Cloud.
- **Server:** CLI `claude` autenticata per mxmap.it (login /login del 29/10). Annotazioni: servizio `tools/annotazioni/server.py` su 127.0.0.1:8790 (cron @reboot), API esposta da Caddy su https://annotazioni.51-158-36-151.sslip.io (il sito resta su GitHub Pages, DNS invariato). Trascrizione completa della sessione, fuori da git perché il repo è pubblico: `~/analisi-spesa-ict/lavoro/sessioni/2026-10-29-via6.jsonl`.
- **Aggiornamento 29/10 pomeriggio:** giro 2 su **Sonnet** (Haiku scartato, esiti in `giro2/esiti-haiku/`), passa da `tools/llm/claude_tetto.py` (tetto + attesa del reset del limite) e da `tools/llm/verifica_esiti.py` (R1-R4); guardiano cron `tools/llm/giro2_guardiano.sh` ogni 30 min lo rilancia finché i 68 pacchetti sono completi. Annotazioni volontari: https://annotazioni.51-158-36-151.sslip.io/ (servizio `tools/annotazioni/`, export orario in `dati/annotazioni/`, coda documenti da cercare). Acquisizione documenti a livelli L0-L7 (`sito/content/progetto/acquisizione-documenti.md`); pilota L2 TED in corso (`tools/acquisizione/ted_l2.py`, #57): solo 16/611 CIG del campione hanno data GUCE. Principio a imbuto in AGENTS.md. Ricerca di classificatori esistenti su GitHub in corso → `report/metodo/ricerca-classificatori-esistenti.md`.
- **Prossimi passi:** 1) `tools/llm/atti.py` (scarica nell'archivio, estrae testo, OCR); 2) runner server `claude -p` con Haiku, ripartibile, per i 59 pacchetti restanti; 3) regole v3.2 con i test sopra; 4) pagina di revisione con proposta del modello, confidenza e fonti.

## Aggiornamento 28/10/2026 — misura della spesa cloud v3

- **Rendiconto pubblico** `/rendiconti/cloud-metodo-2026-10/` (v1.0), per la revisione pubblica.
  Riproduzione: `tools/misura_cloud.sh` (test, attribuisci, rivenditori, pnrr, campione, misura,
  confronta). Il 28/10 sono stati riprodotti 1.449 numeri su 1.449.
- **Classificatore** `tools/analisi/classifica.py` (funzione pura). Regole in `config/`, 58 casi
  in `tests/casi_classifica.yaml`. Contratti 2022-2026; un CIG si conta una volta sola (ultima
  versione, il delta vince).
- **Pubblicati** `report/metodo/*-v3.*`:
  - riepilogo, rivenditori, PNRR, importi da verificare (84 contratti, 9,8 miliardi);
  - campione v3 di 611 contratti, con la copia cieca;
  - `fonti-v3.sha256`.
- **Registri:**
  - `report/metodo/REGISTRO-PROCEDIMENTI.md`, il racconto peritale del lavoro;
  - `report/metodo/richieste-e-raccomandazioni.yaml`, con R01-R15 per ANAC, Consip, PSN, DTD,
    ACN, Sogei. Va aggiornato sempre (AGENTS.md §3). Nulla è stato inviato.
- **Pagina di revisione** (privata, claude.ai): https://claude.ai/artifact/1wcRRvBGz6u2H5D8kbWPVq . Annotazione cieca
  A/B, verifica importi, decisioni R01-R15, lacune. Si ricostruisce con `node tools/revisione/costruisci.js`;
  le risposte stanno nel db della pagina (collezioni campione, importi, richieste) e si leggono con ArtifactData.
- **Prossimo:**
  1. Annotazione alla cieca del campione v3 da parte di due persone. **Serve sapere da Fabio chi
     la fa.**
  2. Verifica degli 84 importi da verificare.
  3. Via 4 (PSN) e catalogo ACN.
- **Ticket:** #48 metodo, #41 rivenditori, #43 PNRR, #52 in-house e datacenter (dopo), #53
  interfaccia di drilldown (dopo), #54 richieste ad ANAC, #22 proposta ad aborruso a fine lavoro.

## Aggiornamento 27/10/2026 (sera)

- **Mirror ANAC completo** (#9 chiuso): 1.793 risorse servite tutte archiviate; 4 rispondono 404 da ANAC.
- **Rendiconto ANAC 1.5**: mesi OCDS duplicati provati byte per byte (24 mesi in 8 gruppi su 96); OCDS vs tabellari (§3.5); controlli CIG su tutto il mirror (12.079.473 CIG); nuovo reperto CD-CSV.
- **Registro problemi** `report/anac/problemi.yaml`: 17 schede, 6 pronte per ANAC (P01 P02 P07 P08 P10 P12); le altre hanno il campo `manca` (quasi sempre la seconda via).
- **Contatti ANAC**: li ha Fabio, non cercarli (#51 chiuso).
- **Metodo cloud provider (#48)**: `tools/analisi/attribuisci_provider.py` (vie 1,2,3,5,7), dizionari in `config/`; campione di sviluppo e campione di misura in `report/metodo/`; prima misura v2 (non cieca): precisione provider 94,6%, provider+servizio 86,6%. Prossimo: regole v3 (sviluppo/sandbox, PSN omonimi, GCP clinico, SAP, in-house pubblico e telco IT), nuovo campione, annotazione umana cieca.
- **#50** `cig_accordo_quadro` vuoto nel 20% (2025) delle adesioni dichiarate: in validazione.
- **Server condiviso**: duckdb con memory_limit 6 GB e nice (il 27/10 un job ha reso il server irraggiungibile).

Prossimi passi ANAC: seconde vie per le 11 schede non pronte (#33), controlli su smartcig, poi documento, presentazione e sito (#34-#36) con la sezione «Come riprodurre tutto» (#47).

## In esecuzione sul server

- **Mirror completo di ANAC** (`tools/mirror_anac.py`, ticket #9): 1.797 risorse, tutti i formati,
  OCDS bulk incluso. Alle 18 del 26/10 era a 719 risorse e 13,1 GB. Si ferma da solo sotto i 40 GB
  liberi.
- **Sonda** ogni giorno alle 06:10 e **metriche di non ricorrenza ANAC** (I1-I9) alle 06:40, esiti in `stato/sonda/` e `stato/metriche/`. Al 26/10: 7 violate su 9; I6 rispettata solo perché l'archivio è nato oggi.
- **Guardiano** in cron ogni 15 minuti (`tools/guardiano.sh`): riavvia il mirror se muore e non ha
  finito.

Controllare con:

```
ssh mxmap.it@51.158.36.151 'cd ~/analisi-spesa-ict && tail -2 log/mirror-anac.log && .venv/bin/python tools/stato_mirror.py | head -9'
```

## Fatto

- Analisi di fonti e strumenti, con le strade scartate → analisi tecnica.
- Roadmap, perimetro delle fonti, attese verso le autorità, registro delle decisioni.
- Censimento ANAC completo: 70 dataset, 1.801 risorse, 128,9 GB reali.
- **Rapporto ANAC pubblicato** e versionato (1.1): https://analisi-spesa-ict.mxmap.it/rendiconti/anac-2026-10/
- Registry delle risorse e sonda; prima sonda su 125 risorse.
- Sito con il tema di osservatorio.mxmap.it.
- 31 ticket, i completati chiusi.

## Prossimo passo

1. **Chiudere ANAC**, macro-obiettivo del setup: criteri nella [roadmap](sito/content/progetto/roadmap.md#8quater-quando-anac-è-finito). Ogni problema con prova, controvalidazione indipendente, azione correttiva e metrica di non ricorrenza (#32, #33); poi documento, presentazione e sito (#34-#36). Prima: lasciar finire il mirror e **riverificare il rapporto su tutte le risorse** (#31) e
   misurare la deduplicazione dell'OCDS (#10).
2. Poi i dataset nell'ordine della [roadmap](sito/content/progetto/roadmap.md#8ter-i-dataset-in-ordine-prima-anac-poi-gli-altri):
   **Consip per primo**, perché cancella oltre i tre anni.

### Todo dalla settimana del 2/11/2026 — puntatori ai documenti prima e dopo il 2024 (#57)

Piano in `report/metodo/acquisizione/prima-e-dopo-2024.md`.
- [ ] Verificare sulle delibere ANAC 261, 263 e 264/2023 il quadro normativo (oggi R) e passarlo a V.
- [ ] Misurare sul mirror ANAC, per i CIG dal 2024 (tutto l'universo e il sottoinsieme cloud/IT):
  - presenza del puntatore ai documenti, per fonte, fase, procedura e piattaforma;
  - funzionamento, su un campione stratificato;
  - coerenza con il CIG e leggibilità;
  - completezza delle schede di esecuzione;
  - confronto con il 2022-2023;
  - costo per documento.
- [ ] Pubblicare il rendiconto, la differenza tra dovuto e pubblicato e le nuove raccomandazioni; mettere le verifiche in `tools/verifiche/`.
- [ ] Comporre il percorso multi-livello (dati strutturati, puntatori, scraping con identificazione, modello, annotazioni, FOIA) con la copertura e il costo misurati di ogni livello.

### Riproducibilità e riuso degli strumenti (Fabio, 3/11/2026)
- Ogni script dell'imbuto (`tools/analisi/imbuto.py`, `padri_ict.py`) deve entrare in `tools/verifiche/` e in `tools/misura_cloud.sh`: un comando da un clone pulito, stessi numeri dallo snapshot sha256.
- [ ] Inventario: per ogni funzione nostra (lettura CSV ANAC, deduplica delta, classificazione, archivio sha256, estrazione testo, crawler) quale strumento esistente la fa già (anac-pl-pp-cli di aborruso, source-observatory di DataCivicLab, anac-appalti-dbt, kingfisher/cardinal di OCP, `sito/content/progetto/strumenti.md`).
- [ ] Dove uno strumento esistente basta con una modifica, preparare la **patch da proporre upstream**, invece di tenere codice nostro. Nessuna PR su repo altrui senza l'ok di Fabio.

## Piano fino al 12/11/2026 — fattibilità dell'imbuto (Fabio, 2/11)

Obiettivo per il 12/11:
1. aver scalfito la superficie di ciò che è **facile** da escludere o includere, con numeri;
2. una **top-5** delle cose ancora da fare, e come farle, per arrivare alla completezza dei dati.

Lo stato di partenza al 2/11:
- giro 2 della via 6 completato (68/68 pacchetti), da verificare e confrontare; negli ultimi pacchetti atti=0, da capire;
- pilota TED L2 fallito (JSONDecodeError dall'API) prima di scrivere risultati.

| giorni | lavoro | esito |
|---|---|---|
| 2-3/11 | chiudere il giro 2: verifica_esiti, registro.js, confronto con il giro 1, perché atti=0; correggere e rilanciare il pilota TED | numeri della via 6 |
| 3-5/11 | **pipeline dettaglio-cig → pagina dell'ente → documenti**: link nei dataset?, copertura per anno e piattaforma, pilota sul campione | fattibilità L2-L3 misurata |
| 4-6/11 | **strati facili dell'imbuto sull'universo ANAC**: esclusione certa con più segnali, inclusione certa (convenzioni e lotti, marchi), distribuzione degli importi per proporre la soglia, conteggio del residuo per gruppo (mega, PSN-like, incerti) | dimensione di ogni strato, in numero e importo |
| 5-6/11 | test di Zenodo ed EuroTender (dentro o fuori) | rendiconto |
| 6-9/11 | puntatori ai documenti prima e dopo il 2024 (presenza, funzionamento, coerenza); censimento ICT AgID (questionari, disponibilità) | fattibilità L1 e fonte di controprova |
| 10-11/11 | rendiconto «Imbuto: dove siamo» + **top-5** con metodo, costo stimato e chi deve agire (noi, enti, AgID/ANAC/DTD) | consegna del 12/11 |

In parallelo, senza bloccare: annotazioni umane (la verità di riferimento serve per tutte le precisioni), CPV (#59, bassa priorità).

### Todo PRIORITARIO dalla ripresa — pipeline dettaglio-cig → link dell'ente → documenti (#57, Fabio 1/11/2026)

Esempio: https://dettaglio-cig.anticorruzione.it/cig/B320E66854 ha in fondo un link alla pagina di pubblicazione dell'ente, https://www.servizipubblicaamministrazione.it/servizi/saturnweb/Pubblicazioni.aspx?Tipo=26&CE=lnmtrn203, da cui dovrebbero scaricarsi altri documenti dell'acquisto. Pipeline da valutare, validare come fattibile e scomporre in tutti i passaggi:

**Esito 4/11/2026:** scaricamento PVL completo; link per il 65,1 % dei 3,73 M CIG 2024-2026 (69,9 % con avviso); mappa di 36.888 domini in `esiti/pvl-link-cig/2026-11-04/` e pagina `progetto/sistemi-documenti`; file per il monitor trasparenza in `lavoro/pvl/` (chiave `cf_ente`, formato in `dettaglio-cig.md`). Prossimo: attribuire le famiglie «ignote» più grandi (halleyweb, trasparenza-pa.net, albofornitori, spaggiari, madisoft), verifica con browser reale, pilota L3; capire i 174.834 CIG PVL assenti dai file BDNCP 2024+; aggiornamento giornaliero via cron. **Nota:** il clone sul server ha un commit locale (590a5d2) non pushato perché i file non tracciati di `tools/trasparenza/` (altra sessione) impediscono il pull --rebase.

**Esito 3/11/2026 (sera):** il link c'è in open data via **API PVL** (`pubblicitalegale.anticorruzione.it/api/v0/avvisi`, campo `documenti_di_gara_link`, senza CAPTCHA, dal 1/1/2024; verificato sul CIG d'esempio). dettaglio-cig usa un'API con CAPTCHA mosparo: non si usa in massa. Pre-2024: nessuna fonte aperta → R30. Scaricamento completo (2,75 M avvisi) in corso sul server: `log/pvl_avvisi.log`, stato `lavoro/pvl/stato.jsonl`, ripresa in `report/metodo/acquisizione/dettaglio-cig.md`. Prima misura (gen-feb 2024): 15 % dei CIG con link; bandi 70-95 %, affidamenti diretti AD3 0,3 %. Prossimo: copertura sull'universo e sul campione ICT, censimento domini, esito versionato, pilota L3.
- [ ] Il link c'è anche nei dataset che scarichiamo già (ANAC, BDNCP, OCDS)? Con quale campo? Se c'è solo nella pagina, vale la pena leggerla, rispettando robots e senza aggirare blocchi?
- [ ] Copertura: quota di CIG con il link, per anno (prima e dopo il 2024), per tipo di procedura, per ente e per piattaforma.
- [ ] Censire le piattaforme e i software di destinazione (es. SaturnWeb) e capire se un crawler per ogni famiglia copre molti enti.
- [ ] Scomporre i passaggi:
  1. CIG;
  2. link;
  3. pagina dell'ente;
  4. elenco dei documenti;
  5. identificazione dei documenti pertinenti;
  6. scaricamento con archivio sha256;
  7. estrazione del testo, con OCR se serve;
  8. interpretazione con regole o modello;
  9. classificazione con il livello registrato (`spesaict.atto/1`).
- [ ] Misurare per ogni passaggio successo, errori e costo. Fare un pilota sul campione di 611, poi decidere se adottarla.
- [ ] Documentarla in `acquisizione-documenti.md` (probabile livello L2-L3).

### Todo — censimento del patrimonio ICT della PA (AgID) (#60, 1/11/2026)

Fonte: https://padigitale2026.gov.it/guide-e-risorse/censimento-del-patrimonio-ict-della-pubblica-amministrazione
- [ ] Analizzare il censimento: chi lo compila, in quali anni, quali dati di spesa ICT, datacenter e cloud raccoglie.
- [ ] Verificare come sono fatti i questionari: domande, granularità, voci di spesa.
- [ ] Capire se i dati sono pubblicati (aggregati o per ente). Se non lo sono, stabilire come ottenerli:
  - accesso civico ad AgID per il dataset completo, oppure ai singoli enti per il questionario compilato;
  - a chi indirizzare la richiesta (ufficio e responsabile).

  Nessuna richiesta parte senza l'ok di Fabio.
- [ ] Inserirlo nella metodologia come fonte di controvalidazione della spesa misurata dagli appalti.

### Todo a bassa priorità — rapporto CPV (#59, 30/10/2026)

Esito atteso: **misura dell'attendibilità del CPV** sui contratti cloud e IT e **raccomandazione di policy per AgID, ANAC e ACN** (R21). Piano in `report/cpv/PIANO.md`, letteratura in `report/cpv/letteratura.md` (nessuna misura di correttezza esistente).
- [ ] Aprire il PDF della Corte dei conti europea 28/2023 (p. 37) e passare la cifra del 49,8% da R a V.
- [ ] Cercare il rapporto finale Ramboll/BME 2012 (450 documenti).
- [ ] Misurare il CPV dichiarato contro la classe vera sul campione, appena ci sono le annotazioni umane.
- [ ] **Dalla settimana del 2/11/2026 (ok di Fabio del 30/10):** scaricare sul server il dataset Zenodo 10007545 ed EuroTender e fare un **test di valutazione con rendiconto**: aiutano la metodologia o no? Possono anche non servire a niente. Criteri:
  - elenchi di esclusione certa ricavati da Zenodo: quanti contratti escludono in più e con quale precisione;
  - EuroTender come voto indipendente: quanto concorda con le nostre classi sul campione e se segnala errori veri.

  Si includono nella pipeline solo se il guadagno misurato giustifica la complessità; altrimenti si scartano, con il motivo scritto.
- [ ] Mappare le lacune del vocabolario, riclassificare, scrivere la proposta di policy, poi il rapporto.

## Bloccanti, che dipendono da Fabio

- ~~**Board di progetto**~~ creata: https://github.com/orgs/mxmap-it/projects/1
- **Tetto**: 20% del limite settimanale su 7 giorni, 2,86% al giorno (`config/budget.yaml`). Da tarare la conversione in token prima di avviare compiti automatici (#20).

## Notte 19/11: livello B (BDNCP) nell'imbuto (#74 #71, decisione di Fabio 19/11)
- `tools/verifiche/imbuto_bdncp.py` → `esiti/2026-11-19/imbuto/bdncp/` (4 min, deterministico). B1 quadro economico: 1.281 CIG / 131,9 M€ fuori dalla misura cloud (campione di misura 37/40, sviluppo in report/metodo/bdncp/). B2 in-house via Indice PA (flag ANAC tutti false → R84): 438 / 77,6 M€ pubblici, 137 / 150,4 M€ privati (40/40). B3 durate: copertura 13 %, quota 2024 5.841 → 4.067 M€ sugli stessi CIG. B4: indicatori PNRR = flag (non indipendenti); Misura 1.2 v3 68 % con flag.
- Metodo: pagina nuova `sito/content/progetto/raffinamento-imbuto.md` (L1-L4 + B, sequenza annuale), RIPRODURRE.md, rendiconto imbuto 0.19 § 2.8-2.9.
- L3 finito (3.540 CIG). L4: 977 CIG / 489 lotti, 95 letti; fermo sul tetto giornaliero (100 USD-eq/24h). Guardiano nuovo `tools/llm/raffinamento_guardiano.sh` (cron 30 min, flock lavoro/raffinamento/l4.lock).
- **Da fare:** B1 v0.2 (locali informatici/tecnologici, area server) + campione nuovo; applicare B1/B2/L2/L3 come strato nel numero finale (tabella di spostamenti unica); finito L4 aggiornare § 2.8.

## 19/11: punto nave e accesso civico alla fine
- Mappa dell'imbuto (`config/mappa-imbuto.yaml` → `tools/pagina_mappa_imbuto.py` → `/progetto/mappa-imbuto/` + 3 SVG); punto nave datato `/rendiconti/punto-nave-2026-11-19/` (1.1). Ticket #76 SmartCIG, #77 precisione S1, #78 rendiconto del risultato parziale.
- **Decisione di Fabio:** accesso civico massivo (#58) solo dopo #78 (checklist nel ticket: livelli completati e uniti, metodo ripetibile, mancanze, grafici, pubblicazioni, integrazioni, open data definitivo, processo annuale).
- Test di ripetibilità in corso (`tools/verifiche/ripetibilita.sh`, esito in `esiti/2026-11-19/ripetibilita/`): da riportare nel punto nave § 5 e nella mappa § 5.
- **Ripetibilità (19/11, sera):** `tools/verifiche/ripetibilita.sh` (69 min): 22 file, tutti i numeri riprodotti (14 identici, 3 ordine righe, 5 sha256 registrato o virgola mobile ≤ 1,2e-4 €). Da fare (M12): ict.csv ordinato, euro al centesimo, tre ingressi solo sul server (lavoro/pvl/cig_link.csv, lavoro/convenzioni/attuativi.csv, pacchetti L3) nell'archivio o in git.
- **Revisione di coerenza del sito (19/11):** 0 link rotti (`tools/verifiche/link_sito.py` obbligatorio dopo ogni build); griglia convenzioni corretta (0 istanze inviate); cruscotto ANAC pubblicato ogni giorno (`tools/pubblica_cruscotto.sh`). Domande aperte a Fabio: menzioni AppaltIntel [R] (anac-2026-10, analisi-tecnica), soglia G3/G4 40.000 € da registrare come decisa, campione cieco «persone» (metodo v3), ritiro di /progetto/imbuto/.
- **19/11, risposte di Fabio:** soglia G3/G4 a 40.000 € decisa; campioni a cieco annotati da Claude (umani a supporto) e dashboard di tutti i contratti ricercabili e annotabili nella checklist #78 (#53, mancanza M13); pagina /progetto/imbuto/ riscritta e GENERATA da `tools/pagina_mappa_imbuto.py` (stesso comando della mappa, numeri dagli esiti; grafico giurisdizione); sezione Metodo per gruppi (`gruppo:` nel front matter, `gruppi:` in progetto/_index.md, layout list.html + partial scheda-elenco.html).
- **ATTENZIONE, archivio:** https://appaltintel.it/sovranita-digitale (archiviata il 19/11 su richiesta di Fabio, sha256 948ea917…) è il PDF «Proteggimi SRL — Progetto parallelo Sovranità digitale — Analisi di fattibilità»: materiale trattato come RISERVATO (AGENTS § 3). Nessuna cifra in pubblico; l'host appaltintel.it va escluso da qualunque mirror pubblico. Il PDF NON contiene le affermazioni citate come [R] (30 mesi OCDS mancanti, analisi ritirata) in anac-2026-10 e analisi-tecnica: decisione chiesta a Fabio.
- In-house nell'imbuto: 0,36 dei 0,66 mld sono 2 CIG con importo da verificare (Cloud Toscana 242 M€, CINECA impianto energetico 117 M€): da rivedere.
