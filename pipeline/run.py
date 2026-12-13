#!/usr/bin/env python3
"""Esegue la pipeline di analisi-spesa-ict, per fase o per intero, nell'ordine delle dipendenze (#93). Versione 0.1 (13/12/2026).

    python3 pipeline/run.py --elenco                 # fasi, livello, rete, memoria, tempo, ingressi presenti
    python3 pipeline/run.py                          # modalità predefinita: livello «leggero», senza rete (solo file in git)
    python3 pipeline/run.py --livello a-valle        # + fasi a valle dell'imbuto (servono l'istantanea o il server)
    python3 pipeline/run.py --livello server         # tutto ciò che non usa la rete (mirror completo, job pesanti)
    python3 pipeline/run.py --rete                   # aggiunge le fasi con rete del livello scelto (≥ 5 s per host)
    python3 pipeline/run.py --solo coda sito-hugo    # solo queste fasi (anche voci di censimento, per id)
    python3 pipeline/run.py --fase 7-pagine          # tutte le fasi curate di una fase
    python3 pipeline/run.py --da campagne-ict        # dalla fase indicata in poi (nel livello scelto)
    python3 pipeline/run.py --controlla              # prova a secco: ingressi presenti e sha256, cosa girerebbe, nulla eseguito

Prima di ogni fase controlla gli ingressi dichiarati in stages.json («legge»): se un file manca la fase si salta e il
log dice come ottenerlo (copia in git, istantanea, server, fase che lo produce). Gli ingressi registrati con sha256
(config/ingressi-lavoro.yaml e pipeline/istantanea-manifest.json) si controllano: se lo sha256 è diverso la fase
gira lo stesso ma il log lo segnala («ingresso diverso dal registro»), perché i numeri possono cambiare.
Ogni esecuzione scrive lavoro/pipeline/AAAAMMGG-HHMMSS.log (uscita completa) e una riga per fase in
lavoro/pipeline/esecuzioni.jsonl (fase, inizio, secondi, esito, commit, ingressi mancanti o diversi).
Le fasi «pesanti» prendono il lucchetto lavoro/pesante.lock (un solo job pesante alla volta, AGENTS.md § 4).
Solo libreria standard: gira anche senza .venv.
"""
import argparse, datetime as dt, fcntl, fnmatch, glob, hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

R = Path(__file__).resolve().parents[1]
DOC = json.loads((R / "pipeline/stages.json").read_text("utf-8"))
STAGES = DOC["stages"]
BYID = {s["id"]: s for s in STAGES}
LIVELLI = ["leggero", "a-valle", "server"]
LOGDIR = R / "lavoro/pipeline"
CACHE = LOGDIR / "sha256-cache.json"


def py():
    v = R / ".venv/bin/python"
    return str(v) if v.exists() else sys.executable


def registro_sha():
    """percorso -> sha256 atteso, da config/ingressi-lavoro.yaml (senza PyYAML: righe «percorso:»/«sha256:») e dal manifest dell'istantanea."""
    att = {}
    reg = R / "config/ingressi-lavoro.yaml"
    if reg.exists():
        cur = None
        for riga in reg.read_text("utf-8").splitlines():
            r = riga.strip()
            if r.startswith("- percorso:"):
                cur = r.split(":", 1)[1].strip()
            elif r.startswith("sha256:") and cur:
                att[cur] = r.split(":", 1)[1].strip()
                cur = None
    man = R / "pipeline/istantanea-manifest.json"
    if man.exists():
        for f in json.loads(man.read_text("utf-8")).get("file", []):
            att.setdefault(f["percorso"], f["sha256"])
    return att


def sha256(p, cache):
    st = p.stat()
    k = f"{p}|{st.st_size}|{int(st.st_mtime)}"
    if k in cache:
        return cache[k]
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    cache[k] = h.hexdigest()
    return cache[k]


def sostituisci(x, data):
    x = x.replace("{py}", py()).replace("{data}", data)
    if x.startswith("{data_ultima:") and x.endswith("}"):
        trovati = sorted(glob.glob(str(R / x[len("{data_ultima:"):-1])))
        if not trovati:
            return None
        rel = Path(trovati[-1]).relative_to(R).parts
        return rel[1] if rel[0] == "esiti" else data
    return x


def come_ottenere(percorso):
    """Suggerimento per un ingresso mancante."""
    if percorso.startswith("programma "):
        return "installalo"
    def generico(w):  # «esiti/{data}/**» e simili non dicono chi produce cosa
        return len(w.replace("{data}", "*").split("*")[0].strip("/").split("/")) < 3
    prod = [s["id"] for s in STAGES if s.get("origine") == "curata" and any(
        not generico(w) and (fnmatch.fnmatch(percorso, w.replace("{data}", "*")) or fnmatch.fnmatch(w.replace("{data}", "*"), percorso))
        for w in s.get("scrive", []))]
    if percorso.startswith("archivio/"):
        return "mirror del server (RIPRODURRE.md); i file piccoli usati a valle sono nell'istantanea: python3 pipeline/istantanea.py scarica"
    if percorso.startswith("lavoro/"):
        reg = registro_sha()
        if percorso in reg:
            return "python3 tools/ingressi_lavoro.py ripristina (copia in git) oppure python3 pipeline/istantanea.py scarica"
        if prod:
            return "esegui prima la fase " + ", ".join(prod)
        return "python3 pipeline/istantanea.py scarica (se è nell'istantanea), altrimenti solo sul server"
    if prod:
        return "esegui prima la fase " + ", ".join(prod)
    return "file atteso in git: git pull"


def controlla_ingressi(s, data, att, cache, sha=True, previste=()):
    mancanti, diversi = [], []
    for w in s.get("legge", []):
        w = w.replace("{data}", data)
        if previste and any(fnmatch.fnmatch(w, x) or fnmatch.fnmatch(x, w) for x in previste):
            continue  # la produce una fase precedente di questa esecuzione (prova a secco)
        if w.endswith("/**") and not any(c in w[:-3] for c in "*?["):
            ok = (R / w[:-3]).exists()
        elif any(c in w for c in "*?["):
            ok = bool(glob.glob(str(R / w), recursive=True))
        else:
            ok = (R / w).exists()
        if not ok:
            mancanti.append(w)
            continue
        if sha and w in att and (R / w).is_file():
            if sha256(R / w, cache) != att[w]:
                diversi.append(w)
    for prog in s.get("richiede", []):
        if prog == "pytest":
            ok = subprocess.run([py(), "-c", "import pytest"], capture_output=True).returncode == 0
        else:
            ok = shutil.which(prog) is not None
        if not ok:
            mancanti.append(f"programma {prog}" + (" (pip install pytest)" if prog == "pytest" else " (https://gohugo.io/installation/, versione extended)" if prog == "hugo" else ""))
    return mancanti, diversi


def ordina(ids):
    """ordine topologico sulle dipendenze «dopo» (fra le fasi scelte), a parità l'ordine di stages.json."""
    pos = {s["id"]: i for i, s in enumerate(STAGES)}
    scelte, fatto, out = set(ids), set(), []

    def visita(i, pila=()):
        if i in fatto or i not in scelte:
            return
        if i in pila:
            raise SystemExit(f"dipendenza circolare: {' -> '.join(pila + (i,))}")
        for d in sorted(BYID[i].get("dopo", []), key=lambda x: pos.get(x, 0)):
            visita(d, pila + (i,))
        fatto.add(i)
        out.append(i)
    for i in sorted(ids, key=lambda x: pos[x]):
        visita(i)
    return out


def scegli(a):
    curate = [s for s in STAGES if s.get("origine") == "curata"]
    if a.solo:
        ignoti = [i for i in a.solo if i not in BYID]
        if ignoti:
            raise SystemExit(f"fasi sconosciute: {', '.join(ignoti)} (python3 pipeline/run.py --elenco)")
        return ordina(a.solo)
    fino = LIVELLI.index(a.livello)
    sel = [s["id"] for s in curate
           if LIVELLI.index(s["livello"]) <= fino and (a.rete or not s.get("rete"))
           and (a.fase is None or s["fase"] == a.fase) and not s.get("manuale")]
    sel = ordina(sel)
    if a.da:
        if a.da not in sel:
            raise SystemExit(f"{a.da} non è fra le fasi scelte: {', '.join(sel)}")
        sel = sel[sel.index(a.da):]
    return sel


def elenco(data):
    att, cache = registro_sha(), {}
    print(f"{'fase':30} {'livello':8} {'tipo':9} {'rete':4} {'mem':5} {'ingressi':9} tempo")
    for s in STAGES:
        if s.get("origine") != "curata":
            continue
        m, _ = controlla_ingressi(s, data, att, cache, sha=False)
        print(f"{s['id']:30} {s['livello']:8} {s['tipo']:9} {'sì' if s.get('rete') else '':4} {s.get('memoria',''):5} "
              f"{'ok' if not m else str(len(m)) + ' mancano':9} {s.get('tempo','')}{'  [manuale]' if s.get('manuale') else ''}")
    c = [s for s in STAGES if s.get("origine") != "curata"]
    print(f"\n{len(c)} voci di censimento (strumenti non ancora curati: si eseguono solo con --solo <id>):")
    print(f"  rete {sum(bool(s.get('rete')) for s in c)}, solo server {sum(bool(s.get('solo_server')) for s in c)}, "
          f"da parametrizzare {sum(bool(s.get('da_parametrizzare')) for s in c)}; elenco in pipeline/stages.json")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--elenco", action="store_true")
    ap.add_argument("--livello", choices=LIVELLI, default="leggero")
    ap.add_argument("--rete", action="store_true", help="include le fasi che usano la rete")
    ap.add_argument("--solo", nargs="+")
    ap.add_argument("--fase")
    ap.add_argument("--da")
    ap.add_argument("--data", default=dt.date.today().isoformat())
    ap.add_argument("--controlla", "--dry-run", dest="controlla", action="store_true")
    ap.add_argument("--senza-sha", action="store_true", help="non calcola gli sha256 degli ingressi registrati")
    a = ap.parse_args()
    if a.elenco:
        return elenco(a.data)
    sel = scegli(a)
    LOGDIR.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text("utf-8")) if CACHE.exists() else {}
    att = registro_sha()
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=R, capture_output=True, text=True).stdout.strip()
    avvio = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    logp = LOGDIR / f"{avvio}{'-controlla' if a.controlla else ''}.log"
    esiti = {"ok": [], "saltata": [], "fallita": [], "fallita-non-bloccante": []}
    with open(logp, "w", encoding="utf-8") as log, open(LOGDIR / "esecuzioni.jsonl", "a", encoding="utf-8") as reg:
        def scrivi(t):
            print(t, flush=True)
            log.write(t + "\n")
            log.flush()
        scrivi(f"# run.py {' '.join(sys.argv[1:])} — {avvio}, commit {commit}, livello {a.livello}{', con rete' if a.rete else ''}, data {a.data}")
        scrivi(f"# fasi: {', '.join(sel)}")
        bloccate, previste = set(), []  # bloccate: fasi FALLITE (una fase saltata non blocca: decidono gli ingressi)
        for i in sel:
            s = BYID[i]
            if s.get("origine") != "curata":
                scrivi(f"!! {i}: voce di censimento (da_curare): comando e ingressi ricavati dal codice, controllali prima")
            mancanti, diversi = controlla_ingressi(s, a.data, att, cache, sha=not a.senza_sha,
                                                  previste=[w.replace("{data}", a.data) for w in previste] if a.controlla else ())
            dip = [d for d in s.get("dopo", []) if d in bloccate]
            cmd = [sostituisci(x, a.data) for x in s["cmd"]]
            riga = {"fase": i, "inizio": dt.datetime.now().isoformat(timespec="seconds"), "commit": commit, "livello": a.livello,
                    "controlla": a.controlla, "mancanti": mancanti, "diversi": diversi}
            if None in cmd:
                mancanti.append("nessun file per " + next(x for x in s["cmd"] if x.startswith("{data_ultima:")))
            if mancanti or dip:
                scrivi(f"-- {i}: SALTATA")
                for m in mancanti:
                    scrivi(f"     manca {m} -> {come_ottenere(m)}")
                for d in dip:
                    scrivi(f"     dipende da {d}, fallita")
                if dip:
                    bloccate.add(i)
                esiti["saltata"].append(i)
                reg.write(json.dumps({**riga, "esito": "saltata", "dipendenze": dip}, ensure_ascii=False) + "\n")
                continue
            for d in diversi:
                scrivi(f"     attenzione: {d} ha uno sha256 diverso dal registro (i numeri possono differire da quelli pubblicati)")
            scrivi(f"== {i}: {' '.join(cmd)}")
            previste += s.get("scrive", [])
            if a.controlla:
                reg.write(json.dumps({**riga, "esito": "da-eseguire"}, ensure_ascii=False) + "\n")
                esiti["ok"].append(i)
                continue
            env = dict(os.environ)
            for k, v in (s.get("env") or {}).items():
                env[k] = str(R / v.replace("{data}", a.data)) if "/" in v else v
                if "/" in v:
                    Path(env[k]).parent.mkdir(parents=True, exist_ok=True)
            t0 = time.time()
            lock = open(R / "lavoro/pesante.lock", "a") if s.get("pesante") else None
            if lock:
                scrivi("     attendo lavoro/pesante.lock (un solo job pesante alla volta)")
                fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                p = subprocess.run(cmd, cwd=R, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
                rc, out = p.returncode, p.stdout
            except FileNotFoundError as e:
                rc, out = 127, str(e)
            finally:
                if lock:
                    lock.close()
            log.write(out)
            coda = out.strip().splitlines()[-5:]
            for r_ in coda:
                print("     " + r_[:200])
            sec = round(time.time() - t0, 1)
            if rc == 0:
                esito = "ok"
            elif s.get("non_bloccante"):
                esito = "fallita-non-bloccante"
            else:
                esito = "fallita"
                bloccate.add(i)
            esiti[esito].append(i)
            scrivi(f"   {i}: {esito} (uscita {rc}, {sec} s)")
            reg.write(json.dumps({**riga, "esito": esito, "uscita": rc, "secondi": sec}, ensure_ascii=False) + "\n")
        scrivi("# riepilogo: " + "; ".join(f"{k} {len(v)}" + (f" ({', '.join(v)})" if v and k != "ok" else "") for k, v in esiti.items()))
        scrivi(f"# log: {logp.relative_to(R)}")
    CACHE.write_text(json.dumps(cache), "utf-8")
    return 1 if esiti["fallita"] else 0


if __name__ == "__main__":
    sys.exit(main())
