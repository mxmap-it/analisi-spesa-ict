#!/usr/bin/env python3
"""Pagina sito/content/progetto/campagne-accesso-civico-ict.md dalle campagne YAML e dagli esiti (#86; 0.1, 2/12/2026).

Ingressi: config/accesso-civico/campagne-ict.yaml, config/accesso-civico/campagne/cmp-ict-*.yaml e
esiti/<DATA>/accesso-civico/campagne/riepilogo.json di tools/verifiche/campagne_accesso_civico_ict.py.
Le parti di testo libero (dubbi per Fabio, registro delle revisioni) stanno qui sotto: a ogni avanzamento si rigenera.
Uso: python3 tools/pagina_campagne_ict.py [DATA]
"""
import datetime as dt
import re
import json
import sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[1]
VERSIONE = "0.15"
ACO = "https://hermescenter.github.io/accessociviconline/"
MODELLO = ACO + "legale/modello-richiesta.html"
REGISTRO = [("0.15", "7/12/2026", "numeri riallineati alla campagna D 0.3 (#78: anche gli incerti da 40.000 € dal 2024 fuori "
             "dall'elenco dei mancanti, fonte F; stato finale ufficiale `lavoro/imbuto/stati-finali.csv.gz`, tabella unica 0.3.0, "
             "sha256 `dc4d1de9…`): da 12.867 richieste a 8.040 enti a **13.089 richieste a 8.068 enti** (D 7.438 richieste, 20.606 CIG); "
             "programmazione mensile da 20.907 a **21.157 PEC** (87.345 → 90.348 documenti), fine invariata 20/5/2031; "
             "vincolo dei 4 mesi: fuori 493 enti, 1.621 richieste, 30.112 documenti; rendiconti dei soggetti rigenerati (#86)"),
            ("0.14", "7/12/2026", "campagna E **definitiva**: la ricerca in rete L3-L4 sui CIG PNRR 1.1/1.2 mai cercati "
             "(`tools/acquisizione/pnrr12.sh`, 2-4/12/2026) è finita; escono solo i CIG con un documento che cita il CIG; "
             "indicepa-expand aggiornato al run 2026-12r2 (metodo 0.5.2, lo stesso del rilascio «IndicePA arricchito 2026-12»), con i "
             "conflitti verso l'analisi dell'ambito soggettivo, che prevale (`tools/verifiche/conflitti_indicepa_expand.py`); "
             "l'esito «escludere» dell'ambito soggettivo prevale anche quando le regole automatiche includerebbero; "
             "campagne, programmazione mensile e vincolo dei 4 mesi ricalcolati; `campagne_accesso_civico_ict.py` 0.9 (#86)"),
            ("0.13", "3/12/2026", "correzione: la tabella delle esclusioni e quella delle lacune dei dati nella sezione "
             "«Perimetro» contavano l'importo una volta per voce (società quotate 939,8 M€ invece di 233,9; l'iniziativa A di Hera "
             "contata 8 volte); ora ogni CIG conta una volta (per A ogni iniziativa), con la colonna dei CIG distinti; lo stesso CIG "
             "scartato sia in B sia in D (33 CIG) contava due volte anche negli esclusi del [vincolo dei 4 mesi](#vincolo-4-mesi) "
             "(quotate da 236,7 a 233,9 M€) e nel [rendiconto di CDP](/rendiconti/soggetti/cassa-depositi-e-prestiti/) (da 29,9 a 28,1 M€); "
             "`campagne_accesso_civico_ict.py` 0.8, `vincolo_4_mesi_aco.py` 0.2 (#86)"),
            ("0.12", "3/12/2026", "decisioni di Fabio del 3/12/2026: invio 7 giorni su 7 nelle 24 ore (festivi, vigilie e "
             "agosto solo come opzioni), 1 casella di sola ricezione + 3 caselle di invio di gestori diversi con la taratura a ritmo "
             "costante, **vincolo: tutto inviato entro 4 mesi**; calendario e programmazione ricalcolati (7/7); nuova sezione "
             "[vincolo dei 4 mesi](#vincolo-4-mesi) con la situazione attuale, otto scenari (aggregazione, "
             "intervallo più corto, tetto per importo, richiesta «elenco» e combinazioni), criticità per gruppo e proposta dei "
             "[rendiconti automatici per soggetto](/rendiconti/soggetti/) (prototipi Trenitalia, RAI, CDP); "
             "`vincolo_4_mesi_aco.py` 0.1, `programmazione_mensile_aco.py` 0.4, `campagne_accesso_civico_ict.py` 0.7 (#86)"),
            ("0.11", "2/12/2026", "decisione di Fabio (D-27 di Accesso Civico Online): niente Legalmail Massiva, troppo "
             "costosa; più caselle PEC economiche con i limiti misurati dalla taratura di ACO (da 50 invii al giorno per casella, "
             "+25 % dopo ogni giorno provato), 1 casella di ricezione separata, invii nelle 24 ore; programmazione ricalcolata "
             "con `programmazione_mensile_aco.py` 0.3 negli scenari con 2, 3 e 5 caselle di invio, con la taratura e a regime "
             "(200 al giorno, tetto pubblicato di Postecertifica Base [S]) (#86)"),
            ("0.10", "2/12/2026", "limiti della casella dal contratto del gestore invece del default di 100 al giorno, che non "
             "aveva fonte ([analisi dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html) di Accesso Civico Online 0.1): proposta una casella "
             "Legalmail Massiva/Maxi Essential (60 al minuto e 10.000 al giorno da contratto, configurata a 30/1.000/5.000); "
             "programmazione ricalcolata con `programmazione_mensile_aco.py` 0.2 in quattro scenari di casella e calendario con "
             "`campagne_accesso_civico_ict.py` (tetto della casella come SCH-R42 di ACO) (#86)"),
            ("0.9", "2/12/2026", "decisione di Fabio: per ogni ente la prima richiesta riguarda un solo documento, poi il resto "
             "aggregato una volta al mese ([programmazione](#programmazione-prima-richiesta-singola-poi-una-al-mese)); nuovo "
             "`tools/verifiche/programmazione_mensile_aco.py` 0.1 con distribuzione degli enti per richieste e per documenti, "
             "calendario per mese, coda lunga, caselle necessarie, grafici e CSV per ente; Accesso Civico Online con i limiti "
             "`richiesta_singola` e `prima_richiesta_singola` (spec 04 0.12); `campagna_aco.py` 0.4 con `--singola` (#86)"),
            ("0.8", "2/12/2026", "analisi giuridica del progetto ([rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/)): "
             "i 9 uffici «includere-ente-di-appartenenza» entrano, con la richiesta all'ufficio che detiene gli atti e intestata all'ente "
             "di appartenenza (art. 5 c. 3 lett. a d.lgs. 33/2013); Gruppo FS, RAI, Veritas, SEA, AGSM AIM, TEA ed ESTRA restano dentro "
             "con rischio alto di diniego e basi in subordine nel blocco «Ambito di applicazione»; IndicePA aggiornato al 2/12/2026 "
             "(10 enti nuovi, 6 tolti, 42 con indirizzi cambiati); `campagne_accesso_civico_ict.py` 0.6 (#86)"),
            ("0.7", "2/12/2026", "recapiti PEC (Fabio: «trovale tu queste pec»): ricerca web di 105 enti registrata in "
             "`pec-ricerca-web.yaml` e riletta da `pec_enti.py` (179 PEC su 222), nuovo `tools/verifiche/recapiti_pec.py` 0.1 con "
             "unità IndicePA, successori ed enti di appartenenza (`recapiti-pec-voci.yaml`) e controllo MX e gestore PEC: 197 recapiti su "
             "231 (154 [V], 43 [R]), enti senza PEC in calendario da 117 a 34; le campagne usano `config/accesso-civico/recapiti-pec.csv` "
             "(«recapito <tipo>» in `pec_fonte`); raccomandazione ad AgID R95 (#86)"),
            ("0.6", "2/12/2026", "decisioni di Fabio: nessun limite per gestore o dominio PEC (scenario unico, calendario "
             "ricalcolato; Accesso Civico Online 0.7 con `invii_giorno_dominio` = 0); regola della capogruppo con catena provata "
             "(controllate del Gruppo FS dal bilancio consolidato FS 2025) e consorzi di bonifica dentro come enti pubblici economici "
             "per legge (ambito soggettivo 0.4); strumento 0.5 (#86)"),
            ("0.5", "2/12/2026", "correzioni di Fabio: niente inclusioni a mano (tolte `inclusioni_manuali` e `cf_esclusi`); "
             "Infratel Italia e Autostrade dello Stato entrano per c. 2 lett. b verificato su fonti primarie, ANCI esce (c. 3: organo non "
             "tutto designato da PA), ambito soggettivo 0.3; il limite di 3 invii al giorno per dominio PEC non è stato deciso (era "
             "registrato per errore come decisione): calendario con due scenari, default prudente con limite; strumento 0.4 (#86)"),
            ("0.4", "2/12/2026", "decisione di Fabio del 2/12: nessuna società inclusa o esclusa a priori; le emittenti di "
             "obbligazioni sono «quotate» solo se hanno ancora in circolazione titoli emessi entro il 31/12/2015 (31/12/2021 per il "
             "comparto energetico) su un mercato regolamentato. Con la verifica dei titoli (ambito soggettivo 0.2) entrano FS Italiane, "
             "Trenitalia, RFI e il gruppo FS, RAI, Invitalia, ATM, MM, SMAT, CAP, Veritas, TPER, SEA, AGSM AIM, TEA ed ESTRA; restano "
             "escluse CDP, SACE, Alto Garda Servizi, Alperia e Dolomiti Energia; la fine stimata si allunga per le 53 richieste a "
             "Trenitalia; `ambito_soggettivo.py` 0.2 conserva gli enti già classificati (prima una regenerazione li perdeva) (#86)"),
            ("0.3", "2/12/2026", "decisioni del 2/12 notte (il limite per ente e non per dominio PEC era una proposta, corretta nella 0.5): limite di invio per ente e non per dominio PEC "
             "(calendario ricalcolato senza limite per dominio, come la politica di invio di Accesso Civico Online), ANCI, Infratel "
             "Italia e Autostrade dello Stato incluse con motivo e fonte, ricerca riproducibile delle PEC mancanti "
             "(`tools/accesso_civico/pec_enti.py` 0.1, livelli L1-L4, [V]/[R]) e sezione sul metodo; "
             "analisi dell'ambito soggettivo 0.1 applicata per gli enti «includere»; `campagne_accesso_civico_ict.py` 0.3 (#86)"),
            ("0.2", "2/12/2026", "decisioni di Fabio del 2/12 sera: fino a 10 CIG dello stesso ente per richiesta (limite di 5 "
             "documenti letto per tipo), tutti i CIG da 5.000 € (D4 in calendario, niente campione), perimetro dell'accesso civico "
             "(società in controllo pubblico anche fuori da IndicePA da indicepa-expand e MEF; esclusioni con motivo e R93), "
             "campagna E «PNRR residuo dopo la ricerca» con numeri provvisori, richiedente Associazione Hermes; "
             "`campagne_accesso_civico_ict.py` 0.2 (#86)"),
            ("0.1", "2/12/2026", "prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di "
             "richiesta, numeri e calendario stimato da `campagne_accesso_civico_ict.py` 0.1 (#86)")]


def ultima_data(data, rel):
    """Data D <= data della cartella esiti/D/<rel> più recente (gli esiti di PEC e recapiti non si rifanno a ogni giro)."""
    dd = sorted(q.parts[-1 - len(Path(rel).parts)] for q in R.glob(f"esiti/*/{rel}"))
    dd = [d for d in dd if d <= data]
    return dd[-1] if dd else data


def giorni_testo(L):
    g = L.get("giorni_invio", list(range(7)))
    base = "7 giorni su 7" if len(g) == 7 else ("lunedì-venerdì" if list(g) == [0, 1, 2, 3, 4] else f"giorni {g}")
    esc = [t for t, k in (("festivi", L.get("escludi_festivi", True)), ("vigilie di festivi", L.get("niente_vigilia_festivi")),
                          (f"{L['pausa_agosto'][0][-2:]}-{L['pausa_agosto'][1][-2:]} agosto" if L.get("pausa_agosto") else "", L.get("pausa_agosto"))) if k]
    return base + (", esclusi " + ", ".join(esc) if esc else ", senza esclusioni (festivi, vigilie e agosto sono opzioni spente)")


def cai_tetto(cas):
    """Tetto giornaliero di una casella nella sua finestra (SCH-R42 di Accesso Civico Online), come le verifiche."""
    h = cas.get("finestra_ore", 3)
    v = [x for x in (cas.get("max_per_giorno"), cas.get("max_per_ora") and cas["max_per_ora"] * h,
                     cas.get("max_per_minuto") and cas["max_per_minuto"] * h * 60) if x]
    return min(v)


def mi(x):
    return f"{x / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def n(x):
    return f"{x:,}".replace(",", ".")


def data_it(s):
    return dt.date.fromisoformat(s).strftime("%-d/%-m/%Y") if s else "—"


CAT = {"comuni": "comuni", "sanita": "sanità", "regioni": "regioni", "centrali": "centrali",
       "istruzione-ricerca": "università e ricerca", "societa-pubbliche": "società", "altre": "altro"}


def pc(x):
    return f"{x:.1f}".replace(".", ",")


def sezione_mensile(w, data, prog, rie):
    """Programmazione mensile (decisione di Fabio del 2/12/2026) da tools/verifiche/programmazione_mensile_aco.py."""
    p = R / f"esiti/{data}/accesso-civico/programmazione-mensile/riepilogo.json"
    if not p.exists():
        return
    pm = json.loads(p.read_text(encoding="utf-8"))
    P, t, d, ca = pm["parametri"], pm["totale"], pm["distribuzione"], pm["caselle"]
    L = prog["limiti"]
    nomi = {c: f"{v['lettera']}" for c, v in pm["per_campagna"].items()}
    w(f"""## Programmazione: prima richiesta singola, poi una al mese

**Decisione di Fabio del 2/12/2026** ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)): per ogni ente la **prima richiesta riguarda un solo documento**; dopo **{P['intervallo_giorni_per_ente']} giorni** parte la seconda con il resto **aggregato** (fino a {L['max_cig_per_richiesta']} CIG e {L['max_tipi_documento_per_richiesta']} tipi di documento per richiesta), poi una al mese finché l'ente ha richieste. Tutte le campagne di uno stesso ente confluiscono nella stessa sequenza: **al massimo una richiesta al mese per ente**. Nessun limite per dominio PEC. Questa programmazione **sostituisce** il calendario della sezione precedente (giri a 7 o 37 giorni), che resta come confronto.

Come si conta (scelte dichiarate, da confermare da Fabio):

- **documento** = un tipo di documento per un contratto (CIG); per la campagna A, che non chiede per CIG, un tipo di documento per un'iniziativa (convenzione o accordo quadro). Una richiesta con 3 tipi e 10 CIG conta 30 documenti;
- **regola del primo documento** (proposta, riproducibile): {'; '.join(P['regola_primo_documento'])};
- i {P['intervallo_giorni_per_ente']} giorni sono **giorni di calendario contati dall'invio** della richiesta precedente (non dalla consegna); con l'invio 7 giorni su 7 (decisione di Fabio del 3/12/2026) non ci sono giorni senza invii; se si attivano le esclusioni opzionali (festivi, vigilie, agosto) si va al primo giorno utile;
- una richiesta appartiene a una sola campagna di [Accesso Civico Online]({ACO}) (un ente compare una volta per campagna): le richieste aggregate sono quelle della sezione precedente, senza mescolare campagne; il primo giro perde il documento già chiesto con la singola;
- caselle del richiedente (**decisione di Fabio del 2/12/2026**, D-27 di Accesso Civico Online): {P['casella']['caselle']} caselle PEC economiche di invio più {P['casella'].get('caselle_ricezione', 0)} di ricezione; ogni casella di invio parte dalla taratura ({P['casella']['taratura']['inizio'] if P['casella'].get('taratura') else '—'} invii al giorno) e sale fino a {n(pm['tetto_giorno_casella'])} al giorno [S] nelle 24 ore ([limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html)); rampa {'/'.join(map(str, P['limiti']['rampa_campagna']))} al giorno per campagna, con le richieste singole di ogni campagna come campagna a sé;
- quando la casella non basta, ogni giorno passa prima l'ente con **più richieste ancora da inviare** (così la coda lunga non slitta), poi l'ordine delle campagne;
- **mese** = 30 giorni dal {data_it(t['primo'])} (data ipotetica, nessuna data decisa): mese 1 dal {data_it(t['primo'])} al {data_it(pm['per_mese'][0]['al'])}, e così via.

In Accesso Civico Online la sequenza si ottiene con una campagna di richieste singole per ogni campagna (`ict-<lettera>-singola`, limite `richiesta_singola`) e con le campagne dei giri (limite `prima_richiesta_singola`), tutte con `giorni_fra_richieste_per_ente` = {P['intervallo_giorni_per_ente']} ([politica di invio]({ACO}limiti-di-invio.html), spec 04 CAM-R04c e CAM-R04d); `tools/accesso_civico/campagna_aco.py --campagna <id> --singola` prepara la prima.

**Totale:** {n(t['enti'])} enti, **{n(t['richieste'])} PEC** ({n(t['singole'])} singole e {n(t['aggregate'])} aggregate; prima erano {n(t['richieste_programmazione_precedente'])}), **{n(t['documenti'])} documenti** (gli stessi di prima). Nessun ente riceve soltanto la richiesta singola: la prima richiesta di ogni ente chiedeva sempre più di un documento, quindi ogni ente ha almeno una richiesta aggregata dopo la singola.

### Enti per numero di richieste e di documenti

![Enti per numero di richieste](/img/programmazione-mensile/enti-per-richieste.svg)

| richieste per ente | enti | % | richieste |
|---|---|---|---|""")
    for k, v in d["per_richieste"].items():
        w(f"| {k} | {n(v['enti'])} | {pc(v['pct'])} | {n(v['richieste'])} |")
    q, qd = d["percentili_richieste"], d["percentili_documenti"]
    w(f"""| **totale** | **{n(d['enti'])}** | 100 | **{n(d['richieste'])}** |

Percentili delle richieste per ente: mediana {q['p50']}, 75° {q['p75']}, 90° {q['p90']}, 95° {q['p95']}, 99° {q['p99']}, massimo {q['max']} (media {pc(q['media'])}). Istogramma completo (richieste: enti): {', '.join(f"{k}: {n(v)}" for k, v in pm['istogramma_richieste_per_ente'].items())}.

![Enti per numero di documenti](/img/programmazione-mensile/enti-per-documenti.svg)

| documenti per ente | enti | % | documenti |
|---|---|---|---|""")
    for k, v in d["per_documenti"].items():
        w(f"| {k} | {n(v['enti'])} | {pc(v['pct'])} | {n(v['documenti'])} |")
    w(f"""| **totale** | **{n(d['enti'])}** | 100 | **{n(d['documenti'])}** |

Percentili dei documenti per ente: mediana {qd['p50']}, 75° {qd['p75']}, 90° {qd['p90']}, 95° {qd['p95']}, 99° {qd['p99']}, massimo {n(qd['max'])} (media {pc(qd['media'])}).

**Per categoria di ente:**

| categoria | enti | richieste | documenti | 2 | 3 | 4 | 5 | 6-10 | 11-20 | >20 | mediana / 90° / max richieste | mediana / 90° / max documenti |
|---|---|---|---|---|---|---|---|---|---|---|---|---|""")
    for k, v in pm["per_categoria"].items():
        r_, q_, d_ = v["per_richieste"], v["percentili_richieste"], v["percentili_documenti"]
        w(f"| {k} | {n(v['enti'])} | {n(v['richieste'])} | {n(v['documenti'])} | " + " | ".join(n(r_[x]['enti']) for x in ('2', '3', '4', '5', '6-10', '11-20', '>20'))
          + f" | {q_['p50']} / {q_['p90']} / {q_['max']} | {d_['p50']} / {d_['p90']} / {n(d_['max'])} |")
    w("""
**Per campagna** (richieste e documenti di quella campagna nella sequenza di ogni ente, richiesta singola compresa; la colonna «1» conta gli enti con una sola richiesta di quella campagna):

| campagna | enti | singole | aggregate | documenti | 1 | 2 | 3 | 4 | 5 | 6-10 | >10 | prima PEC | ultima PEC | fine precedente (minimo / prudente) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|""")
    for cid, v in pm["per_campagna"].items():
        r_ = v["per_richieste"]
        w(f"| **{v['lettera']}** | {n(v['enti'])} | {n(v['singole'])} | {n(v['aggregate'])} | {n(v['documenti'])} | "
          + " | ".join(n(r_[x]['enti']) for x in ('1', '2', '3', '4', '5', '6-10')) + f" | {n(r_['11-20']['enti'] + r_['>20']['enti'])} | "
          f"{data_it(v['prima'])} | **{data_it(v['ultima'])}** | {data_it(v['precedente'].get('minimo'))} / {data_it(v['precedente'].get('prudente'))} |")
    w(f"""
La richiesta singola cade nella campagna più prioritaria dell'ente: {', '.join(f"{nomi.get(c, c)} {n(k)}" for c, k in sorted(pm['singola_per_campagna'].items(), key=lambda kv: -kv[1]))} enti (lettere della campagna).

### Calendario per mese

![PEC inviate per mese](/img/programmazione-mensile/pec-per-mese.svg)

| mese | dal | al | enti che ricevono una PEC | PEC inviate | di cui singole | documenti richiesti | prime richieste partite (cumulate) |
|---|---|---|---|---|---|---|---|""")
    coda = [m for m in pm["per_mese"] if m["mese"] > 12 and m["pec"]]
    for m in pm["per_mese"]:
        if m["pec"] == 0 or m["mese"] > 12:
            continue
        w(f"| {m['mese']} | {data_it(m['dal'])} | {data_it(m['al'])} | {n(m['enti'])} | {n(m['pec'])} | {n(m['singole'])} | {n(m['documenti'])} | {n(m['prime_richieste_cumulate'])} |")
    if coda:
        w(f"| {coda[0]['mese']}-{coda[-1]['mese']} | {data_it(coda[0]['dal'])} | {data_it(coda[-1]['al'])} | da {coda[0]['enti']} a {coda[-1]['enti']} al mese | "
          f"{n(sum(m['pec'] for m in coda))} | 0 | {n(sum(m['documenti'] for m in coda))} | {n(t['enti'])} |")
    w(f"""
Ogni ente riceve al massimo una PEC per mese, quindi «enti» e «PEC» coincidono. Dal mese 13 restano solo gli enti della coda lunga (dettaglio mese per mese in `riepilogo.json`, chiave `per_mese`).

**Caselle e mese delle prime richieste.** Decisione di Fabio del 2/12/2026 (D-27 di Accesso Civico Online): niente casella Legalmail Massiva (450 € + IVA l'anno, troppo costosa); **più caselle PEC economiche**, anche di gestori diversi, con i limiti di ciascuna **misurati** dalla taratura di Accesso Civico Online (ogni casella parte da 2 invii al minuto, 20 all'ora e 50 al giorno e cresce del 25 % dopo ogni giorno «provato», con invii almeno all'80 % del limite, fino al tetto; nella stima il giorno provato si conta sul pool; al primo segnale del gestore torna all'ultimo valore sicuro), più **1 casella di ricezione** che non invia e resta il domicilio per le risposte, e invii distribuiti nelle **24 ore** dei giorni utili. Il tetto a regime è una **stima** [S]: 200 invii al giorno, il limite pubblicato di Postecertifica Base. Nello scenario base ({P['casella']['caselle']} caselle di invio) tutte le {n(ca['prime_richieste'])} prime richieste partono **entro il mese {t['mese_in_cui_partono_tutte_le_prime']}**{": a frenare è la rampa per campagna di Accesso Civico Online, non la casella" if pm['tetto_giorno_casella'] * P['casella']['caselle'] > pm['giorno_piu_carico']['pec'] else ""} (giorno più carico: {n(pm['giorno_piu_carico']['pec'])} PEC il {data_it(pm['giorno_piu_carico']['data'])}, contro un tetto di {n(pm['tetto_giorno_casella'] * P['casella']['caselle'])}). Il numero di caselle non cambia la fine: la decide la coda degli enti con più richieste. Scenari (stesse richieste e regole, cambiano solo caselle e limiti; `scenari_casella` nel programma):

| scenario | invii al giorno all'avvio | invii al giorno a regime | PEC nel mese 1 | giorno più carico | tutte le prime partite entro il mese | ultima prima richiesta | fine |
|---|---|---|---|---|---|---|---|
""" + "\n".join(f"| {x['nome']} | {n(x.get('capacita_iniziale_totale', x['tetto_giorno_totale']))} | {n(x['tetto_giorno_totale'])} | {n(x['pec_mese_1'])} | {n(x['giorno_piu_carico']['pec'])} | {x['mese_in_cui_partono_tutte_le_prime']} | {data_it(x['ultima_prima'])} | {data_it(x['fine'])} (mese {x['mesi']}) |" for x in pm.get('scenari_casella', [])) + f"""

Ogni scenario conta 1 casella di ricezione in più, che non invia. «All'avvio» è la capacità del primo giorno con la taratura (50 per casella); «a regime» il tetto dopo la taratura. La riga di riferimento è la proposta della 0.10 (una casella Legalmail Massiva, finestra 9-12), scartata da Fabio per il costo. **Rischi noti dalle condizioni dei gestori**, registrati come informazione nella decisione D-27 di Accesso Civico Online: alcune caselle ordinarie vietano l'uso da software (Poste/Postel «senza l'uso di software automatici», Legalmail ordinaria «programmi software automatizzati»), Aruba vieta di aggirare i limiti con più account, e una sospensione del gestore blocca anche la ricezione: per questo la casella di ricezione è separata e una casella sospesa esce dal pool con un avviso. Dettaglio, fonti e copie con sha256 nell'[analisi di Accesso Civico Online](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html) (0.2). Quali gestori comprare resta una decisione di Fabio.

### Coda lunga: i 20 enti con più richieste

| ente | categoria | campagne | richieste | documenti | mesi | prima PEC | ultima PEC |
|---|---|---|---|---|---|---|---|""")
    for r in pm["coda_lunga"]:
        w(f"| {r['ente']} | {CAT.get(r['categoria'], r['categoria'])} | {r['campagne']} | {r['richieste']} | {n(r['documenti'])} | {r['mesi']} | {data_it(r['prima'])} | {data_it(r['ultima'])} |")
    fp = t["fine_precedente"]
    tl = pm["coda_lunga"][0]
    w(f"""
### Fine stimata e confronto

| programmazione | PEC | fine stimata |
|---|---|---|
| precedente, giri allo stesso ente dopo {prog['scenari']['minimo']} giorni (minimo) | {n(t['richieste_programmazione_precedente'])} | {data_it(fp['minimo'])} |
| precedente, giri dopo {prog['scenari']['prudente']} giorni (prudente) | {n(t['richieste_programmazione_precedente'])} | {data_it(fp['prudente'])} |
| **prima singola, poi una al mese** | **{n(t['richieste'])}** | **{data_it(t['fine'])}** (mese {t['mesi']}) |

La fine la decide un solo ente: {tl['ente']} con {tl['richieste']} richieste ({n(tl['documenti'])} documenti) riceve l'ultima il {data_it(tl['ultima'])}. Senza i {len([r for r in pm['coda_lunga'] if r['richieste'] > 20])} enti con più di 20 richieste il programma finirebbe molto prima: il 99 % degli enti ha al massimo {q['p99']} richieste, cioè {q['p99']} mesi. Proposta per Fabio, già nei dubbi sotto: per gli enti della coda lunga più CIG per richiesta o un canale concordato con l'ente.

Esiti: [CSV per ente](/dati/accesso-civico/programmazione-mensile-enti.csv) (cf, denominazione, categoria, richieste, documenti, mesi, data della prima e dell'ultima richiesta, campagne, documento della richiesta singola); in git `esiti/{data}/accesso-civico/programmazione-mensile/` con `riepilogo.json`, `enti.csv`, `richieste.csv.gz` (una riga per PEC con mese, data, campagna, CIG e testo dei documenti) e i grafici. Si rifà con `nice .venv/bin/python tools/verifiche/programmazione_mensile_aco.py {data}`.
""")


PROCONTRO = {
    "S0": ("carico leggero e prevedibile: una richiesta al mese, al massimo 50 documenti (10 CIG per 5 tipi)",
           "non rispetta il vincolo: gli enti con più di 4 richieste finiscono oltre il mese 4, l'ultimo al mese {mese_finale}"),
    "S1": ("tutto chiesto nel dettaglio, poche richieste per ente",
           "richieste enormi (fino a {max_documenti_richiesta} documenti, {ore0}-{ore1} ore di lavoro [S]); {richieste_oltre_soglia_doc} richieste oltre 50 documenti: rischio concreto di diniego per manifesta irragionevolezza o di invito a ridefinire l'oggetto (Circolare 2/2017 § 7 lett. d); {miste} richieste mescolano campagne, cosa che Accesso Civico Online non prevede (una richiesta, una campagna); il raggruppamento per anno o per tipo di documento cambia la forma, non il carico"),
    "S2": ("richieste leggere come oggi; motivazione: gli enti con molti contratti hanno uffici acquisti più grandi [S]",
           "non basta: {enti_fuori} enti restano oltre il mese 4 (fine al mese {mese_finale}); fino a {max_documenti_30_giorni_ente} documenti in 30 giorni per ente, e la Circolare 2/2017 consente all'ente di valutare l'impatto cumulativo di più domande dello stesso richiedente"),
    "S2b": ("richieste leggere; usa il minimo della piattaforma (7 giorni)",
            "non basta: {enti_fuori} enti oltre il mese 4 (fine al mese {mese_finale}); una richiesta a settimana per mesi, fino a {max_documenti_30_giorni_ente} documenti in 30 giorni: impatto cumulativo alto"),
    "S3": ("rispetta il vincolo chiedendo tutto ({enti_fuori} enti fuori)",
           "richieste fino a {max_documenti_richiesta} documenti, {richieste_oltre_soglia_doc} oltre 50, fino a {max_documenti_30_giorni_ente} documenti in 30 giorni per ente; {miste} richieste miste"),
    "S4": ("richieste leggere, entro il mese {mese_finale}; resta il {importo_oltre_soglia_coperto_in_dettaglio_pct} % dell'importo degli enti oltre soglia",
           "non rispetta il vincolo: {cig_rinviati} CIG di {enti_fuori} enti rinviati a una fase 2 ({richieste_fase_2} richieste)"),
    "S5": ("rispetta il vincolo con 4 richieste al massimo per ente e richieste leggere; nel dettaglio il {importo_oltre_soglia_coperto_in_dettaglio_pct} % dell'importo degli enti oltre soglia",
           "{cig_coperti_solo_da_elenco} CIG coperti solo dall'«elenco»: se l'ente risponde che i documenti chiesti non esistono, per quei CIG non si ottiene nulla; l'accesso generalizzato riguarda documenti e dati detenuti, l'ente non è tenuto a elaborarne di nuovi [R: Linee guida ANAC 1309/2016 § 4.2, da verificare]"),
    "S6": ("richieste leggere, entro il mese {mese_finale}; nel dettaglio il {importo_oltre_soglia_coperto_in_dettaglio_pct} % dell'importo degli enti oltre soglia",
           "non rispetta il vincolo: {cig_rinviati} CIG di {enti_fuori} enti rinviati a una fase 2"),
    "S7": ("rispetta il vincolo ({enti_fuori} enti fuori), richieste leggere, al massimo {max_richieste_ente} per ente; nel dettaglio il {importo_oltre_soglia_coperto_in_dettaglio_pct} % dell'importo degli enti oltre soglia; l'elenco copre gli altri {cig_coperti_solo_da_elenco} CIG",
           "due richieste al mese agli enti oltre soglia (fino a {max_documenti_30_giorni_ente} documenti in 30 giorni): impatto cumulativo da motivare; stessi limiti dell'«elenco» di S5"),
}


def sezione_vincolo(w, data, prog):
    """Vincolo dei 4 mesi (decisione di Fabio del 3/12/2026) da tools/verifiche/vincolo_4_mesi_aco.py."""
    p = R / f"esiti/{data}/accesso-civico/vincolo-4-mesi/riepilogo.json"
    if not p.exists():
        return
    v = json.loads(p.read_text(encoding="utf-8"))
    P, a, sc, c = v["parametri"], v["attuale"], v["scenari"], v["criticita"]
    S = {x["nome"].split()[0]: x for x in sc}
    pct_ = lambda x, t: pc(100 * x / t) if t else "0"  # noqa: E731
    pm = P["richieste_nei_4_mesi_per_intervallo"]
    w(f"""## Vincolo dei 4 mesi: scenari e criticità {{#vincolo-4-mesi}}

**Decisione di Fabio del 3/12/2026:** entro **4 mesi** dall'inizio si invia **tutto**, cioè tutte le richieste di tutte le campagne. Con mese = {P['mese_giorni']} giorni, sono {P['giorni_vincolo']} giorni: dal {data_it(P['inizio_ipotetico'])} al {data_it(P['fine_vincolo'])} (data di inizio ipotetica). Stesse regole di sopra: {giorni_testo(prog['limiti'])}, {P['casella']['caselle']} caselle di invio di gestori diversi più {P['casella'].get('caselle_ricezione', 1)} di sola ricezione, taratura da {P['casella']['taratura']['inizio']} invii al giorno per casella a ritmo costante, rampa per campagna. Calcolo: `tools/verifiche/vincolo_4_mesi_aco.py` {v['versione']}; nessuna richiesta è stata inviata.

**Ritmo costante della taratura, verificato sul software** (decisione di Fabio del 3/12/2026; Accesso Civico Online, [spec 04](https://hermescenter.github.io/accessociviconline/spec/04-campagne-scheduler.html) SCH-R02.6 e LIM-07/LIM-08, [spec 02](https://hermescenter.github.io/accessociviconline/spec/02-pec.html) PEC-R05d, D-29): lo scheduler gira ogni 5 minuti (288 giri nelle 24 ore) e la quota di ogni giro non supera 1,2 × tetto del giorno / 288, dove il tetto è il minimo fra rampa, limite di campagna e capacità del pool; le caselle ricevono gli invii in proporzione alla loro capacità. Con 50 invii al giorno per casella vuol dire circa un invio ogni 29 minuti per casella, tutto il giorno; un avvio a metà giornata o una pausa **non** si recuperano con una raffica. La taratura conta il giorno «provato» sul giorno di calendario (invii ≥ 80 % del limite, senza segnali) e solo allora alza il limite del 25 %; al primo segnale torna all'ultimo valore sicuro. Prima della D-29 la quota del giorno poteva essere recuperata a raffica dopo un avvio tardivo: corretto con test nel commit `123112d` di Accesso Civico Online.

### Situazione attuale: quanto sfora

Con la regola «prima singola, poi una aggregata ogni {P['intervallo_giorni_per_ente']} giorni» un ente riceve al massimo **{pm['30']} richieste in 4 mesi**: l'ultima richiesta singola parte il giorno {P['ultima_singola_giorno']} (con {P['margine_giorni']} giorni di margine, la quarta cade entro il giorno {P['ultima_singola_giorno'] + P['margine_giorni'] + 3 * P['intervallo_giorni_per_ente']}). Ogni ente con più di {pm['30']} richieste sfora: sono gli **enti oltre soglia**.

| | totale | entro il mese 4 | **oltre il mese 4** | % oltre |
|---|---|---|---|---|
| enti | {n(a['enti'])} | {n(a['enti'] - a['enti_fuori'])} | **{n(a['enti_fuori'])}** | {pct_(a['enti_fuori'], a['enti'])} |
| richieste (PEC) | {n(a['richieste'])} | {n(a['richieste'] - a['richieste_fuori'])} | **{n(a['richieste_fuori'])}** | {pct_(a['richieste_fuori'], a['richieste'])} |
| documenti | {n(a['documenti'])} | {n(a['documenti'] - a['documenti_fuori'])} | **{n(a['documenti_fuori'])}** | {pct_(a['documenti_fuori'], a['documenti'])} |

Gli enti oltre soglia sono {n(a['enti_oltre_soglia'])}: pochi enti, ma con {n(a['richieste_enti_oltre_soglia'])} richieste, {n(a['documenti_enti_oltre_soglia'])} documenti ({pct_(a['documenti_enti_oltre_soglia'], a['documenti'])} % del totale) e {mi(a['importo_enti_oltre_soglia'])} M€ di CIG su {mi(a['importo'])} ({pct_(a['importo_enti_oltre_soglia'], a['importo'])} %). Ultimo invio con la regola attuale: **{data_it(a['fine'])}, mese {a['mese_finale']}**. Per categoria: {', '.join(f'{k} {n(x)}' for k, x in sorted(a['oltre_soglia_per_categoria'].items(), key=lambda kv: -kv[1]))}.

| mese | dal | al | enti | PEC | documenti |
|---|---|---|---|---|---|""")
    for m in a["per_mese"][:6]:
        w(f"| {m['mese']} | {data_it(m['dal'])} | {data_it(m['al'])} | {n(m['enti'])} | {n(m['pec'])} | {n(m['documenti'])} |")
    rest = a["per_mese"][6:]
    if rest:
        w(f"| {rest[0]['mese']}-{rest[-1]['mese']} | {data_it(rest[0]['dal'])} | {data_it(rest[-1]['al'])} | da {rest[0]['enti']} a {rest[-1]['enti']} al mese | {n(sum(m['pec'] for m in rest))} | {n(sum(m['documenti'] for m in rest))} |")
    w("""
| categoria | enti | richieste | documenti | enti oltre il mese 4 | richieste oltre | documenti oltre |
|---|---|---|---|---|---|---|""")
    for k, x in sorted(a["per_categoria"].items(), key=lambda kv: -kv[1]["documenti_fuori"]):
        w(f"| {k} | {n(x['enti'])} | {n(x['richieste'])} | {n(x['documenti'])} | {n(x['enti_fuori'])} | {n(x['richieste_fuori'])} | {n(x['documenti_fuori'])} |")
    w(f"""
Il carico non è uniforme: la sanità ha {n(a['per_categoria'].get('sanità', {}).get('enti_fuori', 0))} enti oltre soglia su {n(a['per_categoria'].get('sanità', {}).get('enti', 0))}. Istogramma delle richieste per ente (richieste: enti): {', '.join(f'{k}: {n(x)}' for k, x in a['istogramma_richieste_per_ente'].items())}.

### Scenari che rispettano i 4 mesi

Ogni scenario cambia la regola **solo per gli enti oltre soglia**; gli altri {n(a['enti'] - a['enti_oltre_soglia'])} enti restano come oggi (singola, poi una al mese). Tutti gli scenari sono simulati con le stesse caselle, la taratura e la rampa. **Carico per richiesta [S]:** documenti × {P['minuti_per_documento_S'][0]}-{P['minuti_per_documento_S'][1]} minuti (trovare l'atto, valutare omissis e limiti dell'art. 5-bis, inviare): ipotesi nostra, non misurata. La [Circolare FOIA 2/2017](https://docs.italia.it/italia/funzione-pubblica/foia-circolare2-docs/) (§ 7 lett. d, letta sul testo archiviato, sha256 `3795d479…`) [V] chiede di valutare la ragionevolezza con l'attività di elaborazione, le risorse «da quantificare in rapporto al numero di ore di lavoro per unità di personale» e la rilevanza dell'interesse; ammette il diniego solo per un onere che comprometta il buon andamento, dopo aver proposto al richiedente di ridefinire la domanda, e consente di valutare **l'impatto cumulativo** di più domande dello stesso soggetto in un periodo limitato. Riferimento per «richiesta leggera»: {P['soglia_documenti_richiesta']} documenti, il massimo per richiesta già deciso da Fabio (10 CIG per 5 tipi).

| scenario | regola per gli enti oltre soglia | richieste | documenti chiesti uno per uno | max richieste per ente | richiesta più pesante (documenti, ore [S]) | richieste oltre {P['soglia_documenti_richiesta']} documenti | max documenti in 30 giorni per ente | mese dell'ultimo invio | enti oltre il mese 4 o rinviati | documenti oltre o rinviati | importo degli enti oltre soglia chiesto nel dettaglio |
|---|---|---|---|---|---|---|---|---|---|---|---|""")
    for x in sc:
        w(f"| **{x['nome']}** | {x['descrizione']} | {n(x['richieste'])} | {n(x['documenti'])} | {x['max_richieste_ente']} | {n(x['max_documenti_richiesta'])} ({pc(x['ore_richiesta_piu_pesante'][0])}-{pc(x['ore_richiesta_piu_pesante'][1])} h; {x['ente_richiesta_piu_pesante']}) | {n(x['richieste_oltre_soglia_doc'])} | {n(x['max_documenti_30_giorni_ente'])} | {x['mese_finale']} | {n(x['enti_fuori'])} | {n(x['documenti_fuori'])} | {pc(x['importo_oltre_soglia_coperto_in_dettaglio_pct'])} % |")
    w(f"""
La richiesta da {n(S['S0']['max_documenti_richiesta'])} documenti di {S['S0']['ente_richiesta_piu_pesante']} è della campagna A (documenti per iniziativa, non per CIG) e resta uguale in tutti gli scenari. «Elenco» = una richiesta di **{P['documenti_richiesta_elenco']} documenti che l'ente già detiene** e che elencano i suoi contratti e servizi cloud: piano triennale ICT o piano di migrazione al cloud, inventario dei servizi cloud in uso, registro dei contratti o tabelle dell'art. 1 c. 32 l. 190/2012; i CIG «solo nell'elenco» non hanno una richiesta di documenti propria.

**Pro e contro** (i numeri sono quelli della tabella):
""")
    for k, x in S.items():
        if k in PROCONTRO:
            pro, contro = PROCONTRO[k]
            d = dict(x, ore0=pc(x['ore_richiesta_piu_pesante'][0]), ore1=pc(x['ore_richiesta_piu_pesante'][1]),
                     importo_oltre_soglia_coperto_in_dettaglio_pct=pc(x['importo_oltre_soglia_coperto_in_dettaglio_pct']),
                     cig_rinviati=n(x['cig_rinviati']), cig_coperti_solo_da_elenco=n(x['cig_coperti_solo_da_elenco']),
                     max_documenti_richiesta=n(x['max_documenti_richiesta']), richieste_fase_2=n(x['richieste_fase_2']))
            w(f"- **{x['nome']}.** Pro: {pro.format(**d)}. Contro: {contro.format(**d)}.")
    fst = ""
    jt = R / f"esiti/{data}/rendiconti-soggetti/trenitalia.json"
    if jt.exists():
        rt = json.loads(jt.read_text(encoding="utf-8"))
        ag = [x for x in rt.get("aggiudicatari", []) if "FSTECHNOLOGY" in x[0].upper()]
        if ag:
            fst = (f"Dal [rendiconto automatico](/rendiconti/soggetti/trenitalia/): dei suoi {n(rt['cig_ict'])} CIG ICT nella misura "
                   f"({mi(rt['importo_netto'])} M€), {n(ag[0][1])} per {mi(ag[0][2])} M€ sono aggiudicati a **FSTechnology**, società ICT "
                   f"del gruppo; i maggiori sono «contratti applicativi» annuali (tabella dei contratti di importo maggiore nel rendiconto).")
    s7 = S.get("S7", {})
    ok = [k for k, x in S.items() if x["enti_fuori"] == 0]
    leggeri = [k for k in ok if S[k]["richieste_oltre_soglia_doc"] <= S["S0"]["richieste_oltre_soglia_doc"]]
    no = [k for k, x in S.items() if x["enti_fuori"] > 0 and k != "S0"]
    w(f"""
**Rispettano il vincolo** (nessun ente oltre il mese 4 né rinviato): {', '.join(ok)}; di questi senza richieste più pesanti di oggi: {', '.join(leggeri)}. **Non lo rispettano:** {', '.join(f"{k} ({S[k]['enti_fuori']} enti)" for k in no)}.

**Proposta per Fabio: S7** (intervallo di 15 giorni, richiesta «elenco» e contratti di importo maggiore nel dettaglio, solo per gli enti oltre soglia): tutto parte entro il mese {s7.get('mese_finale')}, ogni ente riceve al massimo {s7.get('max_richieste_ente')} richieste da al massimo {P['soglia_documenti_richiesta']} documenti (salvo la richiesta A di Consip), e nel dettaglio resta il {pc(s7.get('importo_oltre_soglia_coperto_in_dettaglio_pct', 0))} % dell'importo degli enti oltre soglia. L'alternativa più prudente sul carico è **S5** (stesso schema con l'intervallo di 30 giorni: al massimo 4 richieste, una al mese, ma nel dettaglio solo il {pc(S['S5']['importo_oltre_soglia_coperto_in_dettaglio_pct'])} %). S3 rispetta il vincolo solo con richieste da centinaia di documenti. La scelta per gli enti anomali resta a Fabio, caso per caso (sotto).

Esempio concreto (Trenitalia, {n(c['trenitalia']['cig'])} CIG): oggi {c['trenitalia']['richieste']} richieste fino al mese {c['trenitalia']['mese_finale']}; con S7 {c['trenitalia']['esiti'].get('S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto', {}).get('richieste', '—')} richieste in 4 mesi (singola, elenco, 5 da 10 CIG con i contratti più grandi) e {n(c['trenitalia']['esiti'].get('S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto', {}).get('cig_solo_elenco', 0))} CIG solo nell'elenco; con S1 4 richieste, ma una da {n(c['trenitalia']['esiti'].get('S1 (i) aggregazione', {}).get('max_doc', 0))} documenti.

### Criticità e anomalie da decidere caso per caso

Per ogni gruppo: i dati e una **proposta per Fabio** di strategia (analisi apposita, richiesta su misura, rendiconto automatico dai dati pubblici).

**1. Trenitalia.** {n(c['trenitalia']['cig'])} CIG nelle campagne (voci per campagna: {', '.join(f'{k} {n(x)}' for k, x in c['trenitalia']['unita_per_campagna'].items())}), {mi(c['trenitalia']['importo'])} M€, {c['trenitalia']['richieste']} richieste e {n(c['trenitalia']['documenti'])} documenti con la regola attuale. Ambito: inclusa con rischio alto di diniego (segue FS Italiane). {fst} **Proposta:** S7 con una richiesta su misura al posto dei documenti per CIG: i contratti applicativi con FSTechnology (uno per anno) e l'elenco dei servizi cloud acquistati tramite FSTechnology; rendiconto automatico pubblicato in ogni caso; un diniego per ambito si registra (R93) e chiude la sequenza.

**2. Coda lunga: i 20 enti con più richieste.**

| ente | categoria | campagne | CIG | M€ | richieste oggi | documenti | ultimo mese oggi | S7: richieste | S7: CIG nel dettaglio | S7: CIG solo nell'elenco |
|---|---|---|---|---|---|---|---|---|---|---|""")
    k7 = "S7 (ii)+(iii)+(iv) 15 giorni, elenco e tetto"
    for x in c["coda_lunga"]:
        e7 = x["esiti"].get(k7, {})
        w(f"| {x['ente']} | {CAT.get(x['categoria'], x['categoria'])} | {x['campagne']} | {n(x['cig'])} | {mi(x['importo'])} | {x['richieste']} | {n(x['documenti'])} | {x['mese_finale']} | {e7.get('richieste', '—')} | {n(x['cig'] - e7.get('cig_solo_elenco', 0)) if e7 else '—'} | {n(e7.get('cig_solo_elenco', 0)) if e7 else '—'} |")
    w("""
**Proposta:** S7 per tutti; per le aziende sanitarie (6 dei primi 20, quasi tutti CIG incerti della campagna D) un'**analisi apposita** prima dell'invio: molti CIG incerti di un'azienda sanitaria sono rinnovi o lotti della stessa gara, e una richiesta per gara al posto che per CIG riduce il carico; per Consip la campagna A resta a sé (centrale di committenza, documenti per iniziativa).

**3. Società «inclusa con rischio alto» e altre società dell'[analisi giuridica](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/).**

| società | conclusione | rischio di diniego | CIG nelle campagne | M€ | richieste oggi | documenti |
|---|---|---|---|---|---|---|""")
    for x in sorted(c["analisi_giuridica"], key=lambda x: (x["conclusione"] != "inclusa-rischio-alto", -x["importo"])):
        if x["conclusione"] == "esclusa":
            w(f"| {x['denominazione'] or x['ente']} | esclusa | – | {n(x.get('voci_escluse', 0))} voci escluse | {mi(x.get('importo_escluso', 0))} | – | – |")
        else:
            w(f"| {x['denominazione'] or x['ente']} | {x['conclusione']} | {x['rischio_diniego']} | {n(x['cig'])} | {mi(x['importo'])} | {x['richieste']} | {n(x['documenti'])} |")
    w(f"""
**Proposta:** per le «inclusa con rischio alto» (Gruppo FS, ANAS, Veritas, SEA, AGSM AIM, TEA, ESTRA) la sequenza normale con le basi in subordine già nel blocco «Ambito di applicazione»; per la **RAI** (rischio molto alto: precedente specifico) solo la richiesta singola come prova, e le altre solo se non c'è diniego per ambito; per tutte un **rendiconto automatico** ([RAI](/rendiconti/soggetti/rai/), [Trenitalia](/rendiconti/soggetti/trenitalia/)). Le escluse (CDP, SACE, Alperia, Dolomiti Energia, Alto Garda Servizi, Trenord, Aeroporti di Roma) non ricevono richieste: rendiconto automatico ([CDP](/rendiconti/soggetti/cassa-depositi-e-prestiti/)).

**4. Esclusi dall'accesso civico** (scarti delle campagne, {n(c['esclusi_totale'])} enti; lacune dei dati a parte):

| motivo | enti | voci | M€ |
|---|---|---|---|""")
    for k, x in sorted(c["esclusi_per_motivo"].items(), key=lambda kv: -kv[1]["importo"]):
        w(f"| {k} | {n(x['enti'])} | {n(x['voci'])} | {mi(x['importo'])} |")
    w("""
| i 12 esclusi di importo maggiore | motivo | campagne | voci | M€ |
|---|---|---|---|---|""")
    for x in c["esclusi"][:12]:
        w(f"| {x['ente']} | {x['motivo']} | {x['campagne']} | {n(x['voci'])} | {mi(x['importo'])} |")
    w(f"""
Per le voci della campagna A l'importo è il valore dell'iniziativa (convenzione o accordo quadro, contato una volta), non la spesa dell'ente: per Hera è quasi tutto di un'iniziativa A. In tutte le tabelle degli esclusi (qui e nella sezione «Perimetro») l'importo conta una volta per CIG, anche se il CIG è scartato in più campagne, e una volta per iniziativa A; «voci» conta invece le voci scartate.

**Proposta:** quotate e controllate di quotate (Hera, ENAV, CDP, Poste, Aeroporti di Roma, ENI, IREN, ACEA…): **rendiconto automatico** e, dove la spesa passa per una convenzione o un accordo quadro, accesso civico verso la centrale di committenza o l'amministrazione vigilante; «nessuna prova di controllo pubblico» e «gestore senza prova»: **analisi apposita dell'ambito soggettivo**, perché fra gli esclusi ci sono anomalie evidenti (per esempio l'Archivio centrale dello Stato, istituto del Ministero della cultura [S], da ricondurre all'ente di appartenenza; Croce Rossa Italiana, da classificare); ogni esclusione resta registrata (R93). Elenco completo: `esiti/{data}/accesso-civico/vincolo-4-mesi/esclusi.csv`.

**5. Enti ancora senza PEC:** {n(len(c['senza_pec']))} enti, {n(sum(x['richieste'] for x in c['senza_pec']))} richieste. I primi per importo: {'; '.join(f"{x['ente']} ({x['cig']} CIG, {mi(x['importo'])} M€)" for x in c['senza_pec'][:8])}. **Proposta:** domicilio digitale dal registro delle imprese consultato a mano (INI-PEC chiede un CAPTCHA, che non risolviamo) e registrato come voce `manuale`; in mancanza, la richiesta all'email ordinaria è valida (art. 65 CAD, Circolare 2/2017) ma senza ricevuta di consegna. Elenco: `esiti/{data}/accesso-civico/vincolo-4-mesi/senza-pec.csv`.

### Proposta: rendiconti automatici per soggetto

Per ogni soggetto che si sottrae alla trasparenza (quotate e controllate escluse, società con rischio alto di diniego, enti che non pubblicano) un **rendiconto generato in automatico dai dati già nostri** e ripubblicato a ogni giro: CIG e importi BDNCP nell'imbuto, aggiudicatari, stato e giurisdizione cloud, pubblicità su PVL e Amministrazione trasparente, esito dell'ambito soggettivo con le fonti, posto nelle campagne. Prototipi: [Trenitalia](/rendiconti/soggetti/trenitalia/), [RAI](/rendiconti/soggetti/rai/), [Cassa depositi e prestiti](/rendiconti/soggetti/cassa-depositi-e-prestiti/) ([elenco](/rendiconti/soggetti/)); generatore `tools/verifiche/rendiconti_soggetti.py`, soggetti in `config/rendiconti-soggetti.yaml`. Estensione a tutti i soggetti: [#90](https://github.com/mxmap-it/analisi-spesa-ict/issues/90). Non sostituisce la richiesta: dice che cosa si sa già e che cosa manca.

Esiti: `esiti/{data}/accesso-civico/vincolo-4-mesi/` con `riepilogo.json`, `scenari.csv`, `enti-oltre-soglia.csv` (una riga per ente oltre soglia con l'esito in ogni scenario), `esclusi.csv`, `senza-pec.csv`.
""")


def _ultimo(rel, data):
    """Esito più recente fino a `data` (esiti/<giorno>/<rel>), o None."""
    pp = sorted(p for p in R.glob(f"esiti/*/{rel}") if p.parts[-1 - len(Path(rel).parts)] <= data)
    return json.loads(pp[-1].read_text(encoding="utf-8")) if pp else None


def testo_e(rie, data):
    ce = rie["campagne"]["cmp-ict-e-pnrr-residuo"]["conteggi"]
    if ce.get("provvisorio"):
        return (f"**Campagna E provvisoria.** I numeri di E contano tutti i {n(ce.get('candidati PNRR incerti senza L0-L6', 0))} CIG "
                f"PNRR candidati (di cui {n(ce.get('CIG sotto la soglia minima di importo', 0))} sotto 5.000 €): la ricerca in rete "
                "(`tools/acquisizione/pnrr12.sh`) li ridurrà; stato in `lavoro/pnrr12/STATO.md`.")
    a = _ultimo("acquisizione/pnrr12-avanzamento.json", data) or {}
    f6 = a.get("fase_6_l3_notte") or {}
    gia = sum(v for k, v in ce.items() if k.startswith("già chiesto"))
    return (f"**Campagna E definitiva** (ricerca in rete finita il 4/12/2026). Dei {n(ce.get('candidati PNRR incerti senza L0-L6', 0))} "
            f"CIG PNRR candidati la ricerca L3-L4 ne ha provati {n(a.get('cig_provati', 0))} e trovati in una pagina "
            f"{n(a.get('cig_trovati', 0))}, ma solo {n(ce.get('trovati dalla ricerca in rete (non chiesti)', 0))} hanno un documento "
            f"che cita il CIG ed escono; degli altri {n(ce.get('CIG sotto la soglia minima di importo', 0))} sono sotto 5.000 € e "
            f"{n(gia)} sono già chiesti in B, {n(rie['campagne']['cmp-ict-e-pnrr-residuo']['scarti']['unita'])} hanno un ente fuori dal "
            f"perimetro o non identificato: restano in E {n(rie['campagne']['cmp-ict-e-pnrr-residuo']['cig'])} CIG "
            f"({n(rie['campagne']['cmp-ict-e-pnrr-residuo']['richieste'])} richieste a {n(rie['campagne']['cmp-ict-e-pnrr-residuo']['enti'])} enti). La fase notturna "
            f"sugli host AT esclusi da robots.txt (L3 notte) non è stata eseguita: riguarda {n(f6.get('cig_in_attesa', 0))} CIG, già "
            f"provati in L4 sul loro ente. Residuo completo per L5 (ricerca con modello) e L6 (annotatori), che non partono senza "
            f"decisione di Fabio: `dati/ingressi/pnrr12/residuo-l5l6.csv.gz`; misura in "
            f"`esiti/{a.get('data', data)}/acquisizione/pnrr12-avanzamento.json`.")


def testo_conflitti(data):
    c = _ultimo("accesso-civico/conflitti-indicepa-expand.json", data)
    if not c:
        return "**Conflitti con indicepa-expand:** non ancora misurati."
    tipi = "; ".join(f"{k}: {v}" for k, v in c["conflitti_per_tipo"].items())
    return (f"**Conflitti fra l'ambito soggettivo e indicepa-expand ({c['run'].replace('indicepa-expand-extension-', 'run ')}).** Su {n(c['enti_ambito'])} enti "
            f"classificati dall'analisi giuridica, {n(c['conflitti'])} hanno un esito diverso da indicepa-expand ({tipi}). Prevale "
            "l'ambito soggettivo: le schede del Gruppo FS e i consorzi di bonifica entrano anche se indicepa-expand li esclude, "
            "SACE, Dolomiti Energia e SET Distribuzione restano fuori anche se indicepa-expand li include. Elenco: "
            f"`esiti/{data}/accesso-civico/conflitti-indicepa-expand.csv` (`tools/verifiche/conflitti_indicepa_expand.py`); "
            "da segnalare a transparency-monitor come conflitto (nessuna modifica ai file altrui).")


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    rie = json.loads((R / f"esiti/{data}/accesso-civico/campagne/riepilogo.json").read_text(encoding="utf-8"))
    prog = yaml.safe_load((R / "config/accesso-civico/campagne-ict.yaml").read_text(encoding="utf-8"))
    camps = {p.stem: yaml.safe_load(p.read_text(encoding="utf-8"))
             for p in sorted((R / "config/accesso-civico/campagne").glob("cmp-ict-*.yaml"))}
    t = rie["totale"]
    L = prog["limiti"]
    cal = sum(c["richieste"] - c.get("fuori_calendario", 0) for c in rie["campagne"].values())
    o = []
    w = o.append
    w(f'''---
title: "Campagne di accesso civico sulla spesa ICT"
date: {data}
description: "Cinque campagne di accesso civico generalizzato, solo sulla spesa ICT: documenti mancanti delle convenzioni, acquisti fatti con le convenzioni, progetti PSN, contratti ICT incerti, residuo dei contratti PNRR cloud dopo la ricerca in rete. Obiettivi, documenti chiesti e non chiesti, richieste ed enti calcolati dai dati, calendario stimato. In preparazione: nessuna richiesta inviata. Versione {VERSIONE}."
weight: 47
gruppo: documenti
---

**Stato: in preparazione, versione {VERSIONE} ({data_it(data)}), #86 e #58.** Nessuna richiesta è stata inviata. Perimetro, testi, calendario e approvazione spettano a Fabio; per la sua decisione del 19/11/2026 le richieste partono solo dopo il rendiconto del risultato parziale (#78). Ciò che segue è una **proposta per Fabio**, con numeri calcolati dai dati.

**Decisioni di Fabio del 2/12/2026** ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)):

- le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT**; niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno;
- una richiesta può riguardare **fino a {L['max_cig_per_richiesta']} contratti (CIG) dello stesso ente**, con i documenti chiesti per ciascuno: il limite di {L['max_tipi_documento_per_richiesta']} documenti per richiesta di Accesso Civico Online vale **per tipo di documento**;
- **tutti i contratti da {n(prog['importo_min_cig'])} €** in su, niente campione sotto 140.000 €;
- restano **tutte le pubbliche amministrazioni e tutte le società in controllo pubblico**, anche fuori da IndicePA; escono, con il motivo registrato come problema, gli enti a cui l'accesso civico non si applica ([perimetro](#perimetro-dellaccesso-civico));
- i contratti PNRR cloud incerti mai cercati in rete si cercano prima con i livelli L0-L6; il residuo è la **campagna E**;
- richiedente: **{prog['richiedente']['denominazione']}**, nella persona del legale rappresentante; indirizzo pubblico dell'istanza ancora da decidere;
- l'ordine delle campagne si decide più avanti: quello sotto è una proposta.

**Decisioni e correzioni di Fabio del 2/12/2026:**

- **nessun limite per gestore o dominio PEC** (decisione di Fabio del 2/12/2026, che chiude la proposta registrata prima per errore come decisione): il limite vale per ente e per casella; un solo scenario di calendario ([calendario](#calendario-stimato-e-limiti));
- **niente inclusioni a mano:** ogni ente entra o esce per un criterio dell'art. 2-bis verificato su fonte primaria ([ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/)): Infratel Italia e Autostrade dello Stato entrano (c. 2 lett. b), ANCI esce (c. 3);
- **l'ambito di ogni ente si decide con analisi documentata pubblicata, non con decisioni puntuali di Fabio** (indicazione di Fabio del 2/12/2026): esiti per società nel [rendiconto sull'ambito soggettivo del Gruppo FS e delle emittenti](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/) (analisi del progetto, da revisione legale); a Fabio resta il criterio generale;
- **regola della capogruppo con catena provata:** le controllate del Gruppo FS entrano solo se l'elenco delle partecipazioni del bilancio consolidato FS 2025 le riporta come controllate e il codice fiscale è confermato; Trenord (joint venture al 50 %) no;
- **consorzi di bonifica dentro** come enti pubblici economici (art. 2-bis c. 2 lett. a), natura pubblica stabilita dalla legge ([perché prima erano in dubbio](/progetto/ambito-soggettivo-accesso-civico/#consorzi-di-bonifica));
- la **PEC degli enti che ne sono privi** si cerca con una procedura riproducibile, con prova di ogni indirizzo ([PEC da trovare](#pec-degli-enti-che-ne-sono-privi)).

**Decisioni di Fabio del 3/12/2026:**

- **invio 7 giorni su 7, nelle 24 ore**: festivi, vigilie e agosto non sono più esclusi di default (restano opzioni);
- prima campagna con **1 casella di sola ricezione e 3 caselle di invio di gestori diversi**; la taratura misura i limiti inviando a **ritmo costante** (invii distribuiti in modo uniforme nelle 24 ore al valore corrente, poi aumento graduale);
- **vincolo: entro 4 mesi dall'inizio si invia tutto** (tutte le richieste di tutte le campagne). Con la regola attuale non ci si sta: [scenari e criticità](#vincolo-4-mesi), con la scelta per gli enti anomali lasciata a Fabio.

Le campagne gireranno sull'istanza di [Accesso Civico Online]({ACO}) sul server, con il [modello generico di richiesta]({MODELLO}) (accesso civico generalizzato, art. 5 c. 2 d.lgs. 33/2013) e, per ogni campagna, il **blocco di categoria** riportato sotto. Lo strumento che le prepara si ferma alla prova a secco: [dall'osservatorio a una campagna](/progetto/accesso-civico-campagne/).

## Le cinque campagne in breve

| | campagna | a quale domanda risponde | destinatari | richieste | enti | documenti chiesti | fine stimata (minimo / prudente) | priorità |
|---|---|---|---|---|---|---|---|---|''')
    for cid, c in rie["campagne"].items():
        y = camps[cid]
        fc = f" (di cui {n(c['fuori_calendario'])} fuori calendario)" if c.get("fuori_calendario") else ""
        fc += " (provvisorie: prima della ricerca in rete)" if c["conteggi"].get("provvisorio") else ""
        w(f"| **{c['lettera']}** | [{y['titolo']}](#campagna-{c['lettera'].lower()}) | {re.split(r':| \(|\. ', y['domanda_analisi'])[0]} | "
          f"{y['modello_richiesta']['destinatari']} | {n(c['richieste'])}{fc} | {n(c['enti'])} | {n(c['documenti'])} | "
          f"{data_it(c.get('ultimo_minimo'))} / {data_it(c.get('ultimo_prudente'))} | {y['priorita']} |")
    w(f"""| | **totale** | | | **{n(t['richieste'])}** | **{n(t['enti'])}** | **{n(t['documenti'])}** | **{data_it(t.get('ultimo_minimo'))} / {data_it(t.get('ultimo_prudente'))}** | |

Enti contati una volta sola nel totale: {n(t['enti'])}; {n(rie['code_per_ente']['enti_in_piu_campagne'])} ricevono richieste da più di una campagna ([code per ente](#code-per-ente)). Un CIG chiesto da una campagna non torna nelle successive (C prima di B, B prima di D, D prima di E).

## Calendario stimato e limiti

Simulazione giorno per giorno dal **{data_it(str(prog['inizio_ipotetico']))}** (data ipotetica, nessuna data decisa), con i limiti della [politica di invio]({ACO}limiti-di-invio.html) di Accesso Civico Online:

- al massimo **1 richiesta ogni {L['giorni_fra_richieste_per_ente']} giorni per ente**, contando tutte le campagne;
- al massimo **{L['max_tipi_documento_per_richiesta']} tipi di documento e {L['max_cig_per_richiesta']} CIG per richiesta**, e un ente compare **una volta per campagna**: oltre i primi {L['max_cig_per_richiesta']} CIG servono «giri» successivi (una campagna di Accesso Civico Online per giro);
- {"nessun limite per gestore o dominio PEC (decisione di Fabio del 2/12/2026)" if not L.get('invii_giorno_dominio_pec') else f"al massimo {L['invii_giorno_dominio_pec']} invii al giorno verso lo stesso dominio PEC"}; rampa {'/'.join(map(str, L['rampa_campagna']))} invii al giorno per campagna; caselle del richiedente: {prog['casella']['caselle']} di invio con tetto di {n(cai_tetto(prog['casella']))} invii al giorno ciascuna a regime [S] (decisione di Fabio D-27: più caselle economiche con limiti misurati, [limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html));
- {giorni_testo(L)}; invii distribuiti nelle 24 ore (decisioni di Fabio D-27 del 2/12/2026 e del 3/12/2026).

Due scenari per i giri successivi allo stesso ente: **minimo** ({prog['scenari']['minimo']} giorni, la sola regola della piattaforma) e **prudente** ({prog['scenari']['prudente']} giorni: si aspetta la risposta, 30 giorni per legge, prima del giro successivo).

| scenario | richieste in calendario | primo invio | ultimo invio | settimane | giorni di invio |
|---|---|---|---|---|---|
| minimo | {n(cal)} | {data_it(t.get('primo_minimo'))} | {data_it(t.get('ultimo_minimo'))} | {t.get('settimane_minimo')} | {t.get('giorni_invio_minimo')} |
| prudente | {n(cal)} | {data_it(t.get('primo_prudente'))} | {data_it(t.get('ultimo_prudente'))} | {t.get('settimane_prudente')} | {t.get('giorni_invio_prudente')} |

Nello scenario prudente la fine dipende dai giri verso pochi enti (Trenitalia): l'ordine degli invii può spostarla di qualche settimana anche nella direzione opposta a quella attesa.

Il collo di bottiglia non è la casella ma la **coda dei singoli enti** con molti contratti: un'azienda sanitaria con decine di CIG incerti riceve una richiesta a settimana per mesi. I domini PEC più carichi (solo informazione: nessun limite per dominio): {', '.join(f'{d} ({n(k)})' for d, k in rie['domini_pec_piu_carichi'][:6])}.
""")
    sezione_mensile(w, data, prog, rie)
    sezione_vincolo(w, data, prog)
    for cid, c in rie["campagne"].items():
        y = camps[cid]
        m = y["modello_richiesta"]
        w(f"""## Campagna {c['lettera']}

**{y['titolo']}** (`{cid}`, file `config/accesso-civico/campagne/{cid}.yaml`, priorità {y['priorita']}).

**Domanda dell'analisi.** {y['domanda_analisi']}

### Blocco di categoria del modello di richiesta

- **Categoria:** {m['categoria']}
- **Destinatari:** {m['destinatari']}
- **Riferimento:** {m['riferimento']}
- **Obiettivo:** {m['obiettivo']}
- **Documenti richiesti:**""")
        for i, d in enumerate(m["documenti_richiesti"], 1):
            w(f"  {i}. {re.sub(r',? relativ[oie] ai CIG [{]cig[}]', '', d)}")
        w("- **Documenti NON richiesti:** " + "; ".join(m["documenti_esclusi"]) + ".")
        w(f"- **Ripiego in caso di motivi ostativi** (art. 5-bis): {m['ripiego_motivi_ostativi']}.")
        w(f"- **Periodo:** {m.get('periodo', '')}. Modello generico: [Accesso Civico Online]({MODELLO}).\n")
        w("### Criteri di selezione\n")
        for k in y["criteri"]:
            w(f"- {k}")
        conti = c["conteggi"]
        if conti:
            w("\nConteggi: " + "; ".join(f"{k} {n(v)}" for k, v in conti.items()) + ".")
        sc = c["scarti"]
        if sc["unita"]:
            w(f"\nFuori calendario (scarti): {n(sc['unita'])} {'voci' if c['lettera'] == 'A' else 'CIG'} di {n(sc['enti'])} enti, "
              + "; ".join(f"{k} {n(v)}" for k, v in sc["per_motivo"].items())
              + (" (" + "; ".join(f"{k} {n(v)}" for k, v in sc["per_tipologia_esclusa"].items()) + ")" if sc["per_tipologia_esclusa"] else "") + ".")
        unita = "iniziative / voci" if c["lettera"] == "A" else "CIG"
        euro = "valore ICT lordo dei derivati delle iniziative in BDNCP (con importi da verificare), M€" if c["lettera"] == "A" else "importo dei CIG, M€"
        w(f"\n### Sotto-campagne\n\n| sotto-campagna | priorità | richieste | enti | {unita} | {euro} | giri al massimo | per categoria di ente (richieste) |\n|---|---|---|---|---|---|---|---|")
        for sid, s in c["sotto_campagne"].items():
            u = f"{s['iniziative']} / {s['voci_o_cig']}" if c["lettera"] == "A" else n(s["cig"])
            pc = ", ".join(f"{k} {v['richieste']}" for k, v in sorted(s["per_categoria"].items(), key=lambda kv: -kv[1]["richieste"]))
            fc = " (fuori calendario)" if s.get("fuori_calendario") and "fuori calendario" not in s["titolo"] else ""
            w(f"| `{sid}` {s['titolo']}{fc} | {s['priorita']} | {n(s['richieste'])} | {n(s['enti'])} | {u} | {mi(s['importo'])} | {s['giri_max']} | {pc} |")
        w(f"| **totale** | | **{n(c['richieste'])}** | **{n(c['enti'])}** | | **{mi(c['importo'])}** | | |\n")
        anni = {}
        for s in c["sotto_campagne"].values():
            for a, k in s["per_anno_cig"].items():
                anni[a] = anni.get(a, 0) + k
        if anni and c["lettera"] != "A":
            w("Richieste per anno dei CIG (una richiesta può coprire più anni): " + ", ".join(f"{a} {n(k)}" for a, k in sorted(anni.items())) + ".\n")
        if c["lettera"] == "D":
            w("Gli importi sono quelli lordi dei CIG in BDNCP: alcuni sono massimali o importi da verificare (per esempio un CIG da 2,2 miliardi di «servizi di demand e PMO»), quindi la colonna in euro serve a ordinare, non a misurare.\n")
        if y.get("note"):
            w(f"Nota: {y['note'].strip()}\n")
    pe = rie["perimetro"]
    w(f"""## Perimetro dell'accesso civico

L'accesso civico generalizzato vale per le pubbliche amministrazioni e, «in quanto compatibile», per le società in controllo pubblico (art. 2-bis c. 1 e c. 2 d.lgs. 33/2013); per società partecipate di minoranza e gestori di pubblici servizi solo per l'attività di pubblico interesse (c. 3); non per le società quotate. Gli enti si risolvono per codice fiscale in quest'ordine:

1. **IndicePA** (mirror); «Gestori di pubblici servizi» e «Stazioni appaltanti» di IndicePA restano solo con una prova di controllo pubblico;
2. **[indicepa-expand]({prog['perimetro_foia']['indicepa_expand']['pagina']})** (progetto visibilita-pa/transparency-monitor, run {prog['perimetro_foia']['indicepa_expand']['run'].replace('indicepa-expand-extension-', '')}, metodo {prog['perimetro_foia']['indicepa_expand']['metodo'].rsplit('-', 1)[-1]}, lo stesso del rilascio «IndicePA arricchito 2026-12»; copia in `{prog['perimetro_foia']['indicepa_expand']['extension'].rsplit('/', 1)[0]}/`; dove diverge dall'analisi giuridica dell'ambito soggettivo prevale quest'ultima): stazioni appaltanti ANAC assenti da IndicePA che dovrebbero esserci (società in controllo pubblico per il censimento MEF, amministrazioni per categoria, enti pubblici economici); articolazioni ed enti soppressi si **riconducono all'ente di appartenenza o al successore**;
3. **censimento MEF delle partecipazioni 2023**: quota pubblica a catena ≥ {prog['perimetro_foia']['quota_pubblica_min']} % o controllo dichiarato (stessa regola delle [società ICT pubbliche](/rendiconti/societa-ict-pubbliche/));
4. **nessuna inclusione o esclusione a mano** (correzione di Fabio del 2/12/2026): ANCI, Infratel Italia e Autostrade dello Stato, prima incluse a mano, ora passano per il punto 5 come ogni altro ente;

5. **[analisi dell'ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/)** (0.6; criterio dell'art. 2-bis verificato su fonte primaria; emittenti di obbligazioni secondo la verifica dei titoli; esiti per società dal [rendiconto](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/), da revisione legale): degli enti scartati dalle regole automatiche entrano quelli che l'analisi classifica «includere» o «includere-ente-di-appartenenza» ({', '.join(f"{k.split('(')[-1].rstrip(')')} {n(v)}" for k, v in pe['enti_per_via'].items() if k.startswith('ambito'))} enti: soprattutto consorzi di bonifica, enti pubblici economici dell'art. 2-bis c. 2 lett. a per legge, e le società non più «quotate»: gruppo FS (controllate con catena provata nel bilancio consolidato FS), RAI, Invitalia, società locali (Gruppo FS, RAI, Veritas, SEA, AGSM AIM, TEA ed ESTRA con rischio alto di diniego), e gli uffici con codice fiscale proprio verso l'ufficio che detiene gli atti; gli altri esiti («solo attività di pubblico interesse», «incerto») restano scarti, con l'esito annotato nel motivo in `scarti.csv`.

Enti con almeno una richiesta, per base: {', '.join(f'{k} {n(v)}' for k, v in pe['enti_in_richiesta_per_base'].items())}. Enti che non sono semplici voci di IndicePA (società in controllo pubblico, enti ricondotti, enti fuori da IndicePA): **{n(pe['enti_societa_o_fuori_indicepa'])}** (elenco in `enti-fuori-indicepa-o-societa.csv`); la PEC di {n(sum(pe.get('enti_con_pec_da_tabella', {}).values()))} enti viene dalla [ricerca delle PEC](#pec-degli-enti-che-ne-sono-privi) ({', '.join(f'{k} {n(v)}' for k, v in pe.get('enti_con_pec_da_tabella', {}).items())}); per **{n(pe['enti_con_pec_da_trovare'])}** la **PEC manca ancora** ({n(pe['richieste_con_pec_da_trovare'])} richieste).

**Esclusioni (accesso civico non applicabile)**, ciascuna registrata come problema (R93 in [raccomandazioni](/progetto/raccomandazioni/)):

| motivo | voci | CIG distinti (A: iniziative) | enti | importo, M€ (una volta per CIG o iniziativa) |
|---|---|---|---|---|""")
    for k, v in pe["esclusioni_foia"].items():
        w(f"| {k} | {n(v['unita'])} | {n(v['cig'])} | {n(v['enti'])} | {mi(v['importo'])} |")
    w("""
**Lacune dei dati** (non esclusioni: l'ente esiste ma non si sa dove scrivere):

| motivo | voci | CIG distinti (A: iniziative) | enti | importo, M€ (una volta per CIG o iniziativa) |
|---|---|---|---|---|""")
    for k, v in pe["lacune_dei_dati"].items():
        w(f"| {k} | {n(v['unita'])} | {n(v['cig'])} | {n(v['enti'])} | {mi(v['importo'])} |")
    w("")
    dpec = ultima_data(data, "accesso-civico/pec/riepilogo.json")
    pp = R / f"esiti/{dpec}/accesso-civico/pec/riepilogo.json"
    if pp.exists():
        pc = json.loads(pp.read_text(encoding="utf-8"))
        w(f"""## PEC degli enti che ne sono privi

Decisione di Fabio del 2/12/2026: per gli enti delle campagne fuori da IndicePA o senza PEC in IndicePA la PEC si cerca con una procedura **riproducibile e ripetibile** (`tools/accesso_civico/pec_enti.py` {pc['versione']}), con una prova per ogni indirizzo. Le fonti, in ordine; si scende al livello successivo solo per chi non ha ancora una PEC verificata:

1. **L1, IndicePA** (mirror): codice fiscale dell'ente; codice fiscale di un'unità di fatturazione elettronica o NSO → PEC dell'unità organizzativa (per esempio il Museo archeologico nazionale di Taranto è un'unità del Ministero della cultura con il proprio codice fiscale);
2. **L2, INI-PEC e registro delle imprese**: le ricerche pubbliche richiedono un CAPTCHA, che non si risolve (AGENTS.md § 3); se ne archivia la pagina come evidenza ({', '.join(f"`{e['url']}` sha256 `{e.get('sha256', '')[:12]}…`" for e in pc['registro_imprese'])}) e nessuna ricerca per ente;
3. **L3, sito istituzionale** (indicato da indicepa-expand o trovato con la ricerca web): home e fino a 8 pagine dello stesso sito (contatti, chi siamo, note legali, Amministrazione o Società trasparente, accesso civico), con robots.txt rispettato salvo le sezioni Amministrazione trasparente, ≥ 5 s fra richieste, niente login né CAPTCHA;
4. **L4, ricerca web** registrata a mano in `config/accesso-civico/pec-ricerca-web.yaml` (query, data, URL): lo strumento riscarica e archivia l'URL e tiene la PEC solo se compare nella pagina archiviata.

Ogni pagina letta è archiviata (sha256). **[V] verificata**: PEC di IndicePA per il codice fiscale dell'ente o della sua unica unità, oppure letta sul sito ufficiale dell'ente (codice fiscale o partita IVA dell'ente nelle pagine del sito, o sito abbinato per codice fiscale da indicepa-expand) accanto all'etichetta «PEC» o con un dominio di gestore PEC. **[R] riferita**: tutto il resto; si controlla a mano prima dell'invio.

| | enti |
|---|---|
| bersagli (fuori da IndicePA o senza PEC in IndicePA) | {n(pc['bersagli'])} |
| PEC trovate | **{n(pc['trovate'])}** ({', '.join(f"[{k}] {n(v)}" for k, v in sorted(pc['per_attendibilita'].items(), key=lambda kv: kv[0] != 'V'))}) |
""" + "\n".join(f"| di cui {k} | {n(v)} |" for k, v in pc['per_livello'].items()) + f"""
| **ancora mancanti** | **{n(pc['mancanti'])}** ({n(pc['mancanti_richieste'])} richieste) |

Esiti delle visite ai siti: {', '.join(f"{k} {n(v)}" for k, v in pc['esiti_visite'].items())}. Tabella usata dalle campagne: `dati/accesso-civico/pec-enti.csv` (una riga per ente, con URL, data, sha256, livello, metodo e attendibilità); tutti i bersagli con l'esito: `esiti/{dpec}/accesso-civico/pec/esiti.csv`. INI-PEC e registro delle imprese non consultabili senza CAPTCHA sono una richiesta in [raccomandazioni](/progetto/raccomandazioni/) (R94).
""")
    drec = ultima_data(data, "accesso-civico/recapiti/riepilogo.json")
    rp = R / f"esiti/{drec}/accesso-civico/recapiti/riepilogo.json"
    if rp.exists():   # recapiti (tools/verifiche/recapiti_pec.py): instradamenti e controlli sopra la ricerca delle PEC
        rc = json.loads(rp.read_text(encoding="utf-8"))
        ip = rc["indicepa_senza_pec"]
        w(f"""### Recapiti: unità IndicePA, ente padre, successore

Sopra la ricerca delle PEC, `tools/verifiche/recapiti_pec.py` {rc['versione']} sceglie per ogni ente il **recapito** a cui mandare l'istanza e lo scrive in `config/accesso-civico/recapiti-pec.csv` (codice fiscale, denominazione, PEC, tipo, URL della fonte, sha256, data, livello, note), che le campagne usano quando manca la PEC IndicePA; nella colonna `pec_fonte` delle richieste il recapito compare come «recapito <tipo> [V/R]». Le strade, in ordine:

1. **voci curate** (`config/accesso-civico/recapiti-pec-voci.yaml`), con la PEC riletta da IndicePA o da una pagina archiviata: uffici dello Stato che hanno un proprio codice fiscale ma in IndicePA compaiono solo come AOO del ministero (Scuola nazionale dell'amministrazione, Istituto centrale per gli archivi, Comando interforze cyber), **successori** di enti soppressi (ANPAL → Ministero del lavoro: il dominio `pec.anpal.gov.it` non ha più record MX) ed **enti di appartenenza** (centrale di committenza → Comune);
2. la ricerca delle PEC qui sopra (L1-L4);
3. AOO o UO di IndicePA con denominazione identica [R];
4. indirizzi che IndicePA registra con tipo «Altro» ma su un dominio servito da un gestore PEC [R].

Controlli su ogni indirizzo: sintassi, record MX del dominio, **gestore PEC noto** (il dominio MX serve almeno {rc['gestori_pec']['soglia']} dei {n(rc['gestori_pec']['campione_domini_indicepa'])} domini PEC più frequenti di IndicePA: {', '.join(rc['gestori_pec']['domini_mx'])}). Nessuna email di prova.

| | enti |
|---|---|
| bersagli (ricerca delle PEC più scarti «ente di appartenenza» e voci curate) | {n(rc['bersagli'])} |
| con recapito | **{n(rc['con_recapito'])}** ({', '.join(f"[{k}] {n(v)}" for k, v in sorted(rc['per_livello'].items(), key=lambda kv: kv[0] != 'V'))}) |
""" + "\n".join(f"| di cui {k} | {n(v)} |" for k, v in rc['per_strada_tipo_livello'].items()) + f"""
| **senza recapito** | **{n(rc['senza_recapito'])}** ({n(rc['senza_recapito_richieste'])} richieste) |

Gli uffici «includere-ente-di-appartenenza» dell'ambito soggettivo (articolazioni di una PA con codice fiscale proprio) **entrano dalla 0.8**: la richiesta è intestata all'ente di appartenenza e va all'ufficio che detiene gli atti di gara, alla PEC della sua AOO in IndicePA (art. 5 c. 3 lett. a d.lgs. 33/2013; [analisi](/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/#uffici)); i recapiti [R] si controllano a mano prima dell'invio. Senza recapito, con il motivo: `esiti/{drec}/accesso-civico/recapiti/mancanti.csv`; tutti i candidati con i controlli: `candidati.csv`. In IndicePA {n(ip['senza_pec'])} amministrazioni su {n(ip['amministrazioni'])} non hanno un indirizzo di tipo PEC; {n(ip['con_indirizzo_altro_su_gestore_pec'])} di queste hanno una PEC registrata come «Altro» (raccomandazione ad AgID R95).
""")
    q = rie["code_per_ente"]
    w(f"""## Code per ente

{n(q['enti'])} enti; richieste per ente: {', '.join(f'{k}: {n(v)}' for k, v in q['distribuzione_richieste_per_ente'].items())}. Enti in più campagne per combinazione: {', '.join(f'{k} {n(v)}' for k, v in sorted(q['per_combinazione'].items(), key=lambda kv: -kv[1]))}.

| ente | campagne | richieste | A | B | C | D | E | ultimo invio (minimo) | ultimo invio (prudente) |
|---|---|---|---|---|---|---|---|---|---|""")
    for r in q["primi_15"]:
        w(f"| {r['ente'].strip()} | {r['campagne']} | {r['richieste']} | {r['richieste_A']} | {r['richieste_B']} | {r['richieste_C']} | {r['richieste_D']} | {r.get('richieste_E', 0)} | {data_it(r['ultimo_minimo'])} | {data_it(r['ultimo_prudente'])} |")
    w(f"""
Elenco completo (una riga per ente, con codice IPA, dominio PEC e date stimate): `esiti/{data}/accesso-civico/campagne/enti.csv`; una riga per richiesta, con i documenti: `richieste.csv.gz`; scarti con motivo: `scarti.csv`.

## Proposte e dubbi per Fabio

1. **Ordine (da decidere più avanti).** Proposta: A e C per prime (A tocca le centrali di committenza; C il valore PSN di cui non si conosce il servizio), B dopo la risposta di Consip ad A (se Consip consegna ordinativi e transato per marchio, molte richieste B diventano inutili), poi D, ed E a ricerca in rete finita.
2. **Limite per dominio PEC: deciso (Fabio, 2/12/2026), nessun limite.** Fine stimata {data_it(t.get('ultimo_minimo'))} (minimo) / {data_it(t.get('ultimo_prudente'))} (prudente). Il ritmo dipende dalla rampa e dalla casella del richiedente (decisione D-27: {prog['casella']['caselle']} caselle economiche di invio, tetto a regime {n(cai_tetto(prog['casella']))} al giorno ciascuna [S], con la taratura all'avvio; [limiti dei gestori PEC](https://hermescenter.github.io/accessociviconline/analisi/limiti-gestori-pec.html)). Gestore più carico: {rie['domini_pec_piu_carichi'][0][0]} riceve {n(rie['domini_pec_piu_carichi'][0][1])} richieste in tutto, distribuite nel calendario.
3. **Giri allo stesso ente: superato dalla decisione di Fabio del 2/12/2026** (prima richiesta singola, poi una al mese: [programmazione](#programmazione-prima-richiesta-singola-poi-una-al-mese)). Prima la scelta era fra 7 e 37 giorni: per esempio {q['primi_15'][0]['ente'].strip()} ha {q['primi_15'][0]['richieste']} richieste ({q['primi_15'][0]['richieste_D']} in D, già con 10 CIG ciascuna): con 7 giorni l'ultima parte il {data_it(q['primi_15'][0]['ultimo_minimo'])}, aspettando ogni risposta il {data_it(q['primi_15'][0]['ultimo_prudente'])}.
4. **Emittenti di obbligazioni: decide la verifica dei titoli (0.4).** Per decisione di Fabio del 2/12 una società è «quotata» solo se ha ancora in circolazione titoli emessi entro il 31/12/2015 (31/12/2021 per il comparto energetico) su un mercato regolamentato ([ambito soggettivo](/progetto/ambito-soggettivo-accesso-civico/) 0.2, con ISIN, date e prove). FS Italiane ha rimborsato nel 2020-2021 i titoli del 2013: entrano FS, Trenitalia ({n(506)} CIG), RFI ({n(86)}) e le altre società del gruppo; entrano anche RAI (titolo del 2015 rimborsato nel 2020), Invitalia (primo titolo nel 2017) e 10 società locali. Restano escluse CDP (titoli 2006 e 2013 fino al 2028-2029), SACE (perpetuo del 2015), Alto Garda Servizi, Alperia e Dolomiti Energia. **Rischio:** RAI e Veritas sono state trattate come quotate dal giudice o si dichiarano tali anche dopo il rimborso; il criterio è una lettura da sottoporre agli avvocati (R93). Le sole 53 richieste a Trenitalia (10 CIG ciascuna, una ogni 7 o 37 giorni) portano la fine stimata al {data_it(t.get('ultimo_minimo'))} / {data_it(t.get('ultimo_prudente'))}: proposta per Fabio, più CIG per richiesta o un canale concordato con Trenitalia. Infratel Italia e Autostrade dello Stato, prima escluse come «stazioni appaltanti» senza prova di controllo pubblico, entrano per il c. 2 lett. b verificato su fonti primarie (ambito soggettivo 0.3); ANCI resta fuori (c. 3). Herambiente, Iren Energia e Ireti entrano per «controllo congiunto per effetto di norme di legge» dichiarato nel censimento MEF, ma sono controllate da società quotate (Hera, Iren): da confermare con l'analisi dell'ambito soggettivo. Tutte le esclusioni sono registrate come problema (R93).
5. **PEC ancora mancanti e PEC [R].** {n(pe['enti_con_pec_da_trovare'])} enti restano in calendario senza PEC; le PEC [R] (riferite: unità IndicePA scelta fra più unità con lo stesso codice fiscale, sito non confermato, atti di terzi) vanno controllate a mano prima dell'invio. Proposta per Fabio: per i residui, una consultazione a mano del registro delle imprese (visura) o una telefonata all'ente, registrata come voce `manuale`.
6. {testo_e(rie, data)}
7. {testo_conflitti(data)}
8. **Ambito soggettivo applicato solo per «includere» [S].** L'analisi giuridica è una proposta: qui entrano soltanto gli enti che classifica «includere» (per esempio 30 consorzi di bonifica, ora per categoria giuridica con le fonti di legge, e ISMEA). Da confermare: ANPAL (soppressa dal 1/3/2024, funzioni al Ministero del lavoro) e il Consorzio industriale di Rieti (fuso nel Consorzio industriale del Lazio) sono «includere» ma andrebbero ricondotti al successore; Infratel si dichiara fuori dal d.lgs. 33/2013 dal 2017 come controllata di Invitalia (emittente di obbligazioni), ma Invitalia non ha mai emesso titoli quotati prima del 2016 (verifica 0.2): entrambe incluse; i «solo pubblico interesse» ({n(91)} enti) restano fuori finché non decidi se chiedere solo i contratti strumentali.
9. **Testo e richiedente.** Richiedente: Associazione Hermes nella persona del legale rappresentante. Indirizzo pubblico dell'istanza da decidere (forse sotto hermescenter.org). La lista di 10 CIG per richiesta e il limite per tipo di documento sono stati portati nel modello di Accesso Civico Online.

## Come si rifanno i numeri

```console
.venv/bin/python tools/verifiche/pnrr12_avanzamento.py {data}                 # residuo PNRR della ricerca in rete (campagna E)
nice .venv/bin/python tools/accesso_civico/pec_enti.py {data}                  # PEC degli enti che ne sono privi (rete; ripartibile)
nice .venv/bin/python tools/verifiche/recapiti_pec.py {data}                  # recapiti: unità IndicePA, ente padre, successore, MX
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py {data}   # numeri, code, calendario
python3 tools/verifiche/conflitti_indicepa_expand.py {data}                 # ambito soggettivo contro indicepa-expand
nice .venv/bin/python tools/verifiche/programmazione_mensile_aco.py {data}     # prima singola, poi una al mese
nice .venv/bin/python tools/verifiche/vincolo_4_mesi_aco.py {data}            # vincolo dei 4 mesi: situazione, scenari, criticità
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py {data}                       # rendiconti automatici per soggetto
python3 tools/pagina_campagne_ict.py {data}                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA, indicepa-expand (run {prog['perimetro_foia']['indicepa_expand']['run'].replace('indicepa-expand-extension-', '')}), censimento MEF 2023, società ICT pubbliche e i file BDNCP del mirror (CIG derivati, {n(rie['bdncp']['righe'])} righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|""")
    for v in REGISTRO:
        w(f"| {v[0]} | {v[1]} | {v[2]} |")
    (R / "sito/content/progetto/campagne-accesso-civico-ict.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("pagina scritta")


if __name__ == "__main__":
    main()
