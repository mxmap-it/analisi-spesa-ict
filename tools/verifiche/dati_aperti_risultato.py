#!/usr/bin/env python3
"""Dati aperti del risultato parziale: una riga per contratto (CIG) con lo stato finale sui due assi (#78).

Versione 0.1 (7/12/2026). Licenza dei dati: CC BY-SA 4.0 (derivati dai dati ANAC, CC BY-SA 4.0).

Ingressi (tutti con sha256 nel riepilogo):
  lavoro/imbuto/stati-finali.csv.gz   stato finale per CIG dopo i livelli (tools/verifiche/imbuto_spostamenti.py);
  lavoro/imbuto/ict.csv               strato, sottoclasse, via, provider, giurisdizione del marchio, stazione appaltante;
  lavoro/inhouse/cig-cf.csv.gz        codice fiscale della stazione appaltante;
  esiti/*/accesso-civico/campagne/richieste.csv.gz (ultimo)  campagna di accesso civico che chiede il CIG.
Uscite in sito/static/dati/risultato-parziale/:
  contratti.csv.gz   una riga per CIG (campi nel dizionario);
  dizionario.csv     nome, tipo, valori ammessi e descrizione di ogni campo;
  riepilogo.json     versione, ingressi con sha256, conteggi per asse e per periodo;
  SHA256SUMS         sha256 dei tre file sopra;
  LICENZA.txt        CC BY-SA 4.0, attribuzione e fonti.
e la pagina sito/content/dati/risultato-parziale.md (generata: non si modifica a mano).
Uso: python3 tools/verifiche/dati_aperti_risultato.py AAAA-MM-GG
"""
import collections
import csv
import glob
import gzip
import hashlib
import io
import json
import os
import sys
from datetime import date

VERSIONE = "0.1"
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GIORNO = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
SF = os.environ.get("IMBUTO_STATI_FINALI", os.path.join(R, "lavoro/imbuto/stati-finali.csv.gz"))
ICT = os.environ.get("IMBUTO_ICT", os.path.join(R, "lavoro/imbuto/ict.csv"))
CF = os.path.join(R, "lavoro/inhouse/cig-cf.csv.gz")
CAMP = sorted(glob.glob(os.path.join(R, "esiti/*/accesso-civico/campagne/richieste.csv.gz")))[-1]
OUT = os.environ.get("DATI_APERTI_OUT", os.path.join(R, "sito/static/dati/risultato-parziale"))
PAGINA = os.environ.get("DATI_APERTI_PAGINA", os.path.join(R, "sito/content/dati/risultato-parziale.md"))
csv.field_size_limit(10**9)
LETTERA = {"cmp-ict-a-convenzioni-documenti": "A", "cmp-ict-b-convenzioni-acquisti": "B",
           "cmp-ict-c-psn-progetti": "C", "cmp-ict-d-contratti-incerti": "D", "cmp-ict-e-pnrr-residuo": "E"}

# stato finale -> (asse cloud, categoria)
ASSE = {
    "fuori-misura": ("fuori-misura", "fuori-misura"),
    "escluso-non-ict": ("escluso-certo", "non-ict"),
    "ict-non-cloud": ("escluso-certo", "ict-non-cloud"),
    "cloud-certo": ("incluso-certo", "cloud-esterno"),
    "dc-proprio": ("incluso-certo", "datacenter-ente"),
    "inhouse-certo": ("incluso-certo", "societa-ict-pubblica"),
    "incerto-marchio": ("incerto", "marchio-incerto"),
    "incerto-s6": ("incerto", "residuo-incerto"),
}
CAMPI = [
    ("cig", "testo", "", "Codice identificativo di gara (BDNCP ANAC)"),
    ("anno", "intero", "2020-2026", "Anno di pubblicazione del CIG (ANAC)"),
    ("periodo", "testo", "2020-2023 | dal-2024", "Periodo di analisi: dal 2024 i massimali di accordo quadro sono tolti e le licenze verificate; nel 2020-2023 no"),
    ("strato", "testo", "S0-padre-aq | S2-sotto-soglia | S3-convenzione-lotto | S4-marchio | S5-ict-non-cloud | S6-residuo", "Strato dell'imbuto 0.3.4 prima dei livelli di raffinamento (S1, non ICT per CPV e testo, non è nel file)"),
    ("sottoclasse", "testo", "", "Sottoclasse dell'imbuto (es. cloud, psn, licenze, consulenza-it-altra)"),
    ("stato_finale", "testo", " | ".join(ASSE), "Stato del contratto dopo tutti i livelli (tabella unica tools/verifiche/imbuto_spostamenti.py)"),
    ("asse_cloud", "testo", "escluso-certo | incluso-certo | incerto | fuori-misura", "Asse A, «è cloud o infrastruttura?»: incluso-certo comprende cloud esterno, datacenter dell'ente e società ICT pubbliche"),
    ("categoria", "testo", " | ".join(sorted({v[1] for v in ASSE.values()} | {"psn-incerto"})), "Categoria del risultato: psn-incerto è il residuo di adesioni al Polo Strategico Nazionale con servizio non noto"),
    ("asse_giurisdizione", "testo", "certo | marchio | incerto | non-applicabile", "Asse B, «quale giurisdizione del prodotto?»: certo per gli inclusi certi; marchio se la giurisdizione è quella del marchio noto ma il contratto non è certamente cloud; incerto se il prodotto non è noto; non-applicabile per esclusi e fuori misura"),
    ("giurisdizione", "testo", "IT | UE | EXTRA-UE | (vuoto)", "Giurisdizione del prodotto (non del fornitore). Datacenter dell'ente e società ICT pubbliche: IT per decisione di Fabio Pietrosanti del 20/11/2026"),
    ("livello_decisivo", "testo", "(vuoto) | L2 | B1 | B2 | L3 | LIC | V6R | L4 | DC | MAN | PER", "Livello che ha deciso lo stato finale; vuoto = regole di base dell'imbuto 0.3.4. Descrizioni nella pagina /progetto/raffinamento-imbuto/"),
    ("via", "testo", "", "Via dell'imbuto che ha classificato la riga (lente prodotto, regole v4.5; vedi /progetto/metodo-cloud-provider/)"),
    ("provider", "testo", "", "Produttore o provider del prodotto riconosciuto dall'imbuto (vuoto se non noto)"),
    ("euro_lordi", "decimale", "", "Importo del CIG in euro (ANAC), con l'eventuale quota cloud da L4"),
    ("euro_netti", "decimale", "", "Importo al netto dei massimali di accordo quadro (tetti T1-T4, solo dal 2024); è il valore usato nel rendiconto"),
    ("cf_ente", "testo", "", "Codice fiscale della stazione appaltante (ANAC, cf_amministrazione_appaltante)"),
    ("ente", "testo", "", "Denominazione della stazione appaltante (ANAC)"),
    ("campagna", "testo", "A | B | C | D | E | (vuoto)", "Campagna di accesso civico (proposta, nessun invio) che chiede i documenti del CIG"),
]


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for b in iter(lambda: x.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def gz_scrivi(path):
    return io.TextIOWrapper(gzip.GzipFile(path, mode="wb", mtime=0), encoding="utf-8", newline="")


def giur(g):
    g = (g or "").strip().upper().replace("EXTRA UE", "EXTRA-UE")
    return g if g in ("IT", "UE", "EXTRA-UE") else ""


def main():
    camp = {}
    for r in csv.DictReader(gzip.open(CAMP, "rt", encoding="utf-8")):
        for c in (r["cig"] or "").split():
            camp.setdefault(c, LETTERA.get(r["campagna"], r["campagna"]))
    cf = {r["cig"]: r["cf_sa"] for r in csv.DictReader(gzip.open(CF, "rt", encoding="utf-8"))}
    ict = {}
    with open(ICT, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            ict[r["cig"].strip().upper()] = (r["strato"], r["sottoclasse"], r["via"], r["provider"], r["giurisdizione"],
                                              " ".join((r["stazione_appaltante"] or "").split()))
    os.makedirs(OUT, exist_ok=True)
    conta = collections.defaultdict(lambda: [0, 0.0])
    righe = []
    for r in csv.DictReader(gzip.open(SF, "rt", encoding="utf-8")):
        c = r["cig"]
        strato, sotto, via, prov, gimb, ente = ict.get(c, ("", "", "", "", "", ""))
        st = r["stato"]
        asse, cat = ASSE[st]
        if st == "incerto-s6" and gimb == "incerto-servizio-psn":
            cat = "psn-incerto"
        g = giur(r["giurisdizione"])
        if asse == "incluso-certo":
            g = g or ("IT" if st in ("dc-proprio", "inhouse-certo") else "")
            ab = "certo" if g else "incerto"
        elif st == "incerto-marchio" and giur(gimb):
            g, ab = giur(gimb), "marchio"
        elif asse == "incerto":
            g, ab = "", "incerto"
        else:
            g, ab = "", "non-applicabile"
        per = "2020-2023" if int(r["anno"] or 0) <= 2023 else "dal-2024"
        righe.append([c, r["anno"], per, strato, sotto, st, asse, cat, ab, g, r["livello"], via,
                      prov if asse != "fuori-misura" else "", r["euro_lordi"], r["euro_netti"], cf.get(c, ""), ente, camp.get(c, "")])
        conta[(per, asse, cat, ab, g)][0] += 1
        conta[(per, asse, cat, ab, g)][1] += float(r["euro_netti"] or 0)
    righe.sort()
    fc = os.path.join(OUT, "contratti.csv.gz")
    with gz_scrivi(fc) as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([x[0] for x in CAMPI])
        w.writerows(righe)
    fd = os.path.join(OUT, "dizionario.csv")
    with open(fd, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["campo", "tipo", "valori", "descrizione"])
        w.writerows(CAMPI)
    fl = os.path.join(OUT, "LICENZA.txt")
    with open(fl, "w", encoding="utf-8") as f:
        f.write("Dati aperti del risultato parziale, progetto analisi-spesa-ict (https://analisi-spesa-ict.mxmap.it/).\n"
                "Licenza: Creative Commons Attribuzione - Condividi allo stesso modo 4.0 Internazionale (CC BY-SA 4.0),\n"
                "https://creativecommons.org/licenses/by-sa/4.0/deed.it\n"
                "Attribuzione: «analisi-spesa-ict.mxmap.it, elaborazione su dati ANAC (BDNCP, CC BY-SA 4.0)».\n"
                "Fonti: Banca dati nazionale dei contratti pubblici di ANAC (CC BY-SA 4.0); IndicePA (CC BY 4.0);\n"
                "censimento MEF delle partecipazioni pubbliche. Metodo: https://analisi-spesa-ict.mxmap.it/rendiconti/risultato-parziale/\n")
    ingressi = {os.path.relpath(p, R): sha(p) for p in (SF, ICT, CF, CAMP)}
    tot = collections.defaultdict(lambda: [0, 0.0])
    for k, v in conta.items():
        tot[(k[0], k[1])][0] += v[0]; tot[(k[0], k[1])][1] += v[1]
    ris = {"formato": "spesaict.dati-aperti-risultato/1", "versione": VERSIONE, "data": GIORNO,
           "strumento": "tools/verifiche/dati_aperti_risultato.py", "licenza": "CC-BY-SA-4.0", "righe": len(righe),
           "ingressi": ingressi,
           "per_asse": [{"periodo": k[0], "asse_cloud": k[1], "cig": v[0], "euro_netti": round(v[1], 2)} for k, v in sorted(tot.items())],
           "dettaglio": [{"periodo": k[0], "asse_cloud": k[1], "categoria": k[2], "asse_giurisdizione": k[3], "giurisdizione": k[4],
                          "cig": v[0], "euro_netti": round(v[1], 2)} for k, v in sorted(conta.items())]}
    fr = os.path.join(OUT, "riepilogo.json")
    with open(fr, "w", encoding="utf-8") as f:
        json.dump(ris, f, ensure_ascii=False, indent=1)
        f.write("\n")
    shas = {os.path.basename(p): sha(p) for p in (fc, fd, fr, fl)}
    with open(os.path.join(OUT, "SHA256SUMS"), "w", encoding="utf-8") as f:
        f.write("".join(f"{v}  {k}\n" for k, v in shas.items()))
    pagina(ris, shas, {os.path.basename(p): os.path.getsize(p) for p in (fc, fd, fr, fl)})
    print(json.dumps({"righe": len(righe), "sha256": shas}, ensure_ascii=False, indent=1))


def pagina(ris, shas, dim):
    n = lambda x: f"{x:,}".replace(",", ".")
    mld = lambda x: f"{x / 1e9:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    U = "https://analisi-spesa-ict.mxmap.it/dati/risultato-parziale/"
    desc = {"contratti.csv.gz": "una riga per contratto (CIG), CSV UTF-8 compresso gzip", "dizionario.csv": "dizionario dei campi",
            "riepilogo.json": "versione, ingressi con sha256, conteggi per asse", "LICENZA.txt": "licenza e attribuzione"}
    L = ["---", 'title: "Dati aperti: risultato parziale per contratto"', f"date: {ris['data']}",
         f'description: "Stato finale di ogni contratto ICT (CIG ANAC 2020-2026) sui due assi, cloud e giurisdizione, con livello che l\'ha deciso, via, importo, ente e campagna di accesso civico. Versione {ris["versione"]} del {ris["data"]}, licenza CC BY-SA 4.0."',
         "weight: 5", "---", "",
         f"**Versione {ris['versione']} del {ris['data']}**, generata da `tools/verifiche/dati_aperti_risultato.py` (pagina generata: non si modifica a mano). "
         "Licenza **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.it)**. Attribuzione: «analisi-spesa-ict.mxmap.it, elaborazione su dati ANAC». "
         "Sono i dati del [rendiconto del risultato parziale](/rendiconti/risultato-parziale/): una riga per ogni CIG dell'imbuto (strati S0 e S2-S6), con lo stato dopo tutti i [livelli di raffinamento](/progetto/raffinamento-imbuto/).", "",
         "## File", "", "| file | contenuto | byte | sha256 |", "|---|---|---:|---|"]
    for k in ("contratti.csv.gz", "dizionario.csv", "riepilogo.json", "LICENZA.txt"):
        L.append(f"| [{k}]({U}{k}) | {desc[k]} | {n(dim[k])} | `{shas[k]}` |")
    L += ["", f"Controllo: [`SHA256SUMS`]({U}SHA256SUMS), poi `sha256sum -c SHA256SUMS`. Ingressi dell'elaborazione, con sha256, in `riepilogo.json`.", "",
          "## Campi", "", "| campo | tipo | valori | descrizione |", "|---|---|---|---|"]
    for c in CAMPI:
        L.append(f"| `{c[0]}` | {c[1]} | {c[2].replace('|', '/')} | {c[3]} |")
    L += ["", "## Contenuto", "", f"{n(ris['righe'])} contratti. Euro al netto dei massimali.", "",
          "| periodo | asse cloud | CIG | mld netti |", "|---|---|---:|---:|"]
    for x in ris["per_asse"]:
        L.append(f"| {x['periodo']} | {x['asse_cloud']} | {n(x['cig'])} | {mld(x['euro_netti'])} |")
    L += ["", "**Cautele.** Gli importi sono valori dei contratti, non spesa pagata in un anno. Nel 2020-2023 i massimali non sono tolti. "
          "«incluso-certo» comprende il datacenter dell'ente, che ha la precisione più bassa (85,7 % degli euro, [cloud in proprio](/rendiconti/cloud-in-proprio/)). "
          "Lo strato S1 (non ICT per CPV e testo) non è nel file: è tutto il resto dei CIG ANAC.", "",
          "**Esempio.** `zcat contratti.csv.gz | awk -F, '$3==\"dal-2024\" && $7==\"incluso-certo\"' | wc -l` conta gli inclusi certi dal 2024.", "",
          "Altre cartelle di dati: [indice dei dati aperti](/dati/)."]
    with open(PAGINA, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
