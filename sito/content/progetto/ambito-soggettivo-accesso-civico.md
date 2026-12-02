---
title: "A chi si può chiedere: l'ambito soggettivo dell'accesso civico"
date: 2026-12-02
description: "Quali stazioni appaltanti sono tenute all'accesso civico generalizzato e quali no (società quotate, Gruppo FS, RAI, CDP, gestori, partecipate), con le norme, la giurisprudenza e la conseguenza per le campagne sulla spesa ICT. Versione 0.1, proposta per Fabio."
weight: 48
gruppo: documenti
---

**Stato: versione 0.1 (2/12/2026), #86. Analisi giuridica nostra, proposta per Fabio: non è un parere legale.** Ogni affermazione porta il livello **[V]** (verificata da noi sul testo della fonte primaria, con sha256 quando l'abbiamo archiviata) o **[R]** (riferita da una fonte secondaria o da un dataset, da verificare). Le nostre interpretazioni sono marcate **[S]**.

Regole leggibili dalla macchina: [`config/ambito_soggettivo.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/ambito_soggettivo.yaml). Tabella per ente: [`dati/ambito-soggettivo/enti.csv`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/dati/ambito-soggettivo/enti.csv), rigenerata da `python3 tools/verifiche/ambito_soggettivo.py` dagli scarti delle [campagne ICT](/progetto/campagne-accesso-civico-ict/). Prove archiviate: `report/metodo/prove-ambito-soggettivo/` (SHA256SUMS).

## In breve

- **Ferrovie dello Stato, Trenitalia e RFI non sono tenute all'accesso civico generalizzato.** Il motivo è nella legge. L'art. 2-bis c. 2 lett. b d.lgs. 33/2013 esclude le «società quotate come definite dall'articolo 2, comma 1, lettera p)» del TUSP, «nonché ... le società da esse partecipate, salvo che queste ultime siano, non per il tramite di società quotate, controllate o partecipate da amministrazioni pubbliche» [V]. Per l'art. 2 c. 1 lett. p del TUSP (d.lgs. 175/2016) è quotata anche la società che ha emesso **entro il 31/12/2015** strumenti finanziari diversi dalle azioni quotati in mercati regolamentati [V]. FS Italiane emette obbligazioni sul mercato regolamentato di Dublino dal 2013 [V: ANAC, atto di segnalazione 3/2020, p. 4]. Trenitalia, RFI e le altre società del gruppo (ANAS compresa) sono controllate dal MEF solo per il tramite di FS, quindi sono escluse anche loro. ANAC lo scrive per ANAS: resta esclusa «sia per quanto riguarda gli obblighi di pubblicazione che per quanto attiene alla disciplina dell'accesso civico cd. generalizzato» [V]. **Escluse dalle campagne**, come già fanno.
- **RAI e CDP:** stessa causa (obbligazioni quotate prima del 2016). Sulla RAI c'è giurisprudenza: TAR Lazio sez. III n. 7333/2021 [V] e Consiglio di Stato sez. VI n. 2655/2022 e n. 7896/2022 [R]. **Escluse.**
- **Invitalia** ha emesso il primo prestito quotato **il 20/7/2017** [V, dichiarazione di Infratel]. Questo è dopo la data della definizione. Secondo il testo non sarebbe quindi «quotata», ma si considera esclusa. **Incerta**: serve una decisione, e la stessa decisione vale per **Infratel**, sua controllata.
- **ANCI** (associazione di Comuni, art. 1 c. 2 d.lgs. 165/2001) e **Autostrade dello Stato** (in house del MIT, 100 % MEF) sono **tenute**. Lo sono anche ISMEA e i consorzi di bonifica (enti pubblici economici, art. 2-bis c. 2 lett. a), che le campagne oggi scartano.
- **Gestori privati e partecipate di minoranza:** l'accesso civico si applica, ma solo per l'«attività di pubblico interesse» (art. 2-bis c. 3). Le campagne oggi li scartano tutti: **proposta [S]**: includerli con richieste limitate ai contratti strumentali al servizio pubblico.

## 1. Il quadro normativo

| norma | cosa dice per il nostro problema | livello |
|---|---|---|
| d.lgs. 33/2013, art. 2-bis c. 1 | trasparenza e accesso civico integrali per le pubbliche amministrazioni dell'art. 1 c. 2 d.lgs. 165/2001, comprese le autorità portuali e indipendenti | [V] |
| art. 2-bis c. 2 | «in quanto compatibile»: a) enti pubblici economici e ordini professionali; b) società in controllo pubblico (TUSP art. 2 lett. m), **escluse le quotate (lett. p) e le società da esse partecipate**, salvo che siano controllate o partecipate da PA non per il tramite di quotate; c) associazioni, fondazioni ed enti privati con bilancio > 500.000 €, finanziati in modo maggioritario da PA per due esercizi consecutivi nell'ultimo triennio e con l'intero organo di amministrazione o di indirizzo designato da PA | [V] |
| art. 2-bis c. 3 | «in quanto compatibile, limitatamente ai dati e ai documenti inerenti all'attività di pubblico interesse»: società in partecipazione pubblica e associazioni, fondazioni ed enti privati con bilancio > 500.000 € che esercitano funzioni amministrative, producono beni e servizi per PA o gestiscono servizi pubblici | [V] |
| d.lgs. 175/2016 (TUSP), art. 2 c. 1 | a) amministrazioni pubbliche (art. 1 c. 2 d.lgs. 165/2001, enti pubblici economici, autorità di sistema portuale); b) controllo = art. 2359 c.c.; m) società a controllo pubblico; n) società a partecipazione pubblica; **p) società quotate: azioni quotate in mercati regolamentati, oppure strumenti diversi dalle azioni quotati in mercati regolamentati emessi al 31/12/2015** | [V] |
| TUSP art. 26 c. 5 | per dodici mesi dall'entrata in vigore il TUSP non si applica alle società che entro il 30/6/2016 avevano adottato atti per emettere strumenti quotati. È un esonero transitorio dal TUSP: non cambia la definizione della lett. p a cui rinvia l'art. 2-bis [S] | [V] testo, [S] lettura |
| ANAC, delibera 1134/2017 (Linee guida per società ed enti controllati e partecipati) | espunge la parte sulle quotate, rinviata a un approfondimento con MEF e CONSOB; legge il c. 3 in modo estensivo, includendo anche società interamente private che svolgono attività di pubblico interesse (§§ 2.3.1, 2.3.3); per le controllate che operano anche sul mercato, trasparenza e accesso generalizzato solo per l'attività di pubblico interesse (§ 3.1.3) | [V] dalla Relazione AIR (sha256 `8d5b8c0d…`); paragrafi delle LG [R] |
| ANAC, atto di segnalazione n. 3 del 1/7/2020 | l'esclusione delle emittenti di obbligazioni è un «non perfetto coordinamento tra normative»; cita CDP (Lussemburgo, dal 2014), FS (Dublino, dal 2013), ANAS; propone di escludere solo le società con azioni quotate e di portare le altre nel c. 2 o nel c. 3 | [V] (sha256 `96fddd4e…`) |
| d.lgs. 36/2023, art. 35 c. 1 | le stazioni appaltanti assicurano l'accesso agli atti di gara ed esecuzione «ai sensi degli articoli 3-bis e 22 e seguenti della legge 7 agosto 1990, n. 241 e degli articoli 5 e 5-bis del decreto legislativo 14 marzo 2013, n. 33» | [V]; se questo rinvio estenda l'accesso generalizzato alle stazioni appaltanti escluse dall'art. 2-bis: [da verificare] |
| l. 241/1990, art. 22 c. 1 lett. e, art. 23 | accesso documentale anche verso soggetti di diritto privato «limitatamente alla loro attività di pubblico interesse» e verso i gestori di pubblici servizi; serve un interesse diretto, concreto e attuale | [V] |

**Perché queste società hanno CIG in BDNCP pur senza accesso civico.** Il codice dei contratti si applica per una ragione diversa dalla trasparenza: il soggetto è un'amministrazione aggiudicatrice, un organismo di diritto pubblico o un'impresa pubblica nei settori speciali (trasporti, energia, acqua, poste). Per questo FS, Trenitalia, RFI, ANAS, RAI, ENAV, Poste e le multiutility hanno CIG e trasmettono i dati alla BDNCP, ma per l'art. 2-bis non sono tenute all'accesso civico. Le due cose non coincidono: è la lacuna che la [R93](/progetto/raccomandazioni/) chiede di chiudere.

**Giurisprudenza.**
- TAR Lazio, Roma, sez. III, sent. n. 7333/2021 (ric. 198/2021) [V, sha256 `38b2aa0a…`]. La RAI emette strumenti finanziari quotati dal 28/5/2015, quindi è «società quotata» e l'accesso civico a dati e informazioni è inammissibile. L'accesso documentale resta, perché la RAI è gestore di pubblico servizio (art. 23 l. 241/1990), ed è accolto in parte. Il TAR richiama la propria sentenza 3/3/2021 n. 2607 e il parere del Consiglio di Stato n. 1257/2017: le quotate hanno un sistema di obblighi, controlli e sanzioni autonomo.
- Consiglio di Stato, sez. VI, 12/9/2022 n. 7896 [R, letta su eius.it]. Richiama la sez. VI, 11/4/2022 n. 2655: l'art. 2-bis esprime la volontà di sottrarre all'accesso civico le società in controllo pubblico quotate come la RAI.
- TAR Lazio, 2022 [R, massima di codiceappalti.it; numero da verificare]: l'accesso civico generalizzato non si applica alle quotate nemmeno ai sensi del c. 3.

## 2. Tabella: tipo di soggetto, norme, conseguenza per le campagne

Abbreviazioni: ACS = accesso civico semplice (art. 5 c. 1); ACG = accesso civico generalizzato (art. 5 c. 2); doc. = accesso documentale (l. 241/1990).

| tipo di soggetto | base | trasparenza | ACS / ACG | doc. | codice contratti (CIG) | campagne |
|---|---|---|---|---|---|---|
| pubblica amministrazione (anche consorzi e associazioni di Comuni) | 2-bis c. 1 | integrale | sì / sì | sì | amministrazione aggiudicatrice | **includere** [V] |
| articolazione di una PA con codice fiscale proprio (comandi, dipartimenti) | 2-bis c. 1 tramite l'ente | dell'ente | sì / sì | sì | stazione appaltante | **includere, verso l'ente di appartenenza** [R] |
| ente pubblico economico, ordine professionale (consorzi di bonifica, ISMEA) | c. 2 lett. a | in quanto compatibile | sì / sì | sì | amm. aggiudicatrice / organismo di diritto pubblico | **includere** [V] (natura del singolo ente [R]) |
| società in controllo pubblico, anche indiretto, non tramite quotate | c. 2 lett. b | in quanto compatibile | sì / sì | sì | organismo di diritto pubblico o impresa pubblica | **includere** [V] |
| ente privato in controllo pubblico (bilancio, finanziamento, organi designati da PA) | c. 2 lett. c | in quanto compatibile | sì / sì | sì | se organismo di diritto pubblico | **includere** [V] |
| società con azioni quotate (ENAV, Poste, Hera, Acea, Terna, Rai Way) | c. 2 lett. b, esclusione | no | no / no | sì se gestore, con interesse qualificato | impresa pubblica o organismo di diritto pubblico | **escludere**; via alternativa [V] |
| emittente di strumenti quotati entro il 31/12/2015 (FS, CDP, RAI) | c. 2 lett. b, esclusione; TUSP lett. p | no | no / no (anche c. 3, TAR Lazio 2022 [R]) | sì se gestore (TAR 7333/2021) | impresa pubblica o organismo di diritto pubblico | **escludere**; via alternativa [V] |
| partecipata da una quotata, non controllata da PA in altro modo (Trenitalia, RFI, ANAS, FSTechnology, Busitalia, Trenord, e-distribuzione, Autostrade per l'Italia) | c. 2 lett. b, esclusione | no | no / no | sì se gestore | impresa pubblica (settori speciali) o organismo di diritto pubblico | **escludere**; via alternativa [V] per il gruppo FS, [R] per gli altri |
| flag MEF «emittente strumenti quotati» senza data o mercato provati (Invitalia, ATM, MM, CAP, SMAT, Veritas, ADR, SACE…) | TUSP lett. p (requisito della data) | dipende | incerto | sì | come controllo pubblico | **incerto**: verificare data e mercato della prima emissione [R] |
| partecipata di minoranza non quotata | c. 3 | solo pubblico interesse | sì / sì, solo per l'attività di pubblico interesse | sì, stesso limite | dipende | **includere solo per l'attività di pubblico interesse** [V] norma, [S] applicazione |
| gestore privato, fondazione o associazione con bilancio > 500.000 € (fondazioni ITS, Croce Rossa Italiana, gestori aeroportuali privati) | c. 3, secondo periodo; LG 1134 | solo pubblico interesse | sì / sì, stesso limite | sì (artt. 22-23) | se organismo di diritto pubblico o ente aggiudicatore | **includere solo per l'attività di pubblico interesse** [V] norma, [S] applicazione |
| natura o controllo non determinabili con IndicePA, MEF e indicepa-expand | – | ? | ? | ? | stazione appaltante | **incerto**: visura o statuto [R] |
| cessato senza successore | – | – | – | verso chi ha l'archivio | CIG storici | **escludere**; cercare il successore |

**Vie alternative per gli esclusi** (proposte [S]):
1. **Accesso documentale** (artt. 22-25 l. 241/1990): i gestori di pubblici servizi vi sono tenuti (TAR 7333/2021 per la RAI). Serve però un interesse diretto, concreto e attuale. Un'associazione che chiede per analisi civica difficilmente lo ha: va valutato caso per caso, non in campagna.
2. **Accesso civico verso l'amministrazione vigilante o affidante**, per i documenti che detiene: contratti di programma RFI-MIT, contratti di servizio regionali di Trenitalia, convenzioni MEF-RAI. Non arriva ai singoli CIG ICT.
3. **Dati BDNCP e pubblicazione per art. 28 d.lgs. 36/2023**: valgono per tutte le stazioni appaltanti. Si usano per l'imbuto, senza richiesta.
4. **Prova pilota sull'art. 35 c. 1 d.lgs. 36/2023**: poche richieste di accesso agli atti di gara, per esempio 3 CIG ICT di RFI e Trenitalia, citando il rinvio agli artt. 5 e 5-bis. Servono a vedere se il rinvio regge [S, decisione di Fabio].

## 3. I soggetti chiesti da Fabio

| soggetto | qualificazione | esito | fonti |
|---|---|---|---|
| **Ferrovie dello Stato Italiane S.p.A.** | 100 % MEF; obbligazioni sul mercato regolamentato di Dublino dal 2013, quindi «società quotata» (TUSP lett. p) | **escludere** [V] | art. 2-bis c. 2 lett. b; TUSP art. 2 lett. p; ANAC 3/2020 p. 4 |
| **Trenitalia S.p.A.**, **RFI S.p.A.** (e FSTechnology, Busitalia, Italferr, Ferservizi, Grandi Stazioni Rail) | controllate da FS (quotata), nessun controllo pubblico diretto: «società da esse partecipate» | **escludere** [V] (gruppo [R] per le minori); accesso documentale come gestori; contratti di servizio e di programma presso MIT e Regioni | art. 2-bis c. 2 lett. b ultimo periodo; ANAC 3/2020 (caso ANAS) |
| **ANAS S.p.A.** | nel gruppo FS dal 18/1/2018 | **escludere** [V] | ANAC 3/2020 p. 4 |
| **RAI S.p.A.** | strumenti quotati dal 28/5/2015 | **escludere** [V]; accesso documentale (gestore del servizio pubblico) | TAR Lazio 7333/2021; CdS 2655/2022 e 7896/2022 [R] |
| **Cassa depositi e prestiti S.p.A.** | 82,77 % MEF; strumenti sul mercato regolamentato del Lussemburgo dal 2014 | **escludere** [V]; escluse anche le partecipate controllate tramite CDP (es. Autostrade per l'Italia, Terna tramite CDP Reti) [R] | ANAC 3/2020 p. 4 |
| **Invitalia S.p.A.** | 100 % MEF; prestito quotato su mercato regolamentato emesso il 20/7/2017 (dopo il 31/12/2015). Si considera esclusa (art. 2-bis c. 2 lett. b e art. 26 TUSP, secondo Infratel) | **incerto**. Lettura del testo [S]: non quotata, quindi società in controllo pubblico da **includere**. Da verificare se vale l'art. 26 c. 5 (atti adottati entro il 30/6/2016) e se ci sono orientamenti ANAC o sentenze | pagina Infratel archiviata (sha256 `ddde2da1…`); TUSP artt. 2 e 26 |
| **Infratel Italia S.p.A.** | 100 % Invitalia, in house del MIMIT; si dichiara esclusa da luglio 2017 come controllata di Invitalia | **includere** per decisione di Fabio del 2/12; il suo esito segue quello di Invitalia [S]; prevedibile un diniego motivato | come sopra |
| **ANCI** | associazione dei Comuni: l'art. 1 c. 2 d.lgs. 165/2001 comprende i Comuni «e loro consorzi e associazioni» [V]; S13 nel censimento MEF [R] | **includere** (c. 1; in subordine c. 2 lett. c) [R] | d.lgs. 165/2001 art. 1 c. 2 |
| **Autostrade dello Stato S.p.A.** | in house del MIT, 100 % MEF (d.l. 121/2021 art. 2 c. 2-sexies; DPCM 9/4/2024 [R]) | **includere** (c. 2 lett. b) [R] | pagina «chi siamo» archiviata dall'altro agente |
| **Società quotate e emittenti** in genere | vedi tabella § 2 | **escludere** se la data e il mercato sono provati; altrimenti **incerto** | TUSP lett. p |
| **Gestori di pubblici servizi** | se in controllo pubblico: c. 2 lett. b; se partecipati o privati con bilancio > 500.000 €: c. 3 | **includere** / **solo pubblico interesse** | LG 1134 |
| **Partecipate di minoranza** | c. 3 | **solo pubblico interesse** | art. 2-bis c. 3 |
| **Enti di diritto privato in controllo pubblico** | c. 2 lett. c se tutti i requisiti; altrimenti c. 3 | **includere** / **solo pubblico interesse** | art. 2-bis c. 2 lett. c |
| **Organismi di diritto pubblico** | qualifica del codice dei contratti, non dell'art. 2-bis: ha CIG, ma l'accesso civico dipende dalla forma (PA, ente pubblico economico, società, ente privato) | secondo la forma | d.lgs. 36/2023; art. 2-bis |
| **Imprese pubbliche dei settori speciali** | idem: se società quotata o partecipata da quotata, escluse; se in controllo pubblico, incluse | secondo la forma | idem |

## 4. Cosa cambia per le campagne (proposta per Fabio)

Dati del 2/12/2026 (`esiti/2026-12-02/ambito-soggettivo/riepilogo.json`): ai 407 codici fiscali scartati o con scheda si applicano le regole.
- **escludere** 52 enti, 1.072 CIG, 974 M€: quotate e partecipate da quotate (di cui Trenitalia 506 CIG e RFI 86).
- **incerto** 218 enti, 800 CIG: 16 emittenti senza data (Invitalia, ATM, MM, CAP…) e 202 enti con natura non determinabile.
- **includere** 37 enti, 129 CIG, oggi scartati: ANCI, Infratel e Autostrade dello Stato (incluse a mano nella versione in corso delle campagne), ISMEA, 30 consorzi di bonifica e 3 enti scartati solo perché manca la PEC.
- **includere verso l'ente di appartenenza** 9 articolazioni, 85 CIG, tra cui 37 CIG del Dipartimento per la transizione digitale della Giustizia.
- **includere solo per l'attività di pubblico interesse** 91 enti, 294 CIG: fondazioni ITS, gestori, partecipate di minoranza.

Le regole sono pronte per essere lette dalla pipeline delle campagne (`ambito_soggettivo` in `campagne-ict.yaml`). Se e come usarle lo decide Fabio. Questa pagina non ricalcola le campagne.

## Limiti

- Non è un parere legale. Non abbiamo letto il testo integrale delle LG 1134/2017 (solo la Relazione AIR) né le sentenze del Consiglio di Stato su giustizia-amministrativa.it [R].
- Le date di emissione dei titoli sono verificate solo per FS, CDP e RAI (da ANAC e dal TAR). Per le altre emittenti vale il flag MEF, che non distingue la data né il mercato [R].
- La catena di controllo delle società dei gruppi FS, Enel, Hera, Acea e Terna è [R], dal censimento MEF o da notizie pubbliche, non da visure.
- La natura di ente pubblico economico dei consorzi di bonifica dipende dalla legge regionale [R].

## Registro delle revisioni

| versione | data | modifiche |
|---|---|---|
| 0.1 | 2/12/2026 | prima versione: quadro normativo, tabella per tipo, esiti per FS, RAI, CDP, Invitalia, Infratel, ANCI, Autostrade dello Stato; regole `config/ambito_soggettivo.yaml` 0.1 e tabella `dati/ambito-soggettivo/enti.csv` (#86) |
