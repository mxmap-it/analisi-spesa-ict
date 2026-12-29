# Registro delle decisioni

Una riga per decisione, con data, chi l'ha presa e perché. Le decisioni non si ridiscutono senza
un fatto nuovo; se una cambia, si aggiunge una riga nuova che la sostituisce, non si cancella la
vecchia.

**Ultimo aggiornamento:** 2026-12-18

## Obiettivo e perimetro

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-09-23 | L'obiettivo è la spesa ICT della PA **per giurisdizione del fornitore**, con i quattro bucket di mxmap.it (`it`, `eu_non_it`, `extra_eu`, `unknown`) | Fabio | È il secondo asse dell'Osservatorio, accanto alla posta |
| 2026-10-26 | L'obiettivo si restringe alla spesa in **servizi cloud esterni e datacenter/infrastrutture interne**: quanto in totale e quanto a fornitori nazionali, europei e big tech statunitensi. **Nessun altro obiettivo di analisi** | Fabio | È la spesa che incide sulla sovranità |
| 2026-10-26 | L'analisi della spesa deve essere un **processo ripetibile**: anni passati, anno in corso, anni futuri | Fabio | Va aggiornata, non rifatta |
| 2026-10-26 | Sei obiettivi in quest'ordine: mirror · disponibilità e integrità · stato per ente nel tempo · rendiconti con evidenze · strumenti · **spesa ICT, per ultima** | Fabio | Non si misura la spesa su dati di cui non si conoscono i buchi |
| 2026-10-26 | Nel mirror entrano **solo fonti che riguardano, direttamente o indirettamente, la spesa pubblica** | Fabio | Estendere DataCivicLab non significa ereditarne il perimetro |
| 2026-10-26 | **Regola ristretta**: entrano solo le fonti che servono all'obiettivo finale, la spesa ICT e cloud per giurisdizione. Escono aiuti di Stato, INPS, AIFA, DAIT, NoiPA, Ministero della Salute e OpenCivitas | Fabio | Sostituisce la regola precedente: la spesa pubblica non ICT non serve all'obiettivo |
| 2026-10-26 | **Prima ANAC, fino in fondo.** Poi la roadmap con tutti gli altri dataset mappati | Fabio | Concentrazione; ANAC è la spina dorsale |
| 2026-12-18 | In roadmap, **da fare più avanti**: per ciò che si acquista in abbonamento (licenze periodiche, SaaS, cloud con durata) si tipizzano durata e scadenza, per un **calendario dei rinnovi** per ente e prodotto; prima un'analisi dettagliata (#99). Uso dei dati che si aggiunge alla misura per giurisdizione, senza sostituirla | Fabio | A 12, 9 e 6 mesi dal rinnovo si possono proporre le alternative con valutazione comparativa e piano di migrazione |

## Mirror

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | ANAC **in tutti i formati** (CSV, JSON, TTL) e **da tutte le fonti** | Fabio | Poter confermare e approfondire i rendiconti |
| 2026-10-26 | **Anche l'OCDS bulk**, nonostante i 90 GB: l'archivio per contenuto fa collassare i mesi duplicati, e il risparmio diventa una misura pubblicabile | Fabio (opzione 1) | Sostituisce la proposta di escluderlo |
| 2026-10-26 | **Niente Wayback Machine e nessun recupero retroattivo**: ciò che è sparito si registra come perduto | Fabio | File grandi, copertura casuale |
| 2026-10-26 | Archivio **append-only, indirizzato per contenuto** (`sha256`), con una vista che replica i percorsi originali | Claude, approvato | Prova di cosa era pubblicato e quando; usabile da altri cambiando solo l'URL base |
| 2026-10-26 | Il mirror si ferma se lo spazio libero scende sotto **40 GB** | Claude | Sullo stesso server gira la produzione di mxmap.it |
| 2026-10-26 | Dati **sul VPS di mxmap.it per ora**, forse una macchina dedicata in seguito. Layout trasferibile con un `rsync` | Fabio | — |
| 2026-10-26 | SIOPE: via principale il bulk di `siope.it`; **anche la via BDAP va specchiata e confrontata** | Claude, su domanda di Fabio | Il difetto di BDAP è riferito da AgID, non verificato da noi |

| 2026-10-26 | **La giurisdizione si attribuisce al prodotto, non al fornitore.** Due lenti separate: prodotto (dalla descrizione della gara) e fornitore (chi incassa). La rete dei rivenditori è un tema a sé | Fabio, su indicazione di Pietro Biase | Misurato su marzo 2026: le gare che nominano Microsoft 365, Azure, AWS e Google sono vinte dal produttore fra lo 0% e il 5% delle volte |
| 2026-10-26 | **Sottoinsieme prioritario: i fondi PNRR per il cloud** (Misura 1.2 e collegate): quanta parte è andata a prodotti delle big tech statunitensi | Fabio | Denaro pubblico destinato esplicitamente al cloud, e tracciabile per CUP |

## Lavoro e strumenti

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | **Ricostruzione da zero** nel repository `mxmap-it/analisi-spesa-ict`, pubblico | Fabio | — |
| 2026-10-26 | Tutto il lavoro gira **sul server di mxmap.it**, con l'account `mxmap.it` e il Claude installato lì | Fabio | Job lunghi e ripartibili; ANAC respinge gli user-agent non-browser |
| 2026-10-26 | Push dal server con una **deploy key dedicata** a questo repository | Fabio | La chiave esistente era già legata a un altro repository |
| 2026-10-26 | Prima del codice, l'**analisi di strumenti e dataset nel README**, con le strade scartate | Fabio | Ora spostata in un documento a parte |
| 2026-10-26 | **Riusare il più possibile e scrivere meno codice possibile**; estendere DataCivicLab, ma prima costruire il nostro | Fabio | Il codice non scritto non va mantenuto |
| 2026-09-23 | **Qualunque licenza libera va bene**, si mescola tutto; fuori solo il non libero e i repo senza licenza | Fabio | Rilasciamo tutto |
| 2026-09-23 | Il backend di Biase **non si riusa** | Claude, condiviso | Licenza non commerciale; classificatore che si addestra sulle proprie predizioni |
| 2026-10-26 | **Tetto di sforzo in token al giorno**, non in tempo | Fabio | — |
| 2026-10-26 | Il tetto è **il 20% del limite settimanale dell'account, diviso per 7 giorni**: 2,86% al giorno. Conta il lavoro interattivo e quello automatico | Fabio | Il limite è condiviso con gli altri progetti |
| 2026-10-26 | **Il tetto vale a regime, non durante il setup**: fino al completamento di ANAC, che è il macro-obiettivo, si lavora senza tetto | Fabio | Oggi si costruisce |
| 2026-10-26 | Ogni lavoro è **legato a un ticket**; board di progetto nell'organizzazione | Fabio | — |
| 2026-12-02 | **IndicePA arricchito mensile** (transparency-monitor#4): sincronizzazione con versioni e poi convergenza; chi cambia un dato per ente aggiorna il proprio file pubblicato e la versione, chi lo consuma dichiara la versione usata (regola in AGENTS.md § 4); licenza dell'insieme CC BY-SA 4.0, parti OSM ODbL a parte; monitor AT canonico = transparency-monitor | Fabio | Versioni disallineate (indicepa-expand 0.5.1 contro 0.5.2), chiavi diverse fra progetti, doppioni; primo rilascio `indicepa-arricchito-2026-12` |
| 2026-12-13 | **Contribuzione esterna con agenti AI** (#93): chiunque abbia un agente AI collabora con un'istruzione facile («collegati qui, dai questo prompt e stai collaborando»); pipeline tecnica documentata e ripetibile da zero, per fase e per intero; chi contribuisce migliora anche il metodo e AGENTS.md nella stessa PR | Fabio | allargare la contribuzione esterna al go live; implementazione di riferimento hermescenter/opensource1st |

## Rapporti esterni

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | **AppaltIntel è commerciale: nessuna condivisione di metodo o lavorazioni.** Il loro documento interno resta riservato | Fabio | — |
| 2026-10-26 | Prima tornata di problemi da presentare **ad ANAC**, a stretto giro, attraverso contatti di Fabio | Fabio | — |
| 2026-09-23 | Il seme del registro delle giurisdizioni è il package di **aborruso**; proporgli di esternalizzare la lista in un file dati mantenuto da noi | Claude, da confermare con Fabio | Non partire da zero né in concorrenza |
| 2026-10-26 | **Cruscotto Italia di AgID: per ora lo lasciamo da parte.** Alla fine del percorso lo approfondiamo, ne raccogliamo ogni lezione appresa e lo usiamo per controvalidare i nostri risultati. Non è la base dell'analisi: niente fornitori, solo comuni, solo 12 mesi, dati aggregati | Fabio | Utile per controvalidare, non per misurare la giurisdizione |

## Comunicazione ad ANAC

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | A chiusura di ANAC: **sito aggiornato, un documento e una presentazione** per comunicare i problemi specifici | Fabio | — |
| 2026-10-26 | **Ogni problema ha un'azione correttiva e una metrica di non ricorrenza**: come risolverlo, e il controllo che dimostra che non si ripresenta | Fabio | Un problema senza soluzione proposta è una lamentela |
| 2026-10-26 | **Ogni affermazione è validata e controvalidata** per una via indipendente prima di uscire | Fabio | Evitare figuracce davanti all'autorità |

## Sito

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | Sito su **analisi-spesa-ict.mxmap.it**, GitHub Pages dalla cartella `docs/` di `main` | Fabio | — |
| 2026-10-26 | **Stesso framework, layout e grafica di osservatorio.mxmap.it** (Hugo, Bootstrap Italia) | Fabio | — |
| 2026-10-26 | Sito **conciso**, home **centrata sulla spesa ICT** anche se esce per ultima, **meno sezioni**, nessuna barra con la citazione di Microsoft | Fabio | La prima versione era troppo lunga |
| 2026-10-26 | I rendiconti si **pubblicano man mano**, non a lavoro finito | Fabio | — |

## Metodo

| Data | Decisione | Chi | Perché |
|---|---|---|---|
| 2026-10-26 | **Separare sempre ciò che abbiamo verificato noi da ciò che riportiamo da altri** | Claude, dopo l'errore su BDAP | Avevo scritto come fatto un difetto di BDAP riferito da AgID, e un blocco degli IP cloud riferito da DataCivicLab |
| 2026-10-26 | Un conteggio anomalo non è sempre un errore: si classifica come **errore, incongruenza, convenzione o assenza di schema** | Claude | I codici `CFAVCP-…` e le partite IVA estere sembravano errori e non lo erano |
| 2026-10-28 | **Prima la misura cloud** (big tech USA, provider UE, provider italiani su datacenter propri) con la mappa dei rivenditori, PSN compreso; **in-house e datacenter propri dopo**, come punto aperto (#52) | Fabio | Chiudere bene una misura prima di aprirne un'altra |
| 2026-10-28 | Classificatore **robusto, riusabile e testabile**: funzione pura (`tools/analisi/classifica.py`), tabelle in `config/`, ogni errore trovato diventa un caso in `tests/casi_classifica.yaml` che non si toglie | Fabio, implementato da Claude | Rendere le regole verificabili da terzi e portabili ad altri strumenti |
| 2026-10-28 | Il metodo pubblicato dichiara **difficoltà, vie di analisi, verifica umana alla cieca a campione e raccomandazioni** per semplificare il monitoraggio | Fabio | Il metodo è parte del risultato |
| 2026-10-28 | Le righe lette per scrivere una versione delle regole diventano **campione di sviluppo**; ogni misura si fa su un campione nuovo che esclude tutti quelli già visti, con copia cieca per gli annotatori | Claude | Non misurare la precisione sulle righe usate per tararla |
| 2026-10-28 | **Registro unico delle richieste e raccomandazioni** (ANAC, Consip, PSN, Sogei, DTD, ACN) in `report/metodo/richieste-e-raccomandazioni.yaml`, aggiornato man mano | Fabio | Rendere l'analisi più facile e manutenibile e dare capacità di monitoraggio al DTD e ai progetti indipendenti |
| 2026-10-28 | **Codice nostro al minimo:** a fine lavoro il metodo si propone come miglioramento degli strumenti esistenti (anac-pl-pp-cli di aborruso, #22), almeno per la parte ben gestita e manutenibile | Fabio | Ridurre la manutenzione e ampliare la capacità di analisi di terzi |
| 2026-10-29 | **Cloud sovrano = controllo giuridico dell'operatore, non origine del software.** Un servizio con data center in Italia, gestito da un'azienda italiana a controllo italiano non soggetta al CLOUD Act (immunità giuridica sul modello SecNumCloud 3.2) è cloud sovrano (IT), anche se usa software extra-UE (es. Sistema Cloud Toscana con VMware/Microsoft). Il software extra-UE si registra come *dipendenza tecnologica*, campo separato. Da applicare caso per caso a PSN Managed / Hybrid (stack hyperscaler gestito da PSN) | Fabio | Distinguere il cloud sovrano dal cloud delle big tech USA, coerente con i quadri europei (SecNumCloud, EUCS) |
| 2026-10-29 | **Classificazione via 6 costi quel che costi**, con attendibilità, ripetibilità e basi dati; ogni ostacolo diventa raccomandazione di policy (#55) | Fabio | È il cuore della misura e deve diventare ripetibile ogni anno con meno sforzo |
| 2026-10-29 | **Artefatti intermedi riusabili da terzi:** dataset CIG → atti (URL, sha256, testo estratto) e registro di classificazione per CIG con tutti i passaggi (come, perché, con quali strumenti), in formato strutturato con schema, documentato nella metodologia e tenuto aggiornato. Anche le conversazioni con gli agenti si versionano in git | Fabio | Riprendibilità da terzi con altri software; trasparenza del metodo |

## Decisioni aperte, che spettano a Fabio

1. ~~Valore del tetto~~: 20% del settimanale su 7 giorni. Resta da tarare quanti token vale un punto percentuale (#20).
2. ~~Permesso per la board~~: fatto, board su https://github.com/orgs/mxmap-it/projects/1
3. Da dove servire il **mirror pubblico** (#17).
4. Quando contattare **DataCivicLab** (#21) e **aborruso** (#22).
5. L'**invio del rapporto ad ANAC** e a chi (#19).

- 2026-10-26 — Fabio — Tolte dal perimetro mef_irpef e pagopa: sono entrate, non spesa ICT.
- 2026-10-26 — Fabio — Regole di progetto per persone e agenti AI in AGENTS.md (CLAUDE.md rimanda lì), per permettere ad altri di unirsi con i propri agenti.
- 2026-10-27 — Fabio — La pipeline di verifica dev'essere ripetibile da zero da ANAC o tecnici terzi, come sotto-consegna documentata (#47); è criterio di chiusura di ANAC.
- 2026-10-27 — Fabio — Documento e presentazione per ANAC contengono una sezione «Come riprodurre tutto» con pochi comandi copiabili (#34, #35, #47).
- 2026-10-27 — Fabio — Il cloud provider si rileva con più processamenti differenziati (lotto di convenzione, lotto nel testo, marchio, PSN, fornitore-provider, modello linguistico, indeterminato), ciascuno documentato come metodo; ogni contratto porta la via di attribuzione (#48, #50).
- 2026-10-31 — Fabio — **Imbuto a strati con livelli di attendibilità** (anche da confronto con un esperto esterno):
  1. classificare il facile;
  2. escludere con certezza ciò che è ben classificato come altro;
  3. escludere gli importi troppo piccoli, con soglia documentata e quota di spesa esclusa misurata;
  4. raggruppare il residuo in gruppi da approfondire, ciascuno con il suo metodo: mega contratti a mano; significativi con informazione mancante (es. PSN) tramite documenti e richieste di pubblicazione; significativi ma incerti tramite modello linguistico più revisione;
  5. fondo del barile: lettura con AI dell'Amministrazione trasparente e accesso civico automatizzato.

  I buchi misurati diventano richieste di policy, per esempio la pubblicazione dei piani dei fabbisogni PSN da parte del DTD (R20).

  Riferito dall'esperto, da verificare: le classificazioni dei dati di spesa pubblica in UE «non superano il 40-50%»; EuroTender e Zenodo usati in pipeline per le esclusioni.
- 2026-11-02 — Fabio — Imbuto (`report/metodo/imbuto.md`):
  - **universo dai CIG pubblicati dal 2020**, con vista per annualità e attendibilità per anno. I mondi attesi, 2020-2023 e dal 2024, sono da validare misurando la disponibilità dei link ai documenti; per il 2020-2023 eventualmente solo un sottoinsieme utile. Prima statistica di sovranità (11/11) sul 2024 e oltre;
  - **soglia d'importo 500 €**;
  - in **S5** anche la **consulenza IT riconducibile a infrastrutture in-house**, distinguendo consulenza IT da non IT e, nell'IT, infrastrutturale, migrazione e applicativa.
- 2026-11-03 — Fabio — Convenzioni e accordi quadro (`config/iniziative_ict.yaml`):
  - **«verificato» richiede più fonti indipendenti** (almeno due, di cui una dell'ente che ha bandito la gara: Consip, PCM, ecc.). Una sola fonte, o solo l'avviso di un ente aderente che cita il CIG, resta «da verificare».
  - **Licenze ≠ cloud.** Il produttore extra-UE dà la giurisdizione, ma una licenza installata on-premise non è spesa cloud: per ogni convenzione di licenze (es. Microsoft EA) va accertato cosa contiene (licenze on-premise, abbonamenti SaaS come Microsoft 365, consumo Azure) e in che proporzione.
  - **Ogni convenzione grossa ha un dossier analitico** (`report/convenzioni/`): documenti originali archiviati con sha256, cosa abbiamo compreso, dettaglio analitico, limiti. Ogni dossier passa poi per un **agente avversariale** che cerca di smontarne le assunzioni; si pubblica solo ciò che regge.
- 2026-11-03 — Fabio — Chiarimenti sui casi aperti dalle revisioni dei dossier delle convenzioni:
  1. **L'hosting dedicato è cloud** (ospita servizi per conto dell'ente).
  2. **Affidamenti intragruppo o a società in house** (es. Trenitalia → FSTechnology): si contano solo quando si sa **che cosa usa l'affidatario e come eroga i servizi**. Se usasse un hyperscaler extra-UE (es. solo AWS) non sarebbe sovrano. Finché non lo sappiamo: **incerto**, con l'azione per accertarlo.
  3. **PSN:** il bilancio 2025 non basta, perché lo sviluppo principale avviene nel 2026; serve il **bilancio 2026**. Fino ad allora la ripartizione PSN resta incerta.
  4. **Sovranità = controllo giuridico di chi eroga il servizio** (criterio di immunizzazione giuridica, già deciso il 29/10/2026), non il luogo dei dati o dei data center e non l'origine del software. Un prodotto USA gestito e offerto come servizio da un soggetto italiano a controllo italiano, in Italia, non è soggetto al CLOUD Act ed è sovrano; il software extra-UE è una *dipendenza tecnologica* separata. Vale per la sicurezza da remoto ID 2296 e per tutti i casi analoghi: decide la **catena di controllo** del fornitore che eroga.
  5. **Non inferire.** Ciò che non è accertato su fonte si marca **incerto**, con le azioni per portarlo a certezza (registro `report/convenzioni/incertezze.md`).
- 2026-11-03 — Fabio — **Sostituisce la regola «verificato = due fonti indipendenti»** (stessa data): non servono due fonti archiviate, **basta esserne sicuri** su fonte, senza forzature interpretative. In cambio ogni qualificazione di sovranità passa **sempre per un agente di revisione** che stabilisce se la sovranità è qualificabile **in base alla catena di controllo di chi eroga il servizio cloud**, non in base all'origine del prodotto (un prodotto extra-UE può essere gestito in proprio in modo pienamente sovrano). Se il revisore non è sicuro, resta incerto con l'azione per accertarlo.
- 2026-11-03 — Fabio — **Conta anche che cosa fa l'erogatore.** L'esposizione al CLOUD Act (e normative extra-UE analoghe) riguarda chi **eroga direttamente l'infrastruttura o il servizio cloud** e quindi detiene o controlla i dati. Una società a controllo extra-UE che fa **consulenza o servizi professionali** (progettazione, migrazione, gestione) **su infrastruttura del cliente** non porta la spesa fuori dalla sovranità: la sovranità segue chi gestisce l'infrastruttura. Il revisore di sovranità valuta quindi, per ogni servizio: (a) ruolo dell'erogatore (eroga il servizio cloud / opera su infrastruttura del cliente o di terzi); (b) catena di controllo di chi eroga e gestisce l'infrastruttura; (c) l'origine del prodotto solo come dipendenza tecnologica.
- 2026-11-03 — Fabio — **Criteri di sovranità in un documento dedicato** della metodologia (`sito/content/progetto/criteri-sovranita.md`): sintesi, regole, eccezioni, cosa porta a incertezza; aperto a critiche (issue con etichetta `criteri-sovranita`) e aggiornato a ogni nuova eccezione. Inoltre:
  - **Svizzera = sovrana** (non soggetta al CLOUD Act); si registra il paese CH;
  - **PSN rivenditore di servizi hyperscaler**: se il servizio è erogato da Microsoft/Google/AWS/Oracle il controllo è dell'hyperscaler (extra-UE); i servizi erogati da PSN in proprio seguono il controllo italiano di PSN;
  - **niente richieste alla SEC** che richiedano di dichiarare un'email: le catene che ne dipendono restano incerte con un'azione alternativa.

## 2026-11-03 — Accesso civico solo come ultima risorsa; database dei documenti PSN; lettura dei contratti Microsoft (Fabio, #55)
- **Accesso civico** (PSN, DTD, enti): solo come **ultima risorsa**, documentato e giustificato come compromesso. Prima si raccoglie tutto ciò che è pubblicato.
- **PSN:** si costruisce un database ampio dei **piani dei fabbisogni** inviati dagli enti e dei **Progetti** inviati dal PSN, con ricerca estesa per parole chiave ricavate dai documenti già trovati. Scopo doppio: misurare quanto è ottenibile da fonti pubbliche e dimostrare che questi documenti sono già pubblicati spontaneamente, per prevenire dinieghi. Analisi avversariale dei possibili motivi di diniego (d.lgs. 33/2013 art. 5-bis, clausola di confidenzialità, sicurezza).
- **Licenze Microsoft:** sì alla lettura dei contratti (censimento dei primi 50 con oggetto generico, campioni casuali del resto, controllo degli espliciti).
- **No** alla forbice provvisoria 44-100 % nell'imbuto per ora.

## 2026-11-03 — Amministrazione trasparente: robots.txt e anti-bot non bloccano la raccolta (Fabio, #55)
- **Base:** art. 9 c. 1 d.lgs. 33/2013 (verificato su Normattiva il 3/11/2026). Le amministrazioni «non possono disporre filtri e altre soluzioni tecniche atte ad impedire ai motori di ricerca web di indicizzare ed effettuare ricerche all'interno della sezione "Amministrazione trasparente"».
- **Regola:** sulle sezioni obbligatorie robots.txt non vincola. Contro le protezioni anti-bot sono ammessi un client da browser identificato e un ritmo basso. Restano esclusi la soluzione di CAPTCHA, la rotazione di IP o proxy e l'accesso ad aree riservate.
- **Ogni blocco è un'evidenza di violazione** da registrare e segnalare come raccomandazione. L'accesso civico resta solo per il dato che sul sito non c'è.
- **Perché:** la catena è sito → (solo se assente) accesso civico. Un blocco tecnico non equivale a «dato assente».
- Regola operativa in AGENTS.md §3.

## 2026-11-03 — Monitor dell'accessibilità di «Amministrazione trasparente» (Fabio, #61)
- **Byproduct deciso:** software autonomo e rieseguibile che censisce tutte le PA (registro ANAC art. 1 c. 32 L. 190/2012 + IndicePA) e misura se la sezione AT è indicizzabile (art. 9 c. 1 d.lgs. 33/2013), riconoscendo anche la piattaforma del portale (serve al dimensionamento dello scraping).
- **Pubblicazione nominativa: sì.** Open data con esito per ente (CSV + JSON, schema documentato, CC BY 4.0), una versione datata per giro mai sovrascritta più un «ultimo»; dashboard sul sito che legge l'open data (nessun numero copiato a mano), con ricerca, filtri per esito/tipo/regione/piattaforma e serie storica fra giri.
- **PEC:** saranno inviate da Fabio, non dagli agenti. Il modulo prepara le PEC (testo + allegati con sha256) e tiene un registro append-only degli eventi (invio, accettazione, consegna, risposta); la dashboard mostra lo stato degli invii e il giro successivo misura la risoluzione. L'invio automatico, se mai, va autorizzato a parte.
- **Architettura:** modulo separabile (`tools/trasparenza/`: README, METODO con versione e registro delle revisioni, schema, test, comando unico, licenza EUPL-1.2), senza dipendenze dal resto del repo salvo `requests` (e `playwright` facoltativo). Diventerà un progetto con GitHub e pagina propri; per ora è una sezione del sito (`/progetto/trasparenza-accessibilita/`).
- **Perché:** la catena sito → accesso civico richiede che il sito sia consultabile; un blocco tecnico è una violazione da misurare nel tempo, non un «dato assente».

## 2026-11-05 — Convenzioni ICT: carenze di trasparenza e accesso civico come rimedio di breve periodo (Fabio, #62)
- **Carenze in evidenza:** per ogni iniziativa e in sintesi per tipo di soggetto, la sezione `/convenzioni/` mostra cosa non viene pubblicato pur servendo a controllare spesa e sovranità (classi C1-C8 in `report/convenzioni/database/carenze.yaml`), con la base normativa o, se manca un obbligo, la ragione. «Verificato» = assenza constatata sulla pagina ufficiale con data; il resto è «da verificare».
- **Accesso civico generalizzato (art. 5 c. 2 d.lgs. 33/2013) come rimedio di breve periodo per carenze di policy.** È coerente con la regola del 3/11 («ultima risorsa»): si usa solo per dati che abbiamo cercato sulle fonti ufficiali e che le politiche di pubblicazione non prevedono, quindi non sono reperibili altrove. Le bozze con assenza ancora «da verificare» portano l'avviso di verificarla prima dell'invio.
- **Richieste minime** costruite sull'analisi avversariale dei dinieghi (`report/convenzioni/accesso-civico/analisi-dinieghi.md`): sezioni dell'offerta invece dell'offerta integrale, estrazioni già esistenti invece di elaborazioni, oscuramenti accettati.
- **Nessun invio:** le istanze le invia Fabio; registro `report/convenzioni/accesso-civico/registro.csv` (preparata / inviata / risposta / esito) mostrato sul sito; formato `spesaict.istanza/1` riusabile dal futuro sistema di invii massivi.
- **Rimedio strutturale:** una proposta di policy per classe di carenza (R08, R37-R42), così da non dover più ricorrere all'accesso civico.
- **Criterio del censimento:** iniziative ICT con CIG derivati dal 2024 (o nuove), quote per tipo di soggetto, soglie fuori Consip (3 derivati, 1 M€); storiche segnalate a parte (README della base dati).

## 2026-11-06 — Copie dei documenti delle convenzioni: repository pubblico con GitHub Release, non LFS (Fabio approva il repo; scelta Release verificata da Claude, #62)

- Fabio ha approvato un repository GitHub **pubblico** dedicato, `mxmap-it/convenzioni-ict-documenti`, per le copie dei documenti archiviati (~1.770 file, ~4,7 GB per iniziativa; 1.447 file distinti, 4,1 GB).
- **Release, non Git LFS.** Fatti dalla documentazione GitHub consultata il 6/11/2026:
  - LFS (docs.github.com, «About storage and bandwidth usage»): GitHub Free e Free for organizations hanno **10 GiB di spazio e 10 GiB di banda** LFS; la banda dei download, anche di terzi su repo pubblici, **conta sul proprietario**; superata la banda senza metodo di pagamento LFS si **disattiva fino al mese dopo**; superato lo spazio non si possono più caricare file (i cloni ricevono solo i puntatori). Con 4,1 GB, bastano 2-3 download completi al mese per bloccare tutto, oppure si paga.
  - Release (docs.github.com, «About releases»): ogni file **sotto 2 GiB**, **fino a 1.000 asset per release**, **nessun limite** sulla dimensione totale né sulla banda.
  - Quindi: una release per iniziativa (max 1.000 file; la più grande ne ha meno), nessun file oltre 2 GiB. GitHub espone il digest sha256 di ogni asset: verifica completa senza riscaricare.
- Il repo contiene solo README, licenza CC0 del manifest e `manifest.csv/json`; i documenti restano delle amministrazioni (riuso ex art. 7 d.lgs. 33/2013 e art. 52 CAD, citando la fonte). Esclusi: fonti non ufficiali e materiali interni (es. PDF Proteggimi, che comunque non è nell'archivio delle convenzioni).
- Caricamento dal portatile (il token GitHub non si porta sul server), con i blob copiati dal server.

## 2026-11-06 — DECISIONE (approvata da Fabio il 7/11/2026, «andiamo avanti su tutto»): destinatario dell'accesso civico per le gare Consip su delega (#62)

Stato: **approvata** come regola di instradamento; nessuna istanza inviata (ogni invio resta da approvare). Casi: ID 1774 SIAN (AGEA, `consip-1774`) e ID 2748 INAIL (`cig-B2FB115279`): in BDNCP la stazione
appaltante del CIG padre è l'ente, la pagina con i documenti è su consip.it (Consip centrale di committenza su delega).

- **Norma.** Art. 5 c. 3 d.lgs. 33/2013: l'istanza si presenta «all'ufficio che detiene i dati, le informazioni o i documenti» (in alternativa
  all'URP o all'ufficio indicato in AT); art. 5 c. 2: il diritto vale verso il soggetto che detiene il documento. Linee guida ANAC del. 1309/2016
  §5 e circolare FP 2/2017 §3: l'amministrazione che riceve un'istanza per documenti che non detiene la trasmette a quella che li detiene [R:
  testi da riarchiviare con sha256 prima dell'invio]. Il d.lgs. 36/2023 (art. 62-63) separa la fase di affidamento, svolta dalla centrale
  delegata, dall'esecuzione, che resta all'ente stipulante [R].
- **Atti** [V]: le pagine consip.it delle due gare pubblicano bando, disciplinare, capitolato e aggiudicazione a nome di Consip; il contratto
  si stipula fra ente e aggiudicatario (schema di contratto/AQ fra i documenti di gara).
- **Proposta di instradamento** (implementata in `tools/convenzioni/documenti_mancanti.py`, funzione `detentore`):
  - documenti della procedura (offerte, allegati di gara, verbali, aggiudicazione, chiarimenti) → **Consip** (bozza `mancanti-consip-s-p-a`);
  - atti di esecuzione (contratto stipulato, ordinativi/contratti esecutivi, flussi di monitoraggio, piani dei fabbisogni, proroghe e modifiche,
    listini applicati) → **ente delegante** (bozze `mancanti-agenzia-per-le-erogazioni-in-agricoltura`, `mancanti-istituto-nazionale-…`);
  - nei casi dubbi istanza a Consip con richiesta esplicita di trasmissione all'ente ex art. 5 c. 3 se non detiene il documento.
- Da decidere: approvare l'instradamento; se inviare a entrambi in parallelo per i documenti dubbi.

## 2026-11-07 — RUP: niente accesso civico ad ANAC (Fabio)
I RUP servono solo per i CIG da notificare e si raccolgono con due metodi:
1. navigazione web sulla pagina ANAC che indicherà Fabio, in Chrome vero, a ritmo basso, con gli eventuali CAPTCHA risolti a mano da Fabio;
2. analisi degli atti.

Il metodo è in visibilita-pa `METODO-RUP.md`. La bozza `anac-incaricati-bdncp` è annullata e non cancellata. R47 resta come raccomandazione (dato pubblico senza open data e dietro CAPTCHA), non come istanza. Il prototipo si fa con Fabio.

## 2026-11-07 — Via 6 su G1 e G3 «ad oltranza» (Fabio)
Il giro su G1 (196 CIG) e sui primi 1.000 di G3 continua senza lo stop sul totale, prima fissato a 360 USD-eq +20 %, perché «ci serve conoscenza». Resta il tetto giornaliero del giro. Lo stop si ripristina con `IMBUTO_STOP=1` (`tools/llm/imbuto_budget.py`). Approvato anche il costo di G1, circa 140 USD-eq.

## 2026-11-07 — Perimetro CPV: 79342 fuori, RX_ICT più largo, 3224 rinviato (Fabio, #44)
- **79342 marketing:** tolto da `CPV_ICT` (`tools/analisi/classifica.py`) e da `config/perimetro_cpv.yaml`. Prima c'è stata la review delle descrizioni: campione stratificato per importo, con tutti i CIG sopra 1 M€. Risultato: 3,0 % di ICT veri stimati, nessuno sopra 1 M€, tutti recuperati dal testo. Effetto: 5.706 CIG e 539 M€ dal 2024 passano in S1.
- **3224 telecamere/TV:** resta in lista. La review dà 79 % di videosorveglianza e 2,4 % di ICT stretto. Proposta: una sottoclasse «videosorveglianza» in S5, fuori dalla misura cloud. Decide Fabio.
- **RX_ICT:** aggiunti «sw» e «connettività» (imbuto 0.3.3). Effetto calcolato a parte: 3.593 CIG in più nel residuo S6, 4,1 mld, di cui 29 G1 per 3,8 mld. `ict.csv` si rigenera quando la via 6 sarà finita.
- Prove in `tools/verifiche/perimetro_cpv_effetto.py`, `esiti/2026-11-06/cpv/perimetro-effetto.json` e `report/cpv/review-79342-3224/`.

## 2026-11-09 — Accesso civico: destinatario = PEC istituzionale (protocollo)
**Chi:** Fabio. **Decisione:** le istanze di accesso civico generalizzato si inviano via PEC alla casella istituzionale dell ente (protocollo informatico / URP, da IndicePA), indirizzandole nel testo all ufficio preposto (ufficio che detiene i dati, art. 5 c. 3 d.lgs. 33/2013). Non serve individuare la PEC dedicata né il nome dell RPCT per l invio.
**Perché:** semplicità e robustezza: la PEC istituzionale è sempre presente in IndicePA ed è canale valido di presentazione; lo smistamento interno spetta all ente.
**Effetti:** il giro rpct_destinatari.py serve solo per (a) i 434 enti senza PEC in IndicePA, (b) RPCT come destinatario del riesame, (c) registro degli accessi e moduli online come contesto. Il nome RPCT resta campo C, non usato per l invio.

### Nota di correzione (9/11/2026, sera) alla decisione «Accesso civico: destinatario = PEC istituzionale»
Il numero «434 enti senza PEC in IndicePA» citato sopra non si riproduce: sul file finale (esiti/2026-11-09/accesso-civico/destinatari.csv.gz, giro concluso su 6.626 enti) gli enti senza PEC IndicePA per quel CF sono **775**; ne sono stati risolti 347 (338 via CF delle unità IndicePA, 7 dalla pagina AT, 2 per nome), ne restano **428**. La decisione non cambia.

## 2026-11-18 — Tutto pubblicato e sempre aggiornato (Fabio)
**Chi:** Fabio. **Decisione:** «tieni sempre tutto pubblicamente aggiornato e pubblicato». Le pagine nascoste del sito (rendiconti imbuto, obiettivo 6, perimetro CPV; pagine di progetto usi dei dataset, mirror pubblico, perché un mirror) sono state rese pubbliche ed elencate il 18/11; il rendiconto BDNCP e L. 190 (#74) è sul sito. Da ora ogni avanzamento si pubblica subito (regola in AGENTS.md § 6).
**Perché:** il lavoro deve essere consultabile da chiunque mentre procede, non solo a consegna.
**Limiti:** restano esclusi i materiali riservati (AGENTS.md § 3); stime e proposte restano marcate come tali. Le comunicazioni verso enti e terzi (email, PR, post) restano soggette ad approvazione caso per caso.

## 2026-11-18 — Imbuto largo e raffinamento a livelli, niente P1 (Fabio, #71)
**Chi:** Fabio. **Decisione:** la proposta P1/P1r (escludere a regola i CIG entrati per «sw» o «connettività» con CPV medici, di strumenti o di R&S) **non si applica**: «è meglio un imbuto più largo con maggiori livelli di raffinamento». Quei CIG restano nel residuo e sopra l'imbuto si aggiungono passaggi di esclusione sempre più costosi, anche con modelli più potenti. Stampanti, consumabili e cablaggio «non sono roba che ci interessa ai fini di servizi cloud»: escono dalla misura cloud.
**Come (Claude, stesso giorno):** `tools/llm/raffinamento.py`, nessuna modifica a `ict.csv`; ogni livello produce una tabella per CIG in `esiti/<data>/imbuto/raffinamento-*`. L2 regole (stampanti, consumabili, cablaggio, salvo testo cloud; campione 40/40 corretto); L3 Claude Opus sul solo testo per i CIG a segnale debole (esce solo con certezza alta); L4 via 6 con Opus e ricerca degli atti per ciò che L3 lascia incerto o dice cloud, e come arbitro dei disaccordi sull'asse cloud della revisione C1-C4. I disaccordi in cui entrambe le letture dicono «non cloud» (52 su 57) sono fuori dalla misura cloud senza arbitro.
**Perché:** un'esclusione a regola perde ICT vere (8 su 40 nel campione di P1); i livelli successivi le recuperano e registrano chi ha deciso cosa.

## 2026-11-19 — Banca dati contratti pubblici nell'imbuto: i quattro segnali, metodologia pubblica e ripetibile (Fabio, #74 #71)
**Chi:** Fabio. **Decisione:** «Sì, fai tutto, falli tutti e quattro e pubblica sempre la metodologia, integra la metodologia. Ricorda che tutto deve essere ripetibile poi come processo finale.» I quattro segnali BDNCP non sfruttati entrano nell'imbuto come livello B del raffinamento: B1 quadro economico (quota lavori ≥ 0,8 su S5/S6 senza testo cloud/data center → fuori dalla misura cloud), B2 in-house verificata sul codice fiscale dell'aggiudicatario contro l'anagrafica delle stazioni appaltanti, B3 durate effettive (avvio/fine contratto) per la quota annua, B4 PNRR su tre vie (flag del CIG, indicatori PNRR/PNC, CUP) più la catena v3.
**Come (Claude, stesso giorno):** `tools/verifiche/imbuto_bdncp.py` (deterministico, sha256 di ogni ingresso, esiti in `esiti/<data>/imbuto/bdncp/`); metodo nella pagina nuova `sito/content/progetto/raffinamento-imbuto.md` (tutti i livelli e la sequenza annuale dei comandi), RIPRODURRE.md; numeri nel rendiconto imbuto § 2.9. Guardiano `tools/llm/raffinamento_guardiano.sh` (cron 30 min) per far ripartire L4 dopo il tetto.
**Perché:** i dati sono già nel mirror e costano solo una lettura; danno esclusioni e controlli indipendenti dal testo dell'oggetto.

## 2026-11-19 — Punto nave, mappa dell'imbuto sempre aggiornata, test di ripetibilità (Fabio)
**Chi:** Fabio. **Decisione:** «facciamo punto nave, documentiamo bene tutto per dove siamo arrivati, e facciamo un attimo un test di ripetibilità … dataset usati, i suoi limiti, il disegno dell'imbuto, le mancanze e come cercheremo di risolverle e quanto gravi sono, uno o più grafici delle relazioni dei dati … in un modo molto ben comprensibile e manutenibile nel tempo».
**Come (Claude, stesso giorno):** fonte unica `config/mappa-imbuto.yaml` (20 dataset, 21 relazioni, 5 livelli, 11 mancanze con gravità a criterio fisso, piano e ticket); generatore `tools/pagina_mappa_imbuto.py` (pagina `/progetto/mappa-imbuto/` e tre grafici SVG senza dipendenze esterne, numeri letti dagli esiti più recenti); fotografia datata `/rendiconti/punto-nave-2026-11-19/`; test `tools/verifiche/ripetibilita.sh`. Regola in AGENTS.md § 1 e § 6. Ticket nuovi #76 (SmartCIG) e #77 (precisione S1).
**Perché:** una pagina generata da un file dati non invecchia insieme ai numeri e si mantiene cambiando una riga; la fotografia datata conserva il punto di partenza per confronti futuri.

## 2026-11-19 — Accesso civico massivo solo alla fine, dopo il rendiconto del risultato parziale (Fabio, #58 #78)
**Chi:** Fabio. **Decisione:** «Le richieste di accesso civico massivo le facciamo solo alla fine, dopo che abbiamo completato tutto quello che potevamo fare, avendo documentato estensivamente i risultati intermedi, con una metodologia dettagliatissima, ripetibile, riproducibile, con evidenziate tutte le mancanze, e quindi con un rendiconto che riterremo un risultato parziale con già grafici, pubblicazioni, integrazioni, open data definitivo, funnel di aggiornabilità.»
**Come:** traguardo #78 (checklist); #58 resta aperto ma in attesa di #78; M1 e M2 della mappa aggiornate; punto nave 1.1. Nessuna richiesta agli enti fino ad allora.
**Perché:** chiedere agli enti solo ciò che davvero manca, con un risultato pubblico e un metodo già verificabile alle spalle.

## 2026-11-19 — Revisione di coerenza del sito e controllo dei link a ogni build (Fabio)
**Chi:** Fabio («fai pure una bella revisione di coerenza di tutto ciò che c'è pubblicato»). **Come (Claude):** tre revisioni per sezione (progetto, rendiconti, convenzioni) contro i fatti attuali e le decisioni in vigore; correzioni nei generatori per le pagine generate; `tools/verifiche/link_sito.py` (link e ancore interni: da 16 + 26 rotti a 0), obbligatorio dopo ogni build (AGENTS § 6); cruscotto ANAC ripubblicato ogni giorno (`tools/pubblica_cruscotto.sh` nel cron delle metriche).
**Correzione grave:** la griglia delle convenzioni contava come «inviate» 115 istanze di accesso civico mai inviate (bozze ritirate e annullate): ora 31 bozze, 0 inviate.
**Perché:** il sito è pubblico e deve dire lo stato vero; i numeri superati restano visibili ma marcati, con il rimando alla Mappa dell'imbuto.

## 2026-11-19 — Soglia G3/G4 a 40.000 € (Fabio)
**Chi:** Fabio («Va bene»). **Decisione:** 40.000 € è il confine fra incerti significativi (G3) e coda (G4) del residuo S6; la coda G4 si stima dal campione. Era già in uso in tutte le versioni dell'imbuto come proposta. 500 € resta la soglia di misura (2/11).

## 2026-11-19 — Campioni a cieco annotati da Claude; contratti ricercabili e annotabili da una dashboard (Fabio, #40 #53 #78)
**Chi:** Fabio: «Sì, annotati da Claude, e servirà comunque che tutti i contratti siano ricercabili ed annotandoli a supporto con una Dashboard assieme alla pubblicazione dei risultati». **Decisione:** il campione a cieco «annotato da persone» del metodo v3 è sostituito dai campioni a cieco annotati da Claude (ciechi 1-6, settimo prima del rendiconto finale). Con la pubblicazione dei risultati serve una dashboard in cui **tutti** i contratti sono ricercabili e annotabili (da persone, a supporto e controllo): entra nella checklist del rendiconto del risultato parziale (#78), ticket #53.

## 2026-11-20 — Cloud in proprio: datacenter propri nella misura (Fabio, #52)

- **Si apre il capitolo «cloud in proprio»:** la spesa per i datacenter propri della PA entra nella misura accanto ai servizi cloud esterni (stato `dc-proprio` nella tabella unica degli spostamenti).
- **Giurisdizione:** un datacenter di proprietà dell'ente e gestito da lui è **sovrano (IT)** anche se usa tecnologia extra-UE (es. VMware): il produttore non può accedere giuridicamente ai dati né ai sistemi. Niente seconda lente «tecnologia» per la giurisdizione.
- **Calcolo scientifico** (supercalcolo, impianti dei datacenter di ricerca come CINECA-INFN): entra, come voce separata.
- **Contratti misti** (server e PC insieme): contano come datacenter solo se **prevale** la parte da datacenter; altrimenti restano incerti.
- **Acquisti delle società in-house per i propri datacenter:** entrano quelli sicuri.
- **Vista per società in-house:** si misura espressamente cosa comprano le società in-house (cloud esterno e infrastruttura), per capire cosa fanno.
- Definizione proposta e non contestata: entrano luogo del datacenter, server e storage, software di virtualizzazione; rete e gestione dei sistemi solo se la gara nomina il datacenter.

## 2026-11-20 — Elenco delle in-house dal censimento MEF; riproducibilità di tutte le fonti (Fabio, #81 #82)

- **Elenco delle società ICT in-house:** viene dal censimento ufficiale delle partecipazioni pubbliche (MEF, Dipartimento dell'Economia, CC BY 4.0), per codice fiscale; l'elenco Assinter resta come controprova. Pubblicato come dataset, con i siti web e un'analisi minima di software libero e riuso (catalogo Developers Italia e home page).
- **Riproducibilità:** riguarda tutte le fonti usate e i dataset derivati nostri, non solo il mirror ANAC (#81).
- **Accesso al MEF:** i 404 erano indirizzi vecchi (dt.mef.gov.it, pagine spostate su de.mef.gov.it); nessun blocco, nessun bisogno di altri IP. Restano valide le regole di AGENTS.md § 3 (niente rotazione di IP o proxy).
- **Non specchiato:** il file dei rappresentanti negli organi delle società (nomi di persone).

## 2026-11-20 — Società a controllo pubblico congiunto (Fabio, #82)

**Chi:** Fabio («Sì, scrivi il metodo di valutazione così come proposto»). **Decisione:** nel dataset delle società ICT pubbliche una società senza controllo dichiarato ma con **quota pubblica ≥ 50 %** è «a controllo pubblico congiunto» (presunzione relativa: art. 2 d.lgs. 175/2016; ANAC delibere 1134/2017 e 859/2019, riferite da commenti, testo ufficiale da archiviare) e **conta come le controllate** nel cloud in proprio; le in-house restano solo quelle con controllo analogo o affidamento diretto.
**Come (Claude):** quota pubblica = somma delle quote dirette dichiarate al censimento MEF da amministrazioni S13 e da società a loro volta pubbliche, calcolata a catena su tutto il censimento; verifica a mano dei soci (Società trasparente, bilanci, atti) per le attive con quota 30-50 % o con partecipazione indiretta e fatturato da 1 M€ (`config/inhouse_soci.yaml`, 3 risolte su 13). Società riconosciute nei CIG per codice fiscale o partita IVA (anagrafica ANAC delle stazioni appaltanti), non più per nome.
**Aperto (decisione per Fabio):** i soci quotati controllati di fatto dallo Stato (Leonardo nel Polo Strategico Nazionale: 30 % pubblico certo, 55 % con Leonardo) non sono contati come pubblici.
**Perché:** le società interamente pubbliche senza controllo dichiarato erano classificate come semplici partecipate; la norma e ANAC le trattano come a controllo pubblico.

## 2026-11-20 — Classe «controllata sostanzialmente»; il PSN (Fabio, #82)

**Chi:** Fabio («Sì, ma va indicata una classificazione differente come "controllata sostanzialmente" argomentando … sul fatto che non lo sia ancora giuridicamente»). **Decisione:** una società con quota pubblica di diritto sotto il 50 %, ma oltre il 50 % contando i soci quotati controllati dallo Stato, è «controllata sostanzialmente». Il PSN è il solo caso (30 % senza quotate, 55 % con Leonardo dal 2022, circa 100 % con TIM da settembre 2026). Argomenti di diritto contrari (quotate escluse da TUSP e trasparenza piena, controllo da provare in concreto, autoqualificazione di PSN, fuori da S13) nella pagina del dataset, § 2bis. Nessun effetto sulla giurisdizione (PSN è già cloud IT); il PSN non entra fra i servizi alle società pubbliche del cloud in proprio per non contarlo due volte.
**Dopo:** approfondimento sulla giurisprudenza del Consiglio di Stato sul controllo «in concreto» e sul controllo indiretto tramite quotate (richiesto da Fabio, in corso).

## 2026-11-21 — Niente colonna «livello di sovranità» (Fabio, #83 G)
Proposta respinta: la qualifica di sovranità sarebbe una definizione nostra, non ufficiale. Si resta alle quattro giurisdizioni di mxmap.it (IT / UE / extra-UE / sconosciuta).

## 2026-11-22 — Origine residenziale via tunnel (Fabio)
Fabio ha messo a disposizione un tunnel ssh verso la connessione residenziale (porta SOCKS 127.0.0.1:1080, un solo IP fisso), già usato da EU-China. La diagnosi «desktop» del censimento art. 9 può girare dal server attraverso il tunnel (`TRASPARENZA_PROXY`). Non è rotazione né proxy commerciale: un solo indirizzo, lo stesso del portatile; ogni tentativo registra IP e ASN.

## 2026-11-30 — IP residenziale dell'osservatore: pubblicabile (Fabio)
Fabio: «mi va bene che l'IP sia visionato pubblicamente, non lo vedo un problema». Quindi non si riscrive la storia git
per toglierlo. L'export continua a oscurarlo nei dati nuovi (scelta prudente di default, `_oscura` in
`tools/trasparenza/esporta.py`); se serve come prova del blocco per IP si può togliere l'oscuramento senza chiedere.

## 2026-12-01 — Accesso Civico Online e open data «accesso civico» (Fabio)
- La piattaforma per l'accesso civico generalizzato via PEC vive in un repository autonomo, `hermescenter/accessociviconline` (#86): Python + SQLite, AGPL-3.0, solo PEC, uso anche locale, MCP oltre alle API; costruita da zero con librerie esistenti; decisioni di dettaglio nel suo DECISIONI.md.
- La misura sistematica di ufficio per l'accesso civico, recapiti, RPCT, potere sostitutivo e registro degli accessi sta nel monitoraggio della trasparenza di questo progetto (#87) e diventa un **open data** specificato in `sito/content/progetto/opendata-accesso-civico.md`.
- Accesso Civico Online lo usa come arricchimento facoltativo (instradamento e moduli), con ripiego sulla PEC IndicePA: è una dipendenza dichiarata, quindi schema versionato e compatibilità annunciata.
- Ufficio/recapiti non pubblicati = violazione di un obbligo di pubblicazione; registro degli accessi assente = raccomandazione non seguita, contata a parte.

## 2026-12-02 — Campagne di accesso civico solo sulla spesa ICT (Fabio, #86 #58)
**Chi:** Fabio. **Decisione:** le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT** (convenzioni e accordi quadro, acquisti in adesione, progetti PSN, contratti ICT e cloud incerti). **Niente campagne** su «Amministrazione trasparente», PVL o monitoraggio FOIA: restano monitoraggio esterno (misure e open data, #87). Le campagne girano sull'istanza di Accesso Civico Online sul server. Nella stessa giornata: la pagina delle campagne va pubblicata subito e in dettaglio, con il blocco di categoria del modello di richiesta per ogni campagna (destinatari, riferimento, obiettivo, documenti richiesti e non richiesti, ripiego in caso di motivi ostativi).
**Come:** la proposta «AT non raggiungibile» non è più la prima campagna (`accesso-civico-campagne.md` 0.3); quattro campagne A-D in `config/accesso-civico/campagne/cmp-ict-*.yaml` con il programma comune `config/accesso-civico/campagne-ict.yaml`; numeri e calendario da `tools/verifiche/campagne_accesso_civico_ict.py`; pagina `/progetto/campagne-accesso-civico-ict/`. Stato «in preparazione»: approvazione e invio restano di Fabio e, per la decisione del 19/11, dopo il rendiconto del risultato parziale (#78).
**Perché:** l'unico obiettivo di analisi è la spesa ICT (decisione del 26/10); la trasparenza degli enti si misura, non si sollecita con campagne.

## 2026-12-02 (sera) — Campagne ICT: accorpamento, perimetro dell'accesso civico, soglia, PNRR, richiedente (Fabio, #86 #58)
**Chi:** Fabio. **Decisioni:**
1. **Ordine delle campagne:** si decide più avanti; resta la proposta (A e C prima, poi B, D, E).
2. **Fino a 10 contratti (CIG) dello stesso ente in una sola richiesta**, con i documenti della categoria chiesti per ciascun CIG. Il limite di Accesso Civico Online «al massimo 5 documenti per richiesta» si legge **per tipo di documento**, non per contratto (adeguati spec e modello di Accesso Civico Online).
3. **Fuori gli enti a cui l'accesso civico non si applica** (gestori di pubblici servizi per attività non di pubblico interesse, società quotate, partecipate di minoranza, enti di diritto privato), ma **ogni esclusione si registra come problema** (scarto con motivo e voce R in `report/metodo/richieste-e-raccomandazioni.yaml`). **Dentro, rigidamente, tutte le società in controllo pubblico** a cui l'accesso civico si applica (art. 2-bis c. 2 lett. b), anche fuori da IndicePA: quelle dell'analisi indicepa-expand (progetto visibilita-pa), del censimento MEF 2023 (quota pubblica a catena ≥ 50 % o controllo dichiarato) e le società ICT pubbliche (#82). Articolazioni ed enti soppressi si riconducono all'ente di appartenenza o al successore.
4. **Tutti i contratti da 5.000 €** in su: niente campione sotto 140.000 €.
5. **CIG PNRR incerti mai cercati in rete** (~8.281): prima la ricerca con i livelli L0-L6 esistenti (job ripartibile sul server), poi il residuo diventa la **campagna E «PNRR 1.2 residuo dopo la ricerca»**, oggi con numeri provvisori.
6. **Richiedente:** Associazione Hermes (Hermes Center), persona giuridica, nella persona del legale rappresentante.
7. **Indirizzo pubblico dell'istanza:** da decidere (forse sotto hermescenter.org).
**Come:** programma `campagne-ict.yaml` 0.2 (`limiti.max_cig_per_richiesta`, `max_tipi_documento_per_richiesta`, `importo_min_cig`, `perimetro_foia`, `richiedente`), campagne 0.2 e nuova `cmp-ict-e-pnrr-residuo.yaml`, `campagne_accesso_civico_ict.py` 0.2, copia del run indicepa-expand 0.5.1 in `dati/ingressi/indicepa-expand/2026-12r1/`, ricerca PNRR `tools/acquisizione/pnrr12.sh`.
**Perché:** meno richieste e meno giri verso lo stesso ente (i contratti di un ente si cercano negli stessi archivi: il carico cresce con i tipi di documento); nessuna società in controllo pubblico deve sfuggire perché manca da IndicePA; le esclusioni sono a loro volta un dato sul perimetro dell'accesso civico; i contratti PNRR cloud sono il sottoinsieme prioritario (26/10) e l'imbuto chiede di cercare in rete prima di chiedere.

## 2026-12-02 (notte) — Limite per ente e non per dominio PEC, inclusioni manuali, ricerca delle PEC mancanti (Fabio, #86 #58)
> **Corretta il 2/12/2026 (Fabio): l'inclusione o l'esclusione di singole società o enti non è una decisione di Fabio.** Gli esiti per ente riportati qui (ANCI, Infratel Italia, Autostrade dello Stato) sono **esito dell'analisi giuridica del progetto** ([rendiconto «Ambito soggettivo: Gruppo FS, RAI, Invitalia, CDP, SACE e società emittenti»](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), 1.0), **da revisione legale**. Di Fabio resta solo il criterio generale. Vedi la voce «L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata».

> **Corretta il 2/12/2026 (Fabio), vedi la voce «Correzioni di Fabio» più sotto:** il punto 1 **non è una decisione di Fabio** ma una **proposta, in attesa di Fabio** (registrata qui per errore); il punto 2 è **sostituito**: niente inclusioni a mano, ANCI, Infratel e Autostrade dello Stato entrano o escono per criterio verificato. Resta decisione il punto 3.

**Chi:** Fabio (punto 3); punto 1 proposta dell'agente; punto 2 non è una decisione di Fabio (vedi nota). **Decisioni:**
1. **[PROPOSTA, poi DECISA da Fabio il 2/12/2026: vedi «Decisioni di Fabio: capogruppo, consorzi di bonifica, nessun limite per dominio PEC»] Il limite di invio vale per ente destinatario, non per gestore o dominio PEC.** In Accesso Civico Online il limite «3 invii al giorno per dominio PEC» si disattiva di default (resta attivabile da una campagna come limite più stretto); restano 1 richiesta ogni 7 giorni per ente, una richiesta aperta per ente per campagna, rampa e tetto per campagna, finestre orarie e i limiti della casella mittente. Il calendario dell'osservatorio si ricalcola senza limite per dominio (`campagne-ict.yaml` 0.3, `limiti.invii_giorno_dominio_pec: null`).
2. **[SOSTITUITO il 2/12/2026] ANCI, Infratel Italia e Autostrade dello Stato entrano nelle campagne** con inclusione manuale motivata e fonte (`perimetro_foia.inclusioni_manuali`): ANCI è nel settore S13 (amministrazioni centrali) del censimento MEF 2023; Infratel è controllata al 100 % da Invitalia (società pubblica del MIMIT); Autostrade dello Stato è in house del MIT e interamente controllata dal MEF (pagine dei siti archiviate con sha256). Le regole automatiche le escludevano come «Stazioni Appaltanti» di IndicePA senza prova di controllo pubblico nel censimento MEF.
3. **Pipeline riproducibile per trovare la PEC degli enti che ne sono privi** (~200 enti fuori da IndicePA o senza PEC in IndicePA): fonti in ordine IndicePA (anche unità di fatturazione con lo stesso CF), registro delle imprese/INI-PEC se consultabili senza login o CAPTCHA (oggi no: si archivia l'evidenza), sito istituzionale (contatti, Amministrazione/Società trasparente), ricerca web registrata a mano (query, data, URL). Ogni PEC con URL, data, sha256 della pagina archiviata, metodo e attendibilità **[V]** (verificata sulla pagina ufficiale o nel registro IndicePA) o **[R]** (riferita, da controllare prima dell'invio). Nessun aggiramento di login o CAPTCHA.
**Come:** `tools/accesso_civico/pec_enti.py` 0.1 (ripartibile, progresso in `lavoro/accesso-civico-pec/visite.jsonl`), tabella `dati/accesso-civico/pec-enti.csv` letta da `campagne_accesso_civico_ict.py` 0.3, esiti in `esiti/2026-12-02/accesso-civico/pec/`, ricerche web in `config/accesso-civico/pec-ricerca-web.yaml`; metodo nella pagina delle campagne (0.3).
**Perché:** molti enti condividono pochi domini PEC (pec.it, legalmail.it, reti regionali): il limite per dominio allungava il calendario senza proteggere gli enti, il cui carico si governa già con il limite per ente; l'antispam dei gestori si governa con i limiti della casella. Le tre società/associazioni fanno spesa ICT rilevante e l'esclusione automatica era un difetto delle fonti, non del diritto. Una PEC senza prova non si usa per un atto con effetti giuridici.

## 2026-12-02 (notte) — Ambito soggettivo dell'accesso civico: FS escluse per legge, regole conoscitive (agente, proposta per Fabio, #86)
> **Corretta il 2/12/2026 (Fabio): l'inclusione o l'esclusione di singole società o enti non è una decisione di Fabio.** Gli esiti per ente riportati qui (Gruppo FS, RAI, CDP, Invitalia, Infratel, ISMEA, consorzi di bonifica) sono **esito dell'analisi giuridica del progetto** ([rendiconto «Ambito soggettivo: Gruppo FS, RAI, Invitalia, CDP, SACE e società emittenti»](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), 1.0), **da revisione legale**. Di Fabio resta solo il criterio generale. Vedi la voce «L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata».

**Chi:** agente, su richiesta di Fabio; le conseguenze sul perimetro restano **decisione di Fabio** (etichetta decisione-fabio).
**Esito:** Ferrovie dello Stato Italiane, Trenitalia, RFI (e ANAS e il resto del gruppo) **non sono tenute all'accesso civico generalizzato**: FS emette dal 2013 obbligazioni quotate su un mercato regolamentato (Dublino), quindi è «società quotata» per l'art. 2 c. 1 lett. p d.lgs. 175/2016, e l'art. 2-bis c. 2 lett. b d.lgs. 33/2013 esclude le quotate e le società da esse partecipate non controllate da PA in altro modo (ANAC, atto di segnalazione 3/2020). Restano escluse dalle campagne, con motivo di legge al posto di «gestore senza prova di controllo pubblico». Stessa causa per RAI (TAR Lazio 7333/2021, Cons. Stato 2655 e 7896/2022) e CDP.
**Proposte per Fabio:** (1) Invitalia (emissione quotata del 20/7/2017, dopo la data della definizione) e Infratel vanno trattate allo stesso modo: o entrambe incluse (lettura del testo) o entrambe escluse; (2) includere ISMEA e i 30 consorzi di bonifica (enti pubblici economici, c. 2 lett. a) e le 9 articolazioni ministeriali verso l'ente di appartenenza; (3) gestori privati, fondazioni ITS e partecipate di minoranza (c. 3): richieste limitate ai contratti strumentali all'attività di pubblico interesse invece dell'esclusione; (4) 16 emittenti col solo flag MEF: verificare data e mercato della prima emissione prima di escluderle; (5) prova pilota di poche richieste a RFI/Trenitalia sull'art. 35 c. 1 d.lgs. 36/2023.
**Come:** regole `config/ambito_soggettivo.yaml` 0.1 (tipi con base giuridica, fonti, esito, livello [V]/[R]; schede per ente), tabella `dati/ambito-soggettivo/enti.csv` da `tools/verifiche/ambito_soggettivo.py` 0.1 (legge gli scarti delle campagne, non le ricalcola), prove in `report/metodo/prove-ambito-soggettivo/`, pagina `/progetto/ambito-soggettivo-accesso-civico/`, R93 aggiornata.
**Perché:** il perimetro delle campagne deve poggiare su norme e fonti verificabili, non solo su incroci di dataset; le esclusioni di legge sono esse stesse un dato da raccomandare (R93).

## 2026-12-02 (notte) — Emittenti di obbligazioni: «quotate» solo con titoli ante-2016 ancora in circolazione; nessuna inclusione a priori (Fabio, #86)
> **Corretta il 2/12/2026 (Fabio): l'inclusione o l'esclusione di singole società o enti non è una decisione di Fabio.** Gli esiti per ente riportati qui (FS Italiane e gruppo, RAI, Invitalia, CDP, SACE, ATM, MM, SMAT, CAP, Veritas, TPER, SEA, AGSM AIM, TEA, ESTRA, Alto Garda Servizi, Alperia, Dolomiti Energia, ANCI, Infratel, Autostrade dello Stato) sono **esito dell'analisi giuridica del progetto** ([rendiconto «Ambito soggettivo: Gruppo FS, RAI, Invitalia, CDP, SACE e società emittenti»](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), 1.0), **da revisione legale**. Di Fabio resta solo il criterio generale. Vedi la voce «L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata».

> Di Fabio, in questa voce, sono i punti 1, 2 e 4 (criterio generale). L'analisi giuridica 1.0 giudica più probabile in giudizio la lettura «fatto storico» della lett. p: FS e gruppo, RAI, Veritas, SEA, AGSM AIM, TEA ed ESTRA restano incluse **con rischio alto di diniego**.

**Chi:** Fabio. **Decisioni:**
1. **Nessuna società si include o si esclude a priori** per il solo fatto di emettere strumenti finanziari quotati: vale per FS Italiane, Trenitalia, RFI, RAI, Cassa depositi e prestiti, Invitalia e per tutte le società che le regole escludevano come «quotate» (correzione di Fabio alla prima indicazione di includere senz'altro Trenitalia, RFI, Invitalia, RAI e CDP, che è sostituita da questa). L'esito per ciascuna è dell'analisi giuridica del progetto, non di Fabio.
2. **Criterio:** una società senza azioni quotate è «quotata» (art. 2 c. 1 lett. p d.lgs. 175/2016, richiamato dall'art. 2-bis c. 2 lett. b d.lgs. 33/2013) solo se ha **ancora in circolazione** strumenti diversi dalle azioni emessi entro il 31/12/2015 (31/12/2021 per il comparto energetico, art. 52 c. 1-bis d.l. 50/2022) e quotati su un mercato regolamentato. Se sono tutti scaduti o rimborsati e restano solo emissioni successive, non è «quotata» e, se in controllo pubblico, entra (c. 2 lett. b). Le controllate seguono la capogruppo: escluse come «partecipate da quotata» solo se la capogruppo resta quotata; si verificano anche le loro emissioni proprie. Ciò che non si conferma è marcato [da verificare].
3. **[SOSTITUITO il 2/12/2026, vedi «Correzioni di Fabio»; non è una decisione di Fabio: esito dell'analisi giuridica del progetto] ANCI, Infratel Italia e Autostrade dello Stato restano incluse a mano** con la fonte.
4. **Domanda per gli avvocati** nella R93 e nella pagina: se la qualifica della lett. p sia un fatto storico o cessi col rimborso, l'effetto dell'art. 26 c. 5-bis TUSP («successive emissioni effettuate in sostanziale continuità»), il contrasto con la giurisprudenza sulla RAI, le controllate, l'art. 35 d.lgs. 36/2023.
**Esito della verifica (agente, 2/12/2026):** entrano FS Italiane e il gruppo (titoli EMTN del 2013 rimborsati nel 2020-2021), RAI (titolo del 2015 rimborsato nel 2020), Invitalia (primo titolo nel 2017) e ATM, MM, SMAT, CAP, Veritas, TPER, SEA, AGSM AIM, TEA, ESTRA; restano escluse CDP (titoli del 2006 e del 2013 su Lussemburgo fino al 2029), SACE (perpetuo del 2015), Alto Garda Servizi (titolo del 2014 a Vienna fino al 2033), Alperia e Dolomiti Energia (energia, titoli fino al 2027 e al 2029). Campagne ICT 0.4: 12.894 richieste a 8.059 enti (28.373 CIG), fine stimata 10/3/2028 / 11/10/2030, allungata dalle 53 richieste a Trenitalia.
**Come:** `config/ambito_soggettivo.yaml` 0.2 (`criterio_quotate`, schede con `obbligazioni`: ISIN, date, mercato, stato, prove), `tools/verifiche/ambito_soggettivo.py` 0.2 (esito deciso per ente; conserva gli enti già classificati, prima una rigenerazione dagli scarti li perdeva), prove in `report/metodo/prove-ambito-soggettivo/obbligazioni/` (SHA256SUMS; bilanci grandi in `lavoro/obbligazioni/`, sha256 in LAVORO-SHA256SUMS), pagina ambito soggettivo 0.2, pagina campagne 0.4, R93.
**Perché:** l'esclusione delle emittenti di obbligazioni toglie dall'accesso civico grandi stazioni appaltanti (gruppo FS) per titoli che non esistono più; il perimetro deve dipendere da fatti verificati e ripetibili, e il rischio giuridico va dichiarato, non nascosto.

## 2026-12-02 — Correzioni di Fabio: niente inclusioni «a mano»; il limite per dominio PEC non è deciso (Fabio, #86)
> **Corretta il 2/12/2026 (Fabio): l'inclusione o l'esclusione di singole società o enti non è una decisione di Fabio.** Gli esiti per ente riportati qui (Infratel Italia, Autostrade dello Stato, ANCI, Hera) sono **esito dell'analisi giuridica del progetto** ([rendiconto «Ambito soggettivo: Gruppo FS, RAI, Invitalia, CDP, SACE e società emittenti»](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), 1.0), **da revisione legale**. Di Fabio resta solo il criterio generale. Vedi la voce «L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata».

**Chi:** Fabio. **Decisioni:**
1. **Niente inclusioni né esclusioni a mano nel perimetro dell'accesso civico.** Un ente entra o esce solo per un criterio dell'art. 2-bis d.lgs. 33/2013 verificato su fonte primaria (`config/ambito_soggettivo.yaml` 0.3, `criterio_ambito`): c. 2 lett. b, società in controllo pubblico con catena di controllo provata (bilancio, statuto, Registro imprese, censimento MEF, legge o DPCM istitutivo, prospetto approvato) e non «quotata» (`criterio_quotate`); c. 2 lett. c, enti privati con tutte e tre le condizioni (bilancio > 500.000 €, finanziamento maggioritario da PA per 2 esercizi consecutivi nell'ultimo triennio, organo di amministrazione o di indirizzo tutto designato da PA); altrimenti c. 3 (solo attività di pubblico interesse): fuori dalle campagne, esclusione registrata in R93. Ciò che non si conferma da fonte primaria si marca [R] e l'ente resta fuori fino a verifica. Tolti `perimetro_foia.inclusioni_manuali` e `cf_esclusi` (Hera è esclusa dal flag MEF «azioni quotate» e dalla sua scheda).
2. **[SUPERATO: deciso da Fabio il 2/12/2026, nessun limite; vedi la voce successiva] Il limite di 3 invii al giorno per dominio PEC non è stato deciso:** la voce della notte del 2/12 lo registrava per errore come decisione di Fabio. È una **proposta, in attesa di Fabio**. Fino alla decisione i calcoli usano lo scenario prudente (con limite, `limiti.invii_giorno_dominio_pec: 3`); il riepilogo e la pagina mostrano anche lo scenario senza limite (`limiti.scenari_dominio_pec`). Stessa correzione in Accesso Civico Online (DECISIONI.md, politica di invio 0.6: default di nuovo 3, spegnibile con `invii_giorno_dominio` = 0).
**Esito della verifica (agente, 2/12/2026), prove in `report/metodo/prove-ambito-soggettivo/enti/` (SHA256SUMS):**
- **Infratel Italia: dentro, c. 2 lett. b [V].** 100 % Invitalia, a sua volta 100 % MEF (prospetto Invitalia 2025; pagina «chi siamo» di Infratel); Invitalia non è «quotata» (nessun titolo prima del 2016); Infratel non ha LEI (GLEIF), quindi nessun titolo proprio quotato.
- **Autostrade dello Stato: dentro, c. 2 lett. b [V].** 100 % MEF per legge (art. 2 c. 2-sexies d.l. 121/2021), DPCM 9/4/2024, statuto («interamente partecipata dal Ministero dell'economia e delle finanze»), bilancio 2024; costituita nel 2024, nessun titolo, nessun LEI.
- **ANCI: fuori, c. 3 [V sui fatti, S sulla qualificazione].** Bilancio > 500.000 € (53,5 M€ nel 2025) e finanziamento PA maggioritario (conto prudente 70,0 %, 68,2 %, 87,4 % nel 2023-2025) ci sono, ma l'organo di amministrazione non è tutto designato da PA: lo statuto 2024 prevede membri del Comitato direttivo «designati dal Presidente dell'ANCI» e la cooptazione nel Consiglio nazionale (`tools/verifiche/ambito_anci_lett_c.py` 0.1). Domande per gli avvocati in R93: ANCI come PA ex art. 1 c. 2 d.lgs. 165/2001 («Comuni ... e loro consorzi e associazioni») e l'elezione da parte dei Comuni soci come designazione da PA.
**Come:** `config/ambito_soggettivo.yaml` 0.3, `tools/verifiche/ambito_soggettivo.py` 0.3, `tools/verifiche/ambito_anci_lett_c.py` 0.1, `config/accesso-civico/campagne-ict.yaml` 0.5, `tools/verifiche/campagne_accesso_civico_ict.py` 0.4 (calendario per scenario di limite PEC), pagine ambito soggettivo 0.3 e campagne 0.5, R93.
**Perché:** un perimetro «a mano» non è riproducibile né difendibile davanti a un ente che nega l'accesso; una decisione non presa non va presentata come presa (AGENTS.md § 3 e § 7).

## 2026-12-02 — Decisioni di Fabio: capogruppo con catena provata, consorzi di bonifica, nessun limite per dominio PEC, indici delle cartelle dati (Fabio, #86)
> **Corretta il 2/12/2026 (Fabio): l'inclusione o l'esclusione di singole società o enti non è una decisione di Fabio.** Gli esiti per ente riportati qui (Trenitalia, RFI, FSTechnology, Ferservizi, Grandi Stazioni Rail, FS Engineering, Busitalia, ANAS, Trenord, singoli consorzi di bonifica) sono **esito dell'analisi giuridica del progetto** ([rendiconto «Ambito soggettivo: Gruppo FS, RAI, Invitalia, CDP, SACE e società emittenti»](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), 1.0), **da revisione legale**. Di Fabio resta solo il criterio generale. Vedi la voce «L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata».

> Di Fabio, in questa voce, sono i criteri generali dei punti 1-4 (regola della capogruppo con catena provata, consorzi di bonifica come categoria, nessun limite per dominio PEC, indici delle cartelle).

**Chi:** Fabio. **Decisioni:**
1. **Controllate di una capogruppo: vale la regola della capogruppo, ma la catena va provata.** Ogni controllata si verifica nell'elenco delle partecipazioni del bilancio consolidato della capogruppo (o nel Registro imprese) con fonte e sha256; entra (c. 2 lett. b) se è controllata (consolidamento integrale) da una capogruppo in controllo pubblico e non «quotata». Vale per tutte le controllate di capogruppo verificate (`criterio_ambito.controllate`); il solo nome lascia l'ente «incerto» (tipo `controllata-catena-da-provare`).
2. **Consorzi di bonifica: dentro per categoria giuridica** (enti pubblici economici, art. 2-bis c. 2 lett. a d.lgs. 33/2013), con le fonti di legge e di giurisprudenza; il dubbio residuo è solo l'identità del singolo ente: se manca la prova si segnala, non si esclude.
3. **Nessun limite per gestore o dominio PEC** (corregge la voce «proposta» della notte del 2/12 e il punto 2 delle «Correzioni di Fabio»): in Accesso Civico Online `invii_giorno_dominio` = 0 di default (disattivo); un solo calendario per le campagne.
4. **Ogni URL di cartella citato deve rispondere:** pagina indice per `/dati/ambito-soggettivo/` (e `/dati/accesso-civico/`, `/dati/`).
**Esito (agente, 2/12/2026):** Gruppo FS dal bilancio consolidato FS 2025 (Report integrato, sha256 del PDF `0e6ebf540743…`, estratto in `report/metodo/prove-ambito-soggettivo/enti/`): dentro [V] Trenitalia, RFI, FSTechnology, Grandi Stazioni Rail (100 % RFI), FS Engineering già Italferr (100 % RFI), Busitalia-Sita Nord (100 % Trenitalia), Busitalia Campania (100 %) e Busitalia Veneto (78,78 %) tramite Busitalia-Sita Nord; identità del codice fiscale dal LEI GLEIF (registeredAs), nessuno strumento proprio in ESMA FIRDS. Dentro con identità [R] Ferservizi (100 % FS, nessun LEI) e ANAS (100 % FS, emissioni proprie 2015 da verificare). Trenord è joint venture 50 % Trenitalia / 50 % FNM (bilanci FS e FNM 2025): resta c. 3. Consorzi di bonifica (30): persone giuridiche pubbliche per l'art. 59 r.d. 215/1933 e l'art. 862 c.c. [V], enti pubblici economici per Cass. SS.UU. 17489/2025 e 1548/2017 [R, da rassegna della Corte dei conti] e per le leggi regionali di 9 regioni [V/R]; Emilia-Romagna, Lazio, Bolzano e Sicilia dicono «persone giuridiche pubbliche» (pubblici comunque); 29 confermati in IndicePA, 1 segnalato (cf 00971670674). Campagne: 12.891 richieste a 8.058 enti (28.364 CIG), fine stimata 10/3/2028 (minimo) / 11/10/2030 (prudente).
**Come:** `config/ambito_soggettivo.yaml` 0.4, `tools/verifiche/ambito_soggettivo.py` 0.4 (fonti nelle regole per nome, controllo dell'identità in IndicePA), `tools/pagina_societa_quotate.py` 0.2 (pagina indice `/dati/ambito-soggettivo/`), `config/accesso-civico/campagne-ict.yaml` 0.6, `tools/verifiche/campagne_accesso_civico_ict.py` 0.5 (scenario unico), pagine ambito soggettivo 0.4 e campagne 0.6, R93 (`ambito_0_4`, `richiesta_4`); Accesso Civico Online commit 2320de9.
**Perché:** l'inclusione deve poggiare su fonti primarie anche quando la regola è generale (capogruppo); per i consorzi la natura pubblica è scritta nella legge e il dubbio era solo di identità; il limite per dominio rallentava le campagne senza proteggere i singoli enti.

## 2026-12-02 — L'ambito soggettivo di ogni ente si decide con analisi documentata pubblicata, non con decisioni puntuali di Fabio (Fabio, #86)
**Chi:** Fabio. **Decisione:** l'inclusione di FS, del Gruppo FS e degli altri casi analoghi nelle campagne di accesso civico **non è una decisione di Fabio**. Serve un'**analisi giuridica del progetto**, basata su documenti e pubblicata come **rendiconto online** versionato. L'ambito soggettivo di ogni ente si decide con quell'analisi, non con decisioni puntuali di Fabio, al quale resta il **criterio generale** (art. 2-bis verificato su fonte primaria, criterio della circolazione dei titoli, regola della capogruppo con catena provata, consorzi di bonifica come categoria). Le voci precedenti che attribuivano a Fabio l'inclusione o l'esclusione di singole società (FS e gruppo, RAI, Invitalia, CDP, SACE, ANCI, Infratel, Autostrade dello Stato, società locali) sono corrette con una nota.
**Esito dell'analisi (agente, 2/12/2026, [rendiconto 1.0](https://analisi-spesa-ict.mxmap.it/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale):**
- la lettura della lett. p TUSP come «fatto storico» è la più probabile in giudizio: TAR Lazio 7333/2021 e Cons. Stato 2655/2022 hanno escluso la RAI su un'istanza del 29/10/2020, dopo il rimborso del titolo 2015 (28/5/2020); a favore anche l'art. 26 c. 5-bis TUSP e la ratio del mercato;
- incluse **con rischio alto**: FS Italiane e controllate (Trenitalia, RFI, FSTechnology, Ferservizi, Grandi Stazioni Rail, FS Engineering, Busitalia, ANAS), RAI (rischio molto alto), Veritas, SEA, AGSM AIM, TEA, ESTRA; incluse: Invitalia e Infratel (rischio medio), ATM, MM, SMAT, CAP, TPER, Autostrade dello Stato; escluse: CDP, SACE, Alto Garda Servizi, Alperia, Dolomiti Energia, Trenord, Aeroporti di Roma, ANCI (c. 3);
- blocco «Ambito di applicazione» delle società a rischio alto con le basi in subordine (art. 2-bis c. 3; art. 35 c. 1 d.lgs. 36/2023, applicabile ai settori speciali per l'art. 141 c. 3 lett. c);
- i 9 uffici con codice fiscale proprio entrano: richiesta intestata all'ente di appartenenza e inviata all'ufficio che detiene gli atti (art. 5 c. 3 lett. a d.lgs. 33/2013); un'istanza dalla nostra PEC a un'email ordinaria è valida (art. 65 c. 1 lett. c-bis CAD; Circolare FOIA 2/2017), ma si cerca prima il domicilio digitale della società nel registro delle imprese (art. 16 c. 6 d.l. 185/2008) a mano su INI-PEC;
- IndicePA aggiornato al 2/12/2026; campagne: 12.912 richieste a 8.066 enti (28.448 CIG), fine stimata invariata.
**Come:** prove in `report/metodo/prove-ambito-soggettivo/analisi-giuridica/` (FONTI.tsv, SHA256SUMS), `config/ambito_soggettivo.yaml` 0.6 (`analisi_giuridica` per scheda), `tools/pagina_societa_quotate.py` 0.3, `tools/verifiche/campagne_accesso_civico_ict.py` 0.6, `tools/verifiche/recapiti_pec.py` (uffici dall'analisi dell'ambito), pagine ambito soggettivo 0.6 e campagne 0.8, R93.
**Perché:** un perimetro che dipende da decisioni puntuali non è difendibile né riproducibile; un'analisi pubblicata, con fonti e rischio dichiarato, si può rivedere da un legale e citare nelle richieste.

- **2026-12-02 — Nomi di persone fisiche già pubblici all'origine** (Fabio Pietrosanti): si pubblicano per intero, con fonte e data (es. nomi degli RPCT in `esiti/2026-11-09/accesso-civico/destinatari.csv.gz`). Perché: sono già pubblici per obbligo di legge e servono a instradare richieste e riesami. Regola aggiornata in AGENTS.md § 6.
- **2026-12-02 — IndicePA arricchito mensile, monitoraggio AT canonico in transparency-monitor** (Fabio; scelta del canonico delegata): rilascio mensile «molto arricchito» con fonte per valore e conflitti espliciti, sincronizzazione per versioni e poi convergenza; il monitoraggio della sezione AT converge su transparency-monitor dopo un confronto pubblicato su tutti gli enti in comune. Dettagli: mxmap-it/transparency-monitor#4.

## 2026-12-02 — Programmazione delle richieste: prima richiesta singola, poi una al mese per ente (Fabio, #86)

Decisione di Fabio: per ogni ente la **prima richiesta riguarda un solo documento** (un tipo di documento di un solo contratto); dopo **30 giorni** parte la seconda con il resto **aggregato** (fino a 10 CIG e 5 tipi di documento per richiesta), poi una al mese finché l'ente ha richieste. Tutte le campagne di uno stesso ente confluiscono in questa sequenza: al massimo una richiesta al mese per ente, la prima singola. Nessun limite per dominio PEC (già deciso). Perché: la prima richiesta piccola misura come risponde l'ente con il minimo carico; le successive restano diluite.

Scelte di attuazione dell'agente, dichiarate e da confermare (proposta per Fabio), in `programmazione_mensile` di `config/accesso-civico/campagne-ict.yaml`:
- **regola del primo documento**: campagna con priorità più alta in `ordine_campagne` (proposta A, C, B, D, E) fra quelle che hanno richieste per l'ente → sotto-campagna più prioritaria e suo primo giro → contratto (CIG; per A l'iniziativa) di importo maggiore del giro → documento con criticità più alta (il primo dell'elenco del modello della campagna; per A la categoria più critica fra quelle chieste per l'iniziativa);
- i 30 giorni sono **giorni di calendario dall'invio** (non dalla consegna);
- **documento** = un tipo di documento per un CIG (per A per un'iniziativa);
- le richieste aggregate non mescolano campagne (in Accesso Civico Online una richiesta appartiene a una campagna); il primo giro perde il documento già chiesto;
- casella: default prudente di Accesso Civico Online (1 casella, 100 invii al giorno), perché i limiti del contratto del gestore non sono decisi;
- quando la casella non basta passa prima l'ente con più richieste ancora da inviare.

Esito (`tools/verifiche/programmazione_mensile_aco.py` 0.1, `esiti/2026-12-02/accesso-civico/programmazione-mensile/`): 8.066 enti, 20.978 PEC (8.066 singole, prima 12.912), 87.642 documenti; nessun ente riceve soltanto la singola; fine stimata 27/6/2031 per le 54 richieste a Trenitalia (prima 10/3/2028 con giri a 7 giorni, 11/10/2030 a 37); con una casella le prime richieste partono entro il mese 6, ne servirebbero 5 per farle partire tutte nel mese 1. In Accesso Civico Online: limiti di campagna `richiesta_singola` e `prima_richiesta_singola` (spec 04 0.12, CAM-R04c e CAM-R04d, commit 8b5eb51).

## 2026-12-03 — Pipeline giornaliera e campagna permanente di accesso civico (obiettivo di Fabio; il resto è PROPOSTA PER FABIO, #89)

**Obiettivo di Fabio (3/12/2026):** un sistema online che ogni giorno, in automatico, riprocessa la pipeline (mirror, imbuto, acquisizione L0-L7 compresa la sezione Amministrazione trasparente, fonte canonica AT in transparency-monitor) e invia l'accesso civico dove serve tramite Accesso Civico Online, con una campagna permanente.

**Progetto (proposta, nessun cron, nessun invio):** pagina [Pipeline giornaliera](https://analisi-spesa-ict.mxmap.it/progetto/pipeline-giornaliera/) 0.1; spec 19 di Accesso Civico Online (hermescenter/accessociviconline#18); epica #89 con i passi mancanti P0-P11.

**Proposte per Fabio:**
- **approvazione per regole** della campagna permanente: Fabio approva una volta campagna e regole (categorie, soglie, enti ammessi, testo); le righe conformi entrano in coda da sole con digest giornaliero, limite di 50 righe nuove al giorno, campione del 5 % da confermare, pausa immediata, regole valide 90 giorni; le righe fuori regola aspettano il suo sì. **Cambia la decisione «ogni campagna approvata da una persona prima dell'invio»**: senza il sì esplicito vale l'alternativa prudente (un'approvazione al giorno del lotto del giorno). Proposta: la prudente per 30 giorni, poi le regole;
- **la decisione del 19/11 resta** (accesso civico solo dopo il rendiconto del risultato parziale, #78): la pipeline prepara le righe, la campagna resta in bozza;
- orari della pipeline (01:00 mirror, 02:00 imbuto, 04:00 acquisizione, 07:00 righe, 09:00 pubblicazione) come cron solo dopo 14 giorni di prova a vuoto e con l'ok di Fabio;
- L5 (ricerca con modello) nella pipeline: da decidere, con tetto di token al giorno.

**Perché:** un documento introvabile oggi si chiede una volta sola, senza preparare a mano una campagna per ogni lotto; ogni documento ottenuto torna nell'imbuto come atto L7 con sha256.

## 2026-12-02 — Caselle PEC: più caselle economiche invece di Legalmail Massiva (Fabio, #86)

Decisione di Fabio, presa su Accesso Civico Online (D-27 nel suo `DECISIONI.md`): **niente Legalmail Massiva** (450 € + IVA l'anno, troppo costosa); si attivano **più caselle PEC economiche**, anche di gestori diversi, se ne **misurano** i limiti effettivi con la taratura prudente di ACO (da 2 / 20 / 50 invii al minuto, all'ora e al giorno, +25 % dopo ogni giorno provato, ritorno all'ultimo valore sicuro al primo segnale) e gli invii si distribuiscono nelle **24 ore** dei giorni utili. Aggiunta di Fabio: caselle di **invio** e di **ricezione** separate, con il domicilio digitale per le risposte scritto nella richiesta. Rischi contrattuali (uso da software vietato su alcune caselle ordinarie, policy Aruba contro più account, sospensione che blocca anche la ricezione) registrati in ACO come informazione.

In `config/accesso-civico/campagne-ict.yaml` 0.9: scenario base **1 casella di ricezione + 3 di invio**, tetto a regime 200 invii al giorno per casella [S] (limite pubblicato di Postecertifica Base), avvio a 50 con la taratura; scenari con 2, 3 e 5 caselle di invio (`programmazione_mensile_aco.py` 0.3). Quali gestori comprare resta da decidere (Fabio).

## 2026-12-03 — Invio 7 giorni su 7, caselle 1+3, vincolo dei 4 mesi (Fabio, #86)

**Decisioni di Fabio del 3/12/2026** (registrate anche come D-29 in `DECISIONI.md` di Accesso Civico Online):

1. **Invio 7 giorni su 7, nelle 24 ore.** Sabato, domenica, festivi, prefestivi e 5-25 agosto non sono più esclusi di default; restano opzioni (`escludi_festivi`, `niente_vigilia_festivi`, `pausa_agosto` in `config/accesso-civico/campagne-ict.yaml` 0.10; in ACO LIM-08 con le esclusioni spente). Restano esclusi solo i giorni che il software esclude per ragioni tecniche motivate (nessuno oggi).
2. **Prima campagna: 1 casella di sola ricezione + 3 caselle di invio di gestori diversi.** La taratura misura i limiti inviando a **ritmo costante**: invii distribuiti in modo uniforme nelle 24 ore al valore corrente, aumento graduale (+25 % dopo un giorno provato, ritorno all'ultimo valore sicuro al primo segnale). Verificato sul codice di ACO: lo scheduler distribuiva già la quota del giorno nei giri della finestra, ma dopo un avvio tardivo o una pausa poteva recuperare a raffica; corretto con SCH-R02.6 (quota di ogni giro ≤ 1,2 × tetto di oggi / giri della finestra), con test (ACO commit 123112d).
3. **Vincolo nuovo: entro 4 mesi dall'inizio si invia tutto** (tutte le richieste di tutte le campagne). Nel programma `vincolo_mesi: 4` (mese = 30 giorni, 120 giorni).

**Esito** (`tools/verifiche/vincolo_4_mesi_aco.py` 0.1, `esiti/2026-12-03/accesso-civico/vincolo-4-mesi/`; pagina [campagne](https://analisi-spesa-ict.mxmap.it/progetto/campagne-accesso-civico-ict/#vincolo-4-mesi) 0.12): con la regola attuale (singola, poi una ogni 30 giorni) 8.066 enti, 20.978 richieste, 87.642 documenti; fine al mese 54 (20/5/2031); **oltre il mese 4: 476 enti (5,9 %), 1.517 richieste (7,2 %), 27.748 documenti (31,7 %)**. In 4 mesi entrano 4 richieste per ente (7 con 15 giorni, 14 con 7).

**Proposta per Fabio (non decisa):** scenario **S7** solo per i 476 enti oltre soglia: una richiesta ogni 15 giorni; singola, poi una richiesta «elenco» di 3 documenti già esistenti (piano ICT o di migrazione al cloud, inventario dei servizi cloud, registro dei contratti), poi i contratti di importo maggiore in 5 richieste da 10 CIG. Tutto entro il mese 4, al massimo 7 richieste per ente e 50 documenti per richiesta (salvo la richiesta A di Consip, 75), nel dettaglio il 96,7 % dell'importo degli enti oltre soglia, 4.745 CIG solo nell'elenco. Alternativa più prudente sul carico: **S5** (intervallo di 30 giorni, al massimo 4 richieste, nel dettaglio il 66,5 %). Le altre vie (più CIG per richiesta: fino a 759 documenti in una richiesta; solo intervallo più corto; solo tetto per importo) non rispettano il vincolo o lo rispettano con richieste da centinaia di documenti (Circolare FOIA 2/2017 § 7 lett. d, letta sul testo archiviato).

**Proposte per gruppo (a Fabio caso per caso):** Trenitalia con richiesta su misura (contratti applicativi con FSTechnology, che riceve 419 dei suoi 630 CIG ICT); aziende sanitarie della coda lunga con analisi apposita (richiesta per gara invece che per CIG); RAI (rischio molto alto) solo richiesta singola come prova; esclusi (quotate e controllate) con **rendiconto automatico per soggetto** (prototipi Trenitalia, RAI, CDP in `/rendiconti/soggetti/`, `tools/verifiche/rendiconti_soggetti.py`, estensione #90) e analisi apposita dell'ambito per le anomalie (Archivio centrale dello Stato, Croce Rossa Italiana); 34 enti senza PEC con il registro delle imprese consultato a mano. Raccomandazione R97 (inventario pubblico dei servizi cloud per ente).

**Perché:** la fine al mese 54 la decidono pochi enti con molti contratti; il vincolo dei 4 mesi si rispetta solo cambiando la regola per quei 476 enti, e la scelta fra carico per l'ente e dettaglio ottenuto spetta a Fabio.

## 2026-12-07 — Regola di perimetro via 6 + CPV, campagna D estesa, un solo stato finale (istruzione di Fabio su #78; agente)

**Istruzione di Fabio del 7/12/2026 su #78:** chiudere le mancanze tecniche del risultato parziale. Bisogna spiegare i 1.730 CIG da 40.000 € fuori dalle campagne e correggere le regole di perimetro per i non ICT finiti nell'incerto. Per gli ICT veri rimasti fuori va decisa con una regola documentata l'entrata nelle campagne D/E. Infine serve un solo stato finale.

1. **Regola di perimetro PER** (`config/perimetro_via6.yaml`, `tools/verifiche/perimetro_via6.py`). Un CIG esce come non ICT solo se tre condizioni valgono insieme:
   - la via 6 dice «non ICT»;
   - nessun CPV è nella lista bianca;
   - il testo non ha segnali cloud.
   
   È l'ultima per priorità nella tabella unica (`imbuto_spostamenti.py` 0.3.0), quindi non sovrascrive nessun altro livello. Effetto: 308 CIG dal 2024, 1,63 mld netti. Campione di 48: 0 cloud, 2 ICT non cloud.
2. **Campagna D 0.3.** Entrano gli incerti dal 2024 da 40.000 € fuori dall'elenco dei mancanti e non PNRR (fonte F, `tools/verifiche/incerti_fuori_elenco.py`). Non entrano:
   - i CIG con un documento che cita il CIG già trovato: si legge, non si chiede;
   - il 2020-2023, perché i massimali e le licenze non sono verificati.
   
   Effetto: D passa da 19.677 a 20.606 CIG. L'incerto coperto dalle campagne sale dal 63,7 % al 90,2 %.
3. **Un solo stato finale:** `lavoro/imbuto/stati-finali.csv.gz` (sha256 `dc4d1de9…`), congelato nel registro degli ingressi. Le 114 differenze del 7/12 mattina erano CIG letti da L4 dopo il 21/11.

**Proposta per Fabio (non decisa):** chiedere gli incerti 2020-2023 da 40.000 € (2.303 CIG, 5,20 mld lordi) solo dopo i tetti 2020-2023.

**Perché:** nell'incerto c'erano contratti certamente non ICT, come impianti termici e autobus. Chiedere i loro atti sarebbe stato un costo per gli enti e una figuraccia. Gli ICT veri rimasti fuori erano esclusi solo per come era stato costruito l'elenco del 20/11, non per una scelta.

## 2026-12-07 — Risposte di accesso civico: interpretazione solo via LLM; domande, metadati e KPI dichiarati per campagna (Fabio, #91)

**Decisioni di Fabio (7/12/2026):**
- **(a)** all'inizio l'interpretazione delle risposte si fa **solo via LLM**, con una pipeline semplice e completa; poi si ottimizza scorporando pezzi in software dedicato (regole, classificatori) per ridurre il costo computazionale (hermescenter/accessociviconline#8);
- **(b)** per ogni campagna si dichiara quali **domande** pone la richiesta e quali **metadati** le risposte devono arricchire; serve un **framework configurabile** per l'analisi delle risposte e i KPI da estrarre, configurato per l'osservatorio.

**Attuazione (agente):** il framework sta in Accesso Civico Online (spec 20, decisioni D-30 e D-31 del suo DECISIONI.md, hermescenter/accessociviconline#19); qui la configurazione: schemi `config/accesso-civico/estrazione/cmp-ict-{a..e}.yaml` (domande, campi, mappatura agli assi cloud e giurisdizione secondo il metodo, dieci KPI), via L7 nel [metodo](https://analisi-spesa-ict.mxmap.it/progetto/metodo-cloud-provider/#via-l7-documenti-ottenuti-con-laccesso-civico) e `tools/verifiche/esiti_accesso_civico.py` 0.1, che **propone** gli spostamenti nell'imbuto con livello di verifica (`L7-proposta`, `L7-confermata`) e **non applica nulla** finché non ci sono risposte vere. Provato solo su un'esportazione sintetica.

**Proposte per Fabio:**
- housing del PSN: resta «incerto» sull'asse cloud (colocazione: datacenter o cloud?) finché non decide;
- nei numeri pubblicati entrano solo gli spostamenti `L7-confermata` (una persona ha confermato il valore in Accesso Civico Online); quelli `L7-proposta` restano un elenco da rivedere.

**Perché:** la decisione (a) evita di costruire subito regole su risposte che non abbiamo ancora visto; la (b) fa sì che ogni documento ottenuto con l'accesso civico arrivi già come metadato confrontabile con l'imbuto (CIG, prodotto, produttore, modello di servizio), con la citazione che lo prova.

## 2026-12-13 — Contribuzione esterna con agenti AI: prompt unico, pipeline per fasi, coda dei compiti (Fabio, #93)

**Decisione di Fabio (13/12/2026).** Il progetto si apre alla contribuzione esterna con agenti AI: «chiunque possa avere
un agente AI con un'istruzione facile: collegati qui, dai questo prompt e stai collaborando». Serve una pipeline tecnica
documentata e ripetibile da zero (per fase e per intero); chi contribuisce migliora anche il metodo e AGENTS.md nella
stessa PR. Obiettivo: allargare la contribuzione esterna al go live. Riferimento: hermescenter/opensource1st.

**Attuazione (agente, 13/12/2026)** — scelte tecniche, rivedibili da Fabio:
- prompt unico in `AGENT-QUICKSTART.md` (italiano + inglese breve), pagina `/progetto/contribuire/`, voce «Contribuisci» nel menu;
- `pipeline/stages.json` con **livelli** `leggero` (solo git, predefinito) / `a-valle` (istantanea) / `server`, fasi
  curate a mano e voci di censimento lette dal codice (`pipeline/censisci.py`); `pipeline/run.py` salta le fasi con
  ingressi mancanti dicendo come ottenerli, controlla gli sha256 registrati, scrive il log in `lavoro/pipeline/`;
  gli strumenti esistenti non si riscrivono, si incapsulano;
- `run.py` non sovrascrive mai lo stato finale ufficiale per CIG: `imbuto-spostamenti` scrive in `lavoro/pipeline/`
  (variabile `IMBUTO_STATI_FINALI`); l'ufficiale cambia solo con `tools/ingressi_lavoro.py congela`;
- coda in `coda/` (nome italiano al posto di `research/queue/`), prenotazione con un file per compito in
  `coda/prenotazioni/`, **scadenza 14 giorni** senza PR (come opensource1st);
- le discrepanze di IndicePA entrano nella coda solo per gli enti delle nostre campagne e solo se [R]/candidato; le
  correzioni si propongono a transparency-monitor#4, non si modificano i loro file;
- per i contributori esterni AGENTS.md § 9: al posto della board la prenotazione; lavorano sul proprio computer.

**Proposte per Fabio:** (1) pubblicare l'istantanea degli ingressi a valle (≈ 68 MB) come release a ogni
`ingressi_lavoro.py congela`; (2) aggiungere una LICENSE al repository (oggi manca: AGENTS.md § 5 dice «qualunque
licenza libera», i dati aperti sono CC BY-SA 4.0): un contributore esterno deve sapere con che licenza cede il suo lavoro;
(3) chi rivede e unisce le PR esterne (oggi: Fabio).


- **2026-12-13 — Licenze, istantanee e revisione dei contributi esterni** (Fabio Pietrosanti): codice AGPL-3.0 (file `LICENSE`), dati e testi CC BY-SA 4.0; si pubblica una nuova istantanea degli ingressi (`pipeline/istantanea.py`, release GitHub) ogni volta che si congela lo stato finale ufficiale dei contratti; le PR esterne le rivede e unisce Fabio come code owner (`.github/CODEOWNERS`). Perché: chi contribuisce deve sapere con che licenza cede il lavoro e chi decide.
- **2026-12-13 — Redeploy di prova su un altro server con tre livelli di partenza** (Fabio): (1) solo software, che ripete l'intera pipeline dai sorgenti pubblici (sconsigliato: molto lavoro e risorse); (2) dati grezzi già scaricati (mirror e archivio con sha256) per analizzare, interrogare e rifare le fasi; (3) dati precomputati (istantanea) per partire subito. Da ciascun livello si deve poter mantenere e aggiornare i dati, cercare fonti nuove e contribuire. Lavoro dalla settimana del 14/12.
- **2026-12-29 — Annotatori con un codice nei dati pubblicati** (Fabio, #106): in `dati/annotazioni/annotazioni.jsonl` il nome di chi annota diventa `A<n>` (n = id della sua prima annotazione). Perché: la pagina dei volontari promette di usare il nome solo per non ripetere i contratti e per ringraziare. I nomi restano nel database sul server e nella lista dei ringraziamenti; le versioni già in git non si riscrivono.
