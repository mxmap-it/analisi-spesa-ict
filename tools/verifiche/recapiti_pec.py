#!/usr/bin/env python3
"""Recapiti PEC degli enti delle campagne di accesso civico ICT che non hanno una PEC in IndicePA (#86; 0.1, 2/12/2026).

Nessun contatto con gli enti: nessuna email di prova, nessuna consultazione automatica di INI-PEC o del registro delle
imprese (CAPTCHA, AGENTS.md § 3).

Bersagli: gli enti di esiti/<DATA>/accesso-civico/pec/esiti.csv (tools/accesso_civico/pec_enti.py: fuori da IndicePA o
senza PEC in IndicePA), gli scarti «includere-ente-di-appartenenza» di esiti/<DATA>/accesso-civico/campagne/scarti.csv
e gli enti delle voci curate.

Strade, in ordine (si sceglie il primo recapito che supera i controlli):
  1 voci      config/accesso-civico/recapiti-pec-voci.yaml: scelte curate con fonte. `ipa` (cod_amm e cod_aoo o cod_ou):
              la PEC si rilegge da IndicePA (mirror, sha256 del file); `url` + `pec`: la pagina si scarica e si archivia
              (archivio content-addressed, >= 5 s per host, robots.txt) e la PEC deve comparire nel testo. Tipi: ente, aoo,
              uo (unità dell'ente stesso), ente_padre (ente di appartenenza), successore (ente soppresso o incorporato).
  2 pec_enti  dati/accesso-civico/pec-enti.csv (pec_enti.py: L1 IndicePA per CF dell'ente o di una sua unità di
              fatturazione; L3 sito dell'ente; L4 pagina trovata con ricerca web registrata in pec-ricerca-web.yaml).
  3 ipa-nome  IndicePA, AOO e UO con denominazione identica a quella dell'ente (normalizzata, senza forma giuridica),
              unica e con PEC: [R].
  4 ipa-altro IndicePA, indirizzi dell'ente (stesso CF) registrati con tipo «Altro» ma su un dominio servito da un gestore
              PEC: [R] (l'indirizzo è di fatto una PEC, ma IndicePA non la dichiara tale).
Se la PEC scelta da pec_enti.py non è servita da un gestore PEC noto e la stessa pagina ne riporta altre che lo sono, si
prende la prima di queste ([R]).
Controlli di ogni indirizzo: sintassi; record MX del dominio (dig); gestore PEC noto = il dominio MX (ultimi due livelli)
serve almeno SOGLIA_GESTORE domini PEC di IndicePA (campione dei domini PEC più frequenti, cache in lavoro/). Un indirizzo
senza MX si scarta e si passa alla strada successiva; senza gestore noto resta, con l'annotazione.

Livelli: [V] trovata su fonte ufficiale dell'ente (IndicePA per il suo CF o per una sua unità; sito dell'ente confermato);
[R] riferita o dedotta (ente padre, successore, denominazione, pagina di terzi): da controllare a mano prima dell'invio.

Uscite: config/accesso-civico/recapiti-pec.csv (una riga per ente con recapito; la usa
tools/verifiche/campagne_accesso_civico_ict.py quando manca la PEC IndicePA), esiti/<DATA>/accesso-civico/recapiti/
(riepilogo.json, mancanti.csv con il motivo, candidati.csv con tutti i candidati e i controlli).
Uso (server, come mxmap.it): nice -n 15 .venv/bin/python tools/verifiche/recapiti_pec.py [DATA] [--pec-enti]
  --pec-enti  riesegue prima la ricerca automatica (tools/accesso_civico/pec_enti.py DATA).
"""
import collections
import csv
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

VERSIONE = "0.1"
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools/acquisizione"))
sys.path.insert(0, str(R / "tools/accesso_civico"))
from rpct_destinatari import ipa_file, pec_di  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
DATA = args[0] if args else dt.date.today().isoformat()
PEC_ESITI = R / f"esiti/{DATA}/accesso-civico/pec/esiti.csv"
SCARTI = R / f"esiti/{DATA}/accesso-civico/campagne/scarti.csv"
TAB = R / "dati/accesso-civico/pec-enti.csv"
VOCI = R / "config/accesso-civico/recapiti-pec-voci.yaml"
OUT_CSV = R / "config/accesso-civico/recapiti-pec.csv"
OUT = R / f"esiti/{DATA}/accesso-civico/recapiti"
LAV = R / "lavoro/accesso-civico-pec"
MX_CACHE = LAV / "mx.json"
CAMPIONE_GESTORI = 400      # domini PEC di IndicePA più frequenti usati per riconoscere i gestori
SOGLIA_GESTORE = 3
RX_PEC = re.compile(r"^[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$")
CAMPI = ["cf", "denominazione", "pec", "tipo", "fonte_url", "sha256", "data", "livello", "note", "strada", "ente_destinatario",
         "mx", "gestore_noto"]
FORME = {"spa", "s", "p", "a", "srl", "r", "l", "scarl", "scpa", "societa", "per", "azioni", "responsabilita", "limitata",
         "consortile", "cooperativa", "in", "liquidazione", "unipersonale", "socio", "unico", "onlus", "di", "del", "della",
         "dei", "delle", "degli", "dell", "lo", "la", "il", "le", "gli", "e", "ed", "per", "l", "d", "sigla", "breve", "forma",
         "abbreviata", "abbreviato", "benefit", "u", "c"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cf11(v):
    v = re.sub(r"[^0-9A-Z]", "", (v or "").upper())
    return v.zfill(11) if v.isdigit() else v


def chiave_nome(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    t = [w for w in re.sub(r"[^a-z0-9]+", " ", s).split() if w not in FORME]
    return " ".join(sorted(set(t))) if len(t) >= 2 else ""


# ---------------------------------------------------------------- DNS
def _mx(dom):
    """Host MX del dominio; [] se il DNS risponde senza MX (NOERROR vuoto o NXDOMAIN); None se il DNS non risponde
    (errore transitorio: non si mette in cache)."""
    for _ in range(3):
        try:
            o = subprocess.run(["dig", "+time=5", "+tries=2", "+noall", "+answer", "+comments", "MX", dom],
                               capture_output=True, text=True, timeout=60).stdout
        except Exception:
            continue
        st = re.search(r"status: (\w+)", o)
        if not st or st.group(1) not in ("NOERROR", "NXDOMAIN"):
            continue
        return sorted({l.split()[-1].rstrip(".").lower() for l in o.splitlines()
                       if not l.startswith(";") and len(l.split()) >= 6 and l.split()[3] == "MX"})
    return None


def mx_di(domini, cache):
    nuovi = [d for d in set(domini) if d not in cache]
    with ThreadPoolExecutor(16) as ex:
        for d, h in zip(nuovi, ex.map(_mx, nuovi)):
            if h is not None:
                cache[d] = h
    return cache


def reg(host):
    return ".".join(host.split(".")[-2:])


# ---------------------------------------------------------------- IndicePA
def carica_ipa(ingressi):
    t = {}
    for nome in ("amministrazioni.txt", "aoo.txt", "ou.txt"):
        f, righe = ipa_file(nome)
        ingressi[str(f.relative_to(R))] = sha(f)
        t[nome] = (f, righe)
    return t


def url_ipa(nome):
    return {"amministrazioni.txt": "https://indicepa.gov.it/ipa-dati/dataset/enti",
            "aoo.txt": "https://indicepa.gov.it/ipa-dati/dataset/aree-organizzative-omogenee",
            "ou.txt": "https://indicepa.gov.it/ipa-dati/dataset/unita-organizzative"}[nome]


def gestori_noti(ipa, cache):
    """Domini MX (ultimi livelli) che servono almeno SOGLIA_GESTORE domini PEC fra i più frequenti di IndicePA."""
    c = collections.Counter()
    for nome in ("amministrazioni.txt", "aoo.txt"):
        for r in ipa[nome][1]:
            p = pec_di(r)
            if p and "@" in p:
                c[p.split("@")[1].lower()] += 1
    campione = [d for d, _ in c.most_common(CAMPIONE_GESTORI)]
    mx_di(campione, cache)
    n = collections.Counter()
    for d in campione:
        for g in {reg(h) for h in cache.get(d) or []}:
            n[g] += 1
    return {g for g, k in n.items() if k >= SOGLIA_GESTORE}, len(campione)


# ---------------------------------------------------------------- bersagli e candidati
def bersagli():
    out = {}
    for r in csv.DictReader(open(PEC_ESITI, encoding="utf-8")):
        out[r["cf"]] = {"cf": r["cf"], "ente": r["ente"].strip(), "origine": r["origine"], "richieste": int(r["richieste"] or 0),
                        "importo": float(r["importo"] or 0)}
    if SCARTI.exists():
        for r in csv.DictReader(open(SCARTI, encoding="utf-8")):
            if "includere-ente-di-appartenenza" in r["motivo"]:
                b = out.setdefault(r["cf"], {"cf": r["cf"], "ente": r["ente"].strip(), "origine": "scarto: ente di appartenenza",
                                             "richieste": 0, "importo": 0.0})
                if b["origine"].startswith("scarto"):
                    b["richieste"] += 1
                    b["importo"] += float(r["importo"] or 0)
    # dalla 0.6 delle campagne gli uffici «includere-ente-di-appartenenza» non sono più scarti: si leggono dall'analisi
    # dell'ambito soggettivo, così il loro recapito (AOO dell'ufficio che detiene gli atti) resta nella tabella (#86)
    amb = R / "dati/ambito-soggettivo/enti.csv"
    if amb.exists():
        for r in csv.DictReader(open(amb, encoding="utf-8")):
            if r.get("esito") == "includere-ente-di-appartenenza":
                out.setdefault(r["cf"], {"cf": r["cf"], "ente": r["denominazione"].strip(), "origine": "scarto: ente di appartenenza",
                                         "richieste": 0, "importo": 0.0})
    return out


def da_pec_enti():
    out = {}
    if TAB.exists():
        for r in csv.DictReader(open(TAB, encoding="utf-8")):
            m = r["metodo"]
            tipo = "uo" if m == "ipa-cf-unita" else "ente"
            out[r["cf"]] = {"pec": r["pec"].lower(), "tipo": tipo, "fonte_url": r["url"], "sha256": r["sha256"], "data": r["data"],
                            "livello": r["attendibilita"], "strada": f"pec_enti {r['livello']} {m}", "ente_destinatario": "",
                            "note": r["nota"]}
    return out


def da_voci(ipa, ingressi):
    if not VOCI.exists():
        return {}, []
    ingressi[str(VOCI.relative_to(R))] = sha(VOCI)
    y = yaml.safe_load(VOCI.read_text(encoding="utf-8")) or {}
    idx = {"amm": {r["cod_amm"]: r for r in ipa["amministrazioni.txt"][1]},
           "aoo": {(r["cod_amm"], r["cod_aoo"]): r for r in ipa["aoo.txt"][1]},
           "ou": {(r["cod_amm"], r["cod_ou"]): r for r in ipa["ou.txt"][1]}}
    out, errori = {}, []
    sessione = None
    for v in y.get("voci") or []:
        cf = cf11(str(v["cf"]))
        base = {"tipo": v["tipo"], "livello": v.get("livello", "R"), "data": str(v.get("data", DATA)),
                "ente_destinatario": v.get("ente_destinatario", ""), "note": v.get("motivazione", "")}
        if v.get("fonte_rapporto"):
            base["note"] += f" (fonte del rapporto: {v['fonte_rapporto']})"
        if (i := v.get("ipa")):
            if i.get("cod_aoo"):
                r, nome, k = idx["aoo"].get((i["cod_amm"], i["cod_aoo"])), "aoo.txt", f"AOO {i['cod_amm']}/{i['cod_aoo']}"
                den = (r or {}).get("des_aoo", "")
            elif i.get("cod_ou"):
                r, nome, k = idx["ou"].get((i["cod_amm"], i["cod_ou"])), "ou.txt", f"UO {i['cod_amm']}/{i['cod_ou']}"
                den = (r or {}).get("des_ou", "")
            else:
                r, nome, k = idx["amm"].get(i["cod_amm"]), "amministrazioni.txt", f"amministrazione {i['cod_amm']}"
                den = (r or {}).get("des_amm", "")
            p = pec_di(r or {})
            if not p:
                errori.append({"cf": cf, "errore": f"{k}: assente in IndicePA o senza PEC"})
                continue
            if v.get("pec") and v["pec"].lower() != p.lower():
                errori.append({"cf": cf, "errore": f"{k}: PEC IndicePA {p} diversa da quella attesa {v['pec']}"})
            out[cf] = dict(base, pec=p.lower(), fonte_url=url_ipa(nome), sha256=ingressi[str(ipa[nome][0].relative_to(R))],
                           strada=f"voce ipa ({k}: {den})", data=DATA)
        elif v.get("url") and v.get("pec"):
            import at_cig as A  # noqa: E402  (scarico e archiviazione come pec_enti.py)
            import requests
            P = A.P
            if sessione is None:
                sessione = requests.Session()
                sessione.headers["User-Agent"] = P.UA
            LAV.mkdir(parents=True, exist_ok=True)
            try:
                if not P.robots_ok(v["url"]) and not P.at_esente(v["url"]):
                    errori.append({"cf": cf, "errore": f"robots.txt esclude {v['url']}"})
                    continue
                rr, h, t = P.prendi(sessione, v["url"], LAV)
                if not t and rr.content[:5] == b"%PDF-":
                    t = P.testo_pdf(rr.content)
            except Exception as x:
                errori.append({"cf": cf, "errore": f"{v['url']}: {type(x).__name__}"})
                continue
            if v["pec"].lower() not in (t or rr.text).lower():
                errori.append({"cf": cf, "errore": f"{v['pec']} non compare in {v['url']} (sha256 {h})"})
                continue
            out[cf] = dict(base, pec=v["pec"].lower(), fonte_url=rr.url, sha256=h, strada="voce url", data=DATA)
        else:
            errori.append({"cf": cf, "errore": "voce senza ipa né url+pec"})
    return out, errori


def da_ipa_nome(ipa, bb):
    """Denominazione identica (normalizzata) a quella di una sola AOO/UO/amministrazione con PEC -> [R]."""
    indice = collections.defaultdict(list)
    for nome, campo in (("amministrazioni.txt", "des_amm"), ("aoo.txt", "des_aoo"), ("ou.txt", "des_ou")):
        for r in ipa[nome][1]:
            k = chiave_nome(r.get(campo))
            if k and pec_di(r):
                indice[k].append((nome, r, r[campo]))
    out = {}
    for cf, b in bb.items():
        c = indice.get(chiave_nome(b["ente"]), [])
        pecs = {pec_di(r).lower() for _, r, _ in c}
        if len(pecs) == 1:
            nome, r, den = c[0]
            tipo = {"amministrazioni.txt": "ente", "aoo.txt": "aoo", "ou.txt": "uo"}[nome]
            out[cf] = {"pec": pecs.pop(), "tipo": tipo, "fonte_url": url_ipa(nome), "sha256": "", "_file": nome, "data": DATA,
                       "livello": "R", "strada": f"ipa-nome ({nome[:-4]} {r['cod_amm']}: {den})", "ente_destinatario": den,
                       "note": f"denominazione identica in IndicePA {nome} (CF dell'ente non registrato): da confermare"}
    return out


def da_ipa_altro(ipa, bb):
    per_cf = {}
    for r in ipa["amministrazioni.txt"][1]:
        if r.get("cf"):
            per_cf.setdefault(cf11(r["cf"]), r)
    out = {}
    for cf in bb:
        r = per_cf.get(cf11(cf))
        if not r:
            continue
        mm = [r[f"mail{i}"].strip().lower() for i in range(1, 6)
              if r.get(f"mail{i}") not in (None, "", "null") and (r.get(f"tipo_mail{i}") or "").lower() == "altro"]
        if mm:
            out[cf] = [{"pec": m, "tipo": "ente", "fonte_url": url_ipa("amministrazioni.txt"), "sha256": "", "_file": "amministrazioni.txt",
                        "data": DATA, "livello": "R", "strada": f"ipa-altro ({r['cod_amm']})", "ente_destinatario": r["des_amm"],
                        "note": f"IndicePA {r['cod_amm']}: indirizzo registrato con tipo «Altro»; dominio servito da un gestore PEC"}
                       for m in mm]
    return out


def indicepa_senza_pec(ipa, cache, gestori):
    """Metrica per AgID (R95): amministrazioni di IndicePA senza indirizzo di tipo PEC, e quante hanno un indirizzo «Altro»
    su un dominio servito da un gestore PEC noto (PEC registrata con il tipo sbagliato)."""
    senza = [r for r in ipa["amministrazioni.txt"][1] if not pec_di(r)]
    alt = {r["cod_amm"]: [r[f"mail{i}"].strip().lower() for i in range(1, 6) if "@" in (r.get(f"mail{i}") or "")] for r in senza}
    mx_di([m.split("@")[1] for l in alt.values() for m in l], cache)
    pec_altro = [k for k, l in alt.items() if any(reg(h) in gestori for m in l for h in cache.get(m.split("@")[1]) or [])]
    return {"amministrazioni": len(ipa["amministrazioni.txt"][1]), "senza_pec": len(senza),
            "per_tipologia": dict(collections.Counter(r["tipologia_amm"] for r in senza).most_common()),
            "con_indirizzo_altro_su_gestore_pec": len(pec_altro), "esempi": sorted(pec_altro)[:15]}


# ---------------------------------------------------------------- principale
def main():
    if "--pec-enti" in sys.argv:
        subprocess.run([sys.executable, str(R / "tools/accesso_civico/pec_enti.py"), DATA], check=True)
    ingressi = {}
    for f in (PEC_ESITI, SCARTI, TAB):
        if f.exists():
            ingressi[str(f.relative_to(R))] = sha(f)
    ipa = carica_ipa(ingressi)
    bb = bersagli()
    voci, errori = da_voci(ipa, ingressi)
    for cf in voci:
        bb.setdefault(cf, {"cf": cf, "ente": "", "origine": "voce curata", "richieste": 0, "importo": 0.0})
    pe = da_pec_enti()
    nomi = da_ipa_nome(ipa, bb)
    altri = da_ipa_altro(ipa, bb)
    for d in list(nomi.values()) + [x for l in altri.values() for x in l]:
        d["sha256"] = ingressi[str(ipa[d.pop("_file")][0].relative_to(R))]

    cache = json.loads(MX_CACHE.read_text()) if MX_CACHE.exists() else {}
    gestori, n_campione = gestori_noti(ipa, cache)
    cand = collections.defaultdict(list)
    for cf in bb:
        if cf in voci:
            cand[cf].append(voci[cf])
        if cf in pe:
            cand[cf].append(pe[cf])
            m = re.search(r"altre PEC sul sito: ([^;]+)", pe[cf]["note"])
            for alt in (m.group(1).split() if m else []):   # usate solo se la scelta di pec_enti non è servita da un gestore PEC
                cand[cf].append(dict(pe[cf], pec=alt.lower(), livello="R", strada=pe[cf]["strada"] + " (altra PEC della pagina)"))
        if cf in nomi:
            cand[cf].append(nomi[cf])
        cand[cf] += altri.get(cf, [])
    mx_di([c["pec"].split("@")[-1] for l in cand.values() for c in l if "@" in c["pec"]], cache)
    metrica_ipa = indicepa_senza_pec(ipa, cache, gestori)
    LAV.mkdir(parents=True, exist_ok=True)
    MX_CACHE.write_text(json.dumps(cache, ensure_ascii=False, sort_keys=True, indent=0) + "\n", encoding="utf-8")

    righe, tutti, mancanti = [], [], []
    for cf, b in sorted(bb.items(), key=lambda kv: -kv[1]["importo"]):
        scelta = None
        for c in cand[cf]:
            dom = c["pec"].split("@")[-1]
            mx = cache.get(dom) or []
            noto = any(reg(h) in gestori for h in mx)
            ok_sint = bool(RX_PEC.match(c["pec"]))
            esito = "ok" if ok_sint and mx else ("sintassi" if not ok_sint else "senza MX" if dom in cache else "DNS non risponde")
            if c["strada"].startswith("ipa-altro") and not noto:
                esito = "non PEC (gestore non noto)"
            tutti.append({"cf": cf, "denominazione": b["ente"], **{k: c[k] for k in ("pec", "tipo", "livello", "strada")},
                          "mx": " ".join(mx), "gestore_noto": noto, "esito": esito})
            if esito == "ok" and (not scelta or (noto and not scelta["gestore_noto"] and scelta["strada"].startswith("pec_enti")
                                                 and c["strada"].endswith("(altra PEC della pagina)"))):
                scelta = dict(c, mx=" ".join(mx), gestore_noto=noto)
        if scelta:
            n = scelta["note"]
            if not scelta["gestore_noto"]:
                n += ("; " if n else "") + "MX non riconosciuto fra i gestori PEC di IndicePA: controllare"
            righe.append({"cf": cf, "denominazione": b["ente"] or scelta.get("ente_destinatario", ""), **{k: scelta[k] for k in
                          ("pec", "tipo", "fonte_url", "sha256", "data", "livello", "strada", "ente_destinatario", "mx", "gestore_noto")},
                          "note": n})
        else:
            prove = [f"{c['strada']}: {c['pec']} ({x['esito']})" for c, x in zip(cand[cf], [t for t in tutti if t["cf"] == cf])]
            mancanti.append({"cf": cf, "denominazione": b["ente"], "origine": b["origine"], "richieste": b["richieste"],
                             "importo": round(b["importo"]), "candidati_scartati": "; ".join(prove)})

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, CAMPI)
        w.writeheader()
        w.writerows(sorted(righe, key=lambda r: r["cf"]))
    OUT.mkdir(parents=True, exist_ok=True)
    for nome, dati in (("candidati.csv", tutti), ("mancanti.csv", mancanti)):
        with open(OUT / nome, "w", newline="", encoding="utf-8") as f:
            if dati:
                w = csv.DictWriter(f, list(dati[0]))
                w.writeheader()
                w.writerows(dati)
    sl = collections.Counter()
    for r in righe:
        s = r["strada"].split(" (")[0]
        s = " ".join(s.split()[:2]) if s.startswith("pec_enti") else s
        sl[f"{s}, {r['tipo']} [{r['livello']}]"] += 1
    rie = {"formato": "spesaict.accesso-civico-recapiti-pec/1", "versione": VERSIONE, "data": DATA,
           "bersagli": len(bb), "con_recapito": len(righe), "senza_recapito": len(mancanti),
           "per_livello": dict(collections.Counter(r["livello"] for r in righe)),
           "per_tipo": dict(collections.Counter(r["tipo"] for r in righe).most_common()),
           "per_strada_tipo_livello": dict(sl.most_common()),
           "per_origine": {o: {"bersagli": sum(1 for b in bb.values() if b["origine"] == o),
                               "con_recapito": sum(1 for r in righe if bb[r["cf"]]["origine"] == o)}
                           for o in sorted({b["origine"] for b in bb.values()})},
           "gestore_non_noto": [r["cf"] for r in righe if not r["gestore_noto"]],
           "senza_recapito_richieste": sum(m["richieste"] for m in mancanti),
           "senza_recapito_importo": sum(m["importo"] for m in mancanti),
           "gestori_pec": {"campione_domini_indicepa": n_campione, "soglia": SOGLIA_GESTORE, "domini_mx": sorted(gestori)},
           "indicepa_senza_pec": metrica_ipa, "errori_voci": errori, "ingressi": ingressi}
    (OUT / "riepilogo.json").write_text(json.dumps(rie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(righe)}/{len(bb)} con recapito ({rie['per_livello']}); senza {len(mancanti)}; errori voci {len(errori)}")
    for k, n in rie["per_strada_tipo_livello"].items():
        print(f"  {n:4d}  {k}")


if __name__ == "__main__":
    main()
