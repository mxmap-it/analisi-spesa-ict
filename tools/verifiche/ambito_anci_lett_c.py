#!/usr/bin/env python3
"""ANCI e l'art. 2-bis c. 2 lett. c d.lgs. 33/2013: le tre condizioni, dai documenti di ANCI (#86). Versione 0.1 (2/12/2026).

Condizioni (tutte necessarie):
  1. bilancio superiore a 500.000 €;
  2. attività finanziata in modo maggioritario da pubbliche amministrazioni per almeno due esercizi consecutivi
     nell'ultimo triennio;
  3. totalità dei titolari o dei componenti dell'organo d'amministrazione o di indirizzo designata da PA.

Fonti (fonte primaria: documenti approvati da ANCI e pubblicati nel suo portale «Amministrazione trasparente»):
  - bilanci consuntivi 2023, 2024, 2025 (relazione con valore della produzione, quote associative per tipo di socio e
    schede dei progetti con «ente finanziatore» e «importo a bilancio»), nell'archivio content-addressed con sha256;
  - statuto 2024 (artt. 15, 17, 18: composizione di Consiglio nazionale e Comitato direttivo), in
    report/metodo/prove-ambito-soggettivo/enti/anci-statuto-2024.pdf.

Condizione 2, conto prudente: si contano solo le quote associative di Comuni e Città metropolitane (non quelle dei
consorzi) e l'«importo a bilancio» delle schede dei progetti con ente finanziatore PA (ministeri, dipartimenti della
Presidenza del Consiglio, ARERA); progetti senza scheda e progetti finanziati da CONAI, CORIPET, Poste, UNPLI, Sport e
Salute, fondazioni o UE non contano. «QUOTA ANCI» e «QUOTA PARTNER» ripartiscono l'importo fra ANCI e partner e non si
sottraggono. Condizione 3: si cercano nello statuto i componenti designati da soggetti diversi da PA (Presidente
dell'ANCI, cooptazione del Consiglio nazionale).

Uscita: esiti/<data>/ambito-soggettivo/anci-lett-c.json. Uso: python3 tools/verifiche/ambito_anci_lett_c.py [AAAA-MM-GG]
Richiede pdftotext (poppler). Pochi secondi, nessun accesso in rete (i PDF si ripristinano dall'archivio o dagli URL).
"""
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

VERSIONE = "0.1"
R = Path(__file__).resolve().parents[2]
BASE = "https://anci.portaletrasparenza.net"
CONSUNTIVI = {  # esercizio -> (percorso nel portale, sha256)
    "2023": ("/download/bilanci/19/o_1i2bevajc5if1i2i91a171p1q55g.pdf", "0e2b91e1cdaa1e39d366798e33d9088644ecf75bc956f78e020d1a699920a861"),
    "2024": ("/download/bilanci/25/6ab631de3e1104.89576929.pdf", "dfc9cfe3b7d054d64e1bff8a6185cc0941c66fbe0d1a771f1f95b1b91a406b8e"),
    "2025": ("/download/bilanci/31/6ab631a84f3062.10891147.pdf", "0b282df3cc59bd6ae2be57ab345e955c3a5b2b7613e301eea036e5a6576205e8"),
}
STATUTO = (R / "report/metodo/prove-ambito-soggettivo/enti/anci-statuto-2024.pdf",
           BASE + "/download/attachment/7485/o_1ih88e1a5vb4151uc37m11sphg.pdf",
           "80593cb22a4f55cf1059fa0b2cadfa51c0e6747c28044ad780e8a2637ce5e97c")
NON_PA = re.compile(r"CONAI|CORIPET|POSTE|Unpli|Sport e Salute|Fondazione|UNIONE EUROPEA|Urban Innovative", re.I)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def testo(p):
    return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=True).stdout


def eur(s):
    return float(s.replace(".", "").replace(",", "."))


def esercizio(a):
    rel, h = CONSUNTIVI[a]
    p = R / "archivio/mirror/anci.portaletrasparenza.net" / rel.lstrip("/")
    if not p.exists() or sha(p) != h:
        raise SystemExit(f"{p}: manca o sha256 diverso da {h} (ripristina da {BASE}{rel})")
    t = testo(p)
    vp = eur(re.search(r"valore della produzione ammonta ad € ([\d\.]+)", t).group(1))
    q = re.search(r"di cui € ([\d\.]+) (?:relative a quote|per quote) dai Comuni, € ([\d\.]+) per quote dai Consorzi ed €"
                  r"\s+([\d\.]+) per\s+quote dalle Città", t)
    qc, qcons, qcm = (eur(x) for x in q.groups())
    L = t.split("\n")
    idx = [i for i, l in enumerate(L) if "ENTE FINANZIATORE" in l]
    schede = []
    for k, i in enumerate(idx):
        blocco = "\n".join(L[max(0, i - 3):idx[k + 1] if k + 1 < len(idx) else len(L)])
        ente = re.sub(r"\s+", " ", " ".join(L[i - 1:i + 2]).replace("ENTE FINANZIATORE", "")).strip()[:140]
        m = re.search(r"IMPORTO A BILANCIO\s*\d{4}\s*€\s*([\d\.]+,\d\d)", blocco)
        schede.append({"riga": i + 1, "ente_finanziatore": ente, "importo_a_bilancio": eur(m.group(1)) if m else 0.0,
                       "pa": not NON_PA.search(ente)})
    prog = round(sum(s["importo_a_bilancio"] for s in schede if s["pa"]), 2)
    pa = qc + qcm + prog
    return {"documento": BASE + rel, "sha256": h, "valore_produzione": vp, "quote_comuni": qc,
            "quote_citta_metropolitane": qcm, "quote_consorzi_non_contate": qcons, "progetti_pa_con_scheda": prog,
            "finanziamento_pa_prudente": round(pa, 2), "quota_pa": round(pa / vp, 4), "maggioritario": pa / vp > 0.5,
            "schede": schede}


def statuto():
    p, url, h = STATUTO
    if sha(p) != h:
        raise SystemExit(f"{p}: sha256 diverso da {h}")
    t = re.sub(r"\s+", " ", testo(p))
    trova = lambda rx: (re.search(rx, t).group(0) if re.search(rx, t) else None)
    non_pa = {
        "art. 18.1 Comitato direttivo": trova(r"altri membri designati dal Presidente dell'ANCI[^.]*"),
        "art. 18.1 deleghe": trova(r"titolari delle deleghe politiche attribuite dal Presidente dell'ANCI"),
        "art. 15.5 Consiglio nazionale": trova(r"sono coperte mediante cooptazione deliberate dal Consiglio Nazionale stesso"),
    }
    return {"documento": url, "sha256": h, "componenti_non_designati_da_pa": non_pa,
            "totalita_designata_da_pa": not any(non_pa.values())}


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    es = {a: esercizio(a) for a in CONSUNTIVI}
    st = statuto()
    anni = sorted(es)
    c1 = all(es[a]["valore_produzione"] > 500000 for a in anni)
    c2 = any(es[a]["maggioritario"] and es[b]["maggioritario"] for a, b in zip(anni, anni[1:]))
    c3 = st["totalita_designata_da_pa"]
    out = {"strumento": f"tools/verifiche/ambito_anci_lett_c.py {VERSIONE}", "data": data, "ente": "ANCI", "cf": "80118510587",
           "norma": "art. 2-bis c. 2 lett. c d.lgs. 33/2013",
           "condizioni": {"1_bilancio_oltre_500k": c1, "2_finanziamento_pa_maggioritario_2_esercizi": c2,
                          "3_organo_tutto_designato_da_pa": c3},
           "esito": "c. 2 lett. c" if (c1 and c2 and c3) else "non c. 2 lett. c (c. 3: solo attività di pubblico interesse)",
           "esercizi": es, "statuto": st}
    od = R / f"esiti/{data}/ambito-soggettivo"
    od.mkdir(parents=True, exist_ok=True)
    (od / "anci-lett-c.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("condizioni", "esito")}, ensure_ascii=False, indent=1))
    for a in anni:
        x = es[a]
        print(a, f"valore della produzione {x['valore_produzione']:,.0f} €, finanziamento PA prudente "
                 f"{x['finanziamento_pa_prudente']:,.0f} € ({x['quota_pa']:.1%})")
    for k, v in st["componenti_non_designati_da_pa"].items():
        print(k, "->", v)


if __name__ == "__main__":
    main()
