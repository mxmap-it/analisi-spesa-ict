"""Metadati comportamentali dei siti che rispondono male (#85): identificativi delle pagine di blocco, tempi e tipo di errore.

Dai tentativi pubblicati del censimento art. 9 (nessuna richiesta nuova ai siti) estrae per ogni tentativo:
- identificativi del WAF nella pagina (Signature ID, Message ID, Support/Reference ID, Ray ID, Incident ID, Event ID):
  dicono quale prodotto blocca e con quale regola;
- se la pagina riporta l'IP del client (blocco per IP; l'IP stesso è già oscurato nei dati pubblicati);
- tipo di errore di rete (rifiuto immediato, reset, timeout, DNS) e secondi: un rifiuto in meno di 1 s indica un filtro,
  un timeout un server spento o un filtro silenzioso.
Uscita: esiti/<giorno>/indisponibilita/comportamenti.{csv.gz,json}
Uso: python tools/verifiche/blocchi_identificativi.py [giorno]
"""
import collections, csv, datetime as D, gzip, io, json, os, re, sys

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PUB = os.path.join(R, "sito/static/dati/trasparenza/ultimo")
GIORNO = sys.argv[1] if len(sys.argv) > 1 else D.date.today().isoformat()
OUT = os.path.join(R, "esiti", GIORNO, "indisponibilita")
ID = {"signature_id": r"Signature ID:?\s*([\w-]+)", "message_id": r"Message ID:?\s*([\w-]+)",
      "support_id": r"(?:support|reference)\s*(?:ID|#)\s*(?:is)?:?\s*([\w.-]{6,})", "ray_id": r"Ray ID:?\s*(?:<[^>]+>)*\s*([0-9a-f]{16})",
      "incident_id": r"Incident ID:?\s*([\w-]+)", "event_id": r"Event ID:?\s*([\w-]+)"}
IP_CLIENT = re.compile(r"(?:client|your)\s*IP(?:\s*address)?\s*(?:is)?:?\s*(?:<[^>]+>)*\s*(\[IP residenziale\]|[\d.]{7,15}|[0-9a-f:]{6,})", re.I)


def errore(e):
    e = (e or "").lower()
    for k, rx in (("dns", r"name or service|nodename|getaddrinfo|resolve"), ("rifiuto", r"refused"), ("reset", r"reset|aborted|disconnected"),
                  ("timeout", r"timed? ?out"), ("tls", r"ssl|tls|certificate")):
        if re.search(rx, e):
            return k
    return "altro" if e else ""


righe, conta = [], collections.Counter()
with gzip.open(os.path.join(PUB, "tentativi.jsonl.gz"), "rt", encoding="utf-8") as f:
    for l in f:
        t = json.loads(l)
        corpo = t.get("primi_kb") or ""
        ids = {k: m.group(1) for k, rx in ID.items() if (m := re.search(rx, corpo, re.I))}
        ipc = IP_CLIENT.search(corpo)
        r = {"cf": t["cf"], "origine": t["origine"], "ts": t["ts"], "client": t.get("client", ""), "status": t.get("status"),
             "errore_tipo": errore(t.get("errore")), "secondi": t.get("secondi", ""),
             "vendor": ";".join(t.get("vendor_blocco") or []), "ip_client_in_pagina": bool(ipc)} | ids
        if ids or ipc or r["errore_tipo"]:
            righe.append(r)
            for k in ids:
                conta[k] += 1
            conta["ip_client_in_pagina"] += bool(ipc)
            conta["errore:" + r["errore_tipo"]] += bool(r["errore_tipo"])
os.makedirs(OUT, exist_ok=True)
campi = ["cf", "origine", "ts", "client", "status", "errore_tipo", "secondi", "vendor", "ip_client_in_pagina"] + list(ID)
buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=campi); w.writeheader(); w.writerows(righe)
with gzip.open(os.path.join(OUT, "comportamenti.csv.gz"), "wt", encoding="utf-8") as g:
    g.write(buf.getvalue())
enti = collections.defaultdict(set)
for r in righe:
    for k in ID:
        if r.get(k):
            enti[k].add(r["cf"])
out = {"versione": "1.0", "strumento": "tools/verifiche/blocchi_identificativi.py", "tentativi_con_segnali": len(righe),
       "conteggi": dict(conta.most_common()), "enti_per_identificativo": {k: len(v) for k, v in enti.items()}}
json.dump(out, open(os.path.join(OUT, "comportamenti.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
