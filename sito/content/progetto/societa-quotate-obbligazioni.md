---
title: "Società con obbligazioni quotate: chi è escluso dall'accesso civico e perché"
date: 2026-12-02
description: "Le società pubbliche che hanno emesso obbligazioni quotate: cosa dice la legge (art. 2-bis d.lgs. 33/2013, art. 2 c. 1 lett. p e art. 26 c. 5-bis TUSP), il criterio della circolazione dei titoli, una scheda per società con catena di controllo, titoli (ISIN, date, mercato, rimborso) e prove con sha256. Versione 0.3."
weight: 49
gruppo: documenti
---

**Stato: versione 0.3 (2026-12-02), #86. Analisi nostra, non un parere legale.** Regole: `config/ambito_soggettivo.yaml` 0.6 (sha256 `dcf9b8189e98…`). Livelli: **[V]** verificato da noi sulla fonte primaria, **[R]** riferito, da verificare; **[S]** nostra interpretazione. Dati aperti: [ambito.json](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.json) ([schema](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.schema.json)), [ambito.csv](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.csv), [titoli.csv](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/titoli.csv). Quadro generale: [ambito soggettivo dell'accesso civico](/progetto/ambito-soggettivo-accesso-civico/).

**A cosa serve.** Ogni scheda qui sotto ha un indirizzo stabile, per esempio `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#rai`. Le richieste di accesso civico a quella società lo citano nel blocco «Ambito di applicazione»: se la società ritiene di non rientrare nell'ambito, deve dire perché, con riferimento ai titoli elencati.

## Cosa dice la legge

| norma | testo che conta | livello |
|---|---|---|
| [d.lgs. 33/2013, art. 2-bis c. 2 lett. b](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2013-03-14;33~art2bis!vig=) | trasparenza e accesso civico «in quanto compatibile» alle società in controllo pubblico, **escluse** «le società quotate come definite dall'articolo 2, comma 1, lettera p)» del TUSP «nonché ... le società da esse partecipate, salvo che queste ultime siano, non per il tramite di società quotate, controllate o partecipate da amministrazioni pubbliche» | [V] |
| [d.lgs. 175/2016 (TUSP), art. 2 c. 1 lett. p](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-08-19;175~art2!vig=) | «società quotate»: quelle che emettono azioni quotate in mercati regolamentati e «le società che hanno emesso, alla data del 31 dicembre 2015, strumenti finanziari, diversi dalle azioni, quotati in mercati regolamentati» | [V] |
| [TUSP, art. 26 c. 5-bis](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-08-19;175~art26!vig=) | alle emittenti di strumenti diversi dalle azioni le esenzioni «continuano ad applicarsi» anche «in virtù della proroga dello strumento finanziario o di successive emissioni effettuate in sostanziale continuità» | [V] testo ([prova](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/tusp-art26-normattiva-2026.html)) |
| d.l. 50/2022, art. 52 c. 1-bis (l. 91/2022) | per le società del comparto energetico il termine della lett. p è il **31/12/2021** | [V] sul testo dell'art. 52 (normattiva, [prova](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/analisi-giuridica/dl50-2022-art52-normattiva-20261202.html)) |
| [TAR Lazio, sez. III, n. 7333/2021](https://www.questionegiustizia.it/data/doc/2938/202107333_01.pdf) (RAI) | la RAI, che emette strumenti quotati dal 28/5/2015, è «società quotata»: accesso civico inammissibile; resta l'accesso documentale (l. 241/1990), perché è gestore di pubblico servizio | [V] ([prova](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/tar-lazio-iii-2021-rai-ric-198-2021.pdf)); il numero della sentenza è dal nome del file [da verificare] |
| Consiglio di Stato, sez. VI, n. 2655/2022 e n. 7896/2022 (RAI) | la 2655 (appello sul caso della 7333/2021) dichiara manifestamente infondata la questione di costituzionalità dell'art. 2-bis c. 2 lett. b per le «società in controllo pubblico che hanno emesso strumenti quotati»; la 7896 (istanza del 2019, quando il titolo 2015 era in circolazione) la richiama | 2655 [R] (massima); 7896 [V] testo integrale su copia non istituzionale ([prova](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/analisi-giuridica/cds-vi-7896-2022-eius-20261202.html)) |
| [ANAC, atto di segnalazione n. 3/2020](https://www.anticorruzione.it/documents/91439/cbe018f2-4847-07ee-6be8-2fc43bd46ab8) | l'esclusione delle emittenti di obbligazioni è un difetto di coordinamento: propone di escludere solo le società con azioni quotate | [V] ([prova](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/anac-atto-segnalazione-3-2020.pdf)) |

## Perché alcune società restano escluse e altre no

**Il criterio della circolazione (criterio generale di Fabio del 2/12/2026, lettura [S]).** L'applicazione a ciascuna società è l'esito dell'[analisi giuridica del progetto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (da revisione legale), non una decisione puntuale. La società è «quotata» ai fini dell'art. 2-bis c. 2 lett. b d.lgs. 33/2013 solo se ha in circolazione oggi almeno uno strumento finanziario diverso dalle azioni emesso entro il 31/12/2015 (31/12/2021 per il comparto energetico, art. 52 c. 1-bis d.l. 50/2022) e ammesso, su richiesta dell'emittente, a un mercato regolamentato UE; se tutti quei titoli sono rimborsati restano solo emissioni successive e la società non è più «quotata»: si qualifica per il controllo (c. 2 lett. b se in controllo pubblico, c. 3 se partecipata).

- **Restano escluse** le società che hanno **ancora in circolazione** un titolo emesso entro il termine e quotato su un mercato regolamentato: per queste la lett. p si applica senza dubbi, oggi come nel 2015. Oggi sono Cassa depositi e prestiti, SACE, Alto Garda Servizi, Alperia e Dolomiti Energia.
- **Le riportiamo dentro** quando quei titoli sono **tutti rimborsati** e restano solo emissioni successive: la società non ha più strumenti «emessi al 31 dicembre 2015» sul mercato, e il motivo dell'esclusione (le regole di mercato al posto della trasparenza) non c'è più. Si qualifica allora per il controllo: c. 2 lett. b se è in controllo pubblico, c. 3 se è solo partecipata.
- **Le controllate** seguono la capogruppo: sono escluse come «partecipate da quotata» solo se la capogruppo resta quotata. Si verificano anche i loro titoli.
- **Mercato regolamentato.** Dal codice MIC (ISO 10383, campo MARKET CATEGORY CODE = RMKT) delle sedi in ESMA FIRDS: XLUX (Borsa del Lussemburgo), XMSM (Euronext Dublin MSM), MOTX (MOT) sono regolamentati; EMTF (Euro MTF), XMOT (ExtraMOT), Euronext Dublin GEM, Vienna MTF, EuroTLX no.

**Gli argomenti contrari** (domanda per gli avvocati, [R93](/progetto/raccomandazioni/)). La lettera p usa il passato («hanno emesso, alla data del 31 dicembre 2015»): letta come fatto storico, chi ha emesso resta quotata per sempre; l'art. 26 c. 5-bis TUSP fa salve per le emittenti le esenzioni anche «in virtù della proroga dello strumento finanziario o di successive emissioni effettuate in sostanziale continuità»; il TAR Lazio 7333/2021 ha trattato la RAI come quotata quando il bond del 2015 era già rimborsato (5/2020). Domanda per gli avvocati in R93 [da verificare]. Per questo le richieste alle società «riportate dentro» vanno preparate sapendo che un diniego è possibile, e il blocco «Ambito di applicazione» chiede di motivarlo titolo per titolo. L'[analisi giuridica](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) giudica **più probabile, in giudizio, la lettura come fatto storico** (la sola giurisprudenza, sulla RAI, riguarda un'istanza successiva al rimborso): le società che hanno rimborsato titoli ante-termine restano dentro, ma **con rischio alto di diniego**, e il blocco aggiunge le basi in subordine (art. 2-bis c. 3; art. 35 c. 1 d.lgs. 36/2023).

## Metodo e fonti

1. **Titoli:** ESMA FIRDS per LEI e per ISIN (sede MIC, richiesta dell'emittente, date di ammissione e di fine negoziazione; FIRDS copre gli strumenti attivi dal 3/1/2018, quindi un titolo ante-2016 ancora in circolazione su un mercato UE vi compare per forza), GLEIF per i LEI, ISO 10383 per la natura della sede, poi siti investor relations, final terms, prospetti e bilanci per date di emissione e rimborsi.
2. **Catena di controllo:** fonte primaria (bilancio, statuto, prospetto approvato, legge o DPCM istitutivo, censimento MEF delle partecipazioni). Dove non è stata verificata la scheda lo dice ([R]).
3. **Prove:** ogni documento è archiviato con sha256 in `report/metodo/prove-ambito-soggettivo/` (i bilanci grandi in copia di lavoro, con sha256 in `LAVORO-SHA256SUMS`).
4. **Riproducibilità:** pagina e dati sono generati da `tools/pagina_societa_quotate.py` a partire da `config/ambito_soggettivo.yaml`; l'esito per ente entra nelle [campagne ICT](/progetto/campagne-accesso-civico-ict/) tramite `tools/verifiche/ambito_soggettivo.py`.

## Le società

| società | esito | analisi giuridica (rischio di diniego) | titoli entro il termine ancora in circolazione | livello |
|---|---|---|---|---|
| [Ferrovie dello Stato Italiane S.p.A.](#ferrovie-dello-stato-italiane) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [V] |
| [Trenitalia S.p.A.](#trenitalia) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [V] |
| [Rete Ferroviaria Italiana S.p.A.](#rete-ferroviaria-italiana) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [V] |
| [RAI - Radiotelevisione italiana S.p.A.](#rai) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (molto alto) | nessuno | [R] |
| [Cassa depositi e prestiti S.p.A.](#cassa-depositi-e-prestiti) | fuori: «società quotata» o partecipata da quotata | [esclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) | IT0004124464, IT0004980394 | [V] |
| [Invitalia S.p.A. (Agenzia nazionale per l'attrazione degli investimenti e lo sviluppo d'impresa)](#invitalia) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (medio) | nessuno | [V] |
| [Infratel Italia S.p.A.](#infratel-italia) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (medio) | nessuno | [V] |
| [ANAS S.p.A.](#anas) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [SACE S.p.A.](#sace) | fuori: «società quotata» o partecipata da quotata | [esclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) | XS1182150950 | [V] |
| [ATM - Azienda Trasporti Milanesi S.p.A.](#atm) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (basso) | nessuno | [R] |
| [MM S.p.A.](#mm) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (basso) | nessuno | [R] |
| [SMAT - Società Metropolitana Acque Torino S.p.A.](#smat) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (basso) | nessuno | [R] |
| [CAP Holding S.p.A.](#cap-holding) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (basso) | nessuno | [R] |
| [Veritas S.p.A.](#veritas) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [TPER S.p.A.](#tper) | dentro: l'accesso civico si applica | [inclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (basso) | nessuno | [R] |
| [Alto Garda Servizi S.p.A.](#alto-garda-servizi) | fuori: «società quotata» o partecipata da quotata | [esclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) | IT0005031528 | [V] |
| [SEA - Società Esercizi Aeroportuali S.p.A.](#sea) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [AGSM AIM S.p.A. (oggi MAGIS S.p.A.)](#agsm-aim) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [Alperia S.p.A.](#alperia) | fuori: «società quotata» o partecipata da quotata | [esclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) | XS1540956593, XS1703060746 | [V] |
| [TEA - Territorio Energia Ambiente Mantova S.p.A.](#tea) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [ESTRA S.p.A.](#estra) | dentro: l'accesso civico si applica | [inclusa con rischio alto di diniego](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (alto) | nessuno | [R] |
| [Dolomiti Energia Holding S.p.A.](#dolomiti-energia-holding) | fuori: «società quotata» o partecipata da quotata | [esclusa](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) | IT0004576580 | [R] |

### Ferrovie dello Stato Italiane S.p.A. {#ferrovie-dello-stato-italiane}

Codice fiscale 06359501001. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#ferrovie-dello-stato-italiane`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [V].

100 % MEF. I soli titoli quotati su mercato regolamentato emessi entro il 31/12/2015 (EMTN serie 1 e 2, Irish Stock Exchange, 2013) sono rimborsati nel 2020 e nel 2021; la serie 3 (sottoscritta dalla BEI il 23/12/2015) è regolata il 12/1/2016 ed è rimborsata; i prestiti Eurofima non sono quotati. Restano solo emissioni dal 25/7/2016 (16 serie al 31/12/2025, 6.740 M€). Per il criterio della circolazione non è più «quotata»: società in controllo pubblico (c. 2 lett. b) [S sul criterio; fatti V]. Fino alla 0.1 era esclusa come quotata (ANAC 3/2020, quando le serie 1 e 2 erano in circolazione)

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. titoli ante-2016 rimborsati (2020-2021), emissioni continue sul programma EMTN dal 2016; tesi più probabile in giudizio: «quotata» come fatto storico (TAR Lazio 7333/2021 e Cons. Stato 2655/2022 per la RAI dopo il rimborso; art. 26 c. 5-bis TUSP; FS «emittente strumenti finanziari quotati» per la Corte dei conti 2023).

**Titoli (termine 2015-12-31):** nessuno strumento ante-2016 su mercato regolamentato in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS0954248729 | 2013-07-22 | Euronext Dublin, Main Securities Market (regolamentato) | 2020-07-22 | 2020-07-22 | sì | no | – | [V] |
| XS1004118904 | 2013-12-13 | Euronext Dublin, Main Securities Market (regolamentato) | 2021-12-13 | 2021-12-13 | sì | no | – | [V] |
| XS1339002500 | 2016-01-12 | – | 2025-12-31 | rimborsato | no | no | – | [V] |

Note: XS0954248729: 750 M€ 4,00 %; rimborso dal bilancio FS 2020; XS1004118904: 600 M€ 3,50 %; rimborso dal bilancio FS 2022; XS1339002500: final terms del 23/12/2015, regolamento il 12/1/2016: emesso dopo il termine.

**Prove:** [fs-pagina-emtn-2026-12-02.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/fs-pagina-emtn-2026-12-02.html) (sha256 `4e08b4a63295…`); [fs-final-terms-serie1-2013.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/fs-final-terms-serie1-2013.pdf) (sha256 `6ef18f33970d…`); [fs-final-terms-serie2-2013.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/fs-final-terms-serie2-2013.pdf) (sha256 `de789b5c0f61…`); [fs-final-terms-serie3-2016.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/fs-final-terms-serie3-2016.pdf) (sha256 `157613daf998…`); [fs-annual-report-2015.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/fs-annual-report-2015.pdf) (sha256 `bcbc8e9c939c…`).

### Trenitalia S.p.A. {#trenitalia}

Codice fiscale 05403151003. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#trenitalia`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [V].

controllata al 100 % da FS Italiane, che per il criterio della circolazione non è più «quotata» (titoli ante-2016 rimborsati nel 2020-2021): controllata dal MEF non per il tramite di quotate, c. 2 lett. b [criterio deciso da Fabio, 2/12/2026]; nessuna emissione propria quotata al 31/12/2015 (debito consolidato del gruppo = debito della capogruppo nel bilancio FS 2015) [V]. gestore del trasporto ferroviario passeggeri

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. segue FS: se FS è «quotata», Trenitalia è «partecipata da quotata» non controllata da PA in altro modo.

**Catena di controllo:** Ferrovie dello Stato Italiane S.p.A. (06359501001) 100 % ([fonte](https://www.fsitaliane.it/content/dam/fsitaliane/Documents/investor-relations/relazioni-finanziarie/2026/22.05.2026_REPORT_INTEGRATO_FS2025.pdf))

**Titoli (termine 2015-12-31):** nessuna emissione propria; capogruppo FS non più quotata [V].

**Prove:** [fs-report-integrato-2025-estratto-partecipazioni.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/enti/fs-report-integrato-2025-estratto-partecipazioni.pdf) (sha256 `033b8abb55bc…`).

### Rete Ferroviaria Italiana S.p.A. {#rete-ferroviaria-italiana}

Codice fiscale 01585570581. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#rete-ferroviaria-italiana`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [V].

controllata al 100 % da FS Italiane, che per il criterio della circolazione non è più «quotata» (titoli ante-2016 rimborsati nel 2020-2021): controllata dal MEF non per il tramite di quotate, c. 2 lett. b [criterio deciso da Fabio, 2/12/2026]; nessuna emissione propria quotata al 31/12/2015 (debito consolidato del gruppo = debito della capogruppo nel bilancio FS 2015) [V]. gestore dell'infrastruttura ferroviaria nazionale

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. segue FS; anticorruzione «su base volontaria» (Corte dei conti, RFI 2023): RFI si considera fuori dalla l. 190/2012.

**Catena di controllo:** Ferrovie dello Stato Italiane S.p.A. (06359501001) 100 % ([fonte](https://www.fsitaliane.it/content/dam/fsitaliane/Documents/investor-relations/relazioni-finanziarie/2026/22.05.2026_REPORT_INTEGRATO_FS2025.pdf))

**Titoli (termine 2015-12-31):** nessuna emissione propria; capogruppo FS non più quotata [V].

**Prove:** [fs-report-integrato-2025-estratto-partecipazioni.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/enti/fs-report-integrato-2025-estratto-partecipazioni.pdf) (sha256 `033b8abb55bc…`).

### RAI - Radiotelevisione italiana S.p.A. {#rai}

Codice fiscale 06382641006. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#rai`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

99,56 % MEF. Unico titolo ante-2016: XS1237519571 (28/5/2015, 350 M€, Euronext Dublin MSM, regolamentato), rimborsato a scadenza il 28/5/2020; poi solo emissioni 2019 (rimborsata 12/2024) e 2024 (scad. 2029). Per il criterio della circolazione non è più «quotata»: c. 2 lett. b [S]. ATTENZIONE: TAR Lazio 7333/2021 e Cons. Stato 2655 e 7896/2022 l'hanno trattata come quotata quando il titolo 2015 era già rimborsato: diniego probabile; resta l'accesso documentale come gestore del servizio pubblico

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego molto alto. unico titolo ante-2016 rimborsato il 28/5/2020, ma TAR Lazio 7333/2021 (istanza del 29/10/2020) e Cons. Stato 2655/2022 l'hanno trattata come quotata dopo il rimborso: precedente specifico contrario.

**Titoli (termine 2015-12-31):** nessuno strumento ante-2016 su mercato regolamentato in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1237519571 | 2015-05-28 | Euronext Dublin, Main Securities Market (regolamentato) | 2020-05-28 | 2020-05-28 | sì | no | [rai-esma-firds-XS1237519571-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-esma-firds-XS1237519571-2026.json) (sha256 `35c14704fbb1…`) | [V] |
| XS2089322098 | 2019 | Euronext Dublin, Main Securities Market (regolamentato) | 2024 | 2024 | no | no | [rai-esma-firds-XS2089322098-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-esma-firds-XS2089322098-2026.json) (sha256 `5e9e8f5521e6…`) | [V] |
| XS2844410287 | 2024 | Euronext Dublin, Main Securities Market (regolamentato) | 2029 | – | no | sì | [rai-esma-firds-XS2844410287-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-esma-firds-XS2844410287-2026.json) (sha256 `f03fdc498f5d…`) | [V] |

Note: XS1237519571: 350 M€ 1,5 %; bilancio RAI 2020; FIRDS: fine negoziazione 28/5/2020; XS2089322098: emesso dopo il termine; XS2844410287: emesso dopo il termine.

**Prove:** [rai-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-esma-firds-lei-2026.json) (sha256 `9446c22c27c3…`); [rai-esma-firds-XS1237519571-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-esma-firds-XS1237519571-2026.json) (sha256 `35c14704fbb1…`); [rai-ise-quotazione-2015-mondovisione.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-ise-quotazione-2015-mondovisione.html) (sha256 `d8a378b1755f…`); [rai-admission-notice-2024.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/rai-admission-notice-2024.pdf) (sha256 `4f669e3129d1…`); [tar-lazio-iii-2021-rai-ric-198-2021.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/tar-lazio-iii-2021-rai-ric-198-2021.pdf) (sha256 `38b2aa0ad188…`); [cds-vi-7896-2022-eius-20261202.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/analisi-giuridica/cds-vi-7896-2022-eius-20261202.html) (sha256 `c485ae10a49f…`).

### Cassa depositi e prestiti S.p.A. {#cassa-depositi-e-prestiti}

Codice fiscale 80199230584. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#cassa-depositi-e-prestiti`.

**Esito: fuori: «società quotata» o partecipata da quotata** (art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; tipo `societa-quotata-strumenti`) [V].

82,77 % MEF. Ha ancora in circolazione due titoli EMTN emessi prima del 2016 e ammessi su richiesta dell'emittente al mercato regolamentato della Borsa del Lussemburgo (XLUX): IT0004980394 (11/12/2013, scad. 11/12/2028, 200 M€) e IT0004124464 (31/10/2006, scad. 31/10/2029, 44 M€) [V, FIRDS 29/11/2026 ed elenco attivo su cdp.it]: resta «società quotata» anche per il criterio della circolazione, esclusa con le partecipate controllate tramite CDP; da rivalutare dopo il 31/10/2029 (salvo riacquisti). Nota: quota su mercato regolamentato dal 2005, non dal 2014 come scrive ANAC

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **esclusa**. titoli 2006 e 2013 ancora in circolazione su mercato regolamentato (XLUX): «quotata» per entrambe le letture.

**Titoli (termine 2015-12-31):** ancora in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| IT0004124464 | 2006-10-31 | Borsa del Lussemburgo (regolamentato) | 2029-10-31 | – | sì | sì | [cdp-esma-firds-IT0004124464-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-IT0004124464-2026.json) (sha256 `5f05a7d0da6c…`) | [V] |
| IT0004980394 | 2013-12-11 | Borsa del Lussemburgo (regolamentato) | 2028-12-11 | – | sì | sì | [cdp-esma-firds-IT0004980394-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-IT0004980394-2026.json) (sha256 `a1b5146ca86b…`) | [V] |
| IT0005105488 | 2015-04-09 | Borsa del Lussemburgo (regolamentato) | 2025-04-09 | 2025-04-09 | sì | no | [cdp-esma-firds-IT0005105488-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-IT0005105488-2026.json) (sha256 `740b04135e50…`) | [V] |

Note: IT0004124464: 44 M€ tasso variabile, EMTN; IT0004980394: 200 M€ 4,5 %, EMTN; IT0005105488: 750 M€, scaduto.

**Prove:** [cdp-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-lei-2026.json) (sha256 `d4eee8fe6283…`); [cdp-esma-firds-IT0004980394-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-IT0004980394-2026.json) (sha256 `a1b5146ca86b…`); [cdp-esma-firds-IT0004124464-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-esma-firds-IT0004124464-2026.json) (sha256 `5f05a7d0da6c…`); [cdp-pagina-dip-emtn-2026.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-pagina-dip-emtn-2026.html) (sha256 `b4cc85a77a35…`); [cdp-emtn-base-prospectus-2014.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/cdp-emtn-base-prospectus-2014.pdf) (sha256 `34f1e94cf9c8…`); [anac-atto-segnalazione-3-2020.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/anac-atto-segnalazione-3-2020.pdf) (sha256 `96fddd4e929c…`).

### Invitalia S.p.A. (Agenzia nazionale per l'attrazione degli investimenti e lo sviluppo d'impresa) {#invitalia}

Codice fiscale 05678721001. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#invitalia`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [V].

100 % MEF. Nessun titolo emesso entro il 31/12/2015 (bilancio 2015: «titoli in circolazione» vuota nel 2014 e 2015); primo prestito quotato XS1649668792 del 20/7/2017 (XLUX), deliberato dall'assemblea il 22/12/2016, dopo il 30/6/2016, quindi l'art. 26 c. 5 non si applica; poi XS2530435473 (2022-2025, estinto) e XS3114394995 (2025-2030). Non è «quotata»: c. 2 lett. b [V sui fatti]. Si dichiara esclusa dal 2017 (pagina di Infratel): diniego possibile

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego medio. nessun titolo prima del 2017 e atti di emissione dopo il 30/6/2016: non «quotata» per entrambe le letture; rischio medio perché il gruppo (Infratel) si dichiara escluso.

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1649668792 | 2017-07-20 | Borsa del Lussemburgo (regolamentato) | 2022 | 2022 | no | no | [invitalia-esma-firds-XS1649668792-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-esma-firds-XS1649668792-2026.json) (sha256 `48ac81c95c7d…`) | [V] |
| XS2530435473 | 2022 | Borsa del Lussemburgo (regolamentato) | 2025 | 2025 | no | no | [invitalia-esma-firds-XS2530435473-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-esma-firds-XS2530435473-2026.json) (sha256 `b201de787240…`) | [V] |
| XS3114394995 | 2025 | Borsa del Lussemburgo (regolamentato) | 2030 | – | no | sì | [invitalia-esma-firds-XS3114394995-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-esma-firds-XS3114394995-2026.json) (sha256 `7f71db191e38…`) | [V] |

Note: XS1649668792: primo prestito quotato, deliberato il 22/12/2016; XS2530435473: estinto (comunicato del 18/7/2025); XS3114394995: emesso dopo il termine.

**Prove:** [invitalia-bilancio-2015.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-bilancio-2015.pdf) (sha256 `081babccf7d6…`); [invitalia-cortedeiconti-esercizio2015-p65.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-cortedeiconti-esercizio2015-p65.pdf) (sha256 `6ae8eb3fadff…`); [invitalia-cs-2017-07-19.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-cs-2017-07-19.pdf) (sha256 `93b9c490658e…`); [invitalia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-esma-firds-lei-2026.json) (sha256 `7d2ad4632ee6…`); [invitalia-prospectus-2025.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-prospectus-2025.pdf) (sha256 `54fef4e4185a…`); [infratel-societa-trasparente-20261202.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/infratel-societa-trasparente-20261202.html) (sha256 `ddde2da14d30…`).

### Infratel Italia S.p.A. {#infratel-italia}

Codice fiscale 07791571008. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#infratel-italia`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [V].

c. 2 lett. b [V]. Catena di controllo: Infratel «wholly owned by Invitalia», Invitalia «sole shareholder ... the Ministry of the Economy and Finance» (prospetto Invitalia 2025, fonte primaria; conferma: pagina «chi siamo» di Infratel, «Controllata al 100% da Invitalia», sha256 6d0a8c3f…). Nessuna società della catena è «quotata»: Invitalia non ha titoli emessi entro il 31/12/2015 (scheda Invitalia, criterio_quotate) e Infratel non ha un LEI (GLEIF, 2/12/2026), quindi nessuno strumento proprio su una sede di negoziazione UE. Si dichiara esclusa dal d.lgs. 33/2013 dal luglio 2017 (art. 2-bis c. 2 lett. b e art. 26 TUSP): diniego prevedibile, argomento in R93

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego medio. 100 % Invitalia, non quotata per entrambe le letture; si dichiara esclusa dal 2017: diniego prevedibile, ma infondato.

**Catena di controllo:** Invitalia S.p.A. (05678721001) 100 % ([fonte](https://www.invitalia.it/)) ← Ministero dell'economia e delle finanze 100 % di Invitalia ([fonte](https://www.invitalia.it/))

**Titoli (termine 2015-12-31):** nessun titolo proprio: nessun LEI in GLEIF (2/12/2026); segue la capogruppo Invitalia, non «quotata» [V].

**Prove:** [infratel-gleif-lei-20261202.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/enti/infratel-gleif-lei-20261202.json) (sha256 `46db775daa26…`); [invitalia-prospectus-2025.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/invitalia-prospectus-2025.pdf) (sha256 `54fef4e4185a…`); [infratel-societa-trasparente-20261202.html](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/infratel-societa-trasparente-20261202.html) (sha256 `ddde2da14d30…`).

### ANAS S.p.A. {#anas}

Codice fiscale 80208450587. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#anas`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

nel Gruppo FS dal 18/1/2018: ANAC (3/2020) la riteneva esclusa come partecipata di FS quotata; con FS non più quotata per il criterio della circolazione è controllata da PA non per il tramite di quotate (c. 2 lett. b) [S]. Emissioni proprie quotate al 31/12/2015: nessuna evidenza (Corte dei conti sull'esercizio 2015; bilancio 2024) [R, da verificare sul bilancio ANAS 2015]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. segue FS; ANAC 3/2020 la dice esclusa dal d.lgs. 33/2013; nessuna emissione propria quotata ante-2016 trovata [R].

**Catena di controllo:** Ferrovie dello Stato Italiane S.p.A. (06359501001) 100 % ([fonte](https://www.fsitaliane.it/content/dam/fsitaliane/Documents/investor-relations/relazioni-finanziarie/2026/22.05.2026_REPORT_INTEGRATO_FS2025.pdf))

**Titoli (termine 2015-12-31):** nessuna evidenza di emissioni proprie [da verificare] [R].

**Prove:** [fs-report-integrato-2025-estratto-partecipazioni.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/enti/fs-report-integrato-2025-estratto-partecipazioni.pdf) (sha256 `033b8abb55bc…`); [anac-atto-segnalazione-3-2020.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/anac-atto-segnalazione-3-2020.pdf) (sha256 `96fddd4e929c…`).

### SACE S.p.A. {#sace}

Codice fiscale 05804521002. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#sace`.

**Esito: fuori: «società quotata» o partecipata da quotata** (art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; tipo `societa-quotata-strumenti`) [V].

100 % MEF. Subordinato perpetuo XS1182150950 (500 M€, emesso 2/2015) ammesso su richiesta dell'emittente al mercato regolamentato della Borsa del Lussemburgo (XLUX) dal 10/2/2015, senza fine negoziazione; il richiamo di 2/2025 risulta non esercitato (cedola ricalcolata, record FIRDS del 14/2/2025) [V FIRDS; avviso ufficiale da verificare]; Corte dei conti: passività subordinate 493,5 M€ al 31/12/2024. Resta «società quotata»

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **esclusa**. perpetuo 2015 in circolazione su XLUX: «quotata» per entrambe le letture.

**Titoli (termine 2015-12-31):** ancora in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1182150950 | 2015-02-10 | Borsa del Lussemburgo (regolamentato) | perpetuo | – | sì | sì | [sace-esma-firds-XS1182150950-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/sace-esma-firds-XS1182150950-2026.json) (sha256 `d7db89de3835…`) | [V] |

Note: XS1182150950: 500 M€ subordinato perpetuo 3,875 % poi reset; mancato richiamo dedotto da FIRDS.

**Prove:** [sace-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/sace-esma-firds-lei-2026.json) (sha256 `ab8bd4835b4a…`); [sace-esma-firds-XS1182150950-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/sace-esma-firds-XS1182150950-2026.json) (sha256 `d7db89de3835…`).

### ATM - Azienda Trasporti Milanesi S.p.A. {#atm}

Codice fiscale 97230720159. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#atm`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

100 % Comune di Milano [R]. Primo prestito quotato XS1653969953 dell'8/8/2017 (ISE regolamentato, scad. 2024); al 31/12/2016 prestiti obbligazionari a zero: mai «quotata» per la lett. p (resta il tema art. 26 c. 5, transitorio)

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego basso. primo titolo nel 2017.

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1653969953 | 2017 | – | 2024 | 2024 | no | no | – | [V] |

Note: XS1653969953: unico titolo: emesso dopo il termine.

**Prove:** atm-bilancio-2017.pdf (sha256 `22f8667dccc8…`).

### MM S.p.A. {#mm}

Codice fiscale 01742310152. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#mm`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

100 % Comune di Milano [R]. Project bond idrico 100 M€ (IT0005225898 [R]), dicembre 2016, Euronext Dublin regolamentato, scad. 2035: emesso dopo il 31/12/2015

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego basso. primo titolo a fine 2016 [R].

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [R].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| IT0005225898 | 2016-12 | – | 2035 | – | no | sì | – | [R] |

Note: IT0005225898: da stampa specializzata [R].

### SMAT - Società Metropolitana Acque Torino S.p.A. {#smat}

Codice fiscale 07937540016. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#smat`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comuni della Città metropolitana di Torino [R]. Bond 135 M€ 1,95 % del 2017 su ISE regolamentato (ISIN da verificare): emesso dopo il 31/12/2015

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego basso. primo titolo nel 2017 [R].

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [R] [R].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| – | 2017 | – | – | – | no | ? | – | [R] |

Note: senza ISIN: bond 135 M€; ISIN da verificare.

### CAP Holding S.p.A. {#cap-holding}

Codice fiscale 13187590156. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#cap-holding`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comuni della Città metropolitana di Milano [R]. Il bond 2005 IT0003853568 è «ordinario e non quotato» (ultima rata 2019); primo quotato XS1656754873 del 2/8/2017 (ISE MSM): mai «quotata» per la lett. p; la società invoca l'art. 26 c. 5 (atti comunicati alla Corte dei conti il 21/11/2016), regime transitorio [S]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego basso. bond 2005 non quotato; primo quotato nel 2017.

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| IT0003853568 | 2005 | – | – | – | sì | ? | – | [V] |
| XS1656754873 | 2017 | – | 2024 | 2024 | no | no | – | [V] |

Note: IT0003853568: non quotato: non rileva per la lett. p; XS1656754873: emesso dopo il termine.

**Prove:** cap-bilancio-consolidato-2015.pdf (sha256 `490e90f134f9…`); cap-bilancio-consolidato-2017.pdf (sha256 `7aa6ec811e9a…`).

### Veritas S.p.A. {#veritas}

Codice fiscale 03341820276. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#veritas`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comuni del bacino veneziano [R]. Bond 100 M€ 4,25 % di novembre 2014 sull'ISE Main Securities Market (regolamentato), rimborsato il 14/5/2021; dopo solo il SLB 2020 (scad. 2027). La società si dichiara «quotata» per la lett. p e invoca la continuità delle emissioni (art. 26 c. 5-bis): per il criterio della circolazione non lo è più [S]; diniego probabile

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. bond 2014 su mercato regolamentato rimborsato nel 2021; si dichiara quotata per continuità (art. 26 c. 5-bis).

**Titoli (termine 2015-12-31):** ante-2016 su regolamentato, tutti rimborsati [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| – | 2014-11 | – | – | 2021-05-14 | sì | no | – | [V] |
| – | 2020-12 | – | 2027 | – | no | sì | – | [V] |

Note: senza ISIN: 100 M€; ISIN da verificare [R]; senza ISIN: sustainability-linked bond, emesso dopo il termine.

**Prove:** veritas-bilancio-2016.pdf (sha256 `80f9cc0eef4b…`); veritas-bilancio-2020.pdf (sha256 `4964084d6966…`).

### TPER S.p.A. {#tper}

Codice fiscale 03182161202. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#tper`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Regione Emilia-Romagna 46 %, Comune di Bologna 30 % e altri enti [R]: controllo pubblico congiunto (la società si dice «non di controllo») [S]. Primo bond 15/9/2017 (ISE MSM): mai «quotata» per la lett. p; invoca l'art. 26 c. 5

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa**, rischio di diniego basso. primo titolo nel 2017.

**Titoli (termine 2015-12-31):** mai emessi strumenti quotati prima del 2016 [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| – | 2017 | – | 2024 | 2024 | no | no | – | [V] |
| – | 2024 | – | 2029 | – | no | sì | – | [V] |

Note: senza ISIN: 95 M€; ISIN non riportato; senza ISIN: 100 M€; ISIN non riportato.

**Prove:** tper-bilancio-2018.pdf (sha256 `0fbf5831f88e…`).

### Alto Garda Servizi S.p.A. {#alto-garda-servizi}

Codice fiscale 01581060223. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#alto-garda-servizi`.

**Esito: fuori: «società quotata» o partecipata da quotata** (art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; tipo `societa-quotata-strumenti`) [V].

IT0005031528 emesso il 15/7/2014 e ammesso al mercato regolamentato WBAH della Borsa di Vienna, in FIRDS con scadenza 30/6/2033: ancora in circolazione, resta «quotata»

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **esclusa**. titolo 2014 su mercato regolamentato (Vienna) in circolazione fino al 2033.

**Titoli (termine 2015-12-31 (31/12/2021 se comparto energetico)):** ancora in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| IT0005031528 | 2014 | Borsa di Vienna, Amtlicher Handel (regolamentato) | 2033 | – | sì | sì | [altogardaservizi-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/altogardaservizi-esma-firds-lei-2026.json) (sha256 `85a434fb9036…`) | [V] |

Note: IT0005031528: Borsa di Vienna, mercato regolamentato.

**Prove:** [altogardaservizi-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/altogardaservizi-esma-firds-lei-2026.json) (sha256 `85a434fb9036…`); [altogardaservizi-comunicato-bilancio-2019.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/altogardaservizi-comunicato-bilancio-2019.pdf) (sha256 `421c635f9272…`); [altogardaservizi-comunicato-assemblea-2026.pdf](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/altogardaservizi-comunicato-assemblea-2026.pdf) (sha256 `52f03a3ad452…`).

### SEA - Società Esercizi Aeroportuali S.p.A. {#sea}

Codice fiscale 00826040156. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#sea`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comune di Milano 54,8 % [R]. Bond 300 M€ 3,125 % del 17/4/2014 su ISE regolamentato (XS1059994373 [R]), rimborsato ad aprile 2021; dopo solo emissioni 10/2020 (scad. 10/2025) e 1/2025 (scad. 2032), fatte per mantenere la qualifica di EIP: per il criterio della circolazione non è più «quotata» [S]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. bond 2014 su mercato regolamentato rimborsato nel 2021; emissioni successive.

**Titoli (termine 2015-12-31):** ante-2016 su regolamentato, tutti rimborsati [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1059994373 | 2014-04-17 | Euronext Dublin, Main Securities Market (regolamentato) | 2021-04-17 | 2021-04 | sì | no | – | [R] |
| XS2238279181 | 2020-10 | – | 2025-10 | 2025-10 | no | no | – | [R] |
| XS2968570684 | 2025-01 | – | 2032 | – | no | sì | – | [R] |

Note: XS1059994373: 300 M€ 3,125 %; ISIN [R]; rimborso dal bilancio SEA 2021; XS2238279181: emesso dopo il termine; XS2968570684: emesso dopo il termine.

**Prove:** sea-bilancio-2021.pdf (sha256 `9dd363a0391e…`).

### AGSM AIM S.p.A. (oggi MAGIS S.p.A.) {#agsm-aim}

Codice fiscale 00215120239. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#agsm-aim`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comuni di Verona e Vicenza [R]. Comparto energetico: termine 31/12/2021. Titoli entro il termine su XMSM: XS1683476268 (2017) e XS1878280749 (2018), entrambi scaduti il 20/9/2024 (rimborso dedotto dalla scadenza); dopo solo il green bond XS2856134858 (8/2024-2031): non più «quotata» [S]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. energia (termine 31/12/2021): titoli 2017-2018 su XMSM scaduti nel 2024.

**Titoli (termine 2021-12-31 (comparto energetico)):** entro il 31/12/2021 su regolamentato, tutti scaduti [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1683476268 | 2017 | Euronext Dublin, Main Securities Market (regolamentato) | 2024-09-20 | 2024-09-20 | sì | no | [agsmaim-magis-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/agsmaim-magis-esma-firds-lei-2026.json) (sha256 `fd82f5c5ee0f…`) | [V] |
| XS1878280749 | 2018 | Euronext Dublin, Main Securities Market (regolamentato) | 2024-09-20 | 2024-09-20 | sì | no | [agsmaim-magis-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/agsmaim-magis-esma-firds-lei-2026.json) (sha256 `fd82f5c5ee0f…`) | [V] |
| XS2856134858 | 2024-08 | – | 2031 | – | no | sì | [agsmaim-magis-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/agsmaim-magis-esma-firds-lei-2026.json) (sha256 `fd82f5c5ee0f…`) | [V] |

Note: XS1683476268: comparto energetico (termine 31/12/2021); rimborso dedotto dalla scadenza; XS1878280749: comparto energetico; rimborso dedotto dalla scadenza; XS2856134858: green bond, emesso dopo il termine.

**Prove:** [agsmaim-magis-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/agsmaim-magis-esma-firds-lei-2026.json) (sha256 `fd82f5c5ee0f…`).

### Alperia S.p.A. {#alperia}

Codice fiscale 02858310218. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#alperia`.

**Esito: fuori: «società quotata» o partecipata da quotata** (art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; tipo `societa-quotata-strumenti`) [V].

Provincia di Bolzano e Comuni [R]. Comparto energetico, termine 31/12/2021: su XMSM restano in circolazione XS1540956593 (23/12/2016-23/12/2026) e XS1703060746 (18/10/2017-18/10/2027): resta «quotata» fino al rimborso del 2027. Nessun titolo prima del 2016 (primo bond 30/6/2016)

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **esclusa**. energia: titoli 2016 e 2017 su XMSM in circolazione fino al 2026 e al 2027.

**Titoli (termine 2021-12-31 (comparto energetico)):** entro il 31/12/2021 su regolamentato, ancora in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1540956593 | 2016-12-23 | Euronext Dublin, Main Securities Market (regolamentato) | 2026-12-23 | – | sì | sì | [alperia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/alperia-esma-firds-lei-2026.json) (sha256 `214f438ad884…`) | [V] |
| XS1703060746 | 2017-10-18 | Euronext Dublin, Main Securities Market (regolamentato) | 2027-10-18 | – | sì | sì | [alperia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/alperia-esma-firds-lei-2026.json) (sha256 `214f438ad884…`) | [V] |

Note: XS1540956593: comparto energetico (termine 31/12/2021); XS1703060746: comparto energetico.

**Prove:** [alperia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/alperia-esma-firds-lei-2026.json) (sha256 `214f438ad884…`); alperia-bilancio-2016.pdf (sha256 `948529dae4d4…`).

### TEA - Territorio Energia Ambiente Mantova S.p.A. {#tea}

Codice fiscale 01838280202. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#tea`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

Comuni del Mantovano [R]. Comparto energetico, termine 31/12/2021: XS1608363690 (XMSM dal 7/6/2017, scad. 7/12/2025, rimborso non verificato); dopo XS3248228523 (12/2025-2030): non più «quotata» [S; rimborso R]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. energia: titolo 2017 su XMSM scaduto nel 2025 [rimborso R].

**Titoli (termine 2021-12-31 (comparto energetico)):** entro il 31/12/2021 su regolamentato, scaduti [rimborso da verificare] [R].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1608363690 | 2017-06-07 | Euronext Dublin, Main Securities Market (regolamentato) | 2025-12-07 | 2025-12-07 [da verificare] | sì | no | [teamantova-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/teamantova-esma-firds-lei-2026.json) (sha256 `5c51da0ec7c4…`) | [R] |
| XS3248228523 | 2025-12 | – | 2030 | – | no | sì | [teamantova-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/teamantova-esma-firds-lei-2026.json) (sha256 `5c51da0ec7c4…`) | [V] |

Note: XS1608363690: comparto energetico; rimborso dedotto dalla scadenza; XS3248228523: emesso dopo il termine.

**Prove:** [teamantova-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/teamantova-esma-firds-lei-2026.json) (sha256 `5c51da0ec7c4…`).

### ESTRA S.p.A. {#estra}

Codice fiscale 02149060978. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#estra`.

**Esito: dentro: l'accesso civico si applica** (art. 2-bis c. 2 lett. b; tipo `societa-controllo-pubblico`) [R].

soci pubblici toscani (Coingas, Intesa, Multiservizi) [R]. Il bond 2015 XS1258827069 era sul Global Exchange Market di Dublino (MTF); comparto energetico, termine 31/12/2021: XS1521807724 (XMSM, 2016-28/11/2023) scaduto; dopo XS2464501886 (XMSM 2022-2027) e un titolo su Vienna MTF: non più «quotata» [S; rimborso R]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **inclusa con rischio alto di diniego**, rischio di diniego alto. energia: titolo 2016 su XMSM scaduto nel 2023 [rimborso R].

**Titoli (termine 2021-12-31 (comparto energetico)):** entro il 31/12/2021 su regolamentato, scaduti [rimborso da verificare] [R].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| XS1258827069 | 2015 | Euronext Dublin GEM | – | – | sì | ? | [estra-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/estra-esma-firds-lei-2026.json) (sha256 `57b7a1250dcf…`) | [V] |
| XS1521807724 | 2016 | Euronext Dublin, Main Securities Market (regolamentato) | 2023-11-28 | 2023-11-28 [da verificare] | sì | no | [estra-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/estra-esma-firds-lei-2026.json) (sha256 `57b7a1250dcf…`) | [R] |
| XS2464501886 | 2022 | Euronext Dublin, Main Securities Market (regolamentato) | 2027 | – | no | sì | [estra-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/estra-esma-firds-lei-2026.json) (sha256 `57b7a1250dcf…`) | [V] |

Note: XS1258827069: MTF, non mercato regolamentato: non rileva; XS1521807724: comparto energetico; rimborso dedotto dalla scadenza; XS2464501886: emesso dopo il termine del 31/12/2021.

**Prove:** [estra-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/estra-esma-firds-lei-2026.json) (sha256 `57b7a1250dcf…`).

### Dolomiti Energia Holding S.p.A. {#dolomiti-energia-holding}

Codice fiscale 01614640223. Scheda versione 0.6 del 2026-12-02 (regole sha256 `dcf9b8189e98…`). URL da citare: `https://analisi-spesa-ict.mxmap.it/progetto/societa-quotate-obbligazioni/#dolomiti-energia-holding`.

**Esito: fuori: «società quotata» o partecipata da quotata** (art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; tipo `societa-quotata-strumenti`) [R].

Comparto energetico, termine 31/12/2021: IT0004576580 (subordinated FRN 5,05 M€, ammesso a XMSM il 14/7/2017, scad. 1/8/2029) è in circolazione: resta «quotata». Data di emissione e quotazione prima del 2017 [da verificare]

**Analisi giuridica del progetto** ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): **esclusa**. energia: titolo su XMSM in circolazione fino al 2029.

**Titoli (termine 2021-12-31 (comparto energetico)):** entro il 31/12/2021 su regolamentato, ancora in circolazione [V].

| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |
|---|---|---|---|---|---|---|---|---|
| IT0004576580 | [da verificare] | Euronext Dublin, Main Securities Market (regolamentato) | 2029-08-01 | – | sì | sì | [dolomitienergia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/dolomitienergia-esma-firds-lei-2026.json) (sha256 `b40783c944f3…`) | [R] |
| IT0005669400 | 2025-10 | – | – | – | no | sì | [dolomitienergia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/dolomitienergia-esma-firds-lei-2026.json) (sha256 `b40783c944f3…`) | [V] |

Note: IT0004576580: subordinated FRN 5,05 M€, ammesso a XMSM il 14/7/2017; IT0005669400: emesso dopo il termine.

**Prove:** [dolomitienergia-esma-firds-lei-2026.json](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/report/metodo/prove-ambito-soggettivo/obbligazioni/dolomitienergia-esma-firds-lei-2026.json) (sha256 `b40783c944f3…`).

## Registro delle revisioni

| versione | data | modifiche |
|---|---|---|
| 0.3 | 2/12/2026 | analisi giuridica del progetto (rendiconto /rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/): per ogni scheda conclusione (inclusa, inclusa con rischio alto, esclusa) e rischio di diniego; nel blocco «Ambito di applicazione» delle società a rischio alto le basi in subordine (art. 2-bis c. 3 d.lgs. 33/2013, art. 35 c. 1 d.lgs. 36/2023); Cons. Stato 7896/2022 letta per intero, d.l. 50/2022 art. 52 c. 1-bis sul testo (#86) |
| 0.2 | 2/12/2026 | regola della capogruppo con catena provata (controllate del Gruppo FS dal bilancio consolidato FS 2025, identità del cf da GLEIF) e pagina indice dei dati aperti (#86) |
| 0.1 | 2/12/2026 | prima versione: quadro normativo, criterio della circolazione, una scheda per ognuna delle 22 società verificate con catena di controllo, tabella dei titoli e prove con sha256; dati aperti ambito.json, ambito.csv, titoli.csv con schema (#86) |
