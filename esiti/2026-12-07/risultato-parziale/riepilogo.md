# Risultato parziale per giurisdizione — 2026-12-07

Strumento `tools/verifiche/risultato_parziale.py` 0.1. Euro al netto dei massimali, milioni.

| ingresso | file | sha256 |
|---|---|---|
| stati_finali | `lavoro/rendiconto-78/stati-finali.csv.gz` | `40765b3f49bc6a2f080e70ee7fcd9999690aad8907eacd51dae1becb36216d00` |
| ict | `lavoro/imbuto/ict.csv` | `9604940172cd6f80b52617cf302fcaa7c7002fd06a1162ea93c782c9f8a2fd5c` |
| spostamenti | `esiti/2026-12-07/imbuto/spostamenti/riepilogo.json` | `0cae4cd868f18bb9e05ebd5ab4619b4e5eef59c420f7c0dd3ef1e16025213465` |
| campagne_richieste | `esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `1ffa1feacd9d9f935facd85d90bf758bfc7c14a37c8384201622d671dd652b62` |
| elenco_mancanti | `esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz` | `d8065b7cbeec120e458db15f72264ace7b708ae5c93ba240627ea85f8400a754` |

## dal-2024

| giurisdizione | certo (cloud esterno + datacenter dell'ente + in-house) | di cui cloud esterno | incerto con marchio di questa giurisdizione | massimo (tutto l'ignoto qui) |
|---|---:|---:|---:|---:|
| IT | 2.165,6 | 83,1 | 10,8 | 12.463,1 |
| UE | 239,5 | 239,5 | 81,4 | 10.607,6 |
| EXTRA-UE | 964,6 | 964,6 | 1.563,7 | 12.815,0 |
| non determinata | 1,6 | 1,6 | | |

Incerto di giurisdizione ignota: 10.286,7. ICT S3-S6 dopo i livelli: 287563 CIG, 55.736,3.

| incerto | IT | UE | EXTRA-UE | ignota |
|---|---:|---:|---:|---:|
| incerto-marchio | 10,2 (36) | 81,4 (166) | 1.563,7 (1563) | 0,0 (0) |
| psn | 0,0 (0) | 0,0 (0) | 0,0 (0) | 3.302,2 (847) |
| incerto-s6 | 0,7 (3) | 0,0 (0) | 0,0 (0) | 6.984,4 (46479) |

| incerto coperto dalle campagne | A | B | C | D | E | nessuna |
|---|---:|---:|---:|---:|---:|---:|
| incerto-marchio | 0,0 (0) | 1.068,2 (548) | 0,0 (0) | 0,4 (1) | 0,0 (2) | 586,7 (1214) |
| psn | 0,0 (0) | 0,0 (0) | 3.070,9 (745) | 219,0 (88) | 0,0 (0) | 12,4 (14) |
| incerto-s6 | 0,0 (0) | 764,4 (45) | 0,0 (0) | 2.439,9 (10101) | 46,6 (1168) | 3.734,2 (35168) |

| incerto fuori dalle campagne | perché | CIG | M€ |
|---|---|---:|---:|
| incerto-marchio | da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | 474 | 576,5 |
| incerto-marchio | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 638 | 9,9 |
| incerto-marchio | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 1 | 0,0 |
| incerto-marchio | sotto 5.000 euro | 101 | 0,2 |
| psn | da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | 1 | 1,0 |
| psn | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 10 | 11,3 |
| psn | sotto 5.000 euro | 3 | 0,0 |
| incerto-s6 | da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | 1255 | 2.994,0 |
| incerto-s6 | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 31089 | 490,3 |
| incerto-s6 | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 575 | 244,5 |
| incerto-s6 | sotto 5.000 euro | 2249 | 5,4 |

| residuo S6 fuori dalle campagne | gruppo | CIG | M€ |
|---|---|---:|---:|
| da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | G1 | 129 | 1.809,7 |
| da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | G3 | 1126 | 1.184,3 |
| da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | G4 | 31089 | 490,3 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G1 | 10 | 158,5 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G3 | 547 | 85,6 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G4 | 18 | 0,3 |
| sotto 5.000 euro | G4 | 2249 | 5,4 |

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
| incerto-marchio | da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | 1341 | 1.120,4 |
| incerto-marchio | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 164 | 3,0 |
| incerto-marchio | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 1 | 3,8 |
| incerto-marchio | sotto 5.000 euro | 56 | 0,1 |
| psn | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 3 | 4,3 |
| incerto-s6 | da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | 967 | 4.094,1 |
| incerto-s6 | da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | 3447 | 60,9 |
| incerto-s6 | in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | 558 | 157,6 |
| incerto-s6 | sotto 5.000 euro | 5050 | 12,6 |

| residuo S6 fuori dalle campagne | gruppo | CIG | M€ |
|---|---|---:|---:|
| da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | G1 | 122 | 3.893,9 |
| da 40.000 euro, non in elenco mancanti (ricerca L0-L6 non fatta o atto trovato non ancora letto) | G3 | 845 | 200,2 |
| da 5.000 a 40.000 euro, non in elenco mancanti (coda G4: stimata a campione, non cercata CIG per CIG) | G4 | 3447 | 60,9 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G2 | 19 | 5,4 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G3 | 536 | 152,1 |
| in elenco mancanti, non in campagna (ambito soggettivo, recapito o regola della campagna) | G4 | 3 | 0,1 |
| sotto 5.000 euro | G2 | 10 | 0,0 |
| sotto 5.000 euro | G4 | 5040 | 12,6 |
