"""Indisponibilità persistente (#85): i due passi intermedi, ripetibili da un clone pulito con i dati pubblicati.

  persistenti  dai tentativi pubblicati del censimento art. 9 (sito/static/dati/trasparenza/ultimo/) calcola gli enti
               «irraggiungibili» (esito della sonda) che soddisfano i criteri del § 3 di
               sito/content/progetto/indisponibilita-persistente.md: due origini, >= 3 prove (origine+ora distinte),
               prima e ultima a >= 7 giorni, almeno una in orario d'ufficio (lun-ven 8-12 UTC), nessuna risposta utile
               (2xx/3xx senza pagina di blocco). Distingue l'oggetto provato: sezione AT comunicata o home IndicePA.
  diagnosi     dalle riprove (tools/verifiche/indisponibilita_riprova.py, esiti/<giorno>/indisponibilita/riprova-*.jsonl.gz)
               assegna la diagnosi candidata D1-D5 per ente.

Uscite: esiti/<giorno>/indisponibilita/{persistenti.json, persistenti.csv, diagnosi.csv, diagnosi.json}
Uso: python tools/verifiche/indisponibilita.py persistenti|diagnosi [giorno] [cartella_riprove]
"""
import collections, csv, datetime as D, glob, gzip, io, json, os, sys

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PUB = os.path.join(R, "sito/static/dati/trasparenza/ultimo")
CMD = sys.argv[1]
GIORNO = sys.argv[2] if len(sys.argv) > 2 else D.date.today().isoformat()
OUT = os.path.join(R, "esiti", GIORNO, "indisponibilita")
os.makedirs(OUT, exist_ok=True)
csv.field_size_limit(10**9)


def enti():
    with gzip.open(os.path.join(PUB, "enti.csv.gz"), "rt", newline="", encoding="utf-8") as f:
        return {r["cf"]: r for r in csv.DictReader(f)}


def utile(t):
    return t.get("status") is not None and 200 <= t["status"] < 400 and not t.get("vendor_blocco")


def persistenti():
    E = enti()
    P = collections.defaultdict(list)
    with gzip.open(os.path.join(PUB, "tentativi.jsonl.gz"), "rt", encoding="utf-8") as f:
        for l in f:
            t = json.loads(l)
            P[t["cf"]].append(t)
    conta, righe = collections.Counter(), []
    for cf, L in P.items():
        e = E.get(cf, {})
        if (e.get("esito_sonda") or e.get("esito")) != "irraggiungibile":
            continue
        if any(utile(t) for t in L):
            conta["almeno una risposta utile"] += 1
            continue
        ts = sorted(t["ts"] for t in L)
        giorni = (D.date.fromisoformat(ts[-1][:10]) - D.date.fromisoformat(ts[0][:10])).days
        origini = {t["origine"] for t in L}
        prove = len({(t["origine"], t["ts"][:13]) for t in L})
        ufficio = any(D.datetime.fromisoformat(x[:19]).weekday() < 5 and 8 <= int(x[11:13]) < 12 for x in ts)
        crit = {"due_origini": len(origini) == 2, "giorni_7": giorni >= 7, "prove_3": prove >= 3, "ufficio": ufficio}
        conta["+".join(k for k, v in crit.items() if not v) or "persistente"] += 1
        if all(crit.values()):
            righe.append({"cf": cf, "denominazione": e.get("denominazione", ""), "oggetto": "sezione AT" if e.get("at_url") else "home IndicePA (nessun URL AT)",
                          "at_url": e.get("at_url", ""), "sito_ipa": e.get("sito_ipa", ""), "prima": ts[0], "ultima": ts[-1], "prove": prove, "giorni": giorni})
    with open(os.path.join(OUT, "persistenti.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0])); w.writeheader(); w.writerows(righe)
    out = {"versione": "1.0", "strumento": "tools/verifiche/indisponibilita.py persistenti", "giro": open(os.path.join(PUB, "GIRO")).read().strip(),
           "persistenti": len(righe), "per_oggetto": collections.Counter(r["oggetto"] for r in righe),
           "esclusi_per_criterio_mancante": dict(conta.most_common())}
    json.dump(out | {"cf": [r["cf"] for r in righe]}, open(os.path.join(OUT, "persistenti.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


def ok(x):
    return bool(x) and x.get("status") is not None and x["status"] < 400


def diagnosi():
    cart = sys.argv[3] if len(sys.argv) > 3 else OUT
    per_origine = collections.defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(cart, "riprova-*.jsonl*"))):
        op = gzip.open if f.endswith(".gz") else open
        for l in op(f, "rt", encoding="utf-8"):
            o = json.loads(l)
            per_origine[o["cf"]][o["origine"]] = o
    E = enti()
    righe = []
    for cf, oo in per_origine.items():
        s, c = oo.get("server", {}), oo.get("casa", {})
        ipa = next((x["ipa"] for x in (s, c) if ok(x.get("ipa"))), s.get("ipa") or c.get("ipa"))
        nuova = next((x["at_nuova"] for x in (s, c) if ok(x.get("at_nuova"))), None)
        if ok(s.get("at")) or ok(c.get("at")):
            d = "AT risponde di nuovo (non persistente)"
        elif nuova:
            d = "D5 confermato"
        elif ok(ipa):
            d = "home risponde, sezione AT da individuare a mano"
        else:  # nessuna risposta utile: la causa si legge sul primo punto d'ingresso che esiste (sezione AT, poi home)
            dns_ok = [v for v in (s.get("at_dns"), s.get("ipa_dns")) if v is not None]
            stati = [x.get("status") for x in (s.get("at"), s.get("ipa"), c.get("at"), c.get("ipa")) if x and x.get("status")]
            d = ("D1 dominio inesistente" if dns_ok and not any(dns_ok) else "D3 errore HTTP" if stati else "D2 nessuna risposta")
            if "ipa" not in s:
                d += " (nessun sito in IndicePA)"
        bloccato = any((x.get("at") or {}).get("status") in (401, 403, 429) for x in (s, c))
        righe.append({"cf": cf, "denominazione": E.get(cf, {}).get("denominazione", ""), "diagnosi": d,
                      "oggetto": "sezione AT" if "at" in s else "home IndicePA (nessun URL AT)",
                      "at_url": (s.get("at") or {}).get("url", ""), "at_nuova": (nuova or {}).get("finale", ""),
                      "ipa": (ipa or {}).get("url", ""), "risposta_403_429": bloccato})
    with open(os.path.join(OUT, "diagnosi.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0])); w.writeheader(); w.writerows(sorted(righe, key=lambda r: (r["diagnosi"], r["cf"])))
    tab = collections.Counter((r["diagnosi"], r["oggetto"]) for r in righe)
    out = {"versione": "1.0", "strumento": "tools/verifiche/indisponibilita.py diagnosi", "enti": len(righe),
           "per_diagnosi": dict(collections.Counter(r["diagnosi"] for r in righe).most_common()),
           "per_diagnosi_e_oggetto": {f"{a} | {b}": n for (a, b), n in sorted(tab.items())},
           "con_403_429": sum(r["risposta_403_429"] for r in righe)}
    json.dump(out, open(os.path.join(OUT, "diagnosi.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


{"persistenti": persistenti, "diagnosi": diagnosi}[CMD]()
