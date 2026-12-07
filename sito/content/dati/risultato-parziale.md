---
title: "Dati aperti: risultato parziale per contratto"
date: 2026-12-07
description: "Stato finale di ogni contratto ICT (CIG ANAC 2020-2026) sui due assi, cloud e giurisdizione, con livello che l'ha deciso, via, importo, ente e campagna di accesso civico. Versione 0.1 del 2026-12-07, licenza CC BY-SA 4.0."
weight: 5
---

**Versione 0.1 del 2026-12-07**, generata da `tools/verifiche/dati_aperti_risultato.py` (pagina generata: non si modifica a mano). Licenza **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.it)**. Attribuzione: «analisi-spesa-ict.mxmap.it, elaborazione su dati ANAC». Sono i dati del [rendiconto del risultato parziale](/rendiconti/risultato-parziale/): una riga per ogni CIG dell'imbuto (strati S0 e S2-S6), con lo stato dopo tutti i [livelli di raffinamento](/progetto/raffinamento-imbuto/).

## File

| file | contenuto | byte | sha256 |
|---|---|---:|---|
| [contratti.csv.gz](https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/contratti.csv.gz) | una riga per contratto (CIG), CSV UTF-8 compresso gzip | 18.083.403 | `c26defa6fb5063620aa27ceea910ff859289e43b61b6a01f6fa8de267a40d781` |
| [dizionario.csv](https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/dizionario.csv) | dizionario dei campi | 2.782 | `9e59422ef53232777779c2b849b7d248a694c2958f32336bee6da72300eac6bc` |
| [riepilogo.json](https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/riepilogo.json) | versione, ingressi con sha256, conteggi per asse | 7.290 | `495f386a9a2d6e02248a2c48479a1d2deb0d34493572f763de82673de9d6cf92` |
| [LICENZA.txt](https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/LICENZA.txt) | licenza e attribuzione | 573 | `9e62715e71a8c8831c932da63f57bac4f15b4a92bbfd5863bb3d5ce5f5647d67` |

Controllo: [`SHA256SUMS`](https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/SHA256SUMS), poi `sha256sum -c SHA256SUMS`. Ingressi dell'elaborazione, con sha256, in `riepilogo.json`.

## Campi

| campo | tipo | valori | descrizione |
|---|---|---|---|
| `cig` | testo |  | Codice identificativo di gara (BDNCP ANAC) |
| `anno` | intero | 2020-2026 | Anno di pubblicazione del CIG (ANAC) |
| `periodo` | testo | 2020-2023 / dal-2024 | Periodo di analisi: dal 2024 i massimali di accordo quadro sono tolti e le licenze verificate; nel 2020-2023 no |
| `strato` | testo | S0-padre-aq / S2-sotto-soglia / S3-convenzione-lotto / S4-marchio / S5-ict-non-cloud / S6-residuo | Strato dell'imbuto 0.3.4 prima dei livelli di raffinamento (S1, non ICT per CPV e testo, non è nel file) |
| `sottoclasse` | testo |  | Sottoclasse dell'imbuto (es. cloud, psn, licenze, consulenza-it-altra) |
| `stato_finale` | testo | fuori-misura / escluso-non-ict / ict-non-cloud / cloud-certo / dc-proprio / inhouse-certo / incerto-marchio / incerto-s6 | Stato del contratto dopo tutti i livelli (tabella unica tools/verifiche/imbuto_spostamenti.py) |
| `asse_cloud` | testo | escluso-certo / incluso-certo / incerto / fuori-misura | Asse A, «è cloud o infrastruttura?»: incluso-certo comprende cloud esterno, datacenter dell'ente e società ICT pubbliche |
| `categoria` | testo | cloud-esterno / datacenter-ente / fuori-misura / ict-non-cloud / marchio-incerto / non-ict / psn-incerto / residuo-incerto / societa-ict-pubblica | Categoria del risultato: psn-incerto è il residuo di adesioni al Polo Strategico Nazionale con servizio non noto |
| `asse_giurisdizione` | testo | certo / marchio / incerto / non-applicabile | Asse B, «quale giurisdizione del prodotto?»: certo per gli inclusi certi; marchio se la giurisdizione è quella del marchio noto ma il contratto non è certamente cloud; incerto se il prodotto non è noto; non-applicabile per esclusi e fuori misura |
| `giurisdizione` | testo | IT / UE / EXTRA-UE / (vuoto) | Giurisdizione del prodotto (non del fornitore). Datacenter dell'ente e società ICT pubbliche: IT per decisione di Fabio Pietrosanti del 20/11/2026 |
| `livello_decisivo` | testo | (vuoto) / L2 / B1 / B2 / L3 / LIC / V6R / L4 / DC / MAN / PER | Livello che ha deciso lo stato finale; vuoto = regole di base dell'imbuto 0.3.4. Descrizioni nella pagina /progetto/raffinamento-imbuto/ |
| `via` | testo |  | Via dell'imbuto che ha classificato la riga (lente prodotto, regole v4.5; vedi /progetto/metodo-cloud-provider/) |
| `provider` | testo |  | Produttore o provider del prodotto riconosciuto dall'imbuto (vuoto se non noto) |
| `euro_lordi` | decimale |  | Importo del CIG in euro (ANAC), con l'eventuale quota cloud da L4 |
| `euro_netti` | decimale |  | Importo al netto dei massimali di accordo quadro (tetti T1-T4, solo dal 2024); è il valore usato nel rendiconto |
| `cf_ente` | testo |  | Codice fiscale della stazione appaltante (ANAC, cf_amministrazione_appaltante) |
| `ente` | testo |  | Denominazione della stazione appaltante (ANAC) |
| `campagna` | testo | A / B / C / D / E / (vuoto) | Campagna di accesso civico (proposta, nessun invio) che chiede i documenti del CIG |

## Contenuto

667.303 contratti. Euro al netto dei massimali.

| periodo | asse cloud | CIG | mld netti |
|---|---|---:|---:|
| 2020-2023 | escluso-certo | 121.872 | 33,36 |
| 2020-2023 | fuori-misura | 129.911 | 415,35 |
| 2020-2023 | incerto | 26.402 | 10,27 |
| 2020-2023 | incluso-certo | 5.865 | 2,41 |
| dal-2024 | escluso-certo | 226.757 | 42,25 |
| dal-2024 | fuori-misura | 94.062 | 391,70 |
| dal-2024 | incerto | 48.786 | 10,31 |
| dal-2024 | incluso-certo | 13.648 | 3,37 |

**Cautele.** Gli importi sono valori dei contratti, non spesa pagata in un anno. Nel 2020-2023 i massimali non sono tolti. «incluso-certo» comprende il datacenter dell'ente, che ha la precisione più bassa (85,7 % degli euro, [cloud in proprio](/rendiconti/cloud-in-proprio/)). Lo strato S1 (non ICT per CPV e testo) non è nel file: è tutto il resto dei CIG ANAC.

**Esempio.** `zcat contratti.csv.gz | awk -F, '$3=="dal-2024" && $7=="incluso-certo"' | wc -l` conta gli inclusi certi dal 2024.

Altre cartelle di dati: [indice dei dati aperti](/dati/).
