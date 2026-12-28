#!/usr/bin/env python3
"""Società con obbligazioni quotate: pagina pubblica con una scheda per società e dati aperti dell'ambito soggettivo (#86).
Versione 0.1 (2/12/2026).

Ingresso unico: config/ambito_soggettivo.yaml (schede per ente con `slug`, `obbligazioni`, `titoli`, `catena`, prove) e le
prove in report/metodo/prove-ambito-soggettivo/ (SHA256SUMS, LAVORO-SHA256SUMS).
Uscite:
  sito/content/progetto/societa-quotate-obbligazioni.md     pagina, una scheda per società con ancora stabile (#<slug>);
  sito/static/dati/ambito-soggettivo/ambito.json            tutte le schede per ente (formato spesaict.ambito-soggettivo-dati/1);
  sito/static/dati/ambito-soggettivo/ambito.csv             una riga per ente;
  sito/static/dati/ambito-soggettivo/titoli.csv             una riga per titolo;
  sito/static/dati/ambito-soggettivo/ambito.schema.json     JSON Schema del file JSON;
  sito/content/dati/ambito-soggettivo.md                    pagina indice della cartella (/dati/ambito-soggettivo/):
                                                            descrizione, file con dimensione e sha256, licenza, versione.
0.2 (2/12/2026): pagina indice della cartella dei dati (l'URL della cartella rispondeva 404); licenza nel JSON.
Il sito li pubblica in https://analisi-spesa-ict.mxmap.it/dati/ambito-soggettivo/. L'URL della scheda di una società è
quello da citare nelle richieste di accesso civico a quella società (Accesso Civico Online lo importa con `aco ambito aggiorna`).
Uso: python3 tools/pagina_societa_quotate.py   (pochi secondi, nessun accesso in rete)
"""
import csv
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

VERSIONE = "0.3"
R = Path(__file__).resolve().parents[1]
CONF = R / "config/ambito_soggettivo.yaml"
PROVE = R / "report/metodo/prove-ambito-soggettivo"
PAGINA = R / "sito/content/progetto/societa-quotate-obbligazioni.md"
DATI = R / "sito/static/dati/ambito-soggettivo"
INDICE = R / "sito/content/dati/ambito-soggettivo.md"
LICENZA = "CC BY-SA 4.0"
URL_LICENZA = "https://creativecommons.org/licenses/by-sa/4.0/deed.it"
SITO = "https://analisi-spesa-ict.mxmap.it"
URL_PAGINA = SITO + "/progetto/societa-quotate-obbligazioni/"
URL_AMBITO = SITO + "/progetto/ambito-soggettivo-accesso-civico/"
GH = "https://github.com/mxmap-it/analisi-spesa-ict/blob/main/"
FORMATO = "spesaict.ambito-soggettivo-dati/1"
MIC = {"XMSM": "Euronext Dublin, Main Securities Market (regolamentato)", "XLUX": "Borsa del Lussemburgo (regolamentato)",
       "WBAH": "Borsa di Vienna, Amtlicher Handel (regolamentato)", "MOTX": "Borsa Italiana MOT (regolamentato)"}
REGISTRO = [("prossima", "28/12/2026", "la frase del blocco «Ambito di applicazione» («risultano tutti rimborsati o "
             "scaduti») si scrive solo se ogni titolo ante-termine ha in circolazione «no»; per i titoli di livello [R] dice "
             "che il rimborso è dedotto dalla scadenza; il generatore avvisa dei titoli scaduti ancora segnati in circolazione; l'elenco delle società che restano "
             "escluse si ricava dalle schede, non è più scritto a mano"),
            ("0.3","2/12/2026", "analisi giuridica del progetto (rendiconto /rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/): "
             "per ogni scheda conclusione (inclusa, inclusa con rischio alto, esclusa) e rischio di diniego; nel blocco «Ambito di "
             "applicazione» delle società a rischio alto le basi in subordine (art. 2-bis c. 3 d.lgs. 33/2013, art. 35 c. 1 "
             "d.lgs. 36/2023); Cons. Stato 7896/2022 letta per intero, d.l. 50/2022 art. 52 c. 1-bis sul testo (#86)"),
            ("0.2", "2/12/2026", "regola della capogruppo con catena provata (controllate del Gruppo FS dal bilancio "
             "consolidato FS 2025, identità del cf da GLEIF) e pagina indice dei dati aperti (#86)"),
            ("0.1", "2/12/2026", "prima versione: quadro normativo, criterio della circolazione, una scheda per ognuna delle 22 "
             "società verificate con catena di controllo, tabella dei titoli e prove con sha256; dati aperti ambito.json, "
             "ambito.csv, titoli.csv con schema (#86)")]
ESITI = {"includere": "dentro: l'accesso civico si applica", "escludere": "fuori: «società quotata» o partecipata da quotata",
         "includere-pubblico-interesse": "solo attività di pubblico interesse (c. 3): fuori dalle campagne",
         "incerto": "incerto: da verificare", "includere-ente-di-appartenenza": "richiesta all'ufficio che detiene gli atti, intestata all'ente di appartenenza"}
RENDICONTO = "/rendiconti/ambito-soggettivo-gruppo-fs-e-emittenti/"
CONCLUSIONI = {"inclusa": "inclusa", "inclusa-rischio-alto": "inclusa con rischio alto di diniego", "esclusa": "esclusa"}
SUBORDINE = ("In subordine, la richiesta è proposta ai sensi dell'art. 2-bis, comma 3, del d.lgs. 33/2013, trattandosi di dati e "
             "documenti relativi a contratti pubblici affidati con il codice dei contratti (attività di pubblico interesse "
             "disciplinata dal diritto nazionale e dell'Unione europea), e dell'art. 35, comma 1, del d.lgs. 36/2023, che "
             "richiama gli artt. 5 e 5-bis del d.lgs. 33/2013 per l'accesso agli atti delle procedure di affidamento e di "
             "esecuzione (applicabile anche ai settori speciali per l'art. 141, comma 3, lettera c). In caso di diniego per "
             "motivi di ambito soggettivo si chiede di indicare la norma e, per ciascuno dei titoli elencati, il motivo.")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def somme():
    """percorso (relativo alla radice del progetto) -> sha256, da tutti i file SHA256SUMS delle prove."""
    out = {}
    for f in PROVE.rglob("*SHA256SUMS"):
        for riga in f.read_text(encoding="utf-8").splitlines():
            if "  " not in riga:
                continue
            h, nome = riga.split("  ", 1)
            p = nome if nome.startswith("lavoro/") else str((f.parent / nome).relative_to(R))
            out[p] = h
    return out


def prova(voce, S):
    """voce di `prove` della scheda -> {file, sha256, url, nota}."""
    v = str(voce).strip()
    if v.startswith("lavoro/"):
        return {"file": v, "sha256": S.get(v), "url": None, "nota": "copia di lavoro non in git, ripristinabile dall'URL d'origine"}
    p = PROVE / v
    if p.exists():
        rel = str(p.relative_to(R))
        return {"file": rel, "sha256": S.get(rel) or sha(p), "url": GH + rel, "nota": None}
    return {"file": None, "sha256": None, "url": None, "nota": v}


def prova_titolo(isin, prove, S):
    """La prova più specifica per un ISIN: il record FIRDS dell'ISIN, altrimenti il file FIRDS per LEI che lo contiene."""
    if not isin:
        return None
    for p in sorted((PROVE / "obbligazioni").glob(f"*-esma-firds-{isin}-*.json")):
        return prova(str(p.relative_to(PROVE)), S)
    for pr in prove:
        f = pr.get("file")
        if f and "esma-firds-lei" in f and isin in (R / f).read_text(encoding="utf-8", errors="replace"):
            return pr
    return None


CATEGORIA_RICHIESTA = {
    "societa-controllo-pubblico": "società in controllo pubblico (art. 2-bis, comma 2, lettera b), del d.lgs. 33/2013)",
}


def _data_it(x):
    a, m, g = str(x).split("-") if str(x).count("-") == 2 else (None, None, None)
    return f"{int(g)}/{int(m)}/{a}" if a else str(x)


def conclusione(e, titoli, termine):
    """Frase per il blocco «Ambito di applicazione» delle richieste: solo per le società in controllo pubblico che per il
    criterio della circolazione non sono «quotate» e hanno titoli da elencare."""
    if (e.get("esito") != "includere" or e["tipo"] not in CATEGORIA_RICHIESTA or not titoli):
        return None
    t = _data_it(termine)
    ante = [x for x in titoli if x.get("entro_termine") and x.get("regolamentato")]
    # 28/12/2026: la frase «tutti rimborsati o scaduti» si scrive solo se ogni titolo ante-termine ha in_circolazione
    # esplicitamente falso; altrimenti nessun blocco (None) e un errore a console.
    aperti = [x.get("isin") or "ISIN ?" for x in ante if x.get("in_circolazione") is not False]
    if aperti:
        print(f"ERRORE {e.get('denominazione', '?')}: titoli ante-termine non provati come rimborsati "
              f"({', '.join(aperti)}): nessuna frase «Ambito di applicazione»", file=sys.stderr)
        return None
    dedotti = [x.get("isin") or "ISIN ?" for x in ante if x.get("livello") == "R"]
    cautela = (f" (per {', '.join(dedotti)} il rimborso è dedotto dalla data di scadenza, da verificare)" if dedotti else "")
    fatto = (f"gli strumenti finanziari diversi dalle azioni emessi entro il {t} e quotati in un mercato regolamentato "
             f"risultano tutti rimborsati o scaduti{cautela}" if ante else
             f"non risultano strumenti finanziari diversi dalle azioni emessi entro il {t} e quotati in un mercato regolamentato")
    frase = (f"Dalle fonti indicate {fatto}: secondo questa analisi codesta società non è «società quotata» ai sensi "
             "dell'art. 2, comma 1, lettera p), del d.lgs. 175/2016 e rientra nell'art. 2-bis, comma 2, lettera b), del "
             "d.lgs. 33/2013.")
    if (e.get("analisi_giuridica") or {}).get("conclusione") == "inclusa-rischio-alto":   # 0.3: basi in subordine
        frase += " " + SUBORDINE
    return frase


def scaduti_in_circolazione(rr, oggi=None):
    """Titoli con scadenza completa (AAAA-MM-GG) già passata ma ancora segnati in circolazione: dato da aggiornare."""
    oggi = oggi or datetime.date.today().isoformat()
    return [(r["denominazione"], x.get("isin") or "ISIN ?", str(x["scadenza"])[:10]) for r in rr for x in r["titoli"]
            if x.get("in_circolazione") is True and re.match(r"\d{4}-\d\d-\d\d", str(x.get("scadenza") or ""))
            and str(x["scadenza"])[:10] < oggi]


def titoli_aperti(r):
    """ISIN dei titoli emessi entro il termine, su mercato regolamentato e ancora in circolazione."""
    return [x["isin"] or "ISIN ?" for x in r["titoli"] if x.get("entro_termine") and x.get("regolamentato") and x.get("in_circolazione")]


def escluse_con_titoli(soc):
    """Società escluse che hanno ancora in circolazione un titolo ante-termine (28/12/2026: dai record, non a mano)."""
    return [r["denominazione"] for r in soc if r["esito"] == "escludere" and titoli_aperti(r)]


def elenco_it(xs):
    return ", ".join(xs[:-1]) + " e " + xs[-1] if len(xs) > 1 else "".join(xs)


def record(cf, e, conf, S):
    t = {x["id"]: x for x in conf["tipi"]}[e["tipo"]]
    ob = e.get("obbligazioni") or {}
    prove = [prova(v, S) for v in (ob.get("prove") or [])]
    for k in e.get("fonti") or []:   # le prove delle fonti citate dalla scheda (statuti, prospetti, norme archiviate)
        f = conf["fonti"].get(k) or {}
        if isinstance(f.get("prova"), str) and f["prova"].startswith("report/") and (R / f["prova"]).exists():
            rel = f["prova"]
            if all(p.get("file") != rel for p in prove):
                prove.append({"file": rel, "sha256": S.get(rel) or sha(R / rel), "url": GH + rel, "nota": f.get("titolo")})
    titoli = []
    for x in e.get("titoli") or []:
        x = dict(x)
        x["mercato_descrizione"] = MIC.get(x.get("mercato") or "", x.get("mercato"))
        x["fonte"] = prova_titolo(x.get("isin"), prove, S)
        titoli.append(x)
    slug = e.get("slug")
    termine = str(ob.get("termine") or "2015-12-31")[:10]
    ctrl = e.get("controllo") or {}
    if not ctrl and e.get("catena"):
        ctrl = {"testo": " di ".join(f"{c['quota']} {c['socio']}" for c in e["catena"]), "livello": e["livello"]}
    return {
        "cf": cf, "slug": slug, "denominazione": e["denominazione"], "tipo": e["tipo"],
        "categoria_art2bis": t["base"], "esito": e.get("esito") or t["esito"], "livello": e["livello"],
        "motivazione": e.get("motivazione", ""), "catena": e.get("catena") or [], "lett_c": e.get("lett_c"),
        "obbligazioni": {k: ob[k] for k in ("esito", "termine", "livello") if k in ob} or None,
        "titoli": titoli, "prove": prove, "fonti": e.get("fonti") or [],
        "url_analisi": f"{URL_PAGINA}#{slug}" if slug else URL_AMBITO,
        "termine": termine if ob else None,
        "controllo": ctrl.get("testo"), "controllo_livello": ctrl.get("livello"),
        "categoria_richiesta": CATEGORIA_RICHIESTA.get(e["tipo"]),
        "conclusione_richiesta": conclusione({**e, "esito": e.get("esito") or t["esito"]}, titoli, termine),
        "analisi_giuridica": e.get("analisi_giuridica"),
    }


def schema():
    titolo = {"type": "object", "properties": {
        "isin": {"type": ["string", "null"]}, "emissione": {"type": ["string", "null"]}, "scadenza": {"type": ["string", "null"]},
        "mercato": {"type": ["string", "null"], "description": "codice MIC ISO 10383 o nome della sede"},
        "regolamentato": {"type": ["boolean", "null"]}, "rimborso": {"type": ["string", "null"]},
        "in_circolazione": {"type": ["boolean", "null"]}, "entro_termine": {"type": ["boolean", "null"],
                                                                            "description": "emesso entro il termine della lett. p"},
        "livello": {"enum": ["V", "R"]}, "nota": {"type": ["string", "null"]},
        "mercato_descrizione": {"type": ["string", "null"]}, "fonte": {"$ref": "#/$defs/prova"}},
        "required": ["isin", "emissione", "mercato", "livello"]}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": SITO + "/dati/ambito-soggettivo/ambito.schema.json",
            "title": "Ambito soggettivo dell'accesso civico per ente (analisi-spesa-ict)", "type": "object",
            "required": ["formato", "versione", "data", "fonte", "enti"],
            "properties": {
                "formato": {"const": FORMATO}, "versione": {"type": "string"}, "data": {"type": "string"},
                "fonte": {"type": "object", "required": ["file", "sha256", "url"]},
                "enti": {"type": "array", "items": {"type": "object",
                         "required": ["cf", "denominazione", "tipo", "categoria_art2bis", "esito", "livello", "url_analisi"],
                         "properties": {
                             "cf": {"type": "string", "pattern": "^[0-9]{11}$"}, "slug": {"type": ["string", "null"]},
                             "denominazione": {"type": "string"}, "tipo": {"type": "string"},
                             "categoria_art2bis": {"type": "string"},
                             "esito": {"enum": list(ESITI)}, "livello": {"enum": ["V", "R"]},
                             "motivazione": {"type": "string"},
                             "catena": {"type": "array", "items": {"type": "object"}},
                             "lett_c": {"type": ["object", "null"]}, "obbligazioni": {"type": ["object", "null"]},
                             "titoli": {"type": "array", "items": titolo},
                             "prove": {"type": "array", "items": {"$ref": "#/$defs/prova"}},
                             "fonti": {"type": "array", "items": {"type": "string"}},
                             "url_analisi": {"type": "string", "format": "uri"},
                             "termine": {"type": ["string", "null"], "description": "termine della lett. p (2015-12-31, o 2021-12-31 per l'energia)"},
                             "controllo": {"type": ["string", "null"]}, "controllo_livello": {"enum": ["V", "R", None]},
                             "categoria_richiesta": {"type": ["string", "null"]},
                             "conclusione_richiesta": {"type": ["string", "null"],
                                                       "description": "frase per il blocco «Ambito di applicazione»; null = nessun blocco"},
                             "analisi_giuridica": {"type": ["object", "null"], "description": "esito dell'analisi giuridica del progetto (da revisione legale): conclusione inclusa / inclusa-rischio-alto / esclusa, rischio di diniego, rendiconto, nota"}}}}},
            "$defs": {"prova": {"type": ["object", "null"], "properties": {
                "file": {"type": ["string", "null"]}, "sha256": {"type": ["string", "null"], "pattern": "^[0-9a-f]{64}$"},
                "url": {"type": ["string", "null"]}, "nota": {"type": ["string", "null"]}}}}}


def cella(x):
    return "–" if x in (None, "") else str(x).replace("|", "/")


def link_prova(p):
    if not p:
        return "–"
    nome = (p.get("file") or "").rsplit("/", 1)[-1] or p.get("nota") or ""
    h = f" (sha256 `{p['sha256'][:12]}…`)" if p.get("sha256") else ""
    return (f"[{nome}]({p['url']}){h}" if p.get("url") else f"{cella(nome)}{h}")


def pagina(rr, conf, fonte):
    F = conf["fonti"]
    cq = conf["criterio_quotate"]
    soc = [r for r in rr if r["slug"]]
    w = []
    w.append(f"""---
title: "Società con obbligazioni quotate: chi è escluso dall'accesso civico e perché"
date: 2026-12-02
description: "Le società pubbliche che hanno emesso obbligazioni quotate: cosa dice la legge (art. 2-bis d.lgs. 33/2013, art. 2 c. 1 lett. p e art. 26 c. 5-bis TUSP), il criterio della circolazione dei titoli, una scheda per società con catena di controllo, titoli (ISIN, date, mercato, rimborso) e prove con sha256. Versione {VERSIONE}."
weight: 49
gruppo: documenti
---

**Stato: versione {VERSIONE} ({fonte['data']}), #86. Analisi nostra, non un parere legale.** Regole: `config/ambito_soggettivo.yaml` {conf['versione']} (sha256 `{fonte['sha256'][:12]}…`). Livelli: **[V]** verificato da noi sulla fonte primaria, **[R]** riferito, da verificare; **[S]** nostra interpretazione. Dati aperti: [ambito.json]({SITO}/dati/ambito-soggettivo/ambito.json) ([schema]({SITO}/dati/ambito-soggettivo/ambito.schema.json)), [ambito.csv]({SITO}/dati/ambito-soggettivo/ambito.csv), [titoli.csv]({SITO}/dati/ambito-soggettivo/titoli.csv). Quadro generale: [ambito soggettivo dell'accesso civico](/progetto/ambito-soggettivo-accesso-civico/).

**A cosa serve.** Ogni scheda qui sotto ha un indirizzo stabile, per esempio `{URL_PAGINA}#rai`. Le richieste di accesso civico a quella società lo citano nel blocco «Ambito di applicazione»: se la società ritiene di non rientrare nell'ambito, deve dire perché, con riferimento ai titoli elencati.

## Cosa dice la legge

| norma | testo che conta | livello |
|---|---|---|
| [d.lgs. 33/2013, art. 2-bis c. 2 lett. b]({F['dlgs33-art2bis']['url']}) | trasparenza e accesso civico «in quanto compatibile» alle società in controllo pubblico, **escluse** «le società quotate come definite dall'articolo 2, comma 1, lettera p)» del TUSP «nonché ... le società da esse partecipate, salvo che queste ultime siano, non per il tramite di società quotate, controllate o partecipate da amministrazioni pubbliche» | [V] |
| [d.lgs. 175/2016 (TUSP), art. 2 c. 1 lett. p]({F['tusp-art2']['url']}) | «società quotate»: quelle che emettono azioni quotate in mercati regolamentati e «le società che hanno emesso, alla data del 31 dicembre 2015, strumenti finanziari, diversi dalle azioni, quotati in mercati regolamentati» | [V] |
| [TUSP, art. 26 c. 5-bis]({F['tusp-art26c5bis']['url']}) | alle emittenti di strumenti diversi dalle azioni le esenzioni «continuano ad applicarsi» anche «in virtù della proroga dello strumento finanziario o di successive emissioni effettuate in sostanziale continuità» | [V] testo ([prova]({GH}{F['tusp-art26c5bis']['prova']})) |
| d.l. 50/2022, art. 52 c. 1-bis (l. 91/2022) | per le società del comparto energetico il termine della lett. p è il **31/12/2021** | [V] sul testo dell'art. 52 (normattiva, [prova]({GH}report/metodo/prove-ambito-soggettivo/analisi-giuridica/dl50-2022-art52-normattiva-20261202.html)) |
| [TAR Lazio, sez. III, n. 7333/2021]({F['tar-lazio-7333-2021']['url']}) (RAI) | la RAI, che emette strumenti quotati dal 28/5/2015, è «società quotata»: accesso civico inammissibile; resta l'accesso documentale (l. 241/1990), perché è gestore di pubblico servizio | [V] ([prova]({GH}{F['tar-lazio-7333-2021']['prova']})); il numero della sentenza è dal nome del file [da verificare] |
| Consiglio di Stato, sez. VI, n. 2655/2022 e n. 7896/2022 (RAI) | la 2655 (appello sul caso della 7333/2021) dichiara manifestamente infondata la questione di costituzionalità dell'art. 2-bis c. 2 lett. b per le «società in controllo pubblico che hanno emesso strumenti quotati»; la 7896 (istanza del 2019, quando il titolo 2015 era in circolazione) la richiama | 2655 [R] (massima); 7896 [V] testo integrale su copia non istituzionale ([prova]({GH}report/metodo/prove-ambito-soggettivo/analisi-giuridica/cds-vi-7896-2022-eius-20261202.html)) |
| [ANAC, atto di segnalazione n. 3/2020]({F['anac-segnalazione-3-2020']['url']}) | l'esclusione delle emittenti di obbligazioni è un difetto di coordinamento: propone di escludere solo le società con azioni quotate | [V] ([prova]({GH}{F['anac-segnalazione-3-2020']['prova']})) |

## Perché alcune società restano escluse e altre no

**Il criterio della circolazione (criterio generale di Fabio del 2/12/2026, lettura [S]).** L'applicazione a ciascuna società è l'esito dell'[analisi giuridica del progetto]({RENDICONTO}) (da revisione legale), non una decisione puntuale. {cq['regola'][0].upper()}{cq['regola'][1:]}.

- **Restano escluse** le società che hanno **ancora in circolazione** un titolo emesso entro il termine e quotato su un mercato regolamentato: per queste la lett. p si applica senza dubbi, oggi come nel 2015. Oggi sono {elenco_it(escluse_con_titoli(soc)) or 'nessuna'}.
- **Le riportiamo dentro** quando quei titoli sono **tutti rimborsati** e restano solo emissioni successive: la società non ha più strumenti «emessi al 31 dicembre 2015» sul mercato, e il motivo dell'esclusione (le regole di mercato al posto della trasparenza) non c'è più. Si qualifica allora per il controllo: c. 2 lett. b se è in controllo pubblico, c. 3 se è solo partecipata.
- **Le controllate** seguono la capogruppo: sono escluse come «partecipate da quotata» solo se la capogruppo resta quotata. Si verificano anche i loro titoli.
- **Mercato regolamentato.** {cq['mercato_regolamentato'][0].upper()}{cq['mercato_regolamentato'][1:]}.

**Gli argomenti contrari** (domanda per gli avvocati, [R93](/progetto/raccomandazioni/)). {cq['dubbio_giuridico'][0].upper()}{cq['dubbio_giuridico'][1:]}. Per questo le richieste alle società «riportate dentro» vanno preparate sapendo che un diniego è possibile, e il blocco «Ambito di applicazione» chiede di motivarlo titolo per titolo. L'[analisi giuridica]({RENDICONTO}) giudica **più probabile, in giudizio, la lettura come fatto storico** (la sola giurisprudenza, sulla RAI, riguarda un'istanza successiva al rimborso): le società che hanno rimborsato titoli ante-termine restano dentro, ma **con rischio alto di diniego**, e il blocco aggiunge le basi in subordine (art. 2-bis c. 3; art. 35 c. 1 d.lgs. 36/2023).

## Metodo e fonti

1. **Titoli:** ESMA FIRDS per LEI e per ISIN (sede MIC, richiesta dell'emittente, date di ammissione e di fine negoziazione; FIRDS copre gli strumenti attivi dal 3/1/2018, quindi un titolo ante-2016 ancora in circolazione su un mercato UE vi compare per forza), GLEIF per i LEI, ISO 10383 per la natura della sede, poi siti investor relations, final terms, prospetti e bilanci per date di emissione e rimborsi.
2. **Catena di controllo:** fonte primaria (bilancio, statuto, prospetto approvato, legge o DPCM istitutivo, censimento MEF delle partecipazioni). Dove non è stata verificata la scheda lo dice ([R]).
3. **Prove:** ogni documento è archiviato con sha256 in `report/metodo/prove-ambito-soggettivo/` (i bilanci grandi in copia di lavoro, con sha256 in `LAVORO-SHA256SUMS`).
4. **Riproducibilità:** pagina e dati sono generati da `tools/pagina_societa_quotate.py` a partire da `config/ambito_soggettivo.yaml`; l'esito per ente entra nelle [campagne ICT](/progetto/campagne-accesso-civico-ict/) tramite `tools/verifiche/ambito_soggettivo.py`.

## Le società

| società | esito | analisi giuridica (rischio di diniego) | titoli entro il termine ancora in circolazione | livello |
|---|---|---|---|---|
""")
    for r in soc:
        aperti = titoli_aperti(r)
        ag = r.get("analisi_giuridica") or {}
        agt = (f"[{CONCLUSIONI.get(ag.get('conclusione'), ag.get('conclusione'))}]({RENDICONTO})"
               + (f" ({ag['rischio_diniego']})" if ag.get("rischio_diniego") not in (None, "-") else "")) if ag else "–"
        w.append(f"| [{r['denominazione']}](#{r['slug']}) | {ESITI.get(r['esito'], r['esito'])} | {agt} | {', '.join(aperti) or 'nessuno'} | [{r['livello']}] |\n")
    for r in soc:
        w.append(f"""
### {r['denominazione']} {{#{r['slug']}}}

Codice fiscale {r['cf']}. Scheda versione {conf['versione']} del {fonte['data']} (regole sha256 `{fonte['sha256'][:12]}…`). URL da citare: `{r['url_analisi']}`.

**Esito: {ESITI.get(r['esito'], r['esito'])}** ({r['categoria_art2bis']}; tipo `{r['tipo']}`) [{r['livello']}].

{r['motivazione']}
""")
        ag = r.get("analisi_giuridica")
        if ag:
            w.append(f"\n**Analisi giuridica del progetto** ([rendiconto]({RENDICONTO}), da revisione legale): "
                     f"**{CONCLUSIONI.get(ag.get('conclusione'), ag.get('conclusione'))}**"
                     + (f", rischio di diniego {ag['rischio_diniego']}" if ag.get("rischio_diniego") not in (None, "-") else "")
                     + f". {ag.get('nota', '')}.\n")
        if r["catena"]:
            w.append("\n**Catena di controllo:** " + " ← ".join(
                f"{c['socio']} {c['quota']} ([fonte]({(conf['fonti'].get(c.get('fonte')) or {}).get('url', '')}))" for c in r["catena"]) + "\n")
        if r["obbligazioni"]:
            o = r["obbligazioni"]
            w.append(f"\n**Titoli (termine {o.get('termine', '–')}):** {o.get('esito', '')} [{o.get('livello', '')}].\n")
        if r["titoli"]:
            w.append("\n| ISIN | emissione | mercato | scadenza | rimborso | entro il termine | in circolazione | fonte | livello |\n|---|---|---|---|---|---|---|---|---|\n")
            for x in r["titoli"]:
                b = lambda v: "sì" if v is True else "no" if v is False else "?"
                w.append(f"| {cella(x.get('isin'))} | {cella(x.get('emissione'))} | {cella(x.get('mercato_descrizione'))} | "
                         f"{cella(x.get('scadenza'))} | {cella(x.get('rimborso'))} | {b(x.get('entro_termine'))} | {b(x.get('in_circolazione'))} | "
                         f"{link_prova(x.get('fonte'))} | [{x.get('livello')}] |\n")
            note = [f"{x['isin'] or 'senza ISIN'}: {x['nota']}" for x in r["titoli"] if x.get("nota")]
            if note:
                w.append("\nNote: " + "; ".join(note) + ".\n")
        pr = [p for p in r["prove"] if p.get("file")]
        if pr:
            w.append("\n**Prove:** " + "; ".join(link_prova(p) for p in pr) + ".\n")
    w.append("\n## Registro delle revisioni\n\n| versione | data | modifiche |\n|---|---|---|\n")
    w.extend(f"| {v} | {d} | {m} |\n" for v, d, m in REGISTRO)
    return "".join(w)


def indice(rr, conf, fonte):
    """Pagina indice di /dati/ambito-soggettivo/: descrizione, file (dimensione, sha256), licenza, versione e data."""
    file = [("ambito.json", "tutte le schede per ente: tipo, categoria dell'art. 2-bis, esito, livello, motivazione, catena di "
             "controllo, titoli, prove con sha256, URL dell'analisi da citare, frase per il blocco «Ambito di applicazione»"),
            ("ambito.schema.json", "JSON Schema (draft 2020-12) di ambito.json"),
            ("ambito.csv", "una riga per ente (le colonne principali di ambito.json)"),
            ("titoli.csv", "una riga per titolo (ISIN, emissione, mercato, rimborso, in circolazione, entro il termine, fonte)")]
    esiti = {}
    for r in rr:
        esiti[r["esito"]] = esiti.get(r["esito"], 0) + 1
    w = [f"""---
title: "Dati aperti: ambito soggettivo dell'accesso civico"
date: 2026-12-02
description: "Cartella dei dati aperti sull'ambito soggettivo dell'accesso civico (art. 2-bis d.lgs. 33/2013): schede per ente in JSON e CSV, titoli quotati, JSON Schema. Versione {conf['versione']} del {fonte['data']}, licenza {LICENZA}."
weight: 10
---

**Versione {conf['versione']} del {fonte['data']}** (regole `config/ambito_soggettivo.yaml`, sha256 `{fonte['sha256'][:12]}…`). Licenza **[{LICENZA}]({URL_LICENZA})**. Generati da `tools/pagina_societa_quotate.py` {VERSIONE}; formato `{FORMATO}`. Accesso Civico Online li importa con `aco ambito aggiorna`.

Per ogni ente che le campagne di accesso civico dovevano scartare o di cui era dubbia la natura, i file dicono se l'accesso civico si applica (art. 2-bis d.lgs. 33/2013), perché, con quale livello di verifica (**[V]** verificato da noi sulla fonte primaria, **[R]** riferito) e con quali prove. Analisi e metodo: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/) e [ambito soggettivo dell'accesso civico](/progetto/ambito-soggettivo-accesso-civico/).

## File

| file | contenuto | dimensione | sha256 |
|---|---|---|---|
"""]
    for nome, cosa in file:
        f = DATI / nome
        w.append(f"| [{nome}]({SITO}/dati/ambito-soggettivo/{nome}) | {cosa} | {f"{f.stat().st_size:,}".replace(",", ".")} byte | `{sha(f)[:16]}…` |\n")
    w.append(f"""
Gli sha256 si riferiscono ai file di questa versione; quelli completi stanno nel registro git del progetto.

## Contenuto

{len(rr)} enti con scheda: """ + ", ".join(f"{ESITI.get(k, k)} {n}" for k, n in sorted(esiti.items(), key=lambda kv: -kv[1])) + f""". Tutti gli enti esaminati, comprese le regole per nome (es. consorzi di bonifica), sono nella tabella [`dati/ambito-soggettivo/enti.csv`]({GH}dati/ambito-soggettivo/enti.csv) del repository.

Altre cartelle di dati: [indice dei dati aperti](/dati/).
""")
    return "".join(w)


def main():
    conf = yaml.safe_load(CONF.read_text(encoding="utf-8"))
    S = somme()
    fonte = {"file": str(CONF.relative_to(R)), "sha256": sha(CONF), "url": GH + str(CONF.relative_to(R)),
             "versione": conf["versione"], "data": str(conf["data"])}
    rr = [record(cf, e, conf, S) for cf, e in conf["enti"].items()]
    for den, isin, sc in scaduti_in_circolazione(rr):
        print(f"AVVISO {den}: {isin} scaduto il {sc} ma segnato in circolazione: da aggiornare in {CONF.relative_to(R)}",
              file=sys.stderr)
    DATI.mkdir(parents=True, exist_ok=True)
    out = {"formato": FORMATO, "versione": conf["versione"], "data": str(conf["data"]), "strumento": f"tools/pagina_societa_quotate.py {VERSIONE}",
           "fonte": fonte, "pagina": URL_PAGINA, "licenza": LICENZA, "esiti": ESITI, "enti": rr}
    (DATI / "ambito.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (DATI / "ambito.schema.json").write_text(json.dumps(schema(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with open(DATI / "ambito.csv", "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(["cf", "slug", "denominazione", "tipo", "categoria_art2bis", "esito", "livello", "catena", "titoli",
                    "titoli_entro_termine_in_circolazione", "url_analisi", "versione", "sha256_regole"])
        for r in rr:
            c.writerow([r["cf"], r["slug"] or "", r["denominazione"], r["tipo"], r["categoria_art2bis"], r["esito"], r["livello"],
                        " ← ".join(f"{x['socio']} {x['quota']}" for x in r["catena"]), len(r["titoli"]),
                        " ".join(x["isin"] or "?" for x in r["titoli"] if x.get("entro_termine") and x.get("regolamentato") and x.get("in_circolazione")),
                        r["url_analisi"], conf["versione"], fonte["sha256"]])
    with open(DATI / "titoli.csv", "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(["cf", "denominazione", "isin", "emissione", "scadenza", "mercato", "regolamentato", "rimborso",
                    "in_circolazione", "entro_termine", "livello", "nota", "fonte_url", "fonte_sha256", "url_analisi"])
        for r in rr:
            for x in r["titoli"]:
                p = x.get("fonte") or {}
                c.writerow([r["cf"], r["denominazione"], x.get("isin") or "", x.get("emissione") or "", x.get("scadenza") or "",
                            x.get("mercato") or "", x.get("regolamentato"), x.get("rimborso") or "", x.get("in_circolazione"),
                            x.get("entro_termine"), x.get("livello"), x.get("nota") or "", p.get("url") or "", p.get("sha256") or "",
                            r["url_analisi"]])
    PAGINA.write_text(pagina(rr, conf, fonte), encoding="utf-8")
    INDICE.parent.mkdir(parents=True, exist_ok=True)
    INDICE.write_text(indice(rr, conf, fonte), encoding="utf-8")
    print(f"{len(rr)} enti, {sum(1 for r in rr if r['slug'])} schede società, {sum(len(r['titoli']) for r in rr)} titoli; "
          f"{PAGINA.relative_to(R)} e {DATI.relative_to(R)}/")


if __name__ == "__main__":
    main()
