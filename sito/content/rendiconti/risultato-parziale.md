---
title: "Risultato parziale: spesa ICT e cloud per giurisdizione prima dell'accesso civico"
subtitle: "Quanto è attribuito con certezza a Italia, UE ed extra-UE, quanto resta incerto, chi vende e chi compra, e che cosa dovrebbe sbloccare l'accesso civico"
date: 2026-12-07
lastmod: 2026-12-07T16:00:00Z
datiAl: 2026-12-07
description: "Rendiconto del risultato parziale (#78), versione 1.2: contratti ANAC dal 2024 dopo tutti i livelli di raffinamento. 3,37 miliardi attribuiti con certezza, 75 % del cloud esterno extra-UE, 10,31 miliardi incerti, campagne di accesso civico sul 90 % dell'incerto. Sette grafici con i dati in CSV, limiti, metodo e riproducibilità."
---

**Versione 1.2 del 7/12/2026** · ticket [#78](https://github.com/mxmap-it/analisi-spesa-ict/issues/78) · [registro delle revisioni](#registro-delle-revisioni) · [punto nave del 7/12/2026](/rendiconti/punto-nave-2026-12-07/) · [dati aperti](/dati/risultato-parziale/)

Questo è il traguardo che Fabio ha chiesto il 19/11/2026, prima di inviare le richieste di accesso civico ([#58](https://github.com/mxmap-it/analisi-spesa-ict/issues/58)). Si contano i contratti ICT (CIG) della banca dati ANAC pubblicati dal 1/1/2024 al delta del 1/10/2026, dopo tutti i livelli di classificazione. Gli importi sono valori dei contratti al netto dei massimali di accordo quadro, non spesa pagata in un anno. Ogni numero ha un'etichetta: [V] misurato da noi e rifacibile con i comandi in fondo, [R] riferito da terzi e non riprodotto, [S] stima.

<div class="row g-3 my-4">
<div class="col-12 col-sm-6 col-lg-4"><div class="p-3 h-100" style="border-left:4px solid #2e7d32;background:#f5f7f8"><div style="font-size:2.2rem;font-weight:700;line-height:1.1;white-space:nowrap">3,37 mld €</div><div class="mt-2" style="font-size:.95rem">attribuiti con certezza a una giurisdizione: cloud esterno, datacenter degli enti e società ICT pubbliche, 13.648 contratti [V]</div></div></div>
<div class="col-12 col-sm-6 col-lg-4"><div class="p-3 h-100" style="border-left:4px solid #b3261e;background:#f5f7f8"><div style="font-size:2.2rem;font-weight:700;line-height:1.1;white-space:nowrap">75 %</div><div class="mt-2" style="font-size:.95rem">del cloud esterno riconosciuto (1,29 mld €) è di prodotti extra-UE; Microsoft e Salesforce da soli valgono 661 M€ [V]</div></div></div>
<div class="col-12 col-sm-6 col-lg-4"><div class="p-3 h-100" style="border-left:4px solid #9aa5ad;background:#f5f7f8"><div style="font-size:2.2rem;font-weight:700;line-height:1.1;white-space:nowrap">10,31 mld €</div><div class="mt-2" style="font-size:.95rem">ancora incerti, tre volte il certo; 3,30 sono adesioni al Polo Strategico Nazionale con servizio non noto [V]</div></div></div>
<div class="col-12 col-sm-6 col-lg-4"><div class="p-3 h-100" style="border-left:4px solid #44525c;background:#f5f7f8"><div style="font-size:2.2rem;font-weight:700;line-height:1.1;white-space:nowrap">90 %</div><div class="mt-2" style="font-size:.95rem">dell'incerto (9,30 mld €) è coperto dalle cinque campagne di accesso civico preparate; nessuna è ancora partita [V]</div></div></div>
<div class="col-12 col-sm-6 col-lg-4"><div class="p-3 h-100" style="border-left:4px solid #b3261e;background:#f5f7f8"><div style="font-size:2.2rem;font-weight:700;line-height:1.1;white-space:nowrap">1.701 enti</div><div class="mt-2" style="font-size:.95rem">hanno almeno un contratto cloud extra-UE certo, su 20.402 con contratti ICT dal 2024; è un minimo [V]</div></div></div>
</div>

## Il quadro

Dal 2024 i contratti ICT valgono 54,11 miliardi (287.255 CIG). Di questi, 40,42 miliardi sono informatica che non è cloud né infrastruttura: postazioni, software applicativo, servizi, reti. Restano 13,68 miliardi di cloud e infrastruttura, e solo un quarto è attribuito con certezza.

![Barre orizzontali: certo 3,37 miliardi (cloud esterno extra-UE 0,96, UE 0,24, Italia 0,08; datacenter dell'ente 1,94; società ICT pubbliche 0,14) e incerto 10,31 miliardi (marchio noto 1,66, Polo Strategico Nazionale 3,30, residuo 5,35)](/img/risultato-parziale/composizione.svg)

<small>Dati: [composizione.csv](/dati/risultato-parziale/grafici/composizione.csv)</small>

Il datacenter dell'ente e le società ICT pubbliche contano come italiani, per decisione di Fabio del 20/11/2026 ([cloud in proprio](/rendiconti/cloud-in-proprio/)). La spesa per far girare i sistemi in casa (1,94 miliardi) supera quella per il cloud comprato all'esterno e riconosciuto (1,29). Nel cloud esterno la giurisdizione del prodotto è extra-UE per il 74,8 %, UE per il 18,6 %, Italia per il 6,5 %.

L'incerto ha tre parti. Per 1,66 miliardi si conosce il marchio, quasi sempre Microsoft o Oracle, ma non se il contratto è cloud: un Enterprise Agreement può comprare Microsoft 365 o licenze Windows. Per 3,30 miliardi il CIG dice solo «adesione al PSN», che può essere housing italiano o Secure Public Cloud su Azure, Google o AWS. Gli altri 5,35 miliardi hanno un oggetto troppo breve per capire che cosa si è comprato, e l'atto di gara non si trova da fonti aperte.

## La forbice per giurisdizione

![Forbice per giurisdizione dal 2024: extra-UE da 0,96 a 11,18 miliardi, UE da 0,24 a 8,98, Italia da 2,17 a 10,83](/img/risultato-parziale/forbice.svg)

<small>Dati: [forbice.csv](/dati/risultato-parziale/grafici/forbice.csv)</small>

Il minimo è ciò che è provato. Il massimo è un limite logico: tutto l'incerto di giurisdizione ignota (8,66 miliardi) attribuito a quella giurisdizione. Non succederà, perché gran parte del residuo non è cloud: dei 977 contratti incerti letti con gli atti di gara, 35 (3,6 %) sono risultati cloud e 578 (59 %) informatica non cloud o non ICT.

Con questi dati non si può dire quale giurisdizione prevalga nella spesa cloud e infrastruttura della PA. Si può dire che il cloud comprato all'esterno e riconosciuto è per tre quarti extra-UE, e che l'incerto con marchio è quasi tutto extra-UE (1,56 su 1,66 miliardi). Se quei contratti fossero tutti cloud, l'extra-UE certo passerebbe da 0,96 a 2,53 miliardi.

## Chi vende

![Primi dieci produttori del cloud esterno certo dal 2024: Microsoft 409 M€, Salesforce 252, SAP 214, Amazon Web Services 81, Oracle 63, Google 57, ServiceNow 57, TIM 47, Adobe 33, società in-house 13](/img/risultato-parziale/produttori.svg)

<small>Dati: [produttori.csv](/dati/risultato-parziale/grafici/produttori.csv) (tutti i produttori; 50 contratti cloud certi, 29 M€, non indicano il produttore)</small>

Dieci produttori fanno il 95 % del cloud esterno certo. Sette sono statunitensi, SAP è tedesca, TIM è il primo fornitore italiano con 47 M€. La giurisdizione è quella del prodotto, non del rivenditore: Microsoft 365 venduto da un'azienda italiana resta extra-UE ([metodo](/progetto/metodo-cloud-provider/)).

![Classi di importo del cloud esterno certo: i contratti sotto 40 mila euro sono il 69 % del numero e il 4 % del valore; i 41 contratti da 5 milioni in su sono lo 0,8 % del numero e il 50 % del valore](/img/risultato-parziale/importi.svg)

<small>Dati: [importi.csv](/dati/risultato-parziale/grafici/importi.csv)</small>

Il valore è molto concentrato. I 41 contratti da 5 M€ in su valgono metà del cloud esterno certo; quelli da 1 M€ in su, 193 su 5.068, ne valgono tre quarti. Controllare bene i contratti grandi sposta i numeri più di qualunque lavoro sulla coda.

## Chi compra

![Cloud esterno certo per tipo di ente: gestori di servizi pubblici 333 M€ (81 % extra-UE), enti non in IndicePA 259 (94 %), società pubbliche 239 (76 %), amministrazioni centrali 200 (49 %), enti locali 88 (90 %), regioni 83 (31 %), sanità 60 (80 %), università e scuole 16 (71 %), altri 11 (88 %)](/img/risultato-parziale/enti.svg)

<small>Dati: [enti.csv](/dati/risultato-parziale/grafici/enti.csv). Tipo di ente dalla tipologia ISTAT di IndicePA, con le stesse categorie delle campagne di accesso civico.</small>

I comuni e le altre amministrazioni locali sono 8.603 enti con contratti ICT, e 575 hanno almeno un contratto cloud extra-UE certo: spendono poco, ma quasi tutto extra-UE (90 %). Le cifre più grandi stanno nei gestori di servizi pubblici, come Hera e Acquedotto Pugliese, e nelle società, dentro e fuori IndicePA. Solo regioni (31 %) e amministrazioni centrali (49 %) comprano meno della metà del loro cloud esterno da produttori extra-UE.

Questi conteggi sono un minimo. Dei 1.854 enti che usano la posta Microsoft secondo mxmap.it, il 70 % non ha nessun contratto Microsoft riconosciuto nella banca dati ANAC ([tabellone § 5](/rendiconti/tabellone-bigtech/)).

![Cloud esterno certo per anno: 359 M€ nel 2024 (73 % extra-UE), 533 nel 2025 (83 %), 396 nei primi nove mesi del 2026 (65 %)](/img/risultato-parziale/anni.svg)

<small>Dati: [anni.csv](/dati/risultato-parziale/grafici/anni.csv)</small>

Il 2026 arriva a settembre e i contratti di fine anno non ci sono ancora. Tre anni non bastano per parlare di tendenza; la quota UE del 2026 (112 M€) è quasi tutta SAP (109 M€ in 25 contratti).

## L'incerto e l'accesso civico

![Incerto chiesto dalle campagne: marchio noto 1,55 su 1,66 miliardi, Polo Strategico Nazionale 3,29 su 3,30, residuo 4,46 su 5,35; in totale 9,30 su 10,31 (90,2 %)](/img/risultato-parziale/campagne.svg)

<small>Dati: [campagne.csv](/dati/risultato-parziale/grafici/campagne.csv)</small>

Le cinque campagne ([pagina](/progetto/campagne-accesso-civico-ict/)) preparano 13.089 richieste a 8.068 enti per 29.350 contratti. A e B chiedono listini e ordinativi delle convenzioni cloud e licenze, C i piani dei fabbisogni del PSN, D gli atti dei contratti incerti senza documento, E il servizio comprato con i fondi PNRR delle Misure 1.1 e 1.2. Nessuna richiesta è stata inviata.

Restano fuori 1,01 miliardi, e ogni contratto ha un motivo [V]:

| motivo | CIG | mld € |
|---|---:|---:|
| tra 5.000 e 40.000 €, stimati a campione invece di essere chiesti uno per uno | 31.702 | 0,50 |
| ente fuori dall'ambito dell'accesso civico o senza recapito (quotate, partecipate di minoranza) | 691 | 0,45 |
| documento che cita il CIG già trovato: si legge, non si chiede | 324 | 0,05 |
| sotto i 5.000 €, soglia delle campagne decisa da Fabio il 2/12 | 2.353 | 0,01 |
| PNRR 1.1 e 1.2 non nella campagna E | 26 | 0,002 |

Nessun contratto da 40.000 € in su è fuori senza motivo. Nella versione 1.0 erano 1.730 (3,57 miliardi): 1.001 sono entrati nella campagna D, 298 (1,20 miliardi) sono usciti perché non ICT, gli altri hanno già l'atto o sono di enti fuori ambito. Il dettaglio contratto per contratto è nell'[esito](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-12-07/risultato-parziale/riepilogo.md).

I contratti non ICT sono usciti con una regola di perimetro (`config/perimetro_via6.yaml`): la lettura degli atti con Claude dice «non ICT», nessun codice CPV è informatico e il testo non nomina cloud, hosting, server o simili. Sono 308 contratti dal 2024 per 1,63 miliardi, dagli impianti termici dell'ASP di Catanzaro (134,8 M€) agli autobus ibridi della Regione Calabria. Prima di applicarla ne abbiamo letti 48 a mano: 46 non ICT, 2 informatica non cloud, nessun cloud.

Che cosa aspettarsi [S]: se le risposte arrivassero tutte, PSN e marchio (4,84 miliardi, più del certo di oggi) diventerebbero in gran parte attribuibili; il residuo chiesto da D ed E (3,70 miliardi) finirebbe soprattutto in «informatica non cloud», come è successo leggendo gli atti. Quanti enti risponderanno non lo sappiamo: lo dirà la prima ondata.

## Quanto sono affidabili i certi

| componente | come l'abbiamo misurata | precisione |
|---|---|---|
| cloud esterno, prodotto e giurisdizione | settimo campione a cieco, 210 CIG nuovi ([obiettivo 6 § 1.4](/rendiconti/obiettivo-6/)) | 97,3 % degli euro, 89,1 % dei CIG (81,9-93,6 %); richiamo 99,0 % [V] |
| datacenter dell'ente | terzo campione a cieco ([cloud in proprio § 3](/rendiconti/cloud-in-proprio/)) | 85,7 % degli euro, 74,7 % dei CIG; valore corretto circa 1,66 mld (1,42-1,80) invece di 1,94 [S] |
| società ICT pubbliche | codice fiscale dal censimento MEF più verifica a mano dei grandi affidamenti | 84,0 % sul campione [V] |
| esclusione dei non ICT | campione a cieco di 399 CIG ([imbuto § 2.11](/rendiconti/imbuto-dove-siamo/)) | 98,7 %; nessun contratto cloud perso nel campione [V] |

Ogni contratto certo ha una prova registrata (via, livello, fonte). La parte meno precisa è il datacenter dell'ente.

## Limiti

I numeri sono valori di contratti pluriennali, non uscite di un anno: il valore dei CIG ICT è circa 3,5 volte il pagato, che nel 2024 è stato di circa 5,1 miliardi secondo SIOPE e BDAP [V]. Dal 2024 i massimali degli accordi quadro sono tolti per regola, ma 80 CIG dichiarano ancora 14,4 miliardi da verificare.

Un SaaS italiano che gira su AWS conta come italiano: lo abbiamo misurato solo sulla Misura PNRR 1.2, dove gli hyperscaler pesano 28,3 M€ su 128,6 ([obiettivo 6 § 3.3](/rendiconti/obiettivo-6/)). Gli affidamenti alle in-house senza gara non hanno CIG, per esempio Regione Lombardia verso ARIA e MEF verso Sogei. Il quarto trimestre 2026 manca. Gli SmartCIG pesano meno di 0,06 miliardi di cloud.

Il 2020-2023 non si somma al resto, perché per quegli anni i massimali non sono tolti e le licenze non sono verificate. Con importi lordi: certo extra-UE 0,66 miliardi, UE 0,03, Italia 1,72; incerto con marchio 2,08; residuo 8,20. Gli incerti di quegli anni (2.303 CIG da 40.000 €, 5,20 miliardi lordi) non sono nelle campagne. Proposta per Fabio: chiederli dopo aver applicato i tetti anche al 2020-2023.

Tutte le mancanze, con peso e gravità, sono nella [Mappa dell'imbuto § 4](/progetto/mappa-imbuto/).

## Confronto con fonti terze

Solo come ordine di grandezza. La dashboard di sovranita-digitale.it (19/9/2026) conta per Microsoft 1.857 M€ in 765 contratti, con dati OCDS lordi e filtro CPV [R]; noi, fra cloud, licenze e incerto, 1.324,5 M€ in 3.759 CIG netti ([tabellone § 6](/rendiconti/tabellone-bigtech/)). I bilanci di PSN dicono 3,8 miliardi di portafoglio ordini a fine 2025 e una quota di Secure Public Cloud del 15 % dei canoni [R]; i CIG PSN in ANAC valgono 4,38 miliardi netti ([imbuto § 4.1](/rendiconti/imbuto-dove-siamo/)). Il confronto con il Cruscotto Italia di AgID si farà alla fine; il censimento del patrimonio ICT 2026 di AgID non è pubblicato.

## Metodo e riproducibilità

Ogni contratto ha due stati: è cloud o infrastruttura? e di quale giurisdizione è il prodotto? Ciascuno può essere escluso con certezza, incluso con certezza o incerto. I livelli di classificazione (regole sul testo, dataset ANAC, Claude sul testo, Claude con gli atti di gara su 977 CIG, verifiche a mano, regola di perimetro) sono uniti in una sola tabella per contratto; se due livelli non concordano vince la prova più forte. Dettagli: [raffinamento](/progetto/raffinamento-imbuto/), [criteri di sovranità](/progetto/criteri-sovranita/), [imbuto](/rendiconti/imbuto-dove-siamo/).

Lo stato finale di ogni contratto è nei [dati aperti](/dati/risultato-parziale/): 667.303 CIG, CC BY-SA 4.0, con dizionario e sha256. I dati dei grafici sono in [/dati/risultato-parziale/grafici/](/dati/risultato-parziale/grafici/composizione.csv) (sette CSV, uno per grafico). Si rifà tutto con sei comandi, sul server, da un clone del repository:

```
python3 tools/verifiche/perimetro_via6.py 2026-12-07          # regola di perimetro (non ICT nel residuo)
python3 tools/verifiche/imbuto_spostamenti.py 2026-12-07      # stato finale per CIG
python3 tools/verifiche/incerti_fuori_elenco.py 2026-12-07    # incerti da 40.000 € fuori dall'elenco, con motivo
.venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py 2026-12-07   # campagne A-E
python3 tools/verifiche/risultato_parziale.py 2026-12-07      # numeri di questa pagina, grafici e loro CSV
python3 tools/verifiche/dati_aperti_risultato.py 2026-12-07   # dati aperti per contratto
```

La prova da clone pulito della versione 1.1 (`tools/verifiche/ripetibilita_risultato.sh`, commit d7d90157) ha rifatto la catena in circa 5 minuti: 18 file su 18 identici byte per byte ([esito](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/esiti/2026-12-07/ripetibilita-risultato/esito.txt)). La 1.2 cambia solo il quinto passo (`risultato_parziale.py` 0.3, che aggiunge grafici e CSV): rieseguito due volte, le 16 uscite hanno lo stesso sha256; la prova da clone ora confronta anche i grafici e i CSV. Le letture di Claude (L3, L4, via 6) non si rifanno: si rileggono dagli esiti versionati in git.

<details>
<summary>Ingressi con sha256</summary>

| ingresso | sha256 |
|---|---|
| `lavoro/imbuto/ict.csv` (imbuto 0.3.4, ripristinabile con `tools/ingressi_lavoro.py ripristina`) | `9604940172cd6f80b52617cf302fcaa7c7002fd06a1162ea93c782c9f8a2fd5c` |
| `report/metodo/llm/imbuto-g1g3/verificati.jsonl` (via 6) | `9ddb5487b6ba1af3c855ddc8481dc6a066427dd45d5f934f04b9f2aa9d88630c` |
| `config/perimetro_via6.yaml` | `a85e2957b19d791ddeb8816d16a61df6fdc7810964aa94c6e1bb04fdb2e83e28` |
| `esiti/2026-12-07/imbuto/perimetro-via6/perimetro-cig.csv` | `7e0eafe9ca2b885d6879db7cc58f0ac88f52120e06f15f627e1dff95f234c7d0` |
| `lavoro/imbuto/stati-finali.csv.gz` (stato finale unico) | `dc4d1de9690845aee17466f55da36a5ec9ecafdd0acf37dd0587534b950fa07e` |
| `esiti/2026-12-07/imbuto/spostamenti/riepilogo.json` | `3d8cfea9a36dc0e007058dd737cf9c04c4132898a5aea1c68802de9dd022aa34` |
| `esiti/2026-11-18/imbuto/tetti-cig-v2.csv` (massimali) | `9c90ebbcf32248f01be7d1474a4494e63f981444091787bac57f1f6a02239987` |
| `esiti/2026-11-18/imbuto/raffinamento-l2.csv` | `536cef26752663e344a6c7e0ef9ca48fb0584dab15fada3c0af9b6af36e06018` |
| `esiti/2026-11-18/imbuto/raffinamento-l3.csv` | `d1d5d5657ccd752c7c2a83753cfeaf90872f3e7fd43b6d6aaf0128bd6f0f3bd8` |
| `esiti/2026-11-19/imbuto/bdncp/v0.2/segnali.csv.gz` | `4143155146ca0d39c9366a1a66ad0542e6a1179f6e70740110f73ef325f07659` |
| `esiti/2026-11-18/imbuto/licenze-cig.csv` | `1cc5cc5e569bc731b0a33a83ece5fcec9eb2016b82e4a72c4436e86447fae3a7` |
| `esiti/2026-11-20/imbuto/datacenter/datacenter-cig.csv.gz` | `6773f03cd5bb20a2b907ea3f0f818a30199993d178e4fb3cec96b95013e09cc3` |
| `esiti/2026-11-20/accesso-civico/elenco-mancanti.csv.gz` | `d8065b7cbeec120e458db15f72264ace7b708ae5c93ba240627ea85f8400a754` |
| `esiti/2026-12-07/accesso-civico/incerti-fuori-elenco.csv.gz` | `0a9ca4fea100f6f0499c81c62c15ec7433e9aca3cd43b9d6e932e88f5b44a870` |
| `esiti/2026-12-07/accesso-civico/campagne/richieste.csv.gz` | `672570a7c8b78ed267db62c4c376337bce5b02c61b3640fe3be56195bbdf3766` |
| `lavoro/inhouse/cig-cf.csv.gz` (ente di ogni CIG) | `1056ed9b76fac44cb5bc6ba6806257d22657a6761030cb98cb68e634579bc6a0` |
| IndicePA, `amministrazioni.txt` del mirror (tipo di ente) | `112159030856758f85f723bd67380c80613bd1b90f85eba9bee8d4082b1268b1` |
| `esiti/2026-12-07/risultato-parziale/riepilogo.json` (uscita di questa pagina) | `c7f9d3f4d3785f5b2a8922aefd726fd8b58242419f71c100d49393249d97216f` |
| `/dati/risultato-parziale/contratti.csv.gz` (dati aperti) | `c26defa6fb5063620aa27ceea910ff859289e43b61b6a01f6fa8de267a40d781` |

</details>

## Lista di controllo di #78 {#9-stato-della-lista-di-controllo-di-78}

Fatto: livelli completati e uniti in una tabella per contratto (L4 finito, 977 su 977); un solo stato finale; risultati intermedi documentati ([imbuto](/rendiconti/imbuto-dove-siamo/), [mappa](/progetto/mappa-imbuto/), punti nave del [19/11](/rendiconti/punto-nave-2026-11-19/) e del [7/12](/rendiconti/punto-nave-2026-12-07/)); mancanze con peso e gravità; grafici; [integrazioni](/progetto/integrazioni/); [cruscotto dei contratti](/progetto/cruscotto-contratti/); dati aperti definitivi; i 1.730 contratti della 1.0 spiegati; prova da clone pulito.

In parte: il processo annuale è progettato ([pipeline giornaliera](/progetto/pipeline-giornaliera/), proposta) ma non provato su un mirror nuovo; il documento per gli enti (#34, #35) attende Fabio; nel cruscotto lo stato finale non è ancora una colonna.

Da fare, a cura di persone: la revisione della comunicazione da parte di un revisore esterno al gruppo (commento del 21/11 nel ticket) e la decisione di Fabio sugli invii e sugli incerti 2020-2023.

## Registro delle revisioni

| data | versione | modifica |
|---|---|---|
| 2026-12-07 | 1.0 | Prima versione (#78): tabella unica con L4 finito; certo, incerto e forbice per giurisdizione da `tools/verifiche/risultato_parziale.py` 0.1; precisione dei certi; copertura dell'incerto da parte delle campagne A-E; confronto con fonti terze; comandi e sha256; lista di controllo. |
| 2026-12-07 | 1.1 | I 1.730 CIG fuori dalle campagne spiegati uno per uno; regola di perimetro via 6 + CPV (308 CIG, 1,63 mld); incerto 10,31 mld (era 11,94), coperto al 90,2 % (era 63,7 %); un solo stato finale; dati aperti per contratto; prova da clone pulito. Commit d7d90157. |
| 2026-12-07 | 1.2 | Pagina riscritta, più corta, su richiesta di Fabio: cinque numeri chiave in apertura; sei grafici nuovi oltre alla forbice (composizione, produttori, classi di importo, tipo di ente, anni, campagne) generati da `risultato_parziale.py` 0.3 con i dati in CSV in /dati/risultato-parziale/grafici/; enti con cloud certo per giurisdizione (1.701 extra-UE su 20.402). Tolti o accorciati: la tabella delle campagne (sta nella loro pagina), la tabella dei 1.730 CIG (sta nell'esito), il dettaglio della regola di perimetro e della campagna D 0.3, il confronto con fonti terze in tabella, la lista di controllo in tabella. Numeri invariati rispetto alla 1.1; la versione 1.1 resta nel registro git (commit d7d90157). |
