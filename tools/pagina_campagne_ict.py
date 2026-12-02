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
VERSIONE = "0.2"
ACO = "https://hermescenter.github.io/accessociviconline/"
MODELLO = ACO + "legale/modello-richiesta.html"
REGISTRO = [("0.2", "2/12/2026", "decisioni di Fabio del 2/12 sera: fino a 10 CIG dello stesso ente per richiesta (limite di 5 "
             "documenti letto per tipo), tutti i CIG da 5.000 € (D4 in calendario, niente campione), perimetro dell'accesso civico "
             "(società in controllo pubblico anche fuori da IndicePA da indicepa-expand e MEF; esclusioni con motivo e R93), "
             "campagna E «PNRR residuo dopo la ricerca» con numeri provvisori, richiedente Associazione Hermes; "
             "`campagne_accesso_civico_ict.py` 0.2 (#86)"),
            ("0.1", "2/12/2026", "prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di "
             "richiesta, numeri e calendario stimato da `campagne_accesso_civico_ict.py` 0.1 (#86)")]


def mi(x):
    return f"{x / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def n(x):
    return f"{x:,}".replace(",", ".")


def data_it(s):
    return dt.date.fromisoformat(s).strftime("%-d/%-m/%Y") if s else "—"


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
- al massimo {L['invii_giorno_dominio_pec']} invii al giorno verso lo stesso dominio PEC; rampa {'/'.join(map(str, L['rampa_campagna']))} invii al giorno per campagna; casella del richiedente: {prog['casella']['max_per_giorno']} invii al giorno (default prudente di Accesso Civico Online, da verificare sul contratto del gestore);
- solo lunedì-venerdì 9-12, niente vigilie di festivi né 5-25 agosto.

Due scenari per i giri successivi allo stesso ente: **minimo** ({prog['scenari']['minimo']} giorni, la sola regola della piattaforma) e **prudente** ({prog['scenari']['prudente']} giorni: si aspetta la risposta, 30 giorni per legge, prima del giro successivo).

| scenario | richieste in calendario | primo invio | ultimo invio | settimane | giorni di invio |
|---|---|---|---|---|---|
| minimo | {n(cal)} | {data_it(t.get('primo_minimo'))} | {data_it(t.get('ultimo_minimo'))} | {t.get('settimane_minimo')} | {t.get('giorni_invio_minimo')} |
| prudente | {n(cal)} | {data_it(t.get('primo_prudente'))} | {data_it(t.get('ultimo_prudente'))} | {t.get('settimane_prudente')} | {t.get('giorni_invio_prudente')} |

Il collo di bottiglia non è la casella ma la **coda dei singoli enti** con molti contratti: un'azienda sanitaria con decine di CIG incerti riceve una richiesta a settimana per mesi. I domini PEC più carichi: {', '.join(f'{d} ({n(k)})' for d, k in rie['domini_pec_piu_carichi'][:6])}.
""")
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
2. **[indicepa-expand]({prog['perimetro_foia']['indicepa_expand']['pagina']})** (progetto visibilita-pa, metodo 0.5.1 del 2/12/2026, copia in `dati/ingressi/indicepa-expand/2026-12r1/`): stazioni appaltanti ANAC assenti da IndicePA che dovrebbero esserci (società in controllo pubblico per il censimento MEF, amministrazioni per categoria, enti pubblici economici); articolazioni ed enti soppressi si **riconducono all'ente di appartenenza o al successore**;
3. **censimento MEF delle partecipazioni 2023**: quota pubblica a catena ≥ {prog['perimetro_foia']['quota_pubblica_min']} % o controllo dichiarato (stessa regola delle [società ICT pubbliche](/rendiconti/societa-ict-pubbliche/)).

Enti con almeno una richiesta, per base: {', '.join(f'{k} {n(v)}' for k, v in pe['enti_in_richiesta_per_base'].items())}. Enti che non sono semplici voci di IndicePA (società in controllo pubblico, enti ricondotti, enti fuori da IndicePA): **{n(pe['enti_societa_o_fuori_indicepa'])}** (elenco in `enti-fuori-indicepa-o-societa.csv`); {n(pe['enti_con_pec_da_trovare'])} non sono in IndicePA e la **PEC va trovata** ({n(pe['richieste_con_pec_da_trovare'])} richieste).

**Esclusioni (accesso civico non applicabile)**, ciascuna registrata come problema (R93 in [raccomandazioni](/progetto/raccomandazioni/)):

| motivo | CIG o voci | enti | importo, M€ |
|---|---|---|---|""")
    for k, v in pe["esclusioni_foia"].items():
        w(f"| {k} | {n(v['unita'])} | {n(v['enti'])} | {mi(v['importo'])} |")
    w("""
**Lacune dei dati** (non esclusioni: l'ente esiste ma non si sa dove scrivere):

| motivo | CIG o voci | enti | importo, M€ |
|---|---|---|---|""")
    for k, v in pe["lacune_dei_dati"].items():
        w(f"| {k} | {n(v['unita'])} | {n(v['enti'])} | {mi(v['importo'])} |")
    w("")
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
2. **Il collo di bottiglia è il limite per dominio PEC.** Con tutti i contratti da 5.000 € il limite di {L['invii_giorno_dominio_pec']} invii al giorno per dominio pesa sui gestori PEC condivisi da migliaia di enti: {', '.join(f'{d} {n(k)} richieste' for d, k in rie['domini_pec_piu_carichi'][:3])}. Solo pec.it richiede circa {n(rie['domini_pec_piu_carichi'][0][1] // L['invii_giorno_dominio_pec'])} giorni di invio. Prova [S] dell'agente (stesse richieste, limite contato per casella dell'ente sui 23 domini con più di 30 richieste): fine il 9/9/2027 invece del {data_it(t.get('ultimo_minimo'))} (scenario minimo). Proposta per Fabio: nella politica di invio di Accesso Civico Online contare il limite per casella sui domini dei gestori PEC condivisi.
3. **Giri allo stesso ente: 7 o 37 giorni?** Per esempio {q['primi_15'][0]['ente'].strip()} ha {q['primi_15'][0]['richieste']} richieste ({q['primi_15'][0]['richieste_D']} in D, già con 10 CIG ciascuna): con 7 giorni l'ultima parte il {data_it(q['primi_15'][0]['ultimo_minimo'])}, aspettando ogni risposta il {data_it(q['primi_15'][0]['ultimo_prudente'])}.
4. **Esclusioni da guardare una per una.** Trenitalia ({n(513)} CIG) e Rete Ferroviaria Italiana ({n(87)}) escono come gestori senza prova di controllo pubblico: il censimento MEF non dichiara la catena MEF → FS → controllate, e il gruppo FS emette obbligazioni quotate (società «quotate» per il TUSP, art. 2 lett. p). Invitalia ({n(59)} CIG), RAI e Cassa depositi e prestiti escono come quotate per il flag «emittente di strumenti quotati» del MEF: da confermare. ANCI, Infratel Italia e Autostrade dello Stato escono come «stazioni appaltanti» di IndicePA senza prova di controllo pubblico nel censimento MEF: per Infratel (gruppo Invitalia) e Autostrade dello Stato il controllo pubblico è probabile ma non provato dai dati usati (da verificare). Tutte sono registrate come problema (R93).
5. **PEC da trovare.** {n(pe['enti_con_pec_da_trovare'])} enti fuori da IndicePA (società in controllo pubblico, enti pubblici economici, amministrazioni come il Museo archeologico nazionale di Taranto) restano in calendario ma senza PEC nota: va cercata sul sito o nel registro delle imprese prima dell'invio, ente per ente.
6. **Campagna E provvisoria.** I numeri di E contano tutti i {n(rie['campagne']['cmp-ict-e-pnrr-residuo']['conteggi'].get('candidati PNRR incerti senza L0-L6', 0))} CIG PNRR candidati (di cui {n(rie['campagne']['cmp-ict-e-pnrr-residuo']['conteggi'].get('CIG sotto la soglia minima di importo', 0))} sotto 5.000 €): la ricerca in rete (`tools/acquisizione/pnrr12.sh`, avviata il 2/12) li ridurrà; stato in `lavoro/pnrr12/STATO.md`.
7. **Testo e richiedente.** Richiedente: Associazione Hermes nella persona del legale rappresentante. Indirizzo pubblico dell'istanza da decidere (forse sotto hermescenter.org). La lista di 10 CIG per richiesta e il limite per tipo di documento sono stati portati nel modello di Accesso Civico Online.

## Come si rifanno i numeri

```console
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py {data}   # numeri, code, calendario
python3 tools/pagina_campagne_ict.py {data}                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA, indicepa-expand (run 0.5.1), censimento MEF 2023, società ICT pubbliche e i file BDNCP del mirror (CIG derivati, {n(rie['bdncp']['righe'])} righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|""")
    for v in REGISTRO:
        w(f"| {v[0]} | {v[1]} | {v[2]} |")
    (R / "sito/content/progetto/campagne-accesso-civico-ict.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("pagina scritta")


if __name__ == "__main__":
    main()
