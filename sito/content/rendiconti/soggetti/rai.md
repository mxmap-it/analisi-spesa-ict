---
title: "Rendiconto automatico: RAI - Radiotelevisione italiana S.p.A."
date: 2026-12-07
description: "Rendiconto generato in automatico dai dati del progetto su RAI - Radiotelevisione italiana S.p.A. (codice fiscale 06382641006): ambito dell'accesso civico, contratti ICT in BDNCP e loro stato cloud, aggiudicatari, pubblicità su PVL e Amministrazione trasparente, posto nelle campagne. Prototipo 0.1, ripubblicato a ogni giro."
---

**Rendiconto automatico, prototipo 0.1, dati al 7/12/2026** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86) · generato da `tools/verifiche/rendiconti_soggetti.py`: **nessun testo scritto a mano** oltre al motivo della scheda in `config/rendiconti-soggetti.yaml`. Nessuna richiesta è stata inviata al soggetto.

**Perché questo rendiconto.** inclusa nell'accesso civico con rischio molto alto di diniego: TAR Lazio 7333/2021 e Consiglio di Stato 2655/2022 l'hanno trattata come «quotata» anche dopo il rimborso del titolo del 2015. Quando l'accesso civico non si applica o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene solo dai dati pubblici: qui sono raccolti tutti quelli che il progetto ha già.

Legenda: **[V]** misurato da noi sui dati del mirror, con il comando per rifarlo; **[R]** riferito da una fonte, da verificare; **[S]** stima o interpretazione.

## 1. Ambito soggettivo dell'accesso civico

- **Esito dell'analisi del progetto:** inclusa nell'accesso civico, con rischio alto di diniego (rischio di diniego: molto alto); analisi da revisione legale, non un parere ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/)).
- **Tipo:** societa-controllo-pubblico; base giuridica: art. 2-bis c. 2 lett. b; livello della scheda: R.
- **Motivo:** 99,56 % MEF. Unico titolo ante-2016: XS1237519571 (28/5/2015, 350 M€, Euronext Dublin MSM, regolamentato), rimborsato a scadenza il 28/5/2020; poi solo emissioni 2019 (rimborsata 12/2024) e 2024 (scad. 2029). Per il criterio della circolazione non è più «quotata»: c. 2 lett. b [S]. ATTENZIONE: TAR Lazio 7333/2021 e Cons. Stato 2655 e 7896/2022 l'hanno trattata come quotata quando il titolo 2015 era già rimborsato: diniego probabile; resta l'accesso documentale come gestore del servizio pubblico
- **Nota dell'analisi giuridica:** unico titolo ante-2016 rimborsato il 28/5/2020, ma TAR Lazio 7333/2021 (istanza del 29/10/2020) e Cons. Stato 2655/2022 l'hanno trattata come quotata dopo il rimborso: precedente specifico contrario
- **Controllo:** 99,56 % Ministero dell'economia e delle finanze [R]

| titolo (ISIN) | emissione | scadenza | mercato | in circolazione | entro il termine | livello |
|---|---|---|---|---|---|---|
| XS1237519571 | 2015-05-28 | 2020-05-28 | XMSM | no | sì | V |
| XS2089322098 | 2019 | 2024 | XMSM | no | no | V |
| XS2844410287 | 2024 | 2029 | XMSM | sì | no | V |

Fonti della scheda: `tusp-art2` (d.lgs. 19 agosto 2016, n. 175 (TUSP), art. 2 c. 1 lett. a, b, m, n, p); `esma-firds` (ESMA, Financial Instruments Reference Data System (FIRDS): strumenti ammessi a negoziazione per LEI e ISIN, con sede (M…); `tar-lazio-7333-2021` (TAR Lazio, Roma, sez. III, sentenza n. 7333/2021 (ric. n. 198/2021), c. RAI); `cds-7896-2022` (Consiglio di Stato, sez. VI, sentenza 12/9/2022 n. 7896 (RAI), che richiama sez. VI, 11/4/2022 n. 2655). Schede con ISIN e prove: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/#rai).

## 2. Contratti ICT in BDNCP e stato cloud [V]

Contratti (CIG) dal 2020 dell'universo ICT dell'[imbuto](/rendiconti/imbuto-dove-siamo/) con il soggetto come stazione appaltante, negli stati che entrano nella misura della spesa ICT (cloud, datacenter propri, in-house, incerti, ICT non cloud): **1.162 CIG, 688,2 M€** di valore dei contratti al netto dei tetti degli accordi quadro (non è spesa pagata: in media il valore dei CIG è circa 3,5 volte il pagato annuo). Fuori dalla misura, non sommati: 1.022 CIG per 543,0 M€ (padri di accordo quadro, contati negli attuativi, anche non ICT, e contratti non ICT).

| anno | CIG | M€ |
|---|---|---|
| 2020 | 149 | 105,9 |
| 2021 | 155 | 59,9 |
| 2022 | 154 | 137,0 |
| 2023 | 123 | 95,6 |
| 2024 | 202 | 59,3 |
| 2025 | 206 | 85,7 |
| 2026 | 173 | 144,7 |

| stato nell'imbuto (tutti i CIG, anche fuori misura) | CIG | M€ |
|---|---|---|
| fuori misura (padre di accordo quadro, contato negli attuativi) | 1.012 | 497,3 |
| ICT non cloud (escluso certo) | 853 | 472,5 |
| datacenter o infrastruttura propria | 150 | 120,8 |
| incerto (residuo) | 138 | 59,3 |
| non ICT (escluso certo) | 10 | 45,7 |
| incerto (marchio) | 11 | 34,1 |
| cloud (incluso certo) | 10 | 1,5 |

**Cloud incluso certo, per giurisdizione del prodotto** (IT / UE / extra-UE):

| giurisdizione | CIG | M€ |
|---|---|---|
| EXTRA-UE | 7 | 1,1 |
| IT | 2 | 0,3 |
| UE | 1 | 0,1 |

| fornitore cloud attribuito | CIG | M€ |
|---|---|---|
| Amazon Web Services | 6 | 0,9 |
| Microsoft | 1 | 0,2 |
| TIM | 1 | 0,2 |
| SAP | 1 | 0,1 |
| Aruba | 1 | 0,0 |

**I 15 contratti di importo maggiore nella misura:**

| CIG | anno | oggetto | aggiudicatari | stato | M€ |
|---|---|---|---|---|---|
| B8E342BD19 | 2025 | EA MICROSOFT-RAI / EA MICROSOFT-RAI | MICROSOFT IRELAND OPERATIONS LIMITE | ICT non cloud (escluso certo) | 27,1 |
| 9442875AF4 | 2022 | ACCORDO MICROSOFT ENTERPRISE AGREEMENT - EA / ACCORDO MICROSOFT ENTERPRISE AGRE… | MICROSOFT IRELAND OPERATION LIMITED | incerto (marchio) | 20,4 |
| BB2480578E | 2026 | SERVIZI A PROGETTO PER LO SVILUPPO DEI SISTEMI INFORMATIVI RAI / SERVIZI A PROG… |  | incerto (residuo) | 20,0 |
| A029172B51 | 2023 | PROCEDURA NEGOZIATA, AI SENSI DELL'ART. 76, COMMA 2, LETT. B), PUNTO 3 DEL D. L… | AVID TECHNOLOGY S.R.L. | ICT non cloud (escluso certo) | 17,5 |
| BB9FEFA0CE | 2026 | STORAGE HUAWEI / FORNITURA DI STORAGE, RELATIVI ACCESSORI E SERVIZI |  | datacenter o infrastruttura propria IT | 16,4 |
| BBCC26BD5D | 2026 | SERVIZI A CANONE E RICHIESTA AMBIENTE WEB / SERVIZI DI PROGETTAZIONE, SVILUPPO … |  | ICT non cloud (escluso certo) | 15,1 |
| 94344480C9 | 2022 | SERVIZI DI GESTIONE DELLA RETE FONIA E DATI E DELLA MANUTENZIONE DEGLI APPARATI… | ITALTEL S.P.A. ; MATICMIND S.P.A. ; SETEC SRL | ICT non cloud (escluso certo) | 13,8 |
| BCE45ABF44 | 2026 | SERVIZI DI GESTIONE DELLA RETE FONIA E DATI E DELLA MANUTENZIONE DEGLI APPARATI… |  | ICT non cloud (escluso certo) | 13,6 |
| BD137E0376 | 2026 | SERVIZI DI GESTIONE E MONITORAGGIO DEI SERVIZI INFORMATIVI IT E MANUTENZIONE DE… |  | datacenter o infrastruttura propria IT | 11,4 |
| BBCC26AC8A | 2026 | SERVIZI A CANONE E RICHIESTA AMBIENTE SAP / SERVIZI DI PROGETTAZIONE, SVILUPPO … |  | ICT non cloud (escluso certo) | 10,2 |
| 8502043BD3 | 2020 | LOTTO 4 - SERVIZI A RICHIESTA PER L’EVOLUZIONE E LO SVILUPPO DI NUOVE APPLICAZI… | DGS S.P.A. ; LUTECH ADVANCED SOLUTIONS S.P.A. ; P… | ICT non cloud (escluso certo) | 9,6 |
| 9587069B9B | 2023 | SERVIZI DI PROGETTAZIONE, SVILUPPO E MANUTENZIONE EVOLUTIVA DI APPLICAZIONI E S… | EUSTEMA S.P.A. ; NTT DATA ITALIA S.P.A. | ICT non cloud (escluso certo) | 9,5 |
| 928717426F | 2022 | SERVIZIO DI GESTIONE DOCUMENTALE / SERVIZIO DI GESTIONE DOCUMENTALE | DATLAS S.R.L. ; PLURIMA S.P.A. | ICT non cloud (escluso certo) | 9,5 |
| 9555562B35 | 2022 | SERVIZIO DI GESTIONE E MONITORAGGIO DEI SERVIZI INFORMATIVI IT E MANUTENZIONE D… | CONSORZIO STABILE THREE FOR TECH GROUP SOCIETA' C… | datacenter o infrastruttura propria IT | 9,5 |
| 84960580DC | 2020 | SERVIZI EVOLUTIVI, MANUTENZIONE E PRESIDIO SISTEMA ON AIR / SERVIZI EVOLUTIVI, … | SINTEC MEDIA LTD | ICT non cloud (escluso certo) | 9,3 |

**Aggiudicatari per importo nella misura** (i primi 10, come scritti in BDNCP):

| aggiudicatari | CIG | M€ |
|---|---|---|
| non indicato in BDNCP | 235 | 183,4 |
| MICROSOFT IRELAND OPERATIONS LIMITE | 1 | 27,1 |
| FASTWEB SPA | 43 | 23,9 |
| AVID TECHNOLOGY S.R.L. | 5 | 21,8 |
| TIM S.P.A. | 28 | 21,7 |
| MICROSOFT IRELAND OPERATION LIMITED | 1 | 20,4 |
| DGS S.P.A. ; LUTECH ADVANCED SOLUTIONS S.P.A. ; PUNTO COM - S.R.L. | 2 | 14,4 |
| ITALTEL S.P.A. ; MATICMIND S.P.A. ; SETEC SRL | 1 | 13,8 |
| HP ITALY S.R.L. | 95 | 13,2 |
| CONVERGE S.R.L. | 38 | 10,7 |

## 3. Pubblicità degli atti [V]

- **Piattaforme di pubblicità legale (PVL):** 22.668 CIG del soggetto in BDNCP (tutti i settori), 2.884 (12,7 %) con una scheda sulle PVL, 2.801 (12,4 %) con il link agli atti; per importo, 27,2 % con link ([sistemi e documenti](/progetto/sistemi-documenti/), esiti `esiti/pvl-link-cig/`).
- **Piattaforme di e-procurement dichiarate nei link:** piattaformaacquisti.rai.it (3.042 CIG); acquistinretepa.it (7 CIG).

## 4. Accesso civico: posto nelle campagne

- **Programmazione attuale** (prima richiesta singola, poi una al mese): 12 richieste, 264 documenti, campagne BD, dal 11/1/2027 al 7/12/2027 ([campagne](/progetto/campagne-accesso-civico-ict/)).
- **Negli scenari del [vincolo dei 4 mesi](/progetto/campagne-accesso-civico-ict/#vincolo-4-mesi)** (richieste, documenti della richiesta più pesante, mese dell'ultima, CIG solo nell'elenco o rinviati): S0 attuale: 12 richieste, max 30 documenti, mese 12; S1 (i) aggregazione: 4 richieste, max 90 documenti, mese 4; S2 (ii) 15 giorni: 12 richieste, max 30 documenti, mese 6; S2b (ii) 7 giorni: 12 richieste, max 30 documenti, mese 3; S3 (i)+(ii): 7 richieste, max 45 documenti, mese 4; S4 (iii) tetto: 4 richieste, max 30 documenti, mese 4, 61 CIG rinviati; S5 (iv) elenco: 4 richieste, max 30 documenti, mese 4, 71 CIG solo nell'elenco; S6 (ii)+(iii) 15 giorni e tetto: 7 richieste, max 30 documenti, mese 4, 39 CIG rinviati; S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto: 7 richieste, max 30 documenti, mese 4, 49 CIG solo nell'elenco.

## 5. Limiti

- Universo ICT e stati dell'imbuto 0.3.4: la precisione degli inclusi certi è misurata solo su campione; gli «incerti» sono il lavoro delle campagne.
- Il pagato non c'è: SIOPE copre le amministrazioni, non le società; i bilanci non separano la spesa ICT.
- Aggiudicatari e oggetti sono quelli scritti in BDNCP, senza correzioni.
- Rendiconto **automatico**: i numeri cambiano a ogni giro; le versioni precedenti restano nella storia di git.

## 6. Come si rifà

```console
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py 2026-12-07
```

Ingressi con sha256 in `esiti/2026-12-07/rendiconti-soggetti/rai.json`: `config/rendiconti-soggetti.yaml`, `config/ambito_soggettivo.yaml`, `dati/ambito-soggettivo/enti.csv`, `lavoro/inhouse/cig-cf.csv.gz`, `lavoro/imbuto/stati-finali.csv.gz`, `lavoro/imbuto/ict.csv`, `lavoro/pvl/enti_sistemi.csv`, `esiti/pvl-link-cig/2026-11-04/stazione-appaltante.csv`, `esiti/2026-12-07/accesso-civico/programmazione-mensile/enti.csv`, `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/riepilogo.json`, `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/esclusi.csv`, `esiti/2026-11-09/acquisizione/l4js-url-at.csv`.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.1 | 3/12/2026 | prototipo generato da `tools/verifiche/rendiconti_soggetti.py` 0.1 (proposta del 3/12/2026, #86) |
