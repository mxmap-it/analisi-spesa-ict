---
title: "A chi si può chiedere: l'ambito soggettivo dell'accesso civico"
date: 2026-12-02
description: "Quali stazioni appaltanti sono tenute all'accesso civico generalizzato e quali no (società quotate, Gruppo FS, RAI, CDP, gestori, partecipate), con le norme, la giurisprudenza e la conseguenza per le campagne sulla spesa ICT. Versione 0.3: nessuna inclusione a mano, ANCI, Infratel e Autostrade dello Stato verificate sulle fonti primarie; proposta per Fabio."
weight: 48
gruppo: documenti
---

**Stato: versione 0.3 (2/12/2026), #86. Analisi giuridica nostra, proposta per Fabio: non è un parere legale.** Ogni affermazione porta il livello **[V]** (verificata da noi sul testo della fonte primaria, con sha256 quando l'abbiamo archiviata) o **[R]** (riferita da una fonte secondaria o da un dataset, da verificare). Le nostre interpretazioni sono marcate **[S]**.

Regole leggibili dalla macchina: [`config/ambito_soggettivo.yaml`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/config/ambito_soggettivo.yaml). Tabella per ente: [`dati/ambito-soggettivo/enti.csv`](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/dati/ambito-soggettivo/enti.csv), rigenerata da `python3 tools/verifiche/ambito_soggettivo.py` dagli scarti delle [campagne ICT](/progetto/campagne-accesso-civico-ict/). Prove archiviate: `report/metodo/prove-ambito-soggettivo/` (SHA256SUMS). Una scheda per ogni società con obbligazioni quotate (catena di controllo, titoli, prove), con URL stabile da citare nelle richieste: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/); dati aperti in [ambito.json](https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/ambito.json).

## In breve

- **Criterio (decisione di Fabio del 2/12/2026).** Nessuna società si include o si esclude a priori. Una società che non ha azioni quotate è «quotata» ai fini dell'art. 2-bis c. 2 lett. b d.lgs. 33/2013 solo se ha **ancora in circolazione** uno strumento finanziario diverso dalle azioni emesso entro il 31/12/2015 (31/12/2021 per il comparto energetico) e quotato su un mercato regolamentato. Se quei titoli sono tutti rimborsati e restano solo emissioni successive, la società non è più «quotata» e si qualifica per il controllo. Le sue controllate seguono la capogruppo. **È una lettura [S]**: la lettera p usa il passato («hanno emesso, alla data del 31 dicembre 2015») e un giudice l'ha già letta in senso contrario per la RAI (§ 2-bis, domanda per gli avvocati).
- **Ferrovie dello Stato, Trenitalia e RFI: dentro.** FS ha emesso nel 2013 due titoli EMTN quotati sul mercato regolamentato di Dublino. Sono stati rimborsati nel 2020 e nel 2021. Dal 25/7/2016 ci sono solo emissioni nuove [V: pagina EMTN di FS, final terms, bilanci 2015, 2020, 2022 e 2025]. FS è al 100 % del MEF, quindi è una società in controllo pubblico. Trenitalia, RFI e le altre società del gruppo, ANAS compresa, sono controllate tramite una società non più quotata (c. 2 lett. b).
- **RAI: dentro, con rischio di diniego.** L'unico titolo ante-2016 (28/5/2015, Dublino) è stato rimborsato il 28/5/2020 [V]. Però il TAR Lazio (n. 7333/2021) e il Consiglio di Stato (2022) l'hanno trattata come quotata dopo quel rimborso.
- **Invitalia: dentro.** Non ha mai emesso titoli prima del 2016. Il primo prestito quotato è del 20/7/2017, deliberato il 22/12/2016, quindi l'art. 26 c. 5 non si applica [V]. Infratel, sua controllata, resta inclusa.
- **Cassa depositi e prestiti: fuori.** Ha ancora sul mercato regolamentato del Lussemburgo due titoli EMTN del 2006 e del 2013, in scadenza nel 2029 e nel 2028 [V: ESMA FIRDS]. Restano fuori anche le partecipate controllate tramite CDP. **SACE: fuori** per un subordinato perpetuo del 2015 quotato in Lussemburgo e non richiamato [V].
- **Società locali con il flag MEF «emittente di strumenti quotati».** Dentro ATM, MM, SMAT, CAP, TPER, Veritas, SEA, AGSM AIM, TEA ed ESTRA: hanno emesso dopo il termine, oppure i titoli ante-termine sono rimborsati. Fuori Alto Garda Servizi (titolo del 2014 a Vienna fino al 2033), Alperia e Dolomiti Energia (comparto energetico, titoli fino al 2027 e al 2029). Aeroporti di Roma non è in controllo pubblico (c. 3).
- **Nessuna inclusione a mano (correzione di Fabio del 2/12/2026).** Un ente entra o esce solo per un criterio dell'art. 2-bis verificato su fonte primaria: c. 2 lett. b con la catena di controllo provata (bilancio, statuto, Registro imprese, censimento MEF, legge istitutiva, prospetto) e nessuna società «quotata» nella catena; c. 2 lett. c con tutte e tre le condizioni; altrimenti c. 3, fuori dalle campagne e registrato in R93. Ciò che non si conferma resta [R] e l'ente resta fuori.
- **Infratel Italia: dentro [V].** È al 100 % di Invitalia, che è al 100 % del MEF (prospetto Invitalia 2025). Invitalia non è «quotata» e Infratel non ha un LEI, quindi nessun titolo proprio quotato.
- **Autostrade dello Stato: dentro [V].** È al 100 % del MEF per legge (art. 2 c. 2-sexies d.l. 121/2021), per il DPCM 9/4/2024 e per lo statuto. È nata nel 2024 e non ha titoli.
- **ANCI: fuori (c. 3) [V sui fatti, S sulla qualificazione].** Ha un bilancio di 53,5 M€ e la maggior parte dei ricavi viene da PA (68-87 % nel 2023-2025, conto prudente). Ma lo statuto fa designare alcuni membri del Comitato direttivo dal Presidente dell'ANCI e copre i posti vacanti del Consiglio nazionale per cooptazione: l'organo non è tutto designato da PA, quindi manca la terza condizione della lett. c. Due domande per gli avvocati (§ 3-bis).
- **Gestori privati e partecipate di minoranza:** l'accesso civico si applica solo per l'«attività di pubblico interesse» (art. 2-bis c. 3). **Proposta [S]:** includerli con richieste limitate ai contratti strumentali al servizio pubblico.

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
| TUSP art. 26 c. 5-bis | alle emittenti di strumenti diversi dalle azioni le esenzioni «continuano ad applicarsi ... in virtù della proroga dello strumento finanziario o di successive emissioni effettuate in sostanziale continuità» | [V] testo (sha256 in `obbligazioni/SHA256SUMS`); è l'argomento più forte **contro** il criterio della circolazione [S] |
| d.l. 50/2022, art. 52 c. 1-bis (l. 91/2022) | per le società del comparto energetico il termine della lett. p è il **31/12/2021** | [V] (nota di normattiva all'art. 2 TUSP) |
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
| emittente con titoli ante-2016 (ante-2022 per l'energia) ancora in circolazione su un mercato regolamentato (CDP, SACE, Alto Garda Servizi, Alperia, Dolomiti Energia) | c. 2 lett. b, esclusione; TUSP lett. p | no | no / no (anche c. 3, TAR Lazio 2022 [R]) | sì se gestore (TAR 7333/2021) | impresa pubblica o organismo di diritto pubblico | **escludere**; via alternativa [V] |
| partecipata da una quotata, non controllata da PA in altro modo (e-distribuzione, Autostrade per l'Italia, Terna Rete Italia, Hera Comm, Areti) | c. 2 lett. b, esclusione | no | no / no | sì se gestore | impresa pubblica (settori speciali) o organismo di diritto pubblico | **escludere**; via alternativa [R] |
| flag MEF «emittente strumenti quotati» senza verifica dei titoli | TUSP lett. p (requisito della data) | dipende | incerto | sì | come controllo pubblico | **incerto**: verificare i titoli (§ 2-bis). Dopo la 0.2 nessuna delle società delle campagne resta in questo tipo |
| partecipata di minoranza non quotata | c. 3 | solo pubblico interesse | sì / sì, solo per l'attività di pubblico interesse | sì, stesso limite | dipende | **includere solo per l'attività di pubblico interesse** [V] norma, [S] applicazione |
| gestore privato, fondazione o associazione con bilancio > 500.000 € (fondazioni ITS, Croce Rossa Italiana, gestori aeroportuali privati) | c. 3, secondo periodo; LG 1134 | solo pubblico interesse | sì / sì, stesso limite | sì (artt. 22-23) | se organismo di diritto pubblico o ente aggiudicatore | **includere solo per l'attività di pubblico interesse** [V] norma, [S] applicazione |
| natura o controllo non determinabili con IndicePA, MEF e indicepa-expand | – | ? | ? | ? | stazione appaltante | **incerto**: visura o statuto [R] |
| cessato senza successore | – | – | – | verso chi ha l'archivio | CIG storici | **escludere**; cercare il successore |

**Vie alternative per gli esclusi** (proposte [S]):
1. **Accesso documentale** (artt. 22-25 l. 241/1990): i gestori di pubblici servizi vi sono tenuti (TAR 7333/2021 per la RAI). Serve però un interesse diretto, concreto e attuale. Un'associazione che chiede per analisi civica difficilmente lo ha: va valutato caso per caso, non in campagna.
2. **Accesso civico verso l'amministrazione vigilante o affidante**, per i documenti che detiene: contratti di programma RFI-MIT, contratti di servizio regionali di Trenitalia, convenzioni MEF-RAI. Non arriva ai singoli CIG ICT.
3. **Dati BDNCP e pubblicazione per art. 28 d.lgs. 36/2023**: valgono per tutte le stazioni appaltanti. Si usano per l'imbuto, senza richiesta.
4. **Prova pilota sull'art. 35 c. 1 d.lgs. 36/2023**: poche richieste di accesso agli atti di gara, per esempio 3 CIG ICT di RFI e Trenitalia, citando il rinvio agli artt. 5 e 5-bis. Servono a vedere se il rinvio regge [S, decisione di Fabio].

## 2-bis. Verifica delle obbligazioni quotate (2/12/2026)

**Come.** Per ogni società il registro ESMA FIRDS, interrogato per LEI (da GLEIF) e per ISIN, dà la sede di negoziazione (codice MIC), le date di ammissione e di fine negoziazione e se l'ammissione l'ha chiesta l'emittente. Il codice MIC dice se la sede è un mercato regolamentato secondo la ISO 10383. Sono regolamentati XLUX (Borsa del Lussemburgo), XMSM (Euronext Dublin MSM), MOTX (MOT) e WBAH (Borsa di Vienna). Non lo sono Euro MTF, ExtraMOT, Global Exchange Market di Dublino e Vienna MTF. Le date e i rimborsi si controllano sui siti investor relations, sulle final terms, sui bilanci e sulle relazioni della Corte dei conti. FIRDS copre gli strumenti attivi dal 3/1/2018: un titolo ante-2016 ancora in circolazione su un mercato regolamentato UE vi compare per forza. Prove in `report/metodo/prove-ambito-soggettivo/obbligazioni/` (`SHA256SUMS`). I bilanci sopra i 3 MB restano in `lavoro/obbligazioni/` con l'URL e lo sha256 nel YAML. Regola e schede: `criterio_quotate` ed `enti.*.obbligazioni` in `config/ambito_soggettivo.yaml` 0.2.

| società | titoli emessi entro il termine su mercato regolamentato | stato oggi | esito | livello |
|---|---|---|---|---|
| Ferrovie dello Stato Italiane | XS0954248729 (22/7/2013-2020, 750 M€) e XS1004118904 (13/12/2013-2021, 600 M€), ISE regolamentato; XS1339002500 sottoscritta il 23/12/2015 ma regolata il 12/1/2016 | rimborsati nel 2020, nel 2021 e nel 2025 | **dentro** (controllo pubblico, MEF 100 %), con Trenitalia, RFI, Italferr, Ferservizi, Busitalia, Grandi Stazioni Rail, FSTechnology, ANAS | [V] (ANAS [R]) |
| RAI | XS1237519571 (28/5/2015-2020, 350 M€, XMSM) | rimborsato il 28/5/2020; poi titoli 2019 e 2024 | **dentro**, diniego probabile (TAR 7333/2021) | [V] |
| Invitalia | nessuno: il primo è XS1649668792 (20/7/2017, XLUX) | – | **dentro**; Infratel segue | [V] |
| Cassa depositi e prestiti | IT0004980394 (11/12/2013-11/12/2028, 200 M€) e IT0004124464 (31/10/2006-31/10/2029, 44 M€), XLUX | **in circolazione** | **fuori** almeno fino al 2029 | [V] |
| SACE | XS1182150950 (2/2015, perpetuo, 500 M€, XLUX) | **in circolazione** (richiamo del 2025 non esercitato [V FIRDS; avviso da verificare]) | **fuori** | [V] |
| ATM | nessuno: primo titolo XS1653969953 dell'8/8/2017 | – | **dentro** | [V] |
| MM | nessuno: project bond di 12/2016 | – | **dentro** | [R] |
| SMAT | nessuno: bond del 2017 | – | **dentro** | [R] |
| CAP Holding | nessuno: il bond 2005 non era quotato; primo quotato XS1656754873 del 2/8/2017 | – | **dentro** | [V] |
| TPER | nessuno: primo titolo del 15/9/2017 | – | **dentro** (controllo pubblico congiunto [S]) | [V] |
| Veritas | bond di 11/2014 sull'ISE MSM | rimborsato il 14/5/2021; poi SLB 2020-2027 | **dentro**; si dichiara quotata per continuità (art. 26 c. 5-bis) | [V] |
| SEA | XS1059994373 (17/4/2014-2021, 300 M€, ISE) | rimborsato ad aprile 2021; poi titoli 2020 e 2025 | **dentro** | [V] (ISIN [R]) |
| AGSM AIM (MAGIS) | energia, termine 2021: XS1683476268 e XS1878280749 (XMSM) | scaduti il 20/9/2024; poi green bond 2024 | **dentro** | [V] |
| TEA Mantova | energia: XS1608363690 (XMSM, 2017-7/12/2025) | scaduto [rimborso da verificare] | **dentro** | [R] |
| ESTRA | energia: il bond 2015 era su un MTF; XS1521807724 (XMSM, 2016-2023) | scaduto [rimborso da verificare] | **dentro** | [R] |
| Alto Garda Servizi | IT0005031528 (15/7/2014, WBAH Vienna regolamentato, scad. 30/6/2033) | **in circolazione** | **fuori** | [V] |
| Alperia | energia: XS1540956593 (2016-23/12/2026) e XS1703060746 (2017-18/10/2027), XMSM | **in circolazione** | **fuori** fino al 2027 | [V] |
| Dolomiti Energia Holding | energia: IT0004576580 (XMSM dal 14/7/2017, scad. 2029) | **in circolazione** | **fuori** | [V] FIRDS, emissione [da verificare] |
| Aeroporti di Roma | non verificati | – | non in controllo pubblico (Mundys 99,4 %): c. 3 | [V] azionariato |

**Domanda per gli avvocati (R93).** Lo status di «società quotata» dell'art. 2 c. 1 lett. p TUSP («società che hanno emesso, alla data del 31 dicembre 2015, strumenti finanziari, diversi dalle azioni, quotati in mercati regolamentati»), richiamato dall'art. 2-bis c. 2 lett. b d.lgs. 33/2013:
1. è un fatto storico, per cui chi ha emesso resta quotato per sempre, o vale finché quei titoli sono in circolazione?
2. l'art. 26 c. 5-bis («successive emissioni effettuate in sostanziale continuità») lo conserva anche a chi ha rimborsato i titoli ante-2016 ma ha continuato a emettere, come FS, Veritas e SEA?
3. come si concilia con TAR Lazio 7333/2021 e Cons. Stato 2655 e 7896/2022, che trattano la RAI come quotata dopo il rimborso del 2020?
4. le controllate di una capogruppo non più quotata (Trenitalia, RFI) tornano nel c. 2 lett. b?
5. l'accesso civico generalizzato vale verso le emittenti per gli atti di gara, in forza dell'art. 35 c. 1 d.lgs. 36/2023?

Finché manca una risposta, le richieste alle società «non più quotate» vanno preparate sapendo che il diniego è probabile. Ogni diniego si registra come esito in R93.

## 3. I soggetti chiesti da Fabio

| soggetto | qualificazione | esito | fonti |
|---|---|---|---|
| **Ferrovie dello Stato Italiane S.p.A.** | 100 % MEF; titoli del 2013 (Dublino) rimborsati nel 2020-2021, poi solo emissioni dal 2016: non più «quotata» per il criterio della circolazione | **includere** (0.2; nella 0.1 escludere) [V fatti, S criterio] | § 2-bis; TUSP art. 2 lett. p; ANAC 3/2020 p. 4 (scritto quando i titoli 2013 erano in circolazione) |
| **Trenitalia S.p.A.**, **RFI S.p.A.** (e FSTechnology, Busitalia, Italferr, Ferservizi, Grandi Stazioni Rail) | controllate da FS, che non è più quotata; nessuna emissione propria quotata al 31/12/2015 (debito del gruppo = debito della capogruppo nel bilancio FS 2015) | **includere** (c. 2 lett. b) [S criterio]; catena di controllo delle minori [R] | art. 2-bis c. 2 lett. b; § 2-bis |
| **ANAS S.p.A.** | nel gruppo FS dal 18/1/2018; nessuna evidenza di emissioni proprie [R] | **includere** come il gruppo FS [S] | ANAC 3/2020 p. 4 (allora esclusa) |
| **RAI S.p.A.** | titolo del 28/5/2015 rimborsato il 28/5/2020; poi titoli 2019 e 2024 | **includere** [V fatti, S criterio]; diniego probabile per la giurisprudenza; resta l'accesso documentale | § 2-bis; TAR Lazio 7333/2021; CdS 2655/2022 e 7896/2022 [R] |
| **Cassa depositi e prestiti S.p.A.** | 82,77 % MEF; titoli EMTN del 2006 e del 2013 ancora in circolazione su XLUX (scad. 2029 e 2028); sul mercato regolamentato dal 2005, non dal 2014 | **escludere** [V]; escluse anche le partecipate controllate tramite CDP (es. Autostrade per l'Italia, Terna tramite CDP Reti) [R]; da rivedere dopo il 31/10/2029 | § 2-bis; ESMA FIRDS |
| **Invitalia S.p.A.** | 100 % MEF («sole shareholder», prospetto 2025); nessun titolo prima del 2016; primo prestito quotato il 20/7/2017, deliberato il 22/12/2016 (art. 26 c. 5 non applicabile). Si considera esclusa (secondo Infratel) | **includere** [V] | § 2-bis; bilancio 2015; Corte dei conti; prospetto 2025; pagina Infratel (sha256 `ddde2da1…`) |
| **Infratel Italia S.p.A.** | 100 % Invitalia («wholly owned by Invitalia», prospetto Invitalia 2025 approvato per la Borsa del Lussemburgo; «Controllata al 100% da Invitalia», pagina «chi siamo», sha256 `6d0a8c3f…`), in house del MIMIT; nessun LEI in GLEIF, quindi nessun titolo proprio su una sede UE; si dichiara esclusa dal luglio 2017 come controllata di Invitalia | **includere** (c. 2 lett. b) [V]; prevedibile un diniego motivato | prospetto Invitalia 2025 (sha256 `54fef4e4…`); GLEIF (`enti/infratel-gleif-lei-20261202.json`) |
| **ANCI** | associazione di diritto privato dei Comuni; lett. c: 1) bilancio > 500.000 € sì (valore della produzione 44,2 / 51,5 / 53,5 M€ nel 2023 / 2024 / 2025); 2) finanziamento PA maggioritario sì (conto prudente 70,0 % / 68,2 % / 87,4 %: quote di Comuni e Città metropolitane più progetti con ente finanziatore PA); 3) organo tutto designato da PA **no**: «altri membri designati dal Presidente dell'ANCI» nel Comitato direttivo (art. 18.1), cooptazione nel Consiglio nazionale (art. 15.5) | **fuori: c. 3**, solo attività di pubblico interesse [V fatti, S qualificazione]; esclusione in R93 | statuto 2024 (sha256 `80593cb2…`); consuntivi 2023-2025 (sha256 in `enti/LAVORO-SHA256SUMS`); `tools/verifiche/ambito_anci_lett_c.py` |
| **Autostrade dello Stato S.p.A.** | 100 % MEF e in house del MIT: art. 2 c. 2-sexies d.l. 121/2021 («interamente controllata dal Ministero dell'economia e delle finanze»), DPCM 9/4/2024, statuto («interamente partecipata dal Ministero dell'economia e delle finanze»), bilancio 2024; costituita nel 2024, nessun titolo, nessun LEI | **includere** (c. 2 lett. b) [V] | normattiva (sha256 `e3e4080e…`); DPCM, statuto e bilancio in `enti/` |
| **Società quotate e emittenti** in genere | vedi tabella § 2 | **escludere** se la data e il mercato sono provati; altrimenti **incerto** | TUSP lett. p |
| **Gestori di pubblici servizi** | se in controllo pubblico: c. 2 lett. b; se partecipati o privati con bilancio > 500.000 €: c. 3 | **includere** / **solo pubblico interesse** | LG 1134 |
| **Partecipate di minoranza** | c. 3 | **solo pubblico interesse** | art. 2-bis c. 3 |
| **Enti di diritto privato in controllo pubblico** | c. 2 lett. c se tutti i requisiti; altrimenti c. 3 | **includere** / **solo pubblico interesse** | art. 2-bis c. 2 lett. c |
| **Organismi di diritto pubblico** | qualifica del codice dei contratti, non dell'art. 2-bis: ha CIG, ma l'accesso civico dipende dalla forma (PA, ente pubblico economico, società, ente privato) | secondo la forma | d.lgs. 36/2023; art. 2-bis |
| **Imprese pubbliche dei settori speciali** | idem: se società quotata o partecipata da quotata, escluse; se in controllo pubblico, incluse | secondo la forma | idem |

### 3-bis. Domande per gli avvocati su ANCI

1. ANCI è una pubblica amministrazione per l'art. 1 c. 2 d.lgs. 165/2001, che elenca «i Comuni ... e loro consorzi e associazioni»? In quel caso varrebbe il c. 1 (accesso integrale).
2. Per la lett. c, l'elezione degli organi da parte delle assemblee dei Comuni soci, con componenti che devono essere amministratori comunali (statuto art. 5), vale come «designazione da pubbliche amministrazioni» anche per i membri designati dal Presidente o cooptati?

Finché non c'è risposta ANCI resta fuori. Nota: ANCI pubblica una sezione «Amministrazione trasparente» e un regolamento sull'accesso civico (anci.portaletrasparenza.net).

## 4. Cosa cambia per le campagne (proposta per Fabio)

Dati del 2/12/2026, versione 0.3 (`esiti/2026-12-02/ambito-soggettivo/riepilogo.json`). Le regole si applicano a 407 codici fiscali: quelli scartati dalle campagne, quelli con una scheda e quelli già classificati.
- **includere** 59 enti, 1.072 CIG, 802 M€. Sono le società non più «quotate» (gruppo FS con Trenitalia 506 CIG e RFI 86, RAI, Invitalia, ATM, MM, SMAT, CAP, Veritas, TPER, SEA, AGSM AIM, TEA, ESTRA), Infratel, Autostrade dello Stato, ISMEA, 30 consorzi di bonifica e gli enti scartati solo per la PEC. ANCI non c'è più (c. 3).
- **escludere** 43 enti, 353 CIG, 381 M€: società con azioni quotate, emittenti con titoli ante-termine in circolazione (CDP, SACE, Alto Garda Servizi, Alperia, Dolomiti Energia), partecipate da quotate e cessati.
- **incerto** 202 enti, 511 CIG: natura non determinabile.
- **includere verso l'ente di appartenenza** 9 articolazioni, 85 CIG.
- **includere solo per l'attività di pubblico interesse** 94 enti, 359 CIG: fondazioni ITS, gestori, partecipate di minoranza, Trenord, Aeroporti di Roma e ANCI. Restano fuori dalle campagne.

**Inclusioni ancora a livello [R] (proposta per Fabio).** Dei 59 enti «includere» solo 3 hanno la scheda verificata da cima a fondo [V] (Invitalia, Infratel, Autostrade dello Stato). Gli altri 56 (996 CIG) entrano per un criterio, ma con una parte ancora riferita: 30 consorzi di bonifica (natura di ente pubblico economico per legge regionale), 6 controllate del gruppo FS riconosciute dal nome, 17 schede con la catena di controllo dal censimento MEF o da notizie pubbliche (FS, Trenitalia, RFI, RAI, ANAS, società locali), 3 enti scartati solo per la PEC. Con la regola «ciò che non è confermato da fonte primaria resta fuori» andrebbero sospesi fino alla verifica: lo decide Fabio.

**Effetto sulle [campagne ICT](/progetto/campagne-accesso-civico-ict/) (0.5).** Le campagne usano solo l'esito «includere». Il totale passa da 12.894 richieste a 8.059 enti (28.373 CIG) a **12.891 richieste a 8.058 enti (28.364 CIG)**: esce ANCI (3 richieste, 9 CIG); Infratel e Autostrade dello Stato restano, ora per criterio verificato. Fine stimata con il limite di 3 invii al giorno per dominio PEC (default prudente, decisione aperta): **13/10/2028 (minimo) / 26/8/2030 (prudente)**; senza limite per dominio: 10/3/2028 / 11/10/2030. Nello scenario prudente la fine dipende dalle 53 richieste a Trenitalia e l'ordine degli invii la sposta di qualche settimana in un senso o nell'altro.

## Limiti

- Non è un parere legale. Non abbiamo letto il testo integrale delle LG 1134/2017 (solo la Relazione AIR) né le sentenze del Consiglio di Stato su giustizia-amministrativa.it [R].
- I titoli sono verificati (§ 2-bis) per le 18 emittenti con CIG nelle campagne. Sono [R] i rimborsi di TEA ed ESTRA (dedotti dalla scadenza), gli ISIN di Veritas 2014 e SMAT 2017, i titoli di MM e SMAT (da stampa specializzata), la data di emissione del titolo di Dolomiti Energia, le emissioni proprie di ANAS e il mancato richiamo del perpetuo SACE (dedotto da FIRDS). Il codice fiscale di CDP Reti è 12084871008 (GLEIF).
- Il criterio della circolazione è una lettura [S] decisa da Fabio, non un orientamento di ANAC o del giudice (domanda per gli avvocati, § 2-bis).
- La catena di controllo delle società dei gruppi FS, Enel, Hera, Acea e Terna è [R], dal censimento MEF o da notizie pubbliche, non da visure. Sono [V] quelle di Invitalia, Infratel e Autostrade dello Stato.
- ANCI: il conto del finanziamento pubblico usa solo le schede dei progetti «più significativi» della relazione al consuntivo; i progetti senza scheda sono contati come non pubblici (conto prudente).
- La natura di ente pubblico economico dei consorzi di bonifica dipende dalla legge regionale [R].

## Registro delle revisioni

| versione | data | modifiche |
|---|---|---|
| 0.3 | 2/12/2026 | correzione di Fabio: niente inclusioni a mano, criterio dell'art. 2-bis verificato su fonte primaria (`criterio_ambito`); Infratel e Autostrade dello Stato dentro per c. 2 lett. b con fonti primarie [V], ANCI fuori per c. 3 (terza condizione della lett. c non soddisfatta, `ambito_anci_lett_c.py` 0.1) con domande per gli avvocati; prove in `enti/`; campagne ricalcolate con i due scenari del limite per dominio PEC (#86) |
| 0.2 | 2/12/2026 | decisione di Fabio: «quotata» solo con titoli ante-termine ancora in circolazione su un mercato regolamentato, nessuna inclusione a priori. Verifica dei titoli di 18 emittenti (ESMA FIRDS, ISO 10383, investor relations, bilanci; prove con sha256 in `obbligazioni/`): FS e gruppo, RAI, Invitalia e 10 società locali dentro; CDP, SACE, Alto Garda Servizi, Alperia e Dolomiti Energia fuori. Aggiunti l'art. 26 c. 5-bis TUSP e il termine del 2021 per l'energia (d.l. 50/2022), la domanda per gli avvocati, l'effetto sulle campagne. `ambito_soggettivo.py` 0.2: esito deciso per ente e conservazione degli enti già classificati (#86) |
| 0.1 | 2/12/2026 | prima versione: quadro normativo, tabella per tipo, esiti per FS, RAI, CDP, Invitalia, Infratel, ANCI, Autostrade dello Stato; regole `config/ambito_soggettivo.yaml` 0.1 e tabella `dati/ambito-soggettivo/enti.csv` (#86) |
