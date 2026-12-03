---
title: "Rendiconto automatico: Trenitalia S.p.A."
date: 2026-12-03
description: "Rendiconto generato in automatico dai dati del progetto su Trenitalia S.p.A. (codice fiscale 05403151003): ambito dell'accesso civico, contratti ICT in BDNCP e loro stato cloud, aggiudicatari, pubblicità su PVL e Amministrazione trasparente, posto nelle campagne. Prototipo 0.1, ripubblicato a ogni giro."
---

**Rendiconto automatico, prototipo 0.1, dati al 3/12/2026** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86) · generato da `tools/verifiche/rendiconti_soggetti.py`: **nessun testo scritto a mano** oltre al motivo della scheda in `config/rendiconti-soggetti.yaml`. Nessuna richiesta è stata inviata al soggetto.

**Perché questo rendiconto.** inclusa nell'accesso civico con rischio alto di diniego (segue FS Italiane); la coda più lunga della programmazione: 54 richieste e 1.519 documenti con la regola attuale. Quando l'accesso civico non si applica o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene solo dai dati pubblici: qui sono raccolti tutti quelli che il progetto ha già.

Legenda: **[V]** misurato da noi sui dati del mirror, con il comando per rifarlo; **[R]** riferito da una fonte, da verificare; **[S]** stima o interpretazione.

## 1. Ambito soggettivo dell'accesso civico

- **Esito dell'analisi del progetto:** inclusa nell'accesso civico, con rischio alto di diniego (rischio di diniego: alto); analisi da revisione legale, non un parere ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/)).
- **Tipo:** societa-controllo-pubblico; base giuridica: art. 2-bis c. 2 lett. b; livello della scheda: V.
- **Motivo:** controllata al 100 % da FS Italiane, che per il criterio della circolazione non è più «quotata» (titoli ante-2016 rimborsati nel 2020-2021): controllata dal MEF non per il tramite di quotate, c. 2 lett. b [criterio deciso da Fabio, 2/12/2026]; nessuna emissione propria quotata al 31/12/2015 (debito consolidato del gruppo = debito della capogruppo nel bilancio FS 2015) [V]. gestore del trasporto ferroviario passeggeri
- **Nota dell'analisi giuridica:** segue FS: se FS è «quotata», Trenitalia è «partecipata da quotata» non controllata da PA in altro modo
- **Catena di controllo:** Ferrovie dello Stato Italiane S.p.A. (06359501001) 100 % (fonte fs-rfa-2025)

Fonti della scheda: `fs-rfa-2025` (Gruppo FS Italiane, Report Integrato 2025 (bilancio consolidato al 31/12/2025), allegati «Area di consolidamento e part…); `gleif-firds-fs-controllate` (GLEIF (lei-records, ricerca per nome) e ESMA FIRDS (per LEI) delle controllate del Gruppo FS, 2/12/2026: il campo regis…); `dlgs33-art2bis` (d.lgs. 14 marzo 2013, n. 33, art. 2-bis (testo vigente dal 27/6/2017)); `tusp-art2` (d.lgs. 19 agosto 2016, n. 175 (TUSP), art. 2 c. 1 lett. a, b, m, n, p); `esma-firds` (ESMA, Financial Instruments Reference Data System (FIRDS): strumenti ammessi a negoziazione per LEI e ISIN, con sede (M…). Schede con ISIN e prove: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/#trenitalia).

## 2. Contratti ICT in BDNCP e stato cloud [V]

Contratti (CIG) dal 2020 dell'universo ICT dell'[imbuto](/rendiconti/imbuto-dove-siamo/) con il soggetto come stazione appaltante, negli stati che entrano nella misura della spesa ICT (cloud, datacenter propri, in-house, incerti, ICT non cloud): **630 CIG, 467,8 M€** di valore dei contratti al netto dei tetti degli accordi quadro (non è spesa pagata: in media il valore dei CIG è circa 3,5 volte il pagato annuo). Fuori dalla misura, non sommati: 155 CIG per 5.436,8 M€ (padri di accordo quadro, contati negli attuativi, anche non ICT, e contratti non ICT).

| anno | CIG | M€ |
|---|---|---|
| 2020 | 307 | 83,5 |
| 2021 | 217 | 320,9 |
| 2022 | 17 | 19,9 |
| 2023 | 22 | 5,2 |
| 2024 | 35 | 23,8 |
| 2025 | 20 | 13,9 |
| 2026 | 12 | 0,7 |

| stato nell'imbuto (tutti i CIG, anche fuori misura) | CIG | M€ |
|---|---|---|
| fuori misura (padre di accordo quadro, contato negli attuativi) | 154 | 5.436,7 |
| incerto (residuo) | 518 | 390,0 |
| ICT non cloud (escluso certo) | 110 | 76,5 |
| datacenter o infrastruttura propria | 1 | 1,3 |
| non ICT (escluso certo) | 1 | 0,1 |
| cloud (incluso certo) | 1 | 0,0 |

**Cloud incluso certo, per giurisdizione del prodotto** (IT / UE / extra-UE):

| giurisdizione | CIG | M€ |
|---|---|---|
| EXTRA-UE | 1 | 0,0 |

| fornitore cloud attribuito | CIG | M€ |
|---|---|---|
| Amazon Web Services | 1 | 0,0 |

**I 15 contratti di importo maggiore nella misura:**

| CIG | anno | oggetto | aggiudicatari | stato | M€ |
|---|---|---|---|---|---|
| 8927431D1B | 2021 | 3° CONTRATTO APPLICATIVO FST - 2021 / 3° CONTRATTO APPLICATIVO FST - 2021 | FSTECHNOLOGY S.P.A. | incerto (residuo) | 140,0 |
| 8651313954 | 2021 | 2° CONTRATTO APPLICATIVO FST - 2020 / 2° CONTRATTO APPLICATIVO FST - 2020 | FSTECHNOLOGY S.P.A. | incerto (residuo) | 125,6 |
| 9145210209 | 2022 | SIGMA - AFFIDAMENTO CONTRATTO MANUTENZIONE SELF-SERVICE DELLA DBAV, DBIC E DBR … | SIGMA S.P.A. | incerto (residuo) | 7,2 |
| 8393235C9F | 2020 | SERVIZIO DI CALL CENTER TRENITALIA 2020 / SERVIZIO DI CALL CENTER TRENITALIA 20… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 6,7 |
| 913120089C | 2022 | CA CALL CENTER 2022 / CA CALL CENTER 2022 | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 6,5 |
| 8154225756 | 2020 | SERVIZIO DI CALL CENTER TRENITALIA 2019 / SERVIZIO DI CALL CENTER TRENITALIA 20… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 6,2 |
| 9016327C68 | 2021 | CALL CENTER - CA 2021 E ATTO A REGOLARIZZAZIONE 2020 / CALL CENTER - CA 2021 E … | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 5,2 |
| B297C2AB04 | 2024 | 2024S29 - 1° CA AQ SERVIZI DI BORDO-ALMAVIVA -SERVIZI CONTINUATIVI 2024 / 2024S… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 5,0 |
| 8732902AB3 | 2021 | FST TPTNIPSM210072-SIREV2 – UPGRADE HANA 2 E MIGRAZIONE AL CLOUD / FST TPTNIPSM… | FSTECHNOLOGY S.P.A. | incerto (residuo) | 4,3 |
| 871304475D | 2021 | FST TPTNIPSM210049-ATTIVAZIONE OFFERTA MODALE TRASPORTO REGIONALE-BUS / FST TPT… | FSTECHNOLOGY S.P.A. | incerto (residuo) | 4,2 |
| B97D3B78CD | 2025 | 2025/S/75 CONTRATTO APPLICATIVO SERVIZI CONTINUATIVI ALMAVIVA 2026 (RELATIVO AD… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 4,1 |
| B4856F012F | 2024 | 2024S65 - 2° CA AQ BORDO ALMAVIVA - SERVIZI CONTINUATIVI 2025 / 2024S65 - 2° CA… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 3,8 |
| 8330384259 | 2020 | FST OTNIFST200002 - FORNITURA NETWORK BOX NB3N PER LA FLOTTA ETR500 PER TVCC / … | FSTECHNOLOGY S.P.A. | incerto (residuo) | 3,6 |
| 87130414E4 | 2021 | FST COTNIPSM210005-REALIZZAZIONE TBS S/4 HANA – FASE 2 / FST COTNIPSM210005-REA… | FSTECHNOLOGY S.P.A. | incerto (residuo) | 3,4 |
| 8574730B09 | 2021 | PROROGA CA CALL CENTER AL 30-06-2021 / CA SERVIZIO CALL CENTER 2021 |  | ICT non cloud (escluso certo) | 3,4 |

**Aggiudicatari per importo nella misura** (i primi 10, come scritti in BDNCP):

| aggiudicatari | CIG | M€ |
|---|---|---|
| FSTECHNOLOGY S.P.A. | 419 | 374,9 |
| ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. IN BREVE ALMAVIVA S.P.A. ; ENG… | 4 | 24,6 |
| ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. IN BREVE ALMAVIVA S.P.A. | 13 | 19,1 |
| TIM S.P.A. | 15 | 11,8 |
| non indicato in BDNCP | 107 | 7,9 |
| SIGMA S.P.A. | 1 | 7,2 |
| ITALIAN LIFESTYLE SRL | 1 | 3,3 |
| ALSTOM FERROVIARIA S.P.A. | 3 | 2,9 |
| BOMBARDIER TRANSPORTATION ITALY SPA | 3 | 2,5 |
| RAI COM S.P.A. ; TIM S.P.A. | 1 | 1,7 |

## 3. Pubblicità degli atti [V]

- **Piattaforme di pubblicità legale (PVL):** 3.713 CIG del soggetto in BDNCP (tutti i settori), 2.674 (72,0 %) con una scheda sulle PVL, 2.568 (69,2 %) con il link agli atti; per importo, 61,7 % con link ([sistemi e documenti](/progetto/sistemi-documenti/), esiti `esiti/pvl-link-cig/`).
- **Piattaforme di e-procurement dichiarate nei link:** eprocurement.gruppofs.it (1.911 CIG); acquistionline.trenitalia.it (697 CIG); eprocurement@gruppofs.it (8 CIG); e.procurement.gruppofs.it (6 CIG); portaleacquistitrenitalia.it (6 CIG).
- **Amministrazione o Società trasparente:** URL dichiarato ad ANAC `https://www.gare.trenitalia.it/content/dam/gare_trenitalia/trasparenza/`, risposta HTTP 404, esito della visita pagina-quasi-vuota-js (`esiti/2026-11-09/acquisizione/l4js-url-at.csv`).

## 4. Accesso civico: posto nelle campagne

- **Programmazione attuale** (prima richiesta singola, poi una al mese): 54 richieste, 1.519 documenti, campagne AD, dal 11/1/2027 al 20/5/2031 ([campagne](/progetto/campagne-accesso-civico-ict/)).
- **Negli scenari del [vincolo dei 4 mesi](/progetto/campagne-accesso-civico-ict/#vincolo-4-mesi)** (richieste, documenti della richiesta più pesante, mese dell'ultima, CIG solo nell'elenco o rinviati): S0 attuale: 54 richieste, max 30 documenti, mese 54; S1 (i) aggregazione: 4 richieste, max 759 documenti, mese 4; S2 (ii) 15 giorni: 54 richieste, max 30 documenti, mese 27; S2b (ii) 7 giorni: 54 richieste, max 30 documenti, mese 13; S3 (i)+(ii): 7 richieste, max 303 documenti, mese 4; S4 (iii) tetto: 4 richieste, max 30 documenti, mese 4, 485 CIG rinviati; S5 (iv) elenco: 4 richieste, max 30 documenti, mese 4, 485 CIG solo nell'elenco; S6 (ii)+(iii) 15 giorni e tetto: 7 richieste, max 30 documenti, mese 4, 462 CIG rinviati; S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto: 7 richieste, max 30 documenti, mese 4, 472 CIG solo nell'elenco.

## 5. Limiti

- Universo ICT e stati dell'imbuto 0.3.4: la precisione degli inclusi certi è misurata solo su campione; gli «incerti» sono il lavoro delle campagne.
- Il pagato non c'è: SIOPE copre le amministrazioni, non le società; i bilanci non separano la spesa ICT.
- Aggiudicatari e oggetti sono quelli scritti in BDNCP, senza correzioni.
- Rendiconto **automatico**: i numeri cambiano a ogni giro; le versioni precedenti restano nella storia di git.

## 6. Come si rifà

```console
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py 2026-12-03
```

Ingressi con sha256 in `esiti/2026-12-03/rendiconti-soggetti/trenitalia.json`: `config/rendiconti-soggetti.yaml`, `config/ambito_soggettivo.yaml`, `dati/ambito-soggettivo/enti.csv`, `lavoro/inhouse/cig-cf.csv.gz`, `lavoro/imbuto/stati-finali.csv.gz`, `lavoro/imbuto/ict.csv`, `lavoro/pvl/enti_sistemi.csv`, `esiti/pvl-link-cig/2026-11-04/stazione-appaltante.csv`, `esiti/2026-12-03/accesso-civico/programmazione-mensile/enti.csv`, `esiti/2026-12-03/accesso-civico/vincolo-4-mesi/riepilogo.json`, `esiti/2026-12-03/accesso-civico/vincolo-4-mesi/esclusi.csv`, `esiti/2026-11-09/acquisizione/l4js-url-at.csv`.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.1 | 3/12/2026 | prototipo generato da `tools/verifiche/rendiconti_soggetti.py` 0.1 (proposta del 3/12/2026, #86) |
