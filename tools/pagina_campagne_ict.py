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
VERSIONE = "0.1"
ACO = "https://hermescenter.github.io/accessociviconline/"
MODELLO = ACO + "legale/modello-richiesta.html"
REGISTRO = [("0.1", "2/12/2026", "prima versione: quattro campagne A-D, sotto-campagne, blocchi di categoria del modello di "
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
description: "Quattro campagne di accesso civico generalizzato, solo sulla spesa ICT: documenti mancanti delle convenzioni, acquisti fatti con le convenzioni, progetti PSN, contratti ICT incerti. Obiettivi, documenti chiesti e non chiesti, richieste ed enti calcolati dai dati, calendario stimato. In preparazione: nessuna richiesta inviata. Versione {VERSIONE}."
weight: 47
gruppo: documenti
---

**Stato: in preparazione, versione {VERSIONE} ({data_it(data)}), #86 e #58.** Nessuna richiesta è stata inviata. Perimetro, testi, calendario e approvazione spettano a Fabio; per la sua decisione del 19/11/2026 le richieste partono solo dopo il rendiconto del risultato parziale (#78). Ciò che segue è una **proposta per Fabio**, con numeri calcolati dai dati.

**Decisione di Fabio del 2/12/2026:** le campagne di accesso civico dell'osservatorio riguardano **solo la spesa ICT**. Niente campagne su «Amministrazione trasparente», PVL o monitoraggio FOIA, che restano monitoraggio esterno ([DECISIONI.md](https://github.com/mxmap-it/analisi-spesa-ict/blob/main/DECISIONI.md)).

Le campagne gireranno sull'istanza di [Accesso Civico Online]({ACO}) sul server, con il [modello generico di richiesta]({MODELLO}) (accesso civico generalizzato, art. 5 c. 2 d.lgs. 33/2013) e, per ogni campagna, il **blocco di categoria** riportato sotto. Lo strumento che le prepara si ferma alla prova a secco: [dall'osservatorio a una campagna](/progetto/accesso-civico-campagne/).

## Le quattro campagne in breve

| | campagna | a quale domanda risponde | destinatari | richieste | enti | documenti chiesti | fine stimata (minimo / prudente) | priorità |
|---|---|---|---|---|---|---|---|---|''')
    for cid, c in rie["campagne"].items():
        y = camps[cid]
        fc = f" (di cui {n(c['fuori_calendario'])} fuori calendario)" if c.get("fuori_calendario") else ""
        w(f"| **{c['lettera']}** | [{y['titolo']}](#campagna-{c['lettera'].lower()}) | {re.split(r':| \(|\. ', y['domanda_analisi'])[0]} | "
          f"{y['modello_richiesta']['destinatari']} | {n(c['richieste'])}{fc} | {n(c['enti'])} | {n(c['documenti'])} | "
          f"{data_it(c.get('ultimo_minimo'))} / {data_it(c.get('ultimo_prudente'))} | {y['priorita']} |")
    w(f"""| | **totale** | | | **{n(t['richieste'])}** | **{n(t['enti'])}** | **{n(t['documenti'])}** | **{data_it(t.get('ultimo_minimo'))} / {data_it(t.get('ultimo_prudente'))}** | |

Enti contati una volta sola nel totale: {n(t['enti'])}; {n(rie['code_per_ente']['enti_in_piu_campagne'])} ricevono richieste da più di una campagna ([code per ente](#code-per-ente)). Un CIG chiesto da una campagna non torna nelle successive (C prima di B, B prima di D).

## Calendario stimato e limiti

Simulazione giorno per giorno dal **{data_it(str(prog['inizio_ipotetico']))}** (data ipotetica, nessuna data decisa), con i limiti della [politica di invio]({ACO}limiti-di-invio.html) di Accesso Civico Online:

- al massimo **1 richiesta ogni {L['giorni_fra_richieste_per_ente']} giorni per ente**, contando tutte le campagne;
- al massimo **{L['max_documenti_per_richiesta']} documenti per richiesta**, e un ente compare **una volta per campagna**: oltre i primi 5 documenti servono «giri» successivi (una campagna di Accesso Civico Online per giro);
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
    q = rie["code_per_ente"]
    w(f"""## Code per ente

{n(q['enti'])} enti; richieste per ente: {', '.join(f'{k}: {n(v)}' for k, v in q['distribuzione_richieste_per_ente'].items())}. Enti in più campagne per combinazione: {', '.join(f'{k} {n(v)}' for k, v in sorted(q['per_combinazione'].items(), key=lambda kv: -kv[1]))}.

| ente | campagne | richieste | A | B | C | D | ultimo invio (minimo) | ultimo invio (prudente) |
|---|---|---|---|---|---|---|---|---|""")
    for r in q["primi_15"]:
        w(f"| {r['ente'].strip()} | {r['campagne']} | {r['richieste']} | {r['richieste_A']} | {r['richieste_B']} | {r['richieste_C']} | {r['richieste_D']} | {data_it(r['ultimo_minimo'])} | {data_it(r['ultimo_prudente'])} |")
    w(f"""
Elenco completo (una riga per ente, con codice IPA, dominio PEC e date stimate): `esiti/{data}/accesso-civico/campagne/enti.csv`; una riga per richiesta, con i documenti: `richieste.csv.gz`; scarti con motivo: `scarti.csv`.

## Proposte e dubbi per Fabio

1. **Ordine.** Proposta: A e C per prime (A tocca 15 centrali di committenza; C il valore PSN di cui non si conosce il servizio), B dopo la risposta di Consip ad A: se Consip consegna ordinativi e transato per marchio, molte richieste B diventano inutili. D per ultima.
2. **Giri allo stesso ente: 7 o 37 giorni?** Per esempio l'Azienda sanitaria dell'Alto Adige ha 49 richieste (47 in D): con 7 giorni l'ultima parte il {data_it(q['primi_15'][0]['ultimo_minimo'])}, aspettando ogni risposta il {data_it(q['primi_15'][0]['ultimo_prudente'])}. In alternativa si possono chiedere meno contratti per ente (i primi 5-10 per importo).
3. **Società.** Le società in controllo pubblico (Consip, Sogei, Liguria Digitale e le altre in-house) restano dentro; gestori di pubblici servizi e «stazioni appaltanti» di IndicePA (Trenitalia, Anas e {n(rie['campagne']['cmp-ict-d-contratti-incerti']['scarti']['per_tipologia_esclusa'].get('Gestori di Pubblici Servizi', 0))} CIG di gestori nella sola D) sono fuori, perché l'accesso civico vale solo per le attività di pubblico interesse (art. 2-bis c. 3). Hera è esclusa perché quotata.
4. **Contratti piccoli.** La sotto-campagna D sotto 140.000 € conta {n(rie['campagne']['cmp-ict-d-contratti-incerti']['sotto_campagne']['d4-sotto-140k']['richieste'])} richieste a {n(rie['campagne']['cmp-ict-d-contratti-incerti']['sotto_campagne']['d4-sotto-140k']['enti'])} enti per {mi(rie['campagne']['cmp-ict-d-contratti-incerti']['sotto_campagne']['d4-sotto-140k']['importo'])} M€: proposta di chiederne solo un campione casuale stratificato e stimare il resto. Oggi è fuori calendario.
5. **PNRR Misura 1.2.** {n(rie['campagne']['cmp-ict-d-contratti-incerti']['conteggi'].get('pnrr incerti senza L0-L6 (non chiesti)', 0))} CIG PNRR incerti non sono mai passati per i livelli L0-L6 di acquisizione: non si chiedono finché non si è cercato prima in rete (regola dell'imbuto).
6. **Testo.** Il modello generalizzato v1 di Accesso Civico Online stampa i documenti chiesti ma non ancora «documenti non richiesti» e «ripiego»: lo strumento li carica come variabili della pratica; serve una versione del modello che li stampi (proposta da fare nel repository di Accesso Civico Online).
7. **Casella.** Con 100 invii al giorno la casella non è il limite; il contratto del gestore PEC e il richiedente restano da decidere.

## Come si rifanno i numeri

```console
nice .venv/bin/python tools/verifiche/campagne_accesso_civico_ict.py {data}   # numeri, code, calendario
python3 tools/pagina_campagne_ict.py {data}                                    # questa pagina
.venv/bin/python tools/accesso_civico/campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali --solo-costruisci
```

Ingressi con sha256 in `riepilogo.json`: elenco unico dei mancanti del 20/11/2026, stati finali dell'imbuto, tabella PNRR, documenti PSN già acquisiti, IndicePA e i file BDNCP del mirror (CIG derivati, {n(rie['bdncp']['righe'])} righe estratte). Il primo giro estrae i CIG derivati da BDNCP in streaming (circa 15 minuti), poi bastano pochi secondi.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|""")
    for v in REGISTRO:
        w(f"| {v[0]} | {v[1]} | {v[2]} |")
    (R / "sito/content/progetto/campagne-accesso-civico-ict.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("pagina scritta")


if __name__ == "__main__":
    main()
