---
title: "Rendiconto automatico: Cassa depositi e prestiti S.p.A."
date: 2026-12-07
description: "Rendiconto generato in automatico dai dati del progetto su Cassa depositi e prestiti S.p.A. (codice fiscale 80199230584): ambito dell'accesso civico, contratti ICT in BDNCP e loro stato cloud, aggiudicatari, pubblicità su PVL e Amministrazione trasparente, posto nelle campagne. Prototipo 0.1, ripubblicato a ogni giro."
---

**Rendiconto automatico, prototipo 0.1, dati al 7/12/2026** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86) · generato da `tools/verifiche/rendiconti_soggetti.py`: **nessun testo scritto a mano** oltre al motivo della scheda in `config/rendiconti-soggetti.yaml`. Nessuna richiesta è stata inviata al soggetto.

**Perché questo rendiconto.** esclusa dall'accesso civico generalizzato: titoli emessi nel 2006 e nel 2013 ancora in circolazione su un mercato regolamentato fino al 2028-2029. Quando l'accesso civico non si applica o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene solo dai dati pubblici: qui sono raccolti tutti quelli che il progetto ha già.

Legenda: **[V]** misurato da noi sui dati del mirror, con il comando per rifarlo; **[R]** riferito da una fonte, da verificare; **[S]** stima o interpretazione.

## 1. Ambito soggettivo dell'accesso civico

- **Esito dell'analisi del progetto:** esclusa dall'accesso civico; analisi da revisione legale, non un parere ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/)).
- **Tipo:** societa-quotata-strumenti; base giuridica: art. 2-bis c. 2 lett. b, ultimo periodo; TUSP art. 2 lett. p, secondo periodo; livello della scheda: V.
- **Motivo:** 82,77 % MEF. Ha ancora in circolazione due titoli EMTN emessi prima del 2016 e ammessi su richiesta dell'emittente al mercato regolamentato della Borsa del Lussemburgo (XLUX): IT0004980394 (11/12/2013, scad. 11/12/2028, 200 M€) e IT0004124464 (31/10/2006, scad. 31/10/2029, 44 M€) [V, FIRDS 29/11/2026 ed elenco attivo su cdp.it]: resta «società quotata» anche per il criterio della circolazione, esclusa con le partecipate controllate tramite CDP; da rivalutare dopo il 31/10/2029 (salvo riacquisti). Nota: quota su mercato regolamentato dal 2005, non dal 2014 come scrive ANAC
- **Nota dell'analisi giuridica:** titoli 2006 e 2013 ancora in circolazione su mercato regolamentato (XLUX): «quotata» per entrambe le letture

| titolo (ISIN) | emissione | scadenza | mercato | in circolazione | entro il termine | livello |
|---|---|---|---|---|---|---|
| IT0004124464 | 2006-10-31 | 2029-10-31 | XLUX | sì | sì | V |
| IT0004980394 | 2013-12-11 | 2028-12-11 | XLUX | sì | sì | V |
| IT0005105488 | 2015-04-09 | 2025-04-09 | XLUX | no | sì | V |

Fonti della scheda: `anac-segnalazione-3-2020` (ANAC, atto di segnalazione n. 3 del 1/7/2020 (delibera n. 541) sull'applicazione alle società quotate del d.lgs. 33/201…); `dlgs33-art2bis` (d.lgs. 14 marzo 2013, n. 33, art. 2-bis (testo vigente dal 27/6/2017)); `tusp-art2` (d.lgs. 19 agosto 2016, n. 175 (TUSP), art. 2 c. 1 lett. a, b, m, n, p); `esma-firds` (ESMA, Financial Instruments Reference Data System (FIRDS): strumenti ammessi a negoziazione per LEI e ISIN, con sede (M…). Schede con ISIN e prove: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/#cassa-depositi-e-prestiti).

## 2. Contratti ICT in BDNCP e stato cloud [V]

Contratti (CIG) dal 2020 dell'universo ICT dell'[imbuto](/rendiconti/imbuto-dove-siamo/) con il soggetto come stazione appaltante, negli stati che entrano nella misura della spesa ICT (cloud, datacenter propri, in-house, incerti, ICT non cloud): **892 CIG, 597,5 M€** di valore dei contratti al netto dei tetti degli accordi quadro (non è spesa pagata: in media il valore dei CIG è circa 3,5 volte il pagato annuo). Fuori dalla misura, non sommati: 10 CIG per 9,3 M€ (padri di accordo quadro, contati negli attuativi, anche non ICT, e contratti non ICT).

| anno | CIG | M€ |
|---|---|---|
| 2020 | 65 | 29,7 |
| 2021 | 98 | 49,8 |
| 2022 | 69 | 102,2 |
| 2023 | 112 | 109,8 |
| 2024 | 207 | 115,5 |
| 2025 | 214 | 154,0 |
| 2026 | 127 | 36,4 |

| stato nell'imbuto (tutti i CIG, anche fuori misura) | CIG | M€ |
|---|---|---|
| ICT non cloud (escluso certo) | 752 | 474,0 |
| incerto (residuo) | 80 | 52,0 |
| incerto (marchio) | 24 | 37,8 |
| cloud (incluso certo) | 18 | 29,4 |
| fuori misura (padre di accordo quadro, contato negli attuativi) | 10 | 9,3 |
| datacenter o infrastruttura propria | 18 | 4,3 |

**Cloud incluso certo, per giurisdizione del prodotto** (IT / UE / extra-UE):

| giurisdizione | CIG | M€ |
|---|---|---|
| EXTRA-UE | 13 | 21,8 |
| UE | 4 | 7,5 |
| IT | 1 | 0,1 |

| fornitore cloud attribuito | CIG | M€ |
|---|---|---|
| Microsoft | 4 | 11,3 |
| Salesforce | 1 | 9,5 |
| SAP | 4 | 7,5 |
| Oracle | 2 | 0,7 |
| Adobe | 3 | 0,2 |
| TIM | 1 | 0,1 |
| Amazon Web Services | 1 | 0,0 |
| Cisco Webex | 1 | 0,0 |
| Google | 1 | 0,0 |

**I 15 contratti di importo maggiore nella misura:**

| CIG | anno | oggetto | aggiudicatari | stato | M€ |
|---|---|---|---|---|---|
| 9299288F35 | 2022 | LOTTO 1 - GARA EUROPEA A PROCEDURA APERTA PER I SERVIZI DI OUTSOURCING NELL'AMB… |  | ICT non cloud (escluso certo) | 44,4 |
| 990381028F | 2023 | GARA EUROPEA A PROCEDURA APERTA PER L’AFFIDAMENTO PER L’AFFIDAMENTO DEI SERVIZI… | BE SHAPING THE FUTURE, DIGITECH SOLUTIONS S.P.A. … | ICT non cloud (escluso certo) | 29,7 |
| B60429662F | 2025 | PROCEDURA DI GARA APERTA AI SENSI DELL'ART. 71 DEL D. LGS. N. 36/2023 PER L'AFF… | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 26,4 |
| B0F8D9CC01 | 2024 | GARA EUROPEA A PROCEDURA APERTA PER L'AFFIDAMENTO DELLA REINGEGNERIZZAZIONE DEL… |  | ICT non cloud (escluso certo) | 17,8 |
| B6813F5B99 | 2025 | PROCEDURA DI GARA APERTA PER L'AFFIDAMENTO DELLE ATTIVITẢ REALIZZATIVE E DI PRO… | NTT DATA ITALIA S.P.A. ; PEGASO 2000 S.R.L. ; REP… | ICT non cloud (escluso certo) | 17,8 |
| 967494947C | 2023 | RINNOVO DELLE LICENZE DELLA PIATTAFORMA IN SAAS MUREX PER IL FRONT OFFICE FINAN… | MUREX S.A.S. | incerto (residuo) | 15,8 |
| B97732ABAF | 2025 | SERVIZI PROFESSIONALI IN AMBITO TECHNOLOGY & CLOUD AQ 2025990078 / 2025990078_S… | TIM S.P.A. | ICT non cloud (escluso certo) | 15,7 |
| 9300135A2E | 2022 | LOTTO 3 - GARA EUROPEA A PROCEDURA APERTA PER L’APPROVVIGIONAMENTO DI SOLUZIONI… | ACCENTURE FINANCIAL ADVANCED SOLUTIONS &AMP; TECH… | ICT non cloud (escluso certo) | 13,3 |
| B1C1EDB09E | 2024 | GARA EUROPEA A PROCEDURA APERTA EX ART. 71 D. LGS. N. 36/2023, PER LA FORNITURA… | VAR GROUP S.P.A. | cloud (incluso certo) EXTRA-UE | 11,3 |
| 8374799EC0 | 2020 | SERVIZI PROFESSIONALI INFRA - CIG 8374799EC0 / SERVIZI PROFESSIONALI INFRA | ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. … | ICT non cloud (escluso certo) | 11,0 |
| 929954534E | 2022 | LOTTO 2 - GARA EUROPEA A PROCEDURA APERTA PER L'ACQUISTO DI HW E SW IN AMBITO I… |  | incerto (residuo) | 9,8 |
| A02D461792 | 2023 | GARA EUROPEA A PROCEDURA APERTA AVENTE AD OGGETTO L'ACQUISIZIONE DI LICENZE SAL… | TIM S.P.A. | cloud (incluso certo) EXTRA-UE | 9,5 |
| B2223CE249 | 2024 | LOTTO 1 - SERVIZI PROFESSIONALI PER IL SUPPORTO END-TO-END ALLA REALIZZAZIONE, … | ALTEA UP S.R.L. ; MASHFROG GROUP S.R.L. | ICT non cloud (escluso certo) | 8,4 |
| 9300145271 | 2022 | LOTTO 4 - GARA EUROPEA A PROCEDURA APERTA PER L’APPROVVIGIONAMENTO DI SERVIZI S… | ACCENTURE FINANCIAL ADVANCED SOLUTIONS &AMP; TECH… | ICT non cloud (escluso certo) | 7,7 |
| B7FA411643 | 2025 | AQ SERVIZI ORIZZONTE 2025-2031 / AQ SERVIZI ORIZZONTE 2025-2031 |  | ICT non cloud (escluso certo) | 7,4 |

**Aggiudicatari per importo nella misura** (i primi 10, come scritti in BDNCP):

| aggiudicatari | CIG | M€ |
|---|---|---|
| non indicato in BDNCP | 266 | 188,1 |
| TIM S.P.A. | 50 | 45,6 |
| BE SHAPING THE FUTURE, DIGITECH SOLUTIONS S.P.A. IN FORMA ABBREVIATA BE SOLUTIO… | 1 | 29,7 |
| ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. IN BREVE ALMAVIVA S.P.A. ; BUS… | 1 | 26,4 |
| ACCENTURE FINANCIAL ADVANCED SOLUTIONS &AMP; TECHNOLOGY S.R.L. ; ACCENTURE S.P.… | 2 | 21,1 |
| VAR GROUP S.P.A. | 5 | 20,1 |
| NTT DATA ITALIA S.P.A. ; PEGASO 2000 S.R.L. ; REPLY PUBLIC SECTOR ; TECHNOLOGY … | 1 | 17,8 |
| MUREX S.A.S. | 2 | 15,8 |
| BUSINESS INTEGRATION PARTNERS S.P.A. ; REPLY PUBLIC SECTOR | 4 | 12,6 |
| ALMAVIVA - THE ITALIAN INNOVATION COMPANY S.P.A. IN BREVE ALMAVIVA S.P.A. ; SFE… | 1 | 11,0 |

## 3. Pubblicità degli atti [V]

- **Piattaforme di pubblicità legale (PVL):** 1.780 CIG del soggetto in BDNCP (tutti i settori), 1.670 (93,8 %) con una scheda sulle PVL, 1.605 (90,2 %) con il link agli atti; per importo, 83,8 % con link ([sistemi e documenti](/progetto/sistemi-documenti/), esiti `esiti/pvl-link-cig/`).
- **Piattaforme di e-procurement dichiarate nei link:** portaleacquisti.cdp.it (1.646 CIG); acquistinretepa.it (1 CIG).

## 4. Accesso civico: posto nelle campagne

- **Nessuna richiesta:** 81 voci delle campagne (BD) escluse per «società quotata», 36,8 M€. L'esclusione è registrata come problema ([R93](/progetto/raccomandazioni/)); la via alternativa è l'accesso civico verso l'amministrazione vigilante o affidante, per i documenti che detiene.

## 5. Limiti

- Universo ICT e stati dell'imbuto 0.3.4: la precisione degli inclusi certi è misurata solo su campione; gli «incerti» sono il lavoro delle campagne.
- Il pagato non c'è: SIOPE copre le amministrazioni, non le società; i bilanci non separano la spesa ICT.
- Aggiudicatari e oggetti sono quelli scritti in BDNCP, senza correzioni.
- Rendiconto **automatico**: i numeri cambiano a ogni giro; le versioni precedenti restano nella storia di git.

## 6. Come si rifà

```console
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py 2026-12-07
```

Ingressi con sha256 in `esiti/2026-12-07/rendiconti-soggetti/cassa-depositi-e-prestiti.json`: `config/rendiconti-soggetti.yaml`, `config/ambito_soggettivo.yaml`, `dati/ambito-soggettivo/enti.csv`, `lavoro/inhouse/cig-cf.csv.gz`, `lavoro/imbuto/stati-finali.csv.gz`, `lavoro/imbuto/ict.csv`, `lavoro/pvl/enti_sistemi.csv`, `esiti/pvl-link-cig/2026-11-04/stazione-appaltante.csv`, `esiti/2026-12-07/accesso-civico/programmazione-mensile/enti.csv`, `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/riepilogo.json`, `esiti/2026-12-07/accesso-civico/vincolo-4-mesi/esclusi.csv`, `esiti/2026-11-09/acquisizione/l4js-url-at.csv`.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|
| 0.1 | 3/12/2026 | prototipo generato da `tools/verifiche/rendiconti_soggetti.py` 0.1 (proposta del 3/12/2026, #86) |
