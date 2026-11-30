"""Indisponibilità persistente (#85): riprova di AT e home IndicePA degli enti persistenti, da un'origine
(server o casa via tunnel: TRASPARENZA_PROXY), e ricerca della sezione AT sul sito che risponde (conferma D5).
Una richiesta per host ogni >= 5 s; via tunnel al massimo 3 in parallelo. Nessun CAPTCHA, nessun aggiramento.
Ingressi: lavoro/trasparenza/stato.sqlite (URL AT e IndicePA), elenco dei CF (persistenti.json)
Uscita: lavoro/indisponibilita/riprova-<origine>-<AAAAMMGGHH>.jsonl
Uso: python tools/verifiche/indisponibilita_riprova.py server|casa esiti/<giorno>/indisponibilita/persistenti.json"""
import json, os, re, socket, sqlite3, sys, time, datetime, concurrent.futures as F
from urllib.parse import urlsplit, urljoin
import requests
sys.path.insert(0, "tools/trasparenza"); from comune import UA_BOT
ORIG = sys.argv[1]
PROXY = os.environ.get("TRASPARENZA_PROXY", "") if ORIG == "casa" else ""
PX = {"http": PROXY, "https": PROXY} if PROXY else None
c = sqlite3.connect("lavoro/trasparenza/stato.sqlite"); c.row_factory = sqlite3.Row
per = json.load(open(sys.argv[2]))  # esiti/<giorno>/indisponibilita/persistenti.json (o un elenco di CF)
per = set(per["cf"] if isinstance(per, dict) else per)
host = lambda u: (urlsplit(u if "://" in u else "http://" + u).hostname or "").lower() if u else ""
AT_RE = re.compile(r'href="([^"]+)"[^>]*>[^<]{0,40}amministrazione\s+trasparente', re.I)
def get(u):
    try:
        r = requests.get(u, headers={"User-Agent": UA_BOT}, timeout=(10, 25), allow_redirects=True, proxies=PX)
        t = r.text[:400000] if "html" in r.headers.get("content-type", "") else ""
        m = AT_RE.search(t) or re.search(r'href="([^"]*trasparen[^"]*)"', t, re.I)
        return {"url": u, "status": r.status_code, "finale": r.url, "byte": len(r.content),
                "link_at": urljoin(r.url, m.group(1)) if m else None}
    except Exception as e:
        return {"url": u, "status": None, "errore": f"{type(e).__name__}: {e}"[:160]}
def dns(h):
    try: socket.getaddrinfo(h, 443); return True
    except Exception: return False
def lavora(e):
    o = {"cf": e["cf"], "origine": ORIG, "ora": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"}
    if e["at_url"]:
        o["at"] = get(e["at_url"] if "://" in e["at_url"] else "http://" + e["at_url"]); time.sleep(5)
        o["at_dns"] = dns(host(e["at_url"]))
    if e["sito_ipa"]:
        u = e["sito_ipa"] if "://" in e["sito_ipa"] else "https://" + e["sito_ipa"]
        o["ipa"] = get(u); o["ipa_dns"] = dns(host(u))
        if o["ipa"].get("link_at") and host(o["ipa"]["link_at"]) != host(e["at_url"] or ""):
            time.sleep(5); o["at_nuova"] = get(o["ipa"]["link_at"])
    time.sleep(5)
    return o
enti = [dict(r) for r in c.execute("select cf,sito_ipa,at_url from enti") if r["cf"] in per]
os.makedirs("lavoro/indisponibilita", exist_ok=True)
out = f"lavoro/indisponibilita/riprova-{ORIG}-{datetime.datetime.utcnow():%Y%m%d%H}.jsonl"
with F.ThreadPoolExecutor(3 if PROXY else 8) as ex, open(out, "w") as f:
    for r in ex.map(lavora, enti):
        f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()
print(out, len(enti))
