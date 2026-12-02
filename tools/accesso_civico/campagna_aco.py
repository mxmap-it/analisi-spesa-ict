#!/usr/bin/env python3
"""Campagna su Accesso Civico Online da un elenco dell'osservatorio (#86, versione 0.4, 2/12/2026). NESSUN INVIO.

Da un elenco di enti prodotto qui (persistenti.json dell'indisponibilità, o un CSV con `cf` o `codice_ipa`)
costruisce la campagna (oggetto, testo, righe) e la crea su un'istanza di Accesso Civico Online via API privata,
FERMANDOSI alla prova a secco: crea, carica le righe, esegue la prova e scarica i PDF di prova. Approvazione e
invio non esistono via API (API-R22 di Accesso Civico Online) e spettano a Fabio.

Configurazione da ambiente: ACO_URL (default http://127.0.0.1:8000), ACO_TOKEN (obbligatorio), ACO_CASELLA
(facoltativa: indirizzo della casella PEC del richiedente sull'istanza).

Uso:
  campagna_aco.py esiti/2026-11-30/indisponibilita/persistenti.json [--oggetto "sezione AT"] [--limite 20]
                  [--codice at-irraggiungibili-2026-12] [--pdf 5] [--solo-costruisci]
  campagna_aco.py enti.csv --documento "Registro degli accessi 2025" ...

Uscite in lavoro/accesso-civico/aco/<codice>/: campagna.json (ciò che si manda), risposta-enti.json, prova.json,
pdf/<codice_ipa>.pdf. Codice e IndicePA (amministrazioni.txt nel mirror) sono riusati da elenco_mancanti.py.
Ripartibile: se la campagna esiste ed è ancora in bozza o prova a secco, ricarica le righe e rifà la prova.

0.3 (2/12/2026): campagne sulla spesa ICT da config/accesso-civico/campagne/cmp-ict-*.yaml (decisione di Fabio del
2/12: solo spesa ICT). Con --campagna e --sotto le righe vengono da tools/verifiche/campagne_accesso_civico_ict.py
(stesse richieste dei numeri pubblicati): un giro alla volta (--giro, default 1), perché in Accesso Civico Online un
ente compare una volta per campagna; codice ACO dal campo `aco.codice` (es. ict-c-c1-centrali-g1), tipo generalizzato,
variabili della pratica dal blocco `modello_richiesta` (categoria, documenti_esclusi, ripiego_motivi_ostativi, periodo).
  campagna_aco.py --campagna cmp-ict-c-psn-progetti --sotto c1-centrali [--giro 1] [--limite 20] [--pdf 5] [--solo-costruisci]

0.4 (2/12/2026, decisione di Fabio: prima richiesta singola, poi una al mese; `programmazione_mensile` del programma):
--singola costruisce la campagna delle richieste singole di una campagna ICT (codice ict-<lettera>-singola: per ogni ente
la cui prima richiesta cade in quella campagna, un solo documento di un solo contratto, scelto come in
tools/verifiche/programmazione_mensile_aco.py), con i limiti di Accesso Civico Online `richiesta_singola` e
`giorni_fra_richieste_per_ente` = 30 (CAM-R04c). Le campagne dei giri hanno `prima_richiesta_singola` e lo stesso
intervallo (CAM-R04d); nel giro 1 l'ente della singola riceve il resto, senza il documento già chiesto.
  campagna_aco.py --campagna cmp-ict-d-contratti-incerti --singola [--limite 20] [--solo-costruisci]

Testo proposto per l'uso precedente, AT non raggiungibile (superato dalla decisione del 2/12: campagne solo ICT): accesso civico SEMPLICE (art. 5 c. 1 d.lgs. 33/2013) per la
pubblicazione dei dati obbligatori non consultabili perché la sezione «Amministrazione trasparente» non risponde.
"""
import argparse
import csv
import datetime
import json
import os
import sys
from pathlib import Path

import requests

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from elenco_mancanti import indicepa  # noqa: E402  (riuso: cf -> codice IPA, denominazione, PEC)

MAX_DOCUMENTI = 5  # Accesso Civico Online: al massimo 5 documenti per pratica (CAM-R04)
DOC_AT = ("Dati e documenti di pubblicazione obbligatoria della sezione «Amministrazione trasparente» "
          "(art. 9 d.lgs. 33/2013), in particolare i dati sui contratti pubblici di lavori, servizi e forniture "
          "(art. 37); la sezione{url} non risulta raggiungibile dal {prima} al {ultima} ({prove} prove in {giorni} giorni)")
DOC_HOME = ("Dati e documenti di pubblicazione obbligatoria della sezione «Amministrazione trasparente» "
            "(art. 9 d.lgs. 33/2013), in particolare i dati sui contratti pubblici (art. 37): il sito istituzionale{url} "
            "non risulta raggiungibile e la sezione non è individuabile dal {prima} al {ultima} ({prove} prove in {giorni} giorni)")


def _data(s):
    """AAAA-MM-GG (anche con l'ora dopo) -> GG/MM/AAAA; altro formato -> None (riga scartata con motivo)."""
    try:
        return datetime.date.fromisoformat((s or "")[:10]).strftime("%d/%m/%Y")
    except ValueError:
        return None


def enti_da_persistenti(p: Path, oggetto: str | None):
    """persistenti.json (elenco dei cf) + persistenti.csv accanto (dettaglio per cf)."""
    d = json.loads(p.read_text(encoding="utf-8"))
    det = {}
    c = p.with_suffix(".csv")
    if c.exists():
        det = {r["cf"]: r for r in csv.DictReader(open(c, encoding="utf-8"))}
    else:  # senza il dettaglio non c'è periodo né URL: ogni ente resta senza documento, salvo --documento
        print(f"ATTENZIONE: {c.name} assente accanto a {p.name}: senza --documento tutti gli enti saranno scartati",
              file=sys.stderr)
    out = []
    for cf in d["cf"]:
        r = det.get(cf, {"cf": cf})
        if oggetto and r.get("oggetto") != oggetto:
            continue
        out.append(r)
    return out, {"fonte": str(p.relative_to(R)) if p.is_relative_to(R) else str(p), "giro": d.get("giro"),
                 "versione": d.get("versione")}


def enti_da_csv(p: Path):
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))), {"fonte": str(p)}


def documento(r: dict) -> str:
    """Testo del documento chiesto; vuoto se mancano o non sono date valide `prima` e `ultima`."""
    prima, ultima = _data(r.get("prima")), _data(r.get("ultima"))
    if not prima or not ultima:
        return ""
    modello = DOC_HOME if r.get("oggetto", "").startswith("home") else DOC_AT
    url = r.get("at_url") if not r.get("oggetto", "").startswith("home") else r.get("sito_ipa")
    return modello.format(url=f" ({url})" if url else "", prima=prima, ultima=ultima,
                          prove=r.get("prove", "?"), giorni=r.get("giorni", "?"))


def costruisci(enti: list[dict], origine: dict, *, codice: str, documenti_comuni: list[str], limite: int | None):
    ipa = indicepa()
    righe, scartati = [], []
    for r in enti:
        ci = (r.get("codice_ipa") or "").strip()
        if not ci:
            x = ipa.get((r.get("cf") or "").strip())
            if x is None:
                scartati.append({"cf": r.get("cf"), "motivo": "cf non in IndicePA"})
                continue
            if not x["pec"]:
                scartati.append({"cf": r.get("cf"), "codice_ipa": x["codice_ipa"], "motivo": "senza PEC in IndicePA"})
                continue
            ci = x["codice_ipa"]
        docs = [d for d in [documento(r), *documenti_comuni] if d][:MAX_DOCUMENTI]
        if not docs:
            scartati.append({"cf": r.get("cf"), "codice_ipa": ci,
                             "motivo": "nessun documento (periodo assente o data non AAAA-MM-GG, nessun --documento)"})
            continue
        righe.append({"codice_ipa": ci, "documenti": docs, "cf": r.get("cf", ""),
                      "denominazione": r.get("denominazione", "")})
        if limite and len(righe) >= limite:
            break
    oggi = datetime.date.today().isoformat()
    return {
        "formato": "spesaict.campagna-aco/1", "creata": oggi, "origine": origine,
        "campagna": {"codice": codice, "titolo": "Amministrazione trasparente non raggiungibile: richiesta di pubblicazione",
                     "tipo": "semplice", "pubblica": False, "ident_esterno": f"analisi-spesa-ict:{codice}",
                     "descrizione": ("Enti la cui sezione «Amministrazione trasparente» risulta persistentemente "
                                     "non raggiungibile dal monitoraggio di analisi-spesa-ict (da due origini, per "
                                     "almeno 7 giorni). Si chiede la pubblicazione dei dati obbligatori. "
                                     "Proposta per Fabio: testo e perimetro da approvare.")},
        "righe": righe, "scartati": scartati,
    }


def _limiti_mensili(prog, singola: bool) -> dict:
    """Limiti di campagna di Accesso Civico Online per la programmazione mensile (CAM-R04c, CAM-R04d)."""
    pm = prog.get("programmazione_mensile") or {}
    if not pm.get("prima_richiesta_singola"):
        return {}
    return {"richiesta_singola" if singola else "prima_richiesta_singola": True,
            "giorni_fra_richieste_per_ente": int(pm["intervallo_giorni_per_ente"])}


def costruisci_ict(campagna: str, sotto: str | None, giro: int, limite: int | None, singola: bool = False):
    """Richieste di un giro di una sotto-campagna ICT (o le richieste singole di una campagna, con `singola`), dalle stesse
    funzioni che producono i numeri della pagina."""
    sys.path.insert(0, str(R / "tools/verifiche"))
    import campagne_accesso_civico_ict as cai  # noqa: E402
    import programmazione_mensile_aco as pma  # noqa: E402
    prog = cai.programma()
    camps = cai.campagne(prog)
    c = next((x for x in camps if x["id"] == campagna), None) or sys.exit(f"campagna {campagna} non trovata")
    if not singola and sotto not in {s_["id"] for s_ in c["sotto_campagne"]}:
        sys.exit(f"sotto-campagna {sotto} non in {campagna}")
    richieste, scarti, conti, ingressi, _, _ = cai.costruisci(prog, camps)
    mensile = bool((prog.get("programmazione_mensile") or {}).get("prima_richiesta_singola"))
    seq = pma.sequenze(richieste, prog) if mensile else {}
    m = c["modello_richiesta"]
    var = {"categoria": m["categoria"], "documenti_esclusi": "; ".join(m["documenti_esclusi"]),
           "ripiego_motivi_ostativi": m["ripiego_motivi_ostativi"], "periodo": m.get("periodo", "")}
    if singola:
        if not mensile:
            sys.exit("--singola richiede programmazione_mensile.prima_richiesta_singola: true nel programma")
        ss = sorted((s_[0] for s_ in seq.values() if s_[0]["campagna"] == campagna), key=lambda x: -x["importo"])
        if limite:
            ss = ss[:limite]
        codice = f"ict-{c['lettera'].lower()}-singola"
        return {
            "formato": "spesaict.campagna-aco/1", "creata": datetime.date.today().isoformat(),
            "origine": {"campagna": campagna, "file": c["_file"], "singola": True, "ingressi": ingressi,
                        "regola": prog["programmazione_mensile"]["regola_primo_documento"]},
            "campagna": {"codice": codice, "titolo": f"{c['titolo']} - richiesta singola"[:200],
                         "tipo": c["aco"].get("tipo", "generalizzato"), "pubblica": bool(c["aco"].get("pubblica")),
                         "ident_esterno": f"analisi-spesa-ict:{campagna}:singola",
                         "limiti": _limiti_mensili(prog, True),
                         "descrizione": (c["scopo"] + " Prima richiesta all'ente: un solo documento. "
                                         "Proposta per Fabio: testo e perimetro da approvare.")[:2000]},
            "righe": [{"codice_ipa": x["codice_ipa"], "documenti": [x["testo"]], "cf": x["cf"], "denominazione": x["ente"],
                       "cig": [x["cig"]] if x["cig"] else [], **var} for x in ss],
            "scartati": [s_ for s_ in scarti if s_["campagna"] == campagna],
        }
    rr = [x for x in richieste if x["campagna"] == campagna and x["sotto"] == sotto and x["giro"] == giro]
    if mensile:  # il giro che ha dato la singola manda il resto; se non resta nulla l'ente esce dal giro
        primo = {cf: s_[0] for cf, s_ in seq.items()}
        rr2 = []
        for x in rr:
            p = primo.get(x["cf"])
            if p and p["campagna"] == campagna and p["sotto"] == sotto and p["giro_origine"] == giro:
                if not x["resto_documenti"]:
                    continue
                x = dict(x, documenti=x["resto_documenti"])
            rr2.append(x)
        rr = rr2
    rr.sort(key=lambda x: -x["importo"])
    if limite:
        rr = rr[:limite]
    st = next(s_ for s_ in c["sotto_campagne"] if s_["id"] == sotto)
    codice = c["aco"]["codice"].format(sotto=sotto, giro=giro)
    return {
        "formato": "spesaict.campagna-aco/1", "creata": datetime.date.today().isoformat(),
        "origine": {"campagna": campagna, "file": c["_file"], "sotto": sotto, "giro": giro, "ingressi": ingressi},
        "campagna": {"codice": codice, "titolo": f"{c['titolo']} - {st['titolo']} (giro {giro})"[:200],
                     "tipo": c["aco"].get("tipo", "generalizzato"), "pubblica": bool(c["aco"].get("pubblica")),
                     "ident_esterno": f"analisi-spesa-ict:{campagna}:{sotto}:g{giro}",
                     **({"limiti": _limiti_mensili(prog, False)} if mensile else {}),
                     "descrizione": (c["scopo"] + " Proposta per Fabio: testo e perimetro da approvare.")[:2000]},
        "righe": [{"codice_ipa": x["codice_ipa"], "documenti": x["documenti"], "cf": x["cf"], "denominazione": x["ente"],
                   "cig": x["cig"], **var} for x in rr],
        "scartati": [s_ for s_ in scarti if s_["campagna"] == campagna],
    }


class Aco:
    """Client minimo su requests (già nella .venv di questo progetto). Il client ufficiale `aco.client` (httpx) sta
    nel pacchetto accessociviconline, che non è una dipendenza qui: venv diverse; si usano gli stessi indirizzi API."""
    def __init__(self, url, token):
        self.s = requests.Session()
        self.s.headers["Authorization"] = f"Bearer {token}"
        self.b = url.rstrip("/") + "/api/v1"

    def __call__(self, metodo, percorso, ok=(200, 201), **kw):
        r = self.s.request(metodo, self.b + percorso, timeout=120, **kw)
        if r.status_code not in ok:
            raise SystemExit(f"{metodo} {percorso}: {r.status_code} {r.text[:500]}")
        return r


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("elenco", type=Path, nargs="?")
    a.add_argument("--campagna", help="campagna ICT (config/accesso-civico/campagne/<id>.yaml)")
    a.add_argument("--sotto", help="sotto-campagna (con --campagna)")
    a.add_argument("--giro", type=int, default=1, help="giro (con --campagna): 1 = primi 10 CIG per ente")
    a.add_argument("--singola", action="store_true", help="con --campagna: le richieste singole (prima richiesta all'ente)")
    a.add_argument("--oggetto", help="solo persistenti con questo oggetto (es. «sezione AT»)")
    a.add_argument("--limite", type=int)
    a.add_argument("--codice", default=f"at-irraggiungibili-{datetime.date.today():%Y-%m}")
    a.add_argument("--documento", action="append", default=[], help="documento comune a tutti gli enti (ripetibile)")
    a.add_argument("--pdf", type=int, default=5, help="quanti PDF di prova scaricare (0 = nessuno, -1 = tutti)")
    a.add_argument("--solo-costruisci", action="store_true", help="scrive campagna.json senza chiamare l'API")
    x = a.parse_args()

    if x.campagna:
        if not x.sotto and not x.singola:
            sys.exit("--campagna richiede --sotto o --singola")
        c = costruisci_ict(x.campagna, x.sotto, x.giro, x.limite, x.singola)
    else:
        if not x.elenco:
            sys.exit("serve un elenco oppure --campagna/--sotto")
        p = x.elenco if x.elenco.is_absolute() else (Path.cwd() / x.elenco)
        enti, origine = enti_da_persistenti(p, x.oggetto) if p.suffix == ".json" else enti_da_csv(p)
        c = costruisci(enti, origine, codice=x.codice, documenti_comuni=x.documento, limite=x.limite)
    out = R / "lavoro/accesso-civico/aco" / c["campagna"]["codice"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "campagna.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"campagna costruita: {len(c['righe'])} enti, {len(c['scartati'])} scartati -> {out / 'campagna.json'}")
    motivi = {}
    for s_ in c["scartati"]:
        motivi[s_["motivo"]] = motivi.get(s_["motivo"], 0) + 1
    for m, n in sorted(motivi.items(), key=lambda t: -t[1]):
        print(f"  scartati per «{m}»: {n}")
    if x.solo_costruisci:
        return
    token = os.environ.get("ACO_TOKEN") or sys.exit("ACO_TOKEN mancante")
    aco = Aco(os.environ.get("ACO_URL", "http://127.0.0.1:8000"), token)

    cod = c["campagna"]["codice"]
    r = aco("GET", f"/campagne/{cod}", ok=(200, 404))
    if r.status_code == 404:
        campi = dict(c["campagna"])
        if os.environ.get("ACO_CASELLA"):
            campi["casella"] = os.environ["ACO_CASELLA"]
        aco("POST", "/campagne", json=campi)
    elif r.json()["stato"] not in ("bozza", "prova_a_secco"):
        sys.exit(f"campagna {cod} già in stato {r.json()['stato']}: non si tocca")
    # colonne in più = variabili della pratica (API ACO); cf, denominazione e cig restano solo in campagna.json
    righe = [{k: v for k, v in e.items() if k not in ("cf", "denominazione", "cig")} for e in c["righe"]]
    ris = aco("POST", f"/campagne/{cod}/enti", json={"righe": righe}).json()
    (out / "risposta-enti.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1), encoding="utf-8")
    prova = aco("POST", f"/campagne/{cod}/prova").json()
    (out / "prova.json").write_text(json.dumps(prova, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"righe accettate {ris['righe_accettate']}, scartate {len(ris['scartate'])}; prova a secco: "
          f"{prova['esito']} {prova['errori'] or ''} ({prova['prima_data']} -> {prova['ultima_data']})")
    if prova["esito"] == "ok" and x.pdf:
        (out / "pdf").mkdir(exist_ok=True)
        cal = prova["calendario"] if x.pdf < 0 else prova["calendario"][:x.pdf]
        for e in cal:
            pdf = aco("GET", f"/campagne/{cod}/prova/{e['codice_ipa']}.pdf").content
            (out / "pdf" / f"{e['codice_ipa']}.pdf").write_bytes(pdf)
        print(f"{len(cal)} PDF di prova in {out / 'pdf'}")
    print("STOP: approvazione e invio spettano a Fabio (web o `aco campagna approva`).")


if __name__ == "__main__":
    main()
