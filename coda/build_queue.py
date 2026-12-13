#!/usr/bin/env python3
"""Coda dei compiti per i contributori (persone e agenti AI), generata dai vuoti nei dati (#93). Versione 0.1 (13/12/2026).

Legge i file già nel repository e scrive coda/tasks.jsonl (un compito per riga) e coda/CODA.md (tabella leggibile).
Un compito si prenota con un file coda/prenotazioni/<id>.md (vedi coda/LEGGIMI.md); la prenotazione scade dopo
SCADENZA_GIORNI senza PR. Si rigenera dopo ogni merge: i vuoti colmati spariscono, quelli nuovi diventano compiti.

Fonti dei compiti (tipo -> file letto):
  pec              enti delle campagne senza PEC        esiti/*/accesso-civico/campagne/enti.csv (pec-da-trovare) + recapiti/mancanti.csv
  pec-conferma     PEC trovate solo [R]                 dati/accesso-civico/pec-enti.csv
  legge-regionale  leggi regionali da verificare (#88)  config/ambito_soggettivo.yaml (criterio_consorzi_bonifica, fonti lr-* [R])
  fonte-giuridica  sentenze e fonti [R]                 config/ambito_soggettivo.yaml (fonti con livello R)
  ambito           schede di ambito soggettivo [R]      config/ambito_soggettivo.yaml (enti/<cf> con un livello R)
  atto             contratti incerti con atto trovato   esiti/*/accesso-civico/incerti-fuori-elenco.csv.gz + dati/atti/*.jsonl
  conflitto-expand conflitti con indicepa-expand        esiti/*/accesso-civico/conflitti-indicepa-expand.csv (più recente)
  indicepa         discrepanze di IndicePA [R/cand.]    dati/ingressi/indicepa-arricchito/<AAAA-MM>/ipa_discrepancies.jsonl.gz
  sito             voci «da verificare» nelle pagine    sito/content/**/*.md (escluse pagine generate e punti nave)
  raccomandazione  richieste «da verificare»            report/metodo/richieste-e-raccomandazioni.yaml
  pipeline         strumenti da parametrizzare/curare   pipeline/stages.json
Uso: python3 coda/build_queue.py      (pochi secondi, nessun accesso in rete; PyYAML)
"""
import collections, csv, datetime as dt, glob, gzip, io, json, re, sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[1]
C = R / "coda"
SCADENZA_GIORNI = 14
OGGI = dt.date.today()
tasks = []


def ultimo(pattern):
    f = sorted(glob.glob(str(R / pattern)))
    return Path(f[-1]) if f else None


def rel(p):
    return str(Path(p).relative_to(R))


def riga_di(path, testo, da=1):
    """numero della prima riga (>= da) che contiene testo, oppure None."""
    for n, r in enumerate(Path(path).read_text("utf-8", errors="replace").splitlines(), 1):
        if n >= da and testo in r:
            return n
    return None


def T(id, tipo, titolo, descrizione, file, criterio, fonte, difficolta, priorita, uscita, **k):
    tasks.append({"id": id, "tipo": tipo, "titolo": titolo, "descrizione": descrizione, "file": file, "criterio": criterio,
                  "fonte_suggerita": fonte, "difficolta": difficolta, "priorita": priorita, "uscita": uscita, **k})


def eur(x):
    return f"{float(x or 0):,.0f} €".replace(",", ".")


def leggi_csv(p):
    op = gzip.open if str(p).endswith(".gz") else open
    with op(p, "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------ PEC mancanti e [R]
pec_note = {r["cf"]: r for r in leggi_csv(R / "dati/accesso-civico/pec-enti.csv")} if (R / "dati/accesso-civico/pec-enti.csv").exists() else {}
enti_camp = ultimo("esiti/*/accesso-civico/campagne/enti.csv")
mancanti = ultimo("esiti/*/accesso-civico/recapiti/mancanti.csv")
info = {r["cf"]: (n, r) for n, r in enumerate(leggi_csv(mancanti), 2)} if mancanti else {}
if enti_camp:
    for n, r in enumerate(leggi_csv(enti_camp), 2):
        if not r["dominio_pec"].startswith("pec-da-trovare"):
            continue
        extra = info.get(r["cf"])
        T(f"pec-{r['cf']}", "pec", f"PEC di {r['ente'].strip()} (cf {r['cf']})",
          f"Ente delle campagne di accesso civico con la PEC «da trovare» ({r['richieste']} richieste, campagne {r['campagne']}, {eur(r['importo'])} di contratti). "
          "Trovare la PEC su una fonte primaria aperta e registrare la ricerca, anche se non trova nulla."
          + (f" Candidati già scartati: {extra[1]['candidati_scartati']}." if extra and extra[1].get("candidati_scartati") else ""),
          [f"{rel(enti_camp)}:{n}"] + ([f"{rel(mancanti)}:{extra[0]}"] if extra else []),
          "PEC letta in una pagina del sito dell'ente (o del suo gruppo) o in IndicePA, con URL, data e sha256 della pagina salvata; "
          "senza pagina ufficiale la PEC resta [R]",
          "IndicePA (indicepa.gov.it), sito istituzionale (Contatti, Amministrazione/Società trasparente), visura; INI-PEC e Registro imprese hanno il CAPTCHA: "
          "si consultano a mano, mai risolto in automatico",
          "facile", 2, "config/accesso-civico/pec-ricerca-web.yaml (una voce, anche senza esito) e, sul server, tools/accesso_civico/pec_enti.py")
for n, r in enumerate(leggi_csv(R / "dati/accesso-civico/pec-enti.csv") if pec_note else [], 2):
    if r["attendibilita"] == "R":
        T(f"pec-conferma-{r['cf']}", "pec-conferma", f"Confermare la PEC [R] di {r['ente'].strip()}",
          f"La PEC {r['pec']} viene da {r['metodo']} ({r['url']}), non da una pagina ufficiale dell'ente: confermarla prima di un invio.",
          [f"dati/accesso-civico/pec-enti.csv:{n}"],
          "la stessa PEC (o quella giusta) in una pagina del sito dell'ente o in IndicePA, con URL, data, sha256",
          "sito istituzionale dell'ente, IndicePA", "facile", 3, "config/accesso-civico/pec-ricerca-web.yaml (sito_ufficiale: true)")

# ------------------------------------------------------------------ ambito soggettivo: leggi regionali, fonti, schede [R]
AMB = R / "config/ambito_soggettivo.yaml"
amb = yaml.safe_load(AMB.read_text("utf-8"))
dv = (amb.get("criterio_consorzi_bonifica") or {}).get("da_verificare")
if dv and "Basilicata" in dv:
    T("legge-regionale-basilicata-1-2017", "legge-regionale", "Basilicata, l.r. 1/2017 art. 11 c. 1: consorzi di bonifica «ente pubblico economico»? (#88)",
      dv, [f"{rel(AMB)}:{riga_di(AMB, 'da_verificare: \"Basilicata')}"],
      "testo vigente dell'art. 11 c. 1 letto sulla fonte ufficiale (BUR Basilicata o banca dati del Consiglio regionale), salvato con sha256; "
      "la scheda passa da [R] a [V] o si corregge",
      "BUR Basilicata (bur.regione.basilicata.it), consiglio.basilicata.it; se /consiglio-api è escluso da robots.txt: consultazione a mano "
      "o richiesta al Consiglio regionale, registrata come ostacolo in report/metodo/richieste-e-raccomandazioni.yaml (R93)",
      "media", 1, "config/ambito_soggettivo.yaml (fonte lr-basilicata-1-2017-art11 con prova in report/metodo/prove-ambito-soggettivo/consorzi-bonifica/)", ticket="#88")
for k, f in (amb.get("fonti") or {}).items():
    if not isinstance(f, dict) or f.get("livello") != "R":
        continue
    tipo = "legge-regionale" if k.startswith(("lr-", "ddl-")) else "fonte-giuridica"
    T(f"fonte-{k}", tipo, f"Verificare sulla fonte primaria: {f.get('titolo', k)[:110]}",
      (f.get("nota") or "fonte riferita da una fonte secondaria o da un dataset") + (f" (oggi: {f['url']})" if f.get("url") else ""),
      [f"{rel(AMB)}:{riga_di(AMB, f'  {k}:')}"],
      "testo integrale letto sulla fonte ufficiale (Gazzetta, BUR, giustizia-amministrativa.it, Corte di cassazione, Corte dei conti), "
      "salvato con sha256 in report/metodo/prove-ambito-soggettivo/; livello R -> V, oppure nota su cosa la fonte dice davvero",
      "normattiva.it, gazzettaufficiale.it, BUR regionali, giustizia-amministrativa.it, italgiure.giustizia.it, corteconti.it",
      "media" if tipo == "legge-regionale" else "difficile", 2, "config/ambito_soggettivo.yaml (fonte), prova in report/metodo/prove-ambito-soggettivo/")


def campi_r(x, p=""):
    out = []
    if isinstance(x, dict):
        if x.get("livello") == "R" and p:
            out.append(p)
        for k, v in x.items():
            out += campi_r(v, f"{p}/{k}" if p else str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            out += campi_r(v, f"{p}[{i}]")
    return out


for cf, e in (amb.get("enti") or {}).items():
    if not isinstance(e, dict):
        continue
    r_ = (["(scheda)"] if e.get("livello") == "R" else []) + campi_r({k: v for k, v in e.items() if k != "livello"})
    if not r_:
        continue
    n = riga_di(AMB, f'"{cf}":') or riga_di(AMB, f"{cf}:")
    T(f"ambito-{cf}", "ambito", f"Confermare la scheda di ambito soggettivo di {e.get('denominazione', cf)} ({', '.join(r_)[:60]})",
      f"Esito attuale: {e.get('esito', '?')}. Campi [R] (riferiti, da verificare): {', '.join(r_)}. {str(e.get('motivazione', ''))[:300]}",
      [f"{rel(AMB)}:{n}"],
      "ogni condizione [R] confermata su fonte primaria (bilancio, statuto, Registro imprese, legge o DPCM, ESMA FIRDS, GLEIF) con URL, data e sha256 "
      "della prova; il livello passa a V oppure l'esito cambia con la motivazione",
      "bilancio e statuto dell'ente, censimento MEF, ESMA FIRDS, GLEIF, Gazzetta ufficiale", "difficile", 2,
      "config/ambito_soggettivo.yaml (scheda), prove in report/metodo/prove-ambito-soggettivo/; poi tools/verifiche/ambito_soggettivo.py")

# ------------------------------------------------------------------ contratti incerti con atto già trovato
atti = collections.defaultdict(list)
for f in sorted(glob.glob(str(R / "dati/atti/*.jsonl"))):
    for n, l in enumerate(open(f, encoding="utf-8"), 1):
        try:
            a = json.loads(l)
        except ValueError:
            continue
        if a.get("cig") and a.get("url"):
            if a["url"] not in {x[0] for x in atti[a["cig"]]}:
                atti[a["cig"]].append((a["url"], f"{rel(f)}:{n}", a.get("tipo_atto", "")))
inc = ultimo("esiti/*/accesso-civico/incerti-fuori-elenco.csv.gz")
if inc:
    for n, r in enumerate(leggi_csv(inc), 2):
        if r["motivo"] != "atto-trovato-da-leggere":
            continue
        a = atti.get(r["cig"], [])
        T(f"atto-{r['cig']}", "atto", f"Classificare il CIG {r['cig']} dall'atto già trovato ({r['ente'].strip()[:50]}, {eur(r['importo'])})",
          f"Contratto incerto ({r['note']}): «{r['oggetto'][:220]}». L'atto che cita il CIG è stato trovato ({r['livelli_tentati']}) ma non ancora letto. "
          "Leggerlo e decidere i due assi: è cloud? quale giurisdizione del prodotto?",
          [f"{rel(inc)} (riga {n})"] + [x[1] for x in a[:3]],
          "classificazione spesaict.classificazione/1 con tutti i passaggi (URL dell'atto, sha256 del documento, frase che decide, versione del metodo); "
          "ogni asse escluso certo / incluso certo / incerto (AGENTS.md § 8)",
          "; ".join(x[0] for x in a[:3]) or "documento citato nelle note: ricerca del CIG sul sito dell'ente (Amministrazione trasparente)",
          "media", 1 if float(r["importo"] or 0) >= 500000 else 2,
          "dati/classificazioni/<file>.jsonl (spesaict.classificazione/1) e dati/atti/ (spesaict.atto/1, con sha256)", cig=r["cig"])

# ------------------------------------------------------------------ conflitti con indicepa-expand
conf = ultimo("esiti/*/accesso-civico/conflitti-indicepa-expand.csv")
if conf:
    for n, r in enumerate(leggi_csv(conf), 2):
        T(f"conflitto-expand-{r['cf']}", "conflitto-expand", f"Conflitto con indicepa-expand: {r['denominazione'].strip()} (qui {r['esito_ambito']}, là {r['expand']})",
          f"L'ambito soggettivo dice «{r['esito_ambito']}» [{r['livello']}], indicepa-expand dice «{r['expand']}» ({r['expand_motivo']}). "
          "Prevale l'ambito soggettivo; serve capire chi ha ragione con una prova, poi segnalarlo a transparency-monitor (#4) come conflitto, senza modificare i loro file.",
          [f"{rel(conf)}:{n}", f"{rel(AMB)}:{riga_di(AMB, chr(34) + r['cf'] + chr(34)) or '?'}"],
          "prova primaria della qualifica (controllo pubblico, quotazione, natura giuridica) con URL e sha256; nota nella scheda e testo pronto per transparency-monitor#4",
          "censimento MEF, bilancio, statuto, ESMA FIRDS, GLEIF, IndicePA", "media", 2,
          "config/ambito_soggettivo.yaml (scheda), commento proposto per mxmap-it/transparency-monitor#4 nella PR (nessun contatto diretto)")

# ------------------------------------------------------------------ discrepanze di IndicePA (IndicePA arricchito)
nostri = set()
for p in (ultimo("esiti/*/accesso-civico/campagne/enti.csv"), R / "dati/ambito-soggettivo/enti.csv"):
    if p and p.exists():
        nostri |= {r.get("cf") for r in leggi_csv(p)}
disc = ultimo("dati/ingressi/indicepa-arricchito/*/ipa_discrepancies.jsonl.gz")
TIPI_IPA = {"missing_entity": "ente assente da IndicePA", "site_domain_nonexistent": "sito dichiarato con dominio inesistente",
            "site_govit_expired": "sito .gov.it dichiarato e scaduto", "site_missing_found_elsewhere": "sito mancante in IndicePA, trovato altrove",
            "pec_missing_found_elsewhere": "PEC mancante in IndicePA, trovata altrove"}
if disc:
    with gzip.open(disc, "rt", encoding="utf-8") as f:
        for n, l in enumerate(f, 1):
            d = json.loads(l)
            if d["entity_id"] not in nostri or d["level"] == "V":
                continue
            T(f"indicepa-{d['discrepancy_id']}", "indicepa", f"IndicePA: {TIPI_IPA.get(d['type'], d['type'])} — {d['name'].strip()[:60]} [{d['level']}]",
              f"Campo «{d['ipa_field']}»: IndicePA «{d['ipa_value'] or ''}», osservato «{str(d['observed_value'] or '')[:120]}» "
              f"({d['project']}, {d['source_id']}, {d['date']}). {d['recommendation'][:200]}",
              [f"{rel(disc)} (riga {n})"],
              "il valore osservato confermato (o smentito) su fonte primaria con URL, data e sha256: livello R/candidato -> V; "
              "la discrepanza resta tale finché IndicePA non cambia",
              d.get("evidence") or "IndicePA, sito istituzionale, WHOIS/DNS per i domini", "facile", 3,
              "nota nella PR + proposta di correzione per mxmap-it/transparency-monitor#4 (il loro file non si modifica qui)")

# ------------------------------------------------------------------ voci «da verificare» nel sito
GENERATE = re.compile(r"generat[oa] da|non modificare a mano|GEN:|<!-- GEN", re.I)
for p in sorted((R / "sito/content").rglob("*.md")):
    r_ = rel(p)
    if "/convenzioni/" in r_ or "/punto-nave-" in r_ or r_.endswith(("raccomandazioni.md", "progetto/contribuire.md")):
        continue  # pagine generate dalle basi dati (si corregge la base) e punti nave (immutabili)
    testo = p.read_text("utf-8", errors="replace")
    righe = [n for n, l in enumerate(testo.splitlines(), 1) if re.search(r"da verificare", l, re.I)]
    if not righe:
        continue
    gen = bool(GENERATE.search(testo[:3000]))
    T("sito-" + r_[len("sito/content/"):-3].replace("/", "-").replace("_index", "indice"), "sito", f"Verificare le voci «da verificare» di {r_.replace('sito/content/', '')} ({len(righe)})",
      "Affermazioni pubblicate marcate «da verificare»: verificarle su fonte primaria e controvalidarle (seconda via indipendente), "
      "oppure lasciarle marcate con il motivo (AGENTS.md § 3)." + (" Pagina generata: si corregge la fonte (config/ o lo strumento), non il .md." if gen else ""),
      [f"{r_}:{n}" for n in righe[:20]],
      "ogni voce verificata ha fonte (URL aperto, data, sha256 se salvata) e la marca «da verificare» sparisce; versione e registro delle revisioni della pagina aggiornati",
      "fonte citata accanto alla voce", "media", 3, r_ + (" (tramite il suo generatore)" if gen else ""))

# ------------------------------------------------------------------ raccomandazioni da verificare
RAC = R / "report/metodo/richieste-e-raccomandazioni.yaml"
for v in yaml.safe_load(RAC.read_text("utf-8")) or []:
    st = str(v.get("stato", ""))
    if re.search(r"da.verificare", st, re.I):
        T(f"raccomandazione-{v['id']}", "raccomandazione", f"{v['id']}: verificare l'evidenza — {str(v.get('titolo', ''))[:90]}",
          f"Stato: {st[:200]}. Evidenza: {str(v.get('evidenza', ''))[:300]}",
          [f"{rel(RAC)}:{riga_di(RAC, 'id: ' + v['id']) or '?'}"],
          "evidenza riproducibile (comando o URL con sha256) e stato «verificato (data)», oppure la raccomandazione si ritira con il motivo",
          str(v.get("prova", ""))[:200] or "evidenza citata nella voce", "media", 2, rel(RAC))

# ------------------------------------------------------------------ pipeline: strumenti da parametrizzare o da curare
ST = R / "pipeline/stages.json"
S = json.loads(ST.read_text("utf-8"))["stages"]
for s in S:
    if s.get("da_parametrizzare") and s.get("strumento"):
        T(f"pipeline-param-{s['id']}", "pipeline", f"Parametrizzare {s['strumento']} ({'; '.join(s['da_parametrizzare'])[:80]})",
          "Lo strumento ha percorsi fissi: non gira da un clone pulito o legge un esito datato scritto nel codice. Sostituirli con argomenti, "
          "variabili d'ambiente con default relativo alla radice del repository, o «esito più recente» (glob ordinato).",
          [s["strumento"], f"pipeline/stages.json (id {s['id']})"],
          "python3 pipeline/censisci.py --aggiorna non segnala più percorsi fissi per lo strumento; stesso risultato di prima sugli stessi ingressi (sha256 delle uscite)",
          "il codice stesso", "facile", 3, f"{s['strumento']}, pipeline/stages.json")
for s in S:
    if s.get("da_allineare"):
        T(f"pipeline-allinea-{s['id']}", "pipeline", f"Allineare la fase {s['id']} con ciò che è pubblicato",
          s["da_allineare"], [s.get("strumento") or "", f"pipeline/stages.json (id {s['id']})"],
          "python3 pipeline/run.py --solo " + s["id"] + " rigenera le uscite senza perdere contenuto pubblicato; campo da_allineare tolto",
          "git log delle uscite della fase", "media", 2, f"{s.get('strumento')}, pipeline/stages.json")
per_fase = collections.Counter(s["fase"] for s in S if s.get("da_curare"))
for fase, n in sorted(per_fase.items()):
    T(f"pipeline-cura-{fase}", "pipeline", f"Curare le {n} voci di censimento della fase {fase} in stages.json",
      "Le voci «censimento» vengono dalla lettura statica del codice: comando, ingressi, uscite, rete e memoria sono da controllare. "
      "Curarne alcune (eseguendole con python3 pipeline/run.py --solo <id> dove si può) e passarle a «origine: curata» con tempi e memoria misurati.",
      [f"pipeline/stages.json (fase {fase})"],
      "voce con origine «curata», comando eseguibile da run.py, ingressi e uscite verificati, tempo e memoria misurati (o «non misurato» motivato)",
      "il codice e i log in lavoro/pipeline/", "media", 3, "pipeline/stages.json, pipeline/PIPELINE.md")

# ------------------------------------------------------------------ prenotazioni
pren = {}
for f in sorted((C / "prenotazioni").glob("*.md")):
    t = f.read_text("utf-8")
    campo = lambda k: (re.search(rf"^{k}:\s*(.+?)\s*(#.*)?$", t, re.M) or [None, ""])[1]
    stato = campo("stato") or "prenotato"
    try:
        inizio = dt.date.fromisoformat(campo("inizio"))
    except ValueError:
        inizio = None
    if stato == "prenotato" and (not inizio or (OGGI - inizio).days > SCADENZA_GIORNI):
        stato = "scaduta"
    pren[f.stem] = {"stato": stato, "chi": campo("chi"), "inizio": campo("inizio"), "pr": campo("pr")}
for t in tasks:
    p = pren.get(t["id"])
    t["stato"] = {"prenotato": "prenotato", "fatto": "fatto"}.get(p["stato"], "aperto") if p else "aperto"
    if p:
        t["prenotazione"] = p
orfane = sorted(set(pren) - {t["id"] for t in tasks})

ORD = ["atto", "pec", "legge-regionale", "ambito", "fonte-giuridica", "conflitto-expand", "raccomandazione", "pec-conferma", "indicepa", "sito", "pipeline"]
tasks.sort(key=lambda t: (t["stato"] != "aperto", t["priorita"], ORD.index(t["tipo"]), t["id"]))
(C / "tasks.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks), "utf-8")

DESCR = {"atto": "contratti incerti con l'atto già trovato: da leggere e classificare", "pec": "enti delle campagne senza PEC",
         "legge-regionale": "leggi regionali da verificare sul testo ufficiale", "ambito": "schede di ambito soggettivo con condizioni [R]",
         "fonte-giuridica": "sentenze e fonti [R] da leggere nel testo integrale", "conflitto-expand": "conflitti con indicepa-expand",
         "raccomandazione": "richieste e raccomandazioni «da verificare»", "pec-conferma": "PEC trovate solo su pagine di terzi [R]",
         "indicepa": "discrepanze di IndicePA [R/candidato] sugli enti delle campagne", "sito": "pagine del sito con voci «da verificare»",
         "pipeline": "strumenti da parametrizzare e voci di censimento da curare"}
cnt = collections.Counter((t["tipo"], t["stato"]) for t in tasks)
md = ["# Coda dei compiti", "",
      f"Generata da `coda/build_queue.py` il {OGGI.isoformat()} dai dati del repository: **non modificarla a mano**. "
      "Come prendere un compito: [LEGGIMI.md](LEGGIMI.md). Prompt per il tuo agente: [AGENT-QUICKSTART.md](../AGENT-QUICKSTART.md).", "",
      f"Compiti: **{len(tasks)}**, aperti **{sum(t['stato'] == 'aperto' for t in tasks)}**. Prenotazione valida {SCADENZA_GIORNI} giorni senza PR.", "",
      "| Tipo | Cosa | aperti | prenotati | fatti |", "|---|---|---|---|---|"]
for k in ORD:
    md.append(f"| `{k}` | {DESCR[k]} | {cnt[(k, 'aperto')]} | {cnt[(k, 'prenotato')]} | {cnt[(k, 'fatto')]} |")
if orfane:
    md += ["", "Prenotazioni senza compito (il vuoto è stato colmato o l'id è sbagliato): " + ", ".join(f"`{o}`" for o in orfane)]
for k in ORD:
    sel = [t for t in tasks if t["tipo"] == k and t["stato"] == "aperto"]
    if not sel:
        continue
    md += ["", f"## {k}: {DESCR[k]} ({len(sel)} aperti)", "", "| ID | P | Difficoltà | Compito | File |", "|---|---|---|---|---|"]
    for t in sel[:400]:
        md.append(f"| `{t['id']}` | {t['priorita']} | {t['difficolta']} | {t['titolo'].replace('|', '/')} | {t['file'][0].replace('|', '/')} |")
    if len(sel) > 400:
        md.append(f"| … | | | altri {len(sel) - 400}: vedi tasks.jsonl | |")
(C / "CODA.md").write_text("\n".join(md) + "\n", "utf-8")
print(f"{len(tasks)} compiti:", dict(collections.Counter(t["tipo"] for t in tasks)),
      f"aperti {sum(t['stato'] == 'aperto' for t in tasks)}", f"prenotazioni orfane {len(orfane)}" if orfane else "")
