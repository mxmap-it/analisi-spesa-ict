#!/usr/bin/env python3
"""PEC degli enti delle campagne di accesso civico che ne sono privi (#86; 0.1, 2/12/2026). Nessun contatto con gli enti.

Decisione di Fabio del 2/12/2026 (DECISIONI.md): pipeline di ricerca riproducibile e ripetibile per gli enti delle campagne
ICT senza PEC nota (fuori da IndicePA o senza PEC in IndicePA), con fonti in ordine e prova di ogni indirizzo.

Bersagli: gli enti con `pec_da_trovare` in esiti/<DATA_CAMPAGNE>/accesso-civico/campagne/enti-fuori-indicepa-o-societa.csv,
gli scarti «senza PEC in IndicePA» di scarti.csv (tools/verifiche/campagne_accesso_civico_ict.py) e gli enti già nella
tabella (si ripassano: lo strumento è ripetibile ogni anno).

Livelli, in ordine; si scende solo per chi non ha ancora una PEC [V]:
  L1 indicepa      IndicePA del mirror (riuso di rpct_destinatari.fase1): CF dell'amministrazione; CF di un'unità di
                   fatturazione elettronica o NSO -> PEC dell'unità organizzativa o dell'amministrazione; denominazione
                   identica (solo [R]). Fonte: file IndicePA con sha256.
  L2 registro      INI-PEC e registro delle imprese: le ricerche pubbliche hanno un CAPTCHA (AGENTS.md § 3: non si
                   risolvono). Si archivia la pagina di ricerca come evidenza, una volta per giro; nessuna ricerca per ente.
  L3 sito          sito istituzionale (indicepa-expand `website`, run 2026-12r2, oppure config/accesso-civico/pec-ricerca-web.yaml
                   `sito`): home e fino a MAX_PAGINE pagine dello stesso dominio scelte per etichetta (contatti, PEC,
                   chi siamo, note legali, Amministrazione/Società trasparente, accesso civico, privacy). robots.txt si
                   rispetta, salvo le sezioni Amministrazione trasparente (eccezione art. 9 c. 1 d.lgs. 33/2013,
                   at_cig/piattaforme_cig); niente login né CAPTCHA; >= 5 s fra richieste allo stesso host.
  L4 ricerca-web   pagine trovate con una ricerca web registrata a mano in config/accesso-civico/pec-ricerca-web.yaml
                   (query, data, URL): lo strumento non interroga motori di ricerca (i loro termini lo vietano o
                   richiedono chiavi), riscarica e archivia l'URL e ne estrae la PEC come in L3.
Ogni pagina è archiviata (tools/archivia.py --da-file: sha256 nell'archivio content-addressed).

Attendibilità:
  [V] verificata: PEC del registro IndicePA per il CF dell'ente o di una sua unità; oppure indirizzo letto in una pagina
      archiviata del sito ufficiale dell'ente (sito confermato: il CF o la partita IVA dell'ente compare in una pagina
      del sito, o indicepa-expand ha già abbinato il sito per CF), con l'etichetta «PEC» / «posta elettronica
      certificata» vicina o un dominio di gestore PEC.
  [R] riferita: tutto il resto (denominazione identica in IndicePA, sito non confermato, pagina di terzi, più PEC
      diverse senza etichetta). Va controllata a mano prima dell'invio.

Uscite:
  dati/accesso-civico/pec-enti.csv         tabella usata dalle campagne (una riga per ente con PEC; versionata)
  esiti/<DATA>/accesso-civico/pec/         esiti.csv (tutti i bersagli, con livello ed esito), riepilogo.json,
                                           evidenze-registro.json (L2)
  lavoro/accesso-civico-pec/visite.jsonl   progresso (una riga per ente e livello; ripartibile, idempotente)
Uso (server, come mxmap.it): nice -n 15 .venv/bin/python tools/accesso_civico/pec_enti.py [DATA] [--campagne DATA_CAMPAGNE]
  env: RIPASSA=1 rifà le visite L3/L4 già fatte; MAX_PAGINE (8); HOST_PARALLELI (10); LIMITE (primi N bersagli).
"""
import collections
import csv
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

import requests
import yaml

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools/acquisizione"))
sys.path.insert(0, str(R / "tools/accesso_civico"))
import at_cig as A  # noqa: E402  (piattaforme_cig: prendi, archivia, robots, blocco; visibilita_pa)
P = A.P
from rpct_destinatari import fase1, IPA_DIR  # noqa: E402

VERSIONE = "0.1"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
DATA = args[0] if args else dt.date.today().isoformat()
DATA_CAMP = sys.argv[sys.argv.index("--campagne") + 1] if "--campagne" in sys.argv else DATA
LAV = R / "lavoro/accesso-civico-pec"
OUT = R / f"esiti/{DATA}/accesso-civico/pec"
TAB = R / "dati/accesso-civico/pec-enti.csv"
WEB = R / "config/accesso-civico/pec-ricerca-web.yaml"
CAMP = R / f"esiti/{DATA_CAMP}/accesso-civico/campagne"
EXPAND = R / "dati/ingressi/indicepa-expand/2026-12r2"  # run dichiarato in config/accesso-civico/campagne-ict.yaml
MAX_PAGINE = int(os.environ.get("MAX_PAGINE", "8"))
LIMITE = int(os.environ.get("LIMITE", "0"))
RIPASSA = os.environ.get("RIPASSA") == "1"
REGISTRO_URL = ["https://www.inipec.gov.it/cerca-pec", "https://www.registroimprese.it/ricerca-libera-imprese"]

RX_MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
RX_ETICHETTA = re.compile(r"\bp\.?\s?e\.?\s?c\.?\b|posta\s+elettronica\s+certificata|e-?mail\s+certificata|indirizzo\s+certificato|"
                          r"domicilio\s+digitale|\bcertified\s+e-?mail", re.I)
# domini di gestori PEC e convenzioni dei domini PEC delle PA (in IndicePA: pec.it, legalmail.it, postecert.it, ...)
RX_GESTORE = re.compile(r"(^|[.@])(pec|legalmail|postecert|postacert|pcert|cert|certmail|certificata|pecmail|arubapec|"
                        r"gigapec|sicurezzapostale|registerpec|actaliscertymail|cgn\.legalmail|ingpec|pec\.aruba|"
                        r"postemailcertificata|cert\.legalmail|halleycert|asmepec|geopec|mypec|pecveneto|kpec|"
                        r"emailcertificata|ruparpiemonte|cert\.ip-veneto)\b", re.I)
RX_LINK = re.compile(r"contatt|contact|\bpec\b|posta\s+certificata|chi\s+siamo|about|dove\s+siamo|recapit|note\s+legali|"
                     r"legal|privacy|amministrazione\s+trasparente|societ[aà]\s+trasparente|trasparenza|accesso\s+civico|"
                     r"organizzazione|sede|azienda|struttura|footer|impressum|informazioni\s+societarie|dati\s+societari", re.I)
RX_LINK_FORTE = re.compile(r"contatt|contact|\bpec\b|posta\s+certificata|recapit|accesso\s+civico|altri\s+contenuti|organizzazione", re.I)
RX_FUNZIONE = re.compile(r"dpo|rpd|privacy|fattur|gare|appalt|acquist|odv|anticorruz|whistle|trasparenza|rpct|concors|personale|"
                         r"risorse.?umane|contabil|ufficio.?legale|farmacia|cimiter|tributi|sinistri|reclami", re.I)
RX_GENERALE = re.compile(r"protocollo|segreteria|direzione|amministrazione|^info|posta|pec|generale|societ", re.I)
NO_MAIL = re.compile(r"\.(png|jpe?g|gif|svg|webp)$|example\.|sentry|wixpress|@\d|noreply|no-reply", re.I)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cf11(v):
    v = re.sub(r"[^0-9A-Z]", "", (v or "").upper())
    return v.zfill(11) if v.isdigit() else v


# ---------------------------------------------------------------- bersagli
def bersagli():
    out = {}
    f = CAMP / "enti-fuori-indicepa-o-societa.csv"
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["pec_da_trovare"] == "True" or r.get("pec_fonte"):   # senza PEC, o con la PEC già trovata da questo strumento
            out[r["cf"]] = {"cf": r["cf"], "ente": r["ente"].strip(), "base": r["base"], "campagne": r["campagne"],
                            "richieste": int(r["richieste"]), "importo": float(r["importo"]),
                            "origine": "IndicePA senza PEC" if r["base"].startswith(("IndicePA", "ambito soggettivo 0.1: pa"))
                            else "fuori IndicePA"}
    agg = collections.defaultdict(lambda: {"richieste": 0, "importo": 0.0, "campagne": set()})
    for r in csv.DictReader(open(CAMP / "scarti.csv", encoding="utf-8")):
        if r["motivo"].startswith("senza PEC in IndicePA"):
            a = agg[r["cf"]]
            a.update(ente=r["ente"])
            a["richieste"] += 1
            a["importo"] += float(r["importo"] or 0)
            a["campagne"].add(r["campagna"].split("-")[2].upper())
    for cf, a in agg.items():
        out.setdefault(cf, {"cf": cf, "ente": a["ente"], "base": "IndicePA senza PEC", "campagne": "".join(sorted(a["campagne"])),
                            "richieste": a["richieste"], "importo": a["importo"], "origine": "IndicePA senza PEC"})
    if TAB.exists():   # ripetibile: chi è già in tabella si ripassa anche se le campagne non lo segnano più
        for r in csv.DictReader(open(TAB, encoding="utf-8")):
            out.setdefault(r["cf"], {"cf": r["cf"], "ente": r["ente"], "base": "", "campagne": "", "richieste": 0, "importo": 0.0,
                                     "origine": "già in tabella"})
    exp = {}
    for nome in ("extension.csv.gz", "not-included.csv.gz"):
        for r in csv.DictReader(gzip.open(EXPAND / nome, "rt", encoding="utf-8")):
            exp[cf11(r["cf"])] = r
    for b in out.values():
        x = exp.get(cf11(b["cf"]), {})
        b["sito"] = x.get("website", "")
        b["sito_check"] = x.get("website_check", "")
        b["at_url"] = x.get("at_section_url", "")
    return sorted(out.values(), key=lambda b: -b["importo"])


def web_curato():
    if not WEB.exists():
        return {}
    y = yaml.safe_load(WEB.read_text(encoding="utf-8")) or {}
    return {str(v["cf"]): v for v in (y.get("enti") or [])}


# ---------------------------------------------------------------- L1
def livello1(bb):
    enti = [{"cf": b["cf"], "ente": b["ente"], "pec": ""} for b in bb]
    d1, _, _ = fase1(enti)
    f = next(IPA_DIR.glob("*/resource/*/download/amministrazioni.txt"))
    fonte_sha = sha(f)
    out = {}
    for cf, d in d1.items():
        if not d.get("pec"):
            continue
        # un'unità sola: è l'ente stesso; più unità con lo stesso CF: PEC di una di esse, destinatario da scegliere [R]
        piu = re.search(r"\((\d+) unità\)", d.get("fonte") or "")
        att = "V" if d["via"] == "ipa-cf" or (d["via"] == "ipa-cf-unita" and not (piu and int(piu.group(1)) > 1)) else "R"
        out[cf] = {"pec": d["pec"].lower(), "attendibilita": att, "livello": "L1-indicepa", "metodo": d["via"],
                   "url": "https://indicepa.gov.it/ipa-dati/dataset/enti", "sha256": fonte_sha, "data": DATA,
                   "nota": (d.get("fonte") or "")[:300] + (f"; UO {d.get('uo')}" if d.get("uo") else "")}
    return out


# ---------------------------------------------------------------- L2
def livello2():
    ev = []
    s = requests.Session()
    s.headers["User-Agent"] = P.UA
    for u in REGISTRO_URL:
        try:
            r, h, t = P.prendi(s, u, LAV)
            ev.append({"url": u, "finale": r.url, "http": r.status_code, "sha256": h, "data": DATA,
                       "captcha": bool(re.search(r"captcha", r.text, re.I)),
                       "esito": "non consultabile senza risolvere un CAPTCHA (AGENTS.md § 3)" if re.search(r"captcha", r.text, re.I)
                       else "da esaminare"})
        except Exception as x:
            ev.append({"url": u, "errore": f"{type(x).__name__}: {x}"[:200], "data": DATA})
    return ev


# ---------------------------------------------------------------- L3 / L4
def candidati(testo, url):
    """[(pec, etichetta_vicina, dominio_gestore)] dal testo di una pagina."""
    out = []
    for m in RX_MAIL.finditer(testo):
        x = re.sub(r"^(u003[ce]|x3[ce]|mailto:?)", "", m.group(0).strip(".").lower())
        if NO_MAIL.search(x):
            continue
        prima = testo[max(0, m.start() - 80): m.start()]
        prima = prima[prima.rfind("@") + 1:] if "@" in prima else prima
        dopo = testo[m.end(): m.end() + 25]
        et = bool(RX_ETICHETTA.search(prima) or re.match(r"\s*\(?\s*(pec|p\.e\.c\.)\b", dopo, re.I))
        dom = x.split("@")[1]
        out.append((x, et, bool(RX_GESTORE.search(dom) or re.search(r"pec|certificat", dom.split(".")[0] if dom.count(".") == 1 else dom))))
    return out


def visita(b, url_iniziale, livello, s):
    """Scarica e archivia le pagine, estrae le PEC candidate. -> record della visita."""
    rec = {"cf": b["cf"], "ente": b["ente"], "livello": livello, "url_iniziale": url_iniziale,
           "data": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pagine": [], "candidati": []}
    u = P.normalizza(url_iniziale)
    if not u:
        rec["esito"] = "sito-ignoto"
        return rec
    if not P.robots_ok(u) and not P.at_esente(u):
        rec["esito"] = "robots-escluso"
        rec["robots"] = P.robots_evidenza(u, LAV)
        return rec
    r, h, t = A.prendi_seg(s, u, LAV)
    if not t and r.content[:5] == b"%PDF-":   # L4: atti in PDF di terzi (es. avvisi di procedimento con la PEC dell'ente)
        t = re.sub(r"\s+", " ", P.testo_pdf(r.content))
    rec["pagine"].append({"url": r.url, "sha256": h, "http": r.status_code})
    if (bl := P.blocco(r, t)):
        rec.update(esito="blocco", blocco=bl)
        return rec
    host = ".".join(urlsplit(r.url).netloc.lower().split(".")[-2:])
    pagine = [(r, h, t)]
    coda, visti = list(dict.fromkeys(A.link_con(r, RX_LINK))), {r.url, u}
    while coda and len(pagine) < MAX_PAGINE:
        v = coda.pop(0)
        if v in visti or ".".join(urlsplit(v).netloc.lower().split(".")[-2:]) != host or A.non_documento(v):
            continue
        visti.add(v)
        if re.search(r"\.(pdf|docx?|xlsx?|zip|p7m)(\?|$)", v, re.I):
            continue
        if not P.robots_ok(v) and not P.at_esente(v) and not A.RX_AT.search(v):
            rec["pagine"].append({"url": v, "robots": "escluso"})
            continue
        try:
            rr, hh, tt = P.prendi(s, v, LAV)
        except Exception as x:
            rec["pagine"].append({"url": v, "errore": type(x).__name__})
            continue
        rec["pagine"].append({"url": rr.url, "sha256": hh, "http": rr.status_code})
        if rr.status_code >= 400 or P.blocco(rr, tt):
            continue
        pagine.append((rr, hh, tt))
        coda = [x for x in dict.fromkeys(A.link_con(rr, RX_LINK_FORTE)) if x not in visti and x not in coda] + coda
    cf = cf11(b["cf"])
    rec["cf_nel_sito"] = any(cf in re.sub(r"[^0-9]", "", tt) or b["cf"] in tt for _, _, tt in pagine) if cf.isdigit() else False
    for rr, hh, tt in pagine:
        for pec, et, ge in candidati(tt, rr.url):
            rec["candidati"].append({"pec": pec, "etichetta": et, "gestore": ge, "url": rr.url, "sha256": hh})
    rec["esito"] = "pec-candidata" if any(c["etichetta"] or c["gestore"] for c in rec["candidati"]) else "nessuna-pec"
    return rec


def scegli(rec, b, curato=None):
    """Dalla visita alla PEC scelta, con attendibilità. None se nessuna."""
    cc = [c for c in rec.get("candidati", []) if c["etichetta"] or c["gestore"]]
    if curato and curato.get("pec"):   # PEC indicata a mano: vale solo se compare davvero nella pagina archiviata
        cc = [c for c in rec.get("candidati", []) if c["pec"] == curato["pec"].lower()] or []
    if not cc:
        return None
    # una PEC vera ha di norma il dominio di un gestore o la convenzione «pec.» / «cert.»: se ce n'è almeno una, le email
    # ordinarie vicine all'etichetta (info@, segreteria@) non contano. Fra più PEC si preferisce quella generale
    # (protocollo, segreteria, direzione, amministrazione, nome della società) a quelle di funzione (DPO, gare, fatture).
    if any(c["gestore"] for c in cc):
        cc = [c for c in cc if c["gestore"]]
    punti = collections.Counter()
    for c in cc:
        punti[c["pec"]] += 3 * c["etichetta"] + 1
    for p in list(punti):
        if RX_FUNZIONE.search(p.split("@")[0]):
            punti[p] -= 100
        elif RX_GENERALE.search(p.split("@")[0]):
            punti[p] += 2
    migliore = punti.most_common()
    pec = migliore[0][0]
    c0 = next(c for c in cc if c["pec"] == pec and c["etichetta"]) if any(c["pec"] == pec and c["etichetta"] for c in cc) \
        else next(c for c in cc if c["pec"] == pec)
    altre = [p for p, _ in migliore[1:]]
    sito_conf = rec.get("cf_nel_sito") or (rec["livello"].startswith("L3") and b.get("sito_check") == "match_cf") \
        or bool(curato and curato.get("sito_ufficiale"))
    # [V]: sito confermato, dominio da PEC e etichetta vicina (o unica PEC del sito); le altre PEC di funzione non tolgono la [V]
    generali = [p for p in altre if not RX_FUNZIONE.search(p.split("@")[0])]
    v = sito_conf and c0["gestore"] and (c0["etichetta"] or not altre) and not (generali and punti[generali[0]] >= punti[pec])
    nota = []
    nota.append("sito confermato (" + ("CF/P.IVA nella pagina" if rec.get("cf_nel_sito") else
                                     "indicepa-expand match_cf" if b.get("sito_check") == "match_cf" else "fonte ufficiale") + ")"
                if sito_conf else "sito non confermato")
    if altre:
        nota.append("altre PEC sul sito: " + " ".join(altre[:4]))
    if curato:
        nota.append(f"ricerca web: «{curato.get('query', '')}» ({curato.get('data', '')})")
        if curato.get("nota"):
            nota.append(curato["nota"])
    return {"pec": pec, "attendibilita": "V" if v else "R", "livello": rec["livello"],
            "metodo": ("pagina-sito" if rec["livello"].startswith("L3") else "pagina-web") + (" (etichetta PEC)" if c0["etichetta"] else " (dominio PEC)"),
            "url": c0["url"], "sha256": c0["sha256"], "data": rec["data"][:10], "nota": "; ".join(nota)}


# ---------------------------------------------------------------- giro
def carica_visite():
    v = {}
    if (LAV / "visite.jsonl").exists():
        for l in open(LAV / "visite.jsonl", encoding="utf-8"):
            x = json.loads(l)
            v[(x["cf"], x["livello"], x["url_iniziale"])] = x
    return v


def main():
    LAV.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    bb = bersagli()
    if LIMITE:
        bb = bb[:LIMITE]
    curati = web_curato()
    print(time.strftime("%FT%T"), len(bb), "bersagli;", len(curati), "voci di ricerca web", flush=True)
    l1 = livello1(bb)
    ev2 = livello2() if not (OUT / "evidenze-registro.json").exists() or RIPASSA else json.loads((OUT / "evidenze-registro.json").read_text())
    (OUT / "evidenze-registro.json").write_text(json.dumps(ev2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    visite = carica_visite()
    lavori = []
    for b in bb:
        if l1.get(b["cf"], {}).get("attendibilita") == "V":
            continue
        c = curati.get(b["cf"]) or {}
        sito = c.get("sito") or b["sito"]
        if sito:
            lavori.append((b, sito, "L3-sito", None))
        for u in c.get("url") or []:
            lavori.append((b, u, "L4-ricerca-web", c))
    da_fare = [w for w in lavori if RIPASSA or (w[0]["cf"], w[2], w[1]) not in visite]
    print(time.strftime("%FT%T"), len(lavori), "visite previste,", len(da_fare), "da fare", flush=True)
    locks = {}

    def uno(w):
        b, u, liv, c = w
        h = urlsplit(P.normalizza(u)).netloc.lower()
        with locks.setdefault(h, threading.Lock()):
            s = requests.Session()
            s.headers["User-Agent"] = P.UA
            try:
                rec = visita(b, u, liv, s)
            except Exception as x:
                rec = {"cf": b["cf"], "ente": b["ente"], "livello": liv, "url_iniziale": u, "esito": "errore",
                       "errore": f"{type(x).__name__}: {x}"[:300], "data": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                       "pagine": [], "candidati": []}
        with P.LOCK:
            with open(LAV / "visite.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            visite[(rec["cf"], liv, u)] = rec

    with ThreadPoolExecutor(P.PARALLELO) as ex:
        list(ex.map(uno, da_fare))

    # scelta per ente: L1 [V] > L3 [V] > L4 [V] > L1 [R] > L3 [R] > L4 [R]
    righe, tab = [], []
    for b in bb:
        c = curati.get(b["cf"]) or {}
        scelte = [l1[b["cf"]]] if b["cf"] in l1 else []
        esiti_v = []
        for (cf, liv, u), rec in visite.items():
            if cf != b["cf"] or (liv, u) not in {(w[2], w[1]) for w in lavori if w[0]["cf"] == cf}:
                continue
            esiti_v.append(f"{liv}:{rec.get('esito')}")
            sc = scegli(rec, b, c if liv.startswith("L4") else None)
            if sc:
                scelte.append(sc)
        ordine = {"L1": 0, "L3": 1, "L4": 2}
        scelte.sort(key=lambda x: (x["attendibilita"] != "V", ordine[x["livello"][:2]]))
        s0 = scelte[0] if scelte else None
        if s0 and len({x["pec"] for x in scelte if x["attendibilita"] == "V"}) > 1:
            s0 = dict(s0, nota=(s0["nota"] + "; " if s0["nota"] else "") + "PEC [V] diverse fra le fonti: " +
                      " ".join(sorted({x["pec"] for x in scelte if x["attendibilita"] == "V"} - {s0["pec"]})))
        riga = {"cf": b["cf"], "ente": b["ente"], "origine": b["origine"], "campagne": b["campagne"], "richieste": b["richieste"],
                "importo": round(b["importo"]), "sito": c.get("sito") or b["sito"], "sito_check_expand": b["sito_check"],
                "esiti_visite": " ".join(sorted(esiti_v)), "ricerca_web": c.get("query", ""),
                **({k: s0[k] for k in ("pec", "attendibilita", "livello", "metodo", "url", "sha256", "data", "nota")} if s0 else
                   {"pec": "", "attendibilita": "", "livello": "", "metodo": "", "url": "", "sha256": "", "data": "",
                    "nota": c.get("nota", "")})}
        righe.append(riga)
        if s0:
            tab.append({k: riga[k] for k in ("cf", "ente", "pec", "attendibilita", "livello", "metodo", "url", "sha256", "data", "nota")})
    campi = list(righe[0]) if righe else ["cf"]
    with open(OUT / "esiti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, campi)
        w.writeheader()
        w.writerows(righe)
    if not LIMITE:
        TAB.parent.mkdir(parents=True, exist_ok=True)
        with open(TAB, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["cf", "ente", "pec", "attendibilita", "livello", "metodo", "url", "sha256", "data", "nota"])
            w.writeheader()
            w.writerows(sorted(tab, key=lambda r: r["cf"]))
    trov = [r for r in righe if r["pec"]]
    rie = {"formato": "spesaict.accesso-civico-pec/1", "versione": VERSIONE, "data": DATA, "campagne_da": str(CAMP.relative_to(R)),
           "bersagli": len(righe), "trovate": len(trov),
           "per_attendibilita": dict(collections.Counter(r["attendibilita"] for r in trov)),
           "per_livello": dict(collections.Counter(f"{r['livello']} [{r['attendibilita']}]" for r in trov).most_common()),
           "per_origine": {o: {"bersagli": sum(1 for r in righe if r["origine"] == o), "trovate": sum(1 for r in trov if r["origine"] == o)}
                           for o in sorted({r["origine"] for r in righe})},
           "mancanti": len(righe) - len(trov),
           "mancanti_richieste": sum(r["richieste"] for r in righe if not r["pec"]),
           "mancanti_importo": round(sum(r["importo"] for r in righe if not r["pec"])),
           "esiti_visite": dict(collections.Counter(e.split(":", 1)[1] for r in righe for e in r["esiti_visite"].split() if e)),
           "visite": len(lavori), "voci_ricerca_web": len(curati),
           "registro_imprese": ev2,
           "ingressi": {str(f.relative_to(R)): sha(f) for f in [CAMP / "enti-fuori-indicepa-o-societa.csv", CAMP / "scarti.csv",
                                                                 EXPAND / "extension.csv.gz", EXPAND / "not-included.csv.gz"] + ([WEB] if WEB.exists() else [])}}
    (OUT / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(time.strftime("%FT%T"), f"{len(trov)}/{len(righe)} PEC trovate", rie["per_livello"], "mancanti", rie["mancanti"], flush=True)


if __name__ == "__main__":
    main()
