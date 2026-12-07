# Risultato parziale per giurisdizione — 2026-12-07

Strumento `tools/verifiche/risultato_parziale.py` 0.3. Euro al netto dei massimali, milioni.

| ingresso | file | sha256 |
|---|---|---|
| stati_finali | `lavoro/imbuto/stati-finali.csv.gz` | `dc4d1de9690845aee17466f55da36a5ec9ecafdd0acf37dd0587534b950fa07e` |
| ict | `lavoro/imbuto/ict.csv` | `9604940172cd6f80b52617cf302fcaa7c7002fd06a1162ea93c782c9f8a2fd5c` |
| spostamenti | `esiti/2026-12-07/imbuto/spostamenti/riepilogo.json` | `3d8cfea9a36dc0e007058dd737cf9c04c4132898a5aea1c68802de9dd022aa34` |
| campagne_richieste | `esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `672570a7c8b78ed267db62c4c376337bce5b02c61b3640fe3be56195bbdf3766` |
| elenco_mancanti | `esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz` | `d8065b7cbeec120e458db15f72264ace7b708ae5c93ba240627ea85f8400a754` |
| incerti_fuori_elenco | `esiti/2026-12-07/accesso-civico/incerti-fuori-elenco.csv.gz` | `0a9ca4fea100f6f0499c81c62c15ec7433e9aca3cd43b9d6e932e88f5b44a870` |
| scarti_campagne | `esiti/2026-12-07/accesso-civico/campagne/scarti.csv` | `a46860c6168e6fc87fae7e216336934f05572a53bffa4d20f972bbbdcb690063` |
| campagne_rendiconto_1_0 | `d9160921:esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `(git)` |
| cig_cf | `lavoro/inhouse/cig-cf.csv.gz` | `1056ed9b76fac44cb5bc6ba6806257d22657a6761030cb98cb68e634579bc6a0` |
| indicepa | `archivio/mirror/indicepa.gov.it/ipa-dati/dataset/502ff370-1b2c-4310-94c7-f39ceb7500e3/resource/3ed63523-ff9c-41f6-a6fe-980f3d9e501f/download/amministrazioni.txt` | `112159030856758f85f723bd67380c80613bd1b90f85eba9bee8d4082b1268b1` |
| categorie_enti_e_fasce | `config/accesso-civico/campagne-ict.yaml` | `aaf6f730e17f9a674736af246bad48a96d4639650931fde396ae843cabb2cca8` |

## dal-2024

| giurisdizione | certo (cloud esterno + datacenter dell'ente + in-house) | di cui cloud esterno | incerto con marchio di questa giurisdizione | massimo (tutto l'ignoto qui) |
|---|---:|---:|---:|---:|
| IT | 2.165,6 | 83,1 | 10,8 | 10.832,0 |
| UE | 239,5 | 239,5 | 81,4 | 8.976,5 |
| EXTRA-UE | 964,6 | 964,6 | 1.563,7 | 11.183,9 |
| non determinata | 1,6 | 1,6 | | |

Incerto di giurisdizione ignota: 8.655,6. ICT S3-S6 dopo i livelli: 287255 CIG, 54.105,2.

| incerto | IT | UE | EXTRA-UE | ignota |
|---|---:|---:|---:|---:|
| incerto-marchio | 10,2 (36) | 81,4 (166) | 1.563,7 (1563) | 0,0 (0) |
| psn | 0,0 (0) | 0,0 (0) | 0,0 (0) | 3.302,2 (847) |
| incerto-s6 | 0,7 (3) | 0,0 (0) | 0,0 (0) | 5.353,3 (46171) |

| incerto coperto dalle campagne | A | B | C | D | E | nessuna |
|---|---:|---:|---:|---:|---:|---:|
| incerto-marchio | 0,0 (0) | 1.068,2 (548) | 0,0 (0) | 479,0 (422) | 0,0 (2) | 108,1 (793) |
| psn | 0,0 (0) | 0,0 (0) | 3.070,9 (745) | 219,0 (88) | 0,0 (0) | 12,4 (14) |
| incerto-s6 | 0,0 (0) | 764,4 (45) | 0,0 (0) | 3.648,5 (10672) | 46,6 (1168) | 894,5 (34289) |

| incerto fuori dalle campagne | perché | CIG | M€ |
|---|---|---:|---:|
| incerto-marchio | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 635 | 9,8 |
| incerto-marchio | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 57 | 98,0 |
| incerto-marchio | sotto 5.000 euro (soglia delle campagne) | 101 | 0,2 |
| psn | atto già trovato, da leggere (L4) | 1 | 1,0 |
| psn | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 10 | 11,3 |
| psn | sotto 5.000 euro (soglia delle campagne) | 3 | 0,0 |
| incerto-s6 | PNRR 1.1/1.2 non nella campagna E | 26 | 2,1 |
| incerto-s6 | atto già trovato, da leggere (L4) | 323 | 52,2 |
| incerto-s6 | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 31067 | 489,9 |
| incerto-s6 | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 624 | 344,9 |
| incerto-s6 | sotto 5.000 euro (soglia delle campagne) | 2249 | 5,4 |

| residuo S6 fuori dalle campagne | gruppo | CIG | M€ |
|---|---|---:|---:|
| PNRR 1.1/1.2 non nella campagna E | G3 | 4 | 1,7 |
| PNRR 1.1/1.2 non nella campagna E | G4 | 22 | 0,4 |
| atto già trovato, da leggere (L4) | G3 | 323 | 52,2 |
| da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | G4 | 31067 | 489,9 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G1 | 15 | 215,4 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G3 | 591 | 129,2 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G4 | 18 | 0,3 |
| sotto 5.000 euro (soglia delle campagne) | G4 | 2249 | 5,4 |

## 2020-2023

| giurisdizione | certo (cloud esterno + datacenter dell'ente + in-house) | di cui cloud esterno | incerto con marchio di questa giurisdizione | massimo (tutto l'ignoto qui) |
|---|---:|---:|---:|---:|
| IT | 1.718,5 | 70,5 | 369,8 | 10.283,5 |
| UE | 29,0 | 29,0 | 170,6 | 8.394,8 |
| EXTRA-UE | 659,1 | 659,1 | 1.535,6 | 10.390,0 |
| non determinata | 0,0 | 0,0 | | |

Incerto di giurisdizione ignota: 8.195,3. ICT S3-S6 dopo i livelli: 153532 CIG, 45.480,7.

| incerto | IT | UE | EXTRA-UE | ignota |
|---|---:|---:|---:|---:|
| incerto-marchio | 78,4 (133) | 164,1 (290) | 1.534,3 (1501) | 0,0 (0) |
| psn | 0,0 (0) | 0,0 (0) | 0,0 (0) | 1.027,6 (235) |
| incerto-s6 | 291,4 (403) | 6,4 (4) | 1,2 (4) | 7.167,6 (23832) |

| incerto coperto dalle campagne | A | B | C | D | E | nessuna |
|---|---:|---:|---:|---:|---:|---:|
| incerto-marchio | 0,0 (0) | 647,3 (337) | 0,0 (0) | 0,0 (0) | 2,2 (25) | 1.127,3 (1562) |
| psn | 0,0 (0) | 0,0 (0) | 913,7 (204) | 109,6 (28) | 0,0 (0) | 4,3 (3) |
| incerto-s6 | 0,0 (0) | 660,0 (842) | 1,5 (1) | 2.410,7 (9396) | 69,3 (3982) | 4.325,2 (10022) |

| incerto fuori dalle campagne | perché | CIG | M€ |
|---|---|---:|---:|
| incerto-marchio | 2020-2023 da 40.000 euro: non chiesti (massimali e licenze non verificati) | 1336 | 1.105,2 |
| incerto-marchio | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 164 | 3,0 |
| incerto-marchio | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 6 | 19,0 |
| incerto-marchio | sotto 5.000 euro (soglia delle campagne) | 56 | 0,1 |
| psn | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 3 | 4,3 |
| incerto-s6 | 2020-2023 da 40.000 euro: non chiesti (massimali e licenze non verificati) | 967 | 4.094,1 |
| incerto-s6 | PNRR 1.1/1.2 non nella campagna E | 1 | 0,0 |
| incerto-s6 | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 3431 | 60,5 |
| incerto-s6 | escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | 573 | 157,9 |
| incerto-s6 | sotto 5.000 euro (soglia delle campagne) | 5050 | 12,6 |

| residuo S6 fuori dalle campagne | gruppo | CIG | M€ |
|---|---|---:|---:|
| 2020-2023 da 40.000 euro: non chiesti (massimali e licenze non verificati) | G1 | 122 | 3.893,9 |
| 2020-2023 da 40.000 euro: non chiesti (massimali e licenze non verificati) | G3 | 845 | 200,2 |
| PNRR 1.1/1.2 non nella campagna E | G4 | 1 | 0,0 |
| da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | G4 | 3431 | 60,5 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G2 | 19 | 5,4 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G3 | 536 | 152,1 |
| escluso dalle campagne per ambito soggettivo o recapito (scarti.csv) | G4 | 18 | 0,4 |
| sotto 5.000 euro (soglia delle campagne) | G2 | 10 | 0,0 |
| sotto 5.000 euro (soglia delle campagne) | G4 | 5040 | 12,6 |

## I 1.730 CIG del rendiconto 1.0 (§ 6.3): perché erano fuori e dove sono oggi

| motivo | campagna oggi | CIG | M€ |
|---|---|---:|---:|
| letti dalla via 6 senza esito sull'asse cloud, atto non trovato | D | 412 | 1.212,2 |
| non ICT: tolti dalla regola di perimetro via 6 + CPV (config/perimetro_via6.yaml) | - | 298 | 1.201,5 |
| marchio noto comprato fuori dalle convenzioni, mai cercato contratto per contratto | D | 421 | 478,6 |
| via 6 «ICT non cloud» non controvalidata (revisione C1-C4) | D | 90 | 308,5 |
| marchio noto comprato fuori dalle convenzioni, mai cercato contratto per contratto | nessuna | 53 | 97,9 |
| letti dalla via 6 senza esito sull'asse cloud, atto non trovato | nessuna | 36 | 91,5 |
| via 6 «non ICT» con CPV ICT o segnali cloud nel testo (la regola non si applica) | D | 27 | 89,1 |
| documento che cita il CIG già trovato (L0-L6): si legge, non si chiede | nessuna | 324 | 53,2 |
| entrati nel residuo dopo l'ingresso L0-L6 (imbuto 0.3.4) | D | 47 | 14,8 |
| via 6 «ICT non cloud» non controvalidata (revisione C1-C4) | nessuna | 5 | 14,1 |
| via 6 «cloud» non controvalidata | D | 4 | 5,4 |
| via 6 «non ICT» con CPV ICT o segnali cloud nel testo (la regola non si applica) | nessuna | 2 | 2,3 |
| PNRR 1.1/1.2: residuo della campagna E (ricerca in rete prima) | nessuna | 4 | 1,7 |
| entrati nel residuo dopo l'ingresso L0-L6 (imbuto 0.3.4) | nessuna | 7 | 0,5 |
