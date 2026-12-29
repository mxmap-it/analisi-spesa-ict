#!/usr/bin/env python3
"""Riscrive un file di esiti come JSONL vero (un oggetto per riga), anche se l'agente ha scritto JSON indentato o concatenato.
Tiene l'ultima versione di ogni CIG. Uso: normalizza_jsonl.py FILE

Dal 28/12/2026: un JSON non valido non fa più fallire tutto il file. Si ripara l'escape non valido più comune (\\'),
poi, se il file intero non si legge, si lavora riga per riga; le righe irrecuperabili vanno in FILE.scarti (accodate),
così il conteggio delle righe nei giri scende e il pacchetto risulta incompleto e viene ripreso.
Scrittura con file temporaneo e os.replace."""
import json
import os
import re
import sys
from pathlib import Path

def ripara(s):
    """Toglie la barra degli escape non validi (\\' -> '), lasciando intatti quelli validi (\\\\, \\", \\n…)."""
    return re.sub(r"\\(.)", lambda m: m.group(0) if m.group(1) in "\"\\/bfnrtu" else m.group(1), s, flags=re.S)


def leggi(s):
    try:
        return list(oggetti(s))
    except json.JSONDecodeError:
        return list(oggetti(ripara(s)))


def oggetti(s):
    """Oggetti JSON concatenati/indentati; solleva JSONDecodeError al primo non valido."""
    dec = json.JSONDecoder(); i = 0
    while i < len(s):
        while i < len(s) and s[i] in " \r\n\t,[]": i += 1
        if i >= len(s): break
        o, i = dec.raw_decode(s, i)
        yield o


def normalizza(f: Path):
    s = f.read_text(encoding="utf-8")
    scarti = []
    try:
        lista = leggi(s)
    except json.JSONDecodeError:
        lista = []
        for riga in s.splitlines():
            if not riga.strip():
                continue
            try:
                lista += leggi(riga)
            except json.JSONDecodeError:
                scarti.append(riga)
    per_cig = {}
    for o in lista:
        if isinstance(o, dict):
            per_cig[o.get("cig", len(per_cig))] = o
    tmp = f.with_name(f.name + ".tmp")
    tmp.write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in per_cig.values()), encoding="utf-8")
    os.replace(tmp, f)
    if scarti:
        with f.with_name(f.name + ".scarti").open("a", encoding="utf-8") as g:
            g.write("".join(r + "\n" for r in scarti))
    return len(per_cig), len(scarti)


if __name__ == "__main__":
    f = Path(sys.argv[1])
    n, k = normalizza(f)
    print(f, n, f"(scartate {k})" if k else "")
