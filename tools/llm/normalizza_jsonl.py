#!/usr/bin/env python3
"""Riscrive un file di esiti come JSONL vero (un oggetto per riga), anche se l'agente ha scritto JSON indentato o concatenato.
Tiene l'ultima versione di ogni CIG. Uso: normalizza_jsonl.py FILE

Dal 28/12/2026: un JSON non valido non fa più fallire tutto il file. Si riparano gli escape non validi togliendo la
barra: il più comune è \\', ma vale per ogni \\x che JSON non ammette (es. \\d di una regex citata diventa d); poi si legge oggetto per oggetto: un oggetto non valido va in FILE.scarti (accodato) dal punto dell'errore fino
all'inizio del prossimo oggetto a inizio riga, e la lettura riparte da lì. Gli oggetti validi, anche indentati su
più righe, restano. Il conteggio delle righe nei giri scende, il pacchetto risulta incompleto e viene ripreso.
Scrittura con file temporaneo e os.replace."""
import json
import os
import re
import sys
from pathlib import Path


def ripara(s):
    """Toglie la barra degli escape non validi (\\' -> ', \\d -> d…), lasciando intatti quelli validi (\\\\, \\", \\n…).
    Su un JSON valido non cambia nulla: fuori dalle stringhe la barra non può comparire."""
    return re.sub(r"\\(.)", lambda m: m.group(0) if m.group(1) in "\"\\/bfnrtu" else m.group(1), s, flags=re.S)


def oggetti(s):
    """(oggetti validi, pezzi scartati) da JSON concatenato/indentato, senza fermarsi al primo errore."""
    dec = json.JSONDecoder(); i = 0; lista, scarti = [], []
    while i < len(s):
        while i < len(s) and s[i] in " \r\n\t,[]": i += 1
        if i >= len(s): break
        try:
            o, i = dec.raw_decode(s, i)
            lista.append(o)
        except json.JSONDecodeError:
            j = s.find("\n{", i + 1)  # prossimo oggetto di primo livello
            j = len(s) if j < 0 else j + 1
            scarti.append(s[i:j].rstrip("\r\n"))
            i = j
    return lista, scarti


def normalizza(f: Path):
    s = f.read_text(encoding="utf-8")
    lista, scarti = oggetti(ripara(s))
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
