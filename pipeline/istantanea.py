#!/usr/bin/env python3
"""Istantanea degli ingressi delle fasi a valle, per lavorare senza il server (#93). Versione 0.1 (13/12/2026).

Le fasi «a-valle» di pipeline/stages.json (ambito soggettivo, campagne, spostamenti, risultato parziale, rendiconti…)
leggono pochi file che non stanno in git: lo stato dell'imbuto (lavoro/imbuto/ict.csv), qualche derivato piccolo e
due file del mirror (IndicePA, censimento MEF). Questo strumento li raccoglie, li comprime (gzip deterministico, senza
nome né data), ne scrive gli sha256 (originale e compresso) in un manifest e li pubblica come release GitHub; chi
contribuisce li scarica e rifà le fasi a valle sul proprio computer, con gli stessi sha256 del server.

  python3 pipeline/istantanea.py misura                    # quali file, quanto pesano, quanto peserebbe la release (nulla scritto)
  python3 pipeline/istantanea.py prepara [CARTELLA]        # (server) comprime in CARTELLA (default lavoro/istantanea/<data>)
                                                           #   e scrive pipeline/istantanea-manifest.json (in git)
  python3 pipeline/istantanea.py pubblica TAG [CARTELLA]   # (server, gh autenticato) crea la release TAG; rifiuta oltre
                                                           #   --soglia-mb (300 MB) senza --forza
  python3 pipeline/istantanea.py scarica [TAG]             # (contributore) scarica, controlla gli sha256, decomprime ai percorsi
  python3 pipeline/istantanea.py verifica                  # i file locali hanno lo sha256 del manifest?

I file che hanno già una copia in git (config/ingressi-lavoro.yaml, via git) non entrano: li rimette
`python3 tools/ingressi_lavoro.py ripristina`. Quelli sopra --max-file-mb (default 500) restano solo sul server.
Solo libreria standard (scarica e verifica funzionano senza .venv e senza gh: usano urllib).
"""
import argparse, datetime as dt, glob, gzip, hashlib, json, os, re, shutil, subprocess, sys, urllib.request, zlib
from pathlib import Path

R = Path(__file__).resolve().parents[1]
MAN = R / "pipeline/istantanea-manifest.json"
REPO = "mxmap-it/analisi-spesa-ict"
UA = "analisi-spesa-ict-istantanea/0.1 (+https://analisi-spesa-ict.mxmap.it/progetto/contribuire/)"


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def in_git():
    """percorsi di lavoro/ con copia in git (config/ingressi-lavoro.yaml, via git o git-tar)."""
    out, cur = set(), None
    reg = R / "config/ingressi-lavoro.yaml"
    for riga in reg.read_text("utf-8").splitlines() if reg.exists() else []:
        r = riga.strip()
        if r.startswith("- percorso:"):
            cur = r.split(":", 1)[1].strip()
        elif r.startswith("via:") and cur and r.split(":", 1)[1].strip().startswith("git"):
            out.add(cur)
    return out


def candidati():
    """file non in git letti dalle fasi curate di livello a-valle: (percorso, [fasi])."""
    S = json.loads((R / "pipeline/stages.json").read_text("utf-8"))["stages"]
    git = in_git()
    scritti = {w for s in S if s.get("origine") == "curata" and s["livello"] == "a-valle" and not s["id"].startswith("istantanea")
               for w in s.get("scrive", [])}
    voci = {}
    for s in S:
        if s.get("origine") != "curata" or s["livello"] != "a-valle" or s["id"].startswith("istantanea"):
            continue
        for w in s.get("legge", []):
            if not w.startswith(("lavoro/", "archivio/")) or "{data}" in w or w in scritti:
                continue
            if w in git:
                continue
            files = sorted(glob.glob(str(R / w), recursive=True)) if any(c in w for c in "*?[") else [str(R / w)]
            for f in files:
                voci.setdefault(str(Path(f).relative_to(R)), []).append(s["id"])
    return voci


def nome_asset(percorso):
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", percorso.replace("/", "__"))
    if len(base) > 120:  # i percorsi del mirror sono lunghi: si tiene la coda, più leggibile
        base = hashlib.sha256(percorso.encode()).hexdigest()[:10] + "__" + base[-100:]
    return base + ("" if percorso.endswith(".gz") else ".gz")


def comprimi(src, dst=None):
    """gzip deterministico (mtime 0, senza nome); restituisce (byte compressi, sha256 compresso)."""
    h, n = hashlib.sha256(), 0
    if src.endswith(".gz"):  # già compresso: si copia così com'è
        with open(src, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b); n += len(b)
        if dst:
            shutil.copyfile(src, dst)
        return n, h.hexdigest()
    co = zlib.compressobj(6, zlib.DEFLATED, 31)  # 31 = formato gzip; intestazione con mtime 0
    out = open(dst, "wb") if dst else None
    try:
        with open(src, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                c = co.compress(b)
                h.update(c); n += len(c)
                if out:
                    out.write(c)
        c = co.flush()
        h.update(c); n += len(c)
        if out:
            out.write(c)
    finally:
        if out:
            out.close()
    return n, h.hexdigest()


def misura(a):
    voci = candidati()
    tot = totz = 0
    righe, esclusi, mancanti = [], [], []
    for p, fasi in sorted(voci.items()):
        f = R / p
        if not f.exists():
            mancanti.append((p, fasi)); continue
        b = f.stat().st_size
        if b > a.max_file_mb * 1e6:
            esclusi.append((p, b, fasi)); continue
        z, _ = comprimi(str(f))
        tot += b; totz += z
        righe.append((p, b, z, fasi))
    print(f"{'file':100} {'MB':>8} {'MB gz':>8}  fasi")
    for p, b, z, fasi in righe:
        print(f"{p[-100:]:100} {b / 1e6:8.1f} {z / 1e6:8.1f}  {', '.join(fasi)}")
    print(f"\ntotale: {len(righe)} file, {tot / 1e6:.1f} MB, release compressa ≈ {totz / 1e6:.1f} MB (soglia {a.soglia_mb} MB)")
    for p, b, fasi in esclusi:
        print(f"escluso (> {a.max_file_mb} MB, solo server): {p} {b / 1e6:.0f} MB — {', '.join(fasi)}")
    for p, fasi in mancanti:
        print(f"manca anche qui: {p} — {', '.join(fasi)}")
    return righe, esclusi, mancanti, totz


def prepara(a):
    righe, esclusi, mancanti, totz = misura(a)
    out = Path(a.cartella or R / f"lavoro/istantanea/{dt.date.today().isoformat()}")
    out.mkdir(parents=True, exist_ok=True)
    file = []
    for p, b, _, fasi in righe:
        asset = nome_asset(p)
        z, hz = comprimi(str(R / p), str(out / asset))
        file.append({"percorso": p, "byte": b, "sha256": sha_file(R / p), "asset": asset, "byte_asset": z, "sha256_asset": hz,
                     "compresso": not p.endswith(".gz"), "fasi": fasi})
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=R, capture_output=True, text=True).stdout.strip()
    man = {"formato": "spesaict.istantanea/1", "data": dt.date.today().isoformat(), "commit": commit, "repo": REPO, "tag": a.tag,
           "nota": "ingressi delle fasi a valle (pipeline/stages.json, livello a-valle) che non stanno in git; i file con copia in git "
                   "si ripristinano con tools/ingressi_lavoro.py ripristina",
           "licenza": "dati derivati da fonti aperte (ANAC, IndicePA, MEF): stessa licenza delle fonti (config/risorse.yaml); derivati del progetto CC BY-SA 4.0",
           "byte_totali_asset": sum(f["byte_asset"] for f in file),
           "esclusi_solo_server": [{"percorso": p, "byte": b, "fasi": fs} for p, b, fs in esclusi],
           "file": file}
    (out / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", "utf-8")
    (out / "SHA256SUMS").write_text("".join(f"{f['sha256_asset']}  {f['asset']}\n" for f in file), "utf-8")
    MAN.write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(f"preparata in {out}: {len(file)} file, {man['byte_totali_asset'] / 1e6:.1f} MB; manifest in {MAN.relative_to(R)}")


def pubblica(a):
    man = json.loads(MAN.read_text("utf-8"))
    out = Path(a.cartella or R / f"lavoro/istantanea/{man['data']}")
    mb = man["byte_totali_asset"] / 1e6
    if mb > a.soglia_mb and not a.forza:
        sys.exit(f"la release peserebbe {mb:.0f} MB, oltre la soglia di {a.soglia_mb} MB: non la creo (decisione di Fabio, --forza per procedere)")
    note = (f"Istantanea degli ingressi delle fasi a valle della pipeline ({man['data']}, commit {man['commit']}).\n\n"
            "Uso: `python3 pipeline/istantanea.py scarica " + a.tag + "` poi `python3 pipeline/run.py --livello a-valle`.\n\n"
            + "\n".join(f"- `{f['percorso']}` — {f['byte'] / 1e6:.1f} MB, sha256 `{f['sha256']}`" for f in man["file"]))
    files = [str(out / f["asset"]) for f in man["file"]] + [str(out / "manifest.json"), str(out / "SHA256SUMS")]
    subprocess.run(["gh", "release", "create", a.tag, "-R", REPO, "--title", f"Istantanea degli ingressi a valle {man['data']}",
                    "--notes", note, *files], check=True)


def scarica(a):
    man = json.loads(MAN.read_text("utf-8"))
    tag = a.tag or man.get("tag")
    if not tag:
        sys.exit("nessun tag: python3 pipeline/istantanea.py scarica <TAG> (elenco: https://github.com/%s/releases)" % REPO)
    tmp = R / "lavoro/istantanea/scaricati"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in man["file"]:
        dest = R / f["percorso"]
        if dest.exists() and sha_file(dest) == f["sha256"]:
            print("già presente:", f["percorso"]); continue
        url = f"https://github.com/{REPO}/releases/download/{tag}/{f['asset']}"
        z = tmp / f["asset"]
        print("scarico", url)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r, open(z, "wb") as o:
            shutil.copyfileobj(r, o, 1 << 20)
        if sha_file(z) != f["sha256_asset"]:
            sys.exit(f"sha256 dell'asset diverso dal manifest: {f['asset']} (scaricamento corrotto o release cambiata)")
        dest.parent.mkdir(parents=True, exist_ok=True)
        if f.get("compresso"):
            with gzip.open(z, "rb") as i, open(dest, "wb") as o:
                shutil.copyfileobj(i, o, 1 << 20)
        else:
            shutil.copyfile(z, dest)
        if sha_file(dest) != f["sha256"]:
            sys.exit(f"sha256 diverso dal manifest dopo la decompressione: {f['percorso']}")
        z.unlink()
        print("ok:", f["percorso"])


def verifica(a):
    if not MAN.exists():
        sys.exit("manca pipeline/istantanea-manifest.json (git pull)")
    man = json.loads(MAN.read_text("utf-8"))
    male = 0
    for f in man["file"]:
        p = R / f["percorso"]
        st = "manca" if not p.exists() else ("ok" if sha_file(p) == f["sha256"] else "DIVERSO")
        male += st != "ok"
        print(f"{st:8} {f['percorso']}")
    print(f"{len(man['file']) - male}/{len(man['file'])} file come nell'istantanea {man['data']} (tag {man.get('tag')})")
    return 1 if male else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("comando", choices=["misura", "prepara", "pubblica", "scarica", "verifica"])
    ap.add_argument("arg", nargs="*")
    ap.add_argument("--soglia-mb", type=int, default=300)
    ap.add_argument("--max-file-mb", type=int, default=500)
    ap.add_argument("--forza", action="store_true")
    ap.add_argument("--tag", default=None)
    a = ap.parse_args()
    a.cartella = None
    if a.comando == "prepara":
        a.cartella = a.arg[0] if a.arg else None
        a.tag = a.tag or f"istantanea-{dt.date.today().isoformat()}"
    elif a.comando == "pubblica":
        if not a.arg:
            sys.exit("uso: pubblica TAG [CARTELLA]")
        a.tag, a.cartella = a.arg[0], (a.arg[1] if len(a.arg) > 1 else None)
    elif a.comando == "scarica":
        a.tag = a.arg[0] if a.arg else a.tag
    return {"misura": lambda a: misura(a) and 0, "prepara": prepara, "pubblica": pubblica, "scarica": scarica, "verifica": verifica}[a.comando](a)


if __name__ == "__main__":
    sys.exit(main() or 0)
