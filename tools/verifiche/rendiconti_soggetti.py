#!/usr/bin/env python3
"""Rendiconti automatici per soggetto (#86; 0.1, 3/12/2026, PROTOTIPO). NESSUNA RICHIESTA, NESSUN CONTATTO.

Per ogni soggetto di config/rendiconti-soggetti.yaml (società quotate o controllate escluse dall'accesso civico, società
«inclusa con rischio alto» di diniego, in generale chi si sottrae alla trasparenza) scrive un rendiconto generato SOLO dai
dati già nostri, da ripubblicare a ogni giro:

- ambito soggettivo: scheda di config/ambito_soggettivo.yaml (esito, analisi giuridica, rischio di diniego, motivazione,
  catena di controllo, titoli, fonti) e riga di dati/ambito-soggettivo/enti.csv;
- spesa ICT nei dati pubblici: CIG dell'imbuto (BDNCP 2020-2025) con il soggetto come stazione appaltante
  (lavoro/inhouse/cig-cf.csv.gz), stato finale e importo netto (lavoro/imbuto/stati-finali.csv.gz), strato, fornitore cloud,
  giurisdizione, servizio, aggiudicatari e oggetto (lavoro/imbuto/ict.csv);
- pubblicità: CIG in BDNCP, quota sulle piattaforme di pubblicità legale (PVL) e con link (esiti/pvl-link-cig/),
  piattaforme di e-procurement (lavoro/pvl/enti_sistemi.csv), sezione Amministrazione trasparente dichiarata ad ANAC e
  esito della visita (esiti/<data>/acquisizione/l4js-url-at.csv);
- accesso civico: richieste e documenti nella programmazione (esiti/<data>/accesso-civico/programmazione-mensile/enti.csv),
  esito negli scenari del vincolo dei 4 mesi, oppure voci escluse con il motivo (vincolo-4-mesi/esclusi.csv).

Il pagato (SIOPE, BDAP) non c'è: SIOPE copre le amministrazioni, non le società; il valore dei contratti non è spesa.
Uscite: sito/content/rendiconti/soggetti/<slug>.md e _index.md; esiti/<DATA>/rendiconti-soggetti/<slug>.json con gli
sha256 degli ingressi. Uso (server): nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py [DATA]
"""
import collections
import csv
import datetime as dt
import glob
import gzip
import hashlib
import json
import sys
from pathlib import Path

import yaml

R = Path(__file__).resolve().parents[2]
VERSIONE = "0.1"
csv.field_size_limit(10 ** 9)
CFG = R / "config/rendiconti-soggetti.yaml"
AMB = R / "config/ambito_soggettivo.yaml"
AMB_CSV = R / "dati/ambito-soggettivo/enti.csv"
CIGCF = R / "lavoro/inhouse/cig-cf.csv.gz"
STATI = R / "lavoro/imbuto/stati-finali.csv.gz"
ICT = R / "lavoro/imbuto/ict.csv"
PVL_SA = sorted(glob.glob(str(R / "esiti/pvl-link-cig/*/stazione-appaltante.csv")))
PVL_SIS = R / "lavoro/pvl/enti_sistemi.csv"
STATO = {"cloud-certo": "cloud (incluso certo)", "dc-proprio": "datacenter o infrastruttura propria",
         "inhouse-certo": "in-house (incluso certo)", "incerto-s6": "incerto (residuo)", "incerto-marchio": "incerto (marchio)",
         "ict-non-cloud": "ICT non cloud (escluso certo)", "escluso-non-ict": "non ICT (escluso certo)",
         "fuori-misura": "fuori misura (padre di accordo quadro, contato negli attuativi)"}
# stati che entrano nella misura della spesa ICT (strati S3-S6 dell'imbuto); gli altri si mostrano a parte, non sommati
MISURA = {"cloud-certo", "dc-proprio", "inhouse-certo", "incerto-s6", "incerto-marchio", "ict-non-cloud"}
REGISTRO = [("0.1", "3/12/2026", "prototipo generato da `tools/verifiche/rendiconti_soggetti.py` 0.1 (proposta del 3/12/2026, #86)")]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ultimo(data, rel):
    """Il file esiti/<D>/<rel> più recente con D <= data."""
    cc = sorted(p for p in glob.glob(str(R / "esiti/*" / rel)) if Path(p).parts[-1 - len(Path(rel).parts)] <= data)
    return Path(cc[-1]) if cc else None


def mi(x):
    return f"{x / 1e6:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def n(x):
    return f"{x:,}".replace(",", ".")


def cella(s, k=90):
    s = " ".join(str(s or "").split()).replace("|", "/")
    return s if len(s) <= k else s[:k - 1] + "…"


def data_it(s):
    return dt.date.fromisoformat(s).strftime("%-d/%-m/%Y") if s else "—"


def carica(cfs):
    """CIG ICT dell'imbuto per stazione appaltante, con stato finale e dettaglio (streaming: poca memoria)."""
    cig = collections.defaultdict(dict)
    for r in csv.DictReader(gzip.open(CIGCF, "rt", encoding="utf-8")):
        if r["cf_sa"] in cfs:
            cig[r["cig"]] = {"cf": r["cf_sa"], "cf_aggiudicatari": r["cf_aggiudicatari"]}
    for r in csv.DictReader(gzip.open(STATI, "rt", encoding="utf-8")):
        if r["cig"] in cig:
            cig[r["cig"]] |= {"anno": r["anno"], "stato": r["stato"], "livello": r["livello"], "giurisdizione_sf": r["giurisdizione"],
                              "euro_netti": float(r["euro_netti"] or 0), "euro_lordi": float(r["euro_lordi"] or 0)}
    with open(ICT, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["cig"] in cig:
                cig[r["cig"]] |= {k: r[k] for k in ("strato", "sottoclasse", "via", "provider", "giurisdizione", "servizio",
                                                    "cod_cpv", "aggiudicatari", "testo")}
    per = collections.defaultdict(list)
    for c, v in cig.items():
        per[v["cf"]].append(dict(v, cig=c))
    return per


def righe_csv(p, cf, chiave="cf"):
    if not p or not Path(p).exists():
        return []
    with open(p, encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r.get(chiave) == cf]


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    cfg = yaml.safe_load(CFG.read_text(encoding="utf-8"))
    amb = yaml.safe_load(AMB.read_text(encoding="utf-8"))
    schede = amb.get("enti") or {}
    fonti = amb.get("fonti") or {}
    sogg = cfg["soggetti"]
    per = carica({s["cf"] for s in sogg})
    p_prog = ultimo(data, "accesso-civico/programmazione-mensile/enti.csv")
    p_vinc = ultimo(data, "accesso-civico/vincolo-4-mesi/riepilogo.json")
    p_esc = ultimo(data, "accesso-civico/vincolo-4-mesi/esclusi.csv")
    p_at = ultimo(data, "acquisizione/l4js-url-at.csv")
    vinc = json.loads(p_vinc.read_text(encoding="utf-8")) if p_vinc else {}
    esiti_vinc = {x["cf"]: x for x in (vinc.get("criticita") or {}).get("analisi_giuridica", []) + (vinc.get("criticita") or {}).get("coda_lunga", [])}
    ingressi = {str(p.relative_to(R)): sha(p) for p in [CFG, AMB, AMB_CSV, CIGCF, STATI, ICT, PVL_SIS] + [Path(x) for x in PVL_SA[-1:]]
                + [x for x in (p_prog, p_vinc, p_esc, p_at) if x]}
    dsito = R / "sito/content/rendiconti/soggetti"
    dsito.mkdir(parents=True, exist_ok=True)
    desiti = R / f"esiti/{data}/rendiconti-soggetti"
    desiti.mkdir(parents=True, exist_ok=True)
    indice = []
    for s in sogg:
        cf, slug = s["cf"], s["slug"]
        sc = schede.get(cf) or {}
        ag = sc.get("analisi_giuridica") or {}
        ar = (righe_csv(AMB_CSV, cf) or [{}])[0]
        tutti = sorted(per.get(cf, []), key=lambda x: -x.get("euro_netti", 0))
        cc = [x for x in tutti if x.get("stato") in MISURA]
        fuori = [x for x in tutti if x.get("stato") not in MISURA]
        nome = sc.get("denominazione") or ar.get("denominazione") or cf
        tot = sum(x.get("euro_netti", 0) for x in cc)
        per_anno = collections.defaultdict(lambda: [0, 0.0])
        per_stato = collections.defaultdict(lambda: [0, 0.0])
        per_giur = collections.defaultdict(lambda: [0, 0.0])
        per_prov = collections.defaultdict(lambda: [0, 0.0])
        per_agg = collections.defaultdict(lambda: [0, 0.0])
        for x in tutti:
            d, k = per_stato, STATO.get(x.get("stato"), x.get("stato") or "senza stato")
            d[k][0] += 1
            d[k][1] += x.get("euro_netti", 0)
        for x in cc:
            e = x.get("euro_netti", 0)
            per_anno[x.get("anno", "?")][0] += 1
            per_anno[x.get("anno", "?")][1] += e
            if x.get("stato") == "cloud-certo":
                g = x.get("giurisdizione_sf") or x.get("giurisdizione") or "non attribuita"
                per_giur[g][0] += 1
                per_giur[g][1] += e
                p = x.get("provider") or "non attribuito"
                per_prov[p][0] += 1
                per_prov[p][1] += e
            a = (x.get("aggiudicatari") or "").strip() or "non indicato in BDNCP"
            per_agg[a][0] += 1
            per_agg[a][1] += e
        pvl = next(iter(righe_csv(PVL_SA[-1] if PVL_SA else None, cf, "cf_ente")), {})
        sis = sorted(righe_csv(PVL_SIS, cf, "cf_ente"), key=lambda r: -int(r["n_cig"] or 0))[:5]
        at = next(iter(righe_csv(p_at, cf)), {})
        prog = next(iter(righe_csv(p_prog, cf)), {})
        esc = next(iter(righe_csv(p_esc, cf)), {})
        ev = (esiti_vinc.get(cf) or {}).get("esiti") or {}
        dati = {"formato": "spesaict.rendiconto-soggetto/1", "versione": VERSIONE, "data": data, "cf": cf, "slug": slug,
                "denominazione": nome, "perche": s.get("perche", ""), "ambito": {"esito": sc.get("esito") or ar.get("esito"),
                "tipo": sc.get("tipo"), "analisi_giuridica": ag, "livello": sc.get("livello")},
                "cig_ict": len(cc), "importo_netto": round(tot), "cig_fuori_misura": len(fuori),
                "importo_fuori_misura": round(sum(x.get("euro_netti", 0) for x in fuori)), "per_anno": per_anno, "per_stato": per_stato,
                "per_giurisdizione_cloud": per_giur, "per_provider": per_prov, "pvl": pvl, "at": {k: at.get(k) for k in ("at_url_dichiarato", "http", "classe", "esito_l4js")},
                "aggiudicatari": [[k, v[0], round(v[1])] for k, v in sorted(per_agg.items(), key=lambda kv: -kv[1][1])[:20]],
                "accesso_civico": {"programmazione": prog, "esclusione": esc, "scenari": ev}, "ingressi": ingressi}
        (desiti / f"{slug}.json").write_text(json.dumps(dati, ensure_ascii=False, indent=1, default=list) + "\n", encoding="utf-8")
        o = []
        w = o.append
        concl = {"inclusa-rischio-alto": "inclusa nell'accesso civico, con rischio alto di diniego", "esclusa": "esclusa dall'accesso civico",
                 "inclusa": "inclusa nell'accesso civico"}.get(ag.get("conclusione"), ag.get("conclusione") or sc.get("esito") or ar.get("esito") or "non classificata")
        w(f'''---
title: "Rendiconto automatico: {nome}"
date: {data}
description: "Rendiconto generato in automatico dai dati del progetto su {nome} (codice fiscale {cf}): ambito dell'accesso civico, contratti ICT in BDNCP e loro stato cloud, aggiudicatari, pubblicità su PVL e Amministrazione trasparente, posto nelle campagne. Prototipo {VERSIONE}, ripubblicato a ogni giro."
---

**Rendiconto automatico, prototipo {VERSIONE}, dati al {data_it(data)}** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86) · generato da `tools/verifiche/rendiconti_soggetti.py`: **nessun testo scritto a mano** oltre al motivo della scheda in `config/rendiconti-soggetti.yaml`. Nessuna richiesta è stata inviata al soggetto.

**Perché questo rendiconto.** {s.get("perche", "")}. Quando l'accesso civico non si applica o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene solo dai dati pubblici: qui sono raccolti tutti quelli che il progetto ha già.

Legenda: **[V]** misurato da noi sui dati del mirror, con il comando per rifarlo; **[R]** riferito da una fonte, da verificare; **[S]** stima o interpretazione.

## 1. Ambito soggettivo dell'accesso civico

- **Esito dell'analisi del progetto:** {concl}{f" (rischio di diniego: {ag.get('rischio_diniego')})" if ag.get('rischio_diniego') not in (None, '-') else ""}; analisi da revisione legale, non un parere ([rendiconto]({ag.get('rendiconto') or '/progetto/ambito-soggettivo-accesso-civico/'})).
- **Tipo:** {sc.get("tipo") or ar.get("tipo") or "—"}; base giuridica: {ar.get("base_giuridica") or "—"}; livello della scheda: {sc.get("livello") or ar.get("livello") or "—"}.
- **Motivo:** {cella(sc.get("motivazione") or ar.get("motivazione"), 900)}
- **Nota dell'analisi giuridica:** {cella(ag.get("nota"), 600) or "—"}''')
        if sc.get("catena"):
            w("- **Catena di controllo:** " + "; ".join(f"{c.get('socio')} {c.get('quota')} (fonte {c.get('fonte')})" for c in sc["catena"]))
        if sc.get("controllo"):
            w(f"- **Controllo:** {sc['controllo'].get('testo')} [{sc['controllo'].get('livello')}]")
        tt = sc.get("titoli") or []
        if tt:
            w("\n| titolo (ISIN) | emissione | scadenza | mercato | in circolazione | entro il termine | livello |\n|---|---|---|---|---|---|---|")
            for t in tt:
                w(f"| {t.get('isin')} | {t.get('emissione')} | {t.get('scadenza')} | {t.get('mercato') or '—'} | {'sì' if t.get('in_circolazione') else 'no'} | {'sì' if t.get('entro_termine') else 'no'} | {t.get('livello')} |")
        ff = sc.get("fonti") or []
        if ff:
            w("\nFonti della scheda: " + "; ".join(f"`{f}`" + (f" ({cella((fonti.get(f) or {}).get('titolo') if isinstance(fonti.get(f), dict) else fonti.get(f), 120)})" if fonti.get(f) else "") for f in ff)
              + f". Schede con ISIN e prove: [società con obbligazioni quotate](/progetto/societa-quotate-obbligazioni/#{sc.get('slug', slug)}).")
        w(f"""
## 2. Contratti ICT in BDNCP e stato cloud [V]

Contratti (CIG) dal 2020 dell'universo ICT dell'[imbuto](/rendiconti/imbuto-dove-siamo/) con il soggetto come stazione appaltante, negli stati che entrano nella misura della spesa ICT (cloud, datacenter propri, in-house, incerti, ICT non cloud): **{n(len(cc))} CIG, {mi(tot)} M€** di valore dei contratti al netto dei tetti degli accordi quadro (non è spesa pagata: in media il valore dei CIG è circa 3,5 volte il pagato annuo). Fuori dalla misura, non sommati: {n(len(fuori))} CIG per {mi(sum(x.get("euro_netti", 0) for x in fuori))} M€ (padri di accordo quadro, contati negli attuativi, anche non ICT, e contratti non ICT).

| anno | CIG | M€ |
|---|---|---|""")
        for k in sorted(per_anno):
            w(f"| {k} | {n(per_anno[k][0])} | {mi(per_anno[k][1])} |")
        w("\n| stato nell'imbuto (tutti i CIG, anche fuori misura) | CIG | M€ |\n|---|---|---|")
        for k, v in sorted(per_stato.items(), key=lambda kv: -kv[1][1]):
            w(f"| {k} | {n(v[0])} | {mi(v[1])} |")
        if per_giur:
            w("\n**Cloud incluso certo, per giurisdizione del prodotto** (IT / UE / extra-UE):\n\n| giurisdizione | CIG | M€ |\n|---|---|---|")
            for k, v in sorted(per_giur.items(), key=lambda kv: -kv[1][1]):
                w(f"| {k} | {n(v[0])} | {mi(v[1])} |")
            w("\n| fornitore cloud attribuito | CIG | M€ |\n|---|---|---|")
            for k, v in sorted(per_prov.items(), key=lambda kv: -kv[1][1])[:10]:
                w(f"| {cella(k, 60)} | {n(v[0])} | {mi(v[1])} |")
        else:
            w("\nNessun CIG del soggetto è «cloud incluso certo» nell'imbuto: la giurisdizione non è attribuita.")
        w("\n**I 15 contratti di importo maggiore nella misura:**\n\n| CIG | anno | oggetto | aggiudicatari | stato | M€ |\n|---|---|---|---|---|---|")
        for x in cc[:15]:
            w(f"| {x['cig']} | {x.get('anno', '')} | {cella(x.get('testo'), 80)} | {cella(x.get('aggiudicatari'), 50)} | {STATO.get(x.get('stato'), x.get('stato', ''))}{(' ' + x.get('giurisdizione_sf')) if x.get('giurisdizione_sf') else ''} | {mi(x.get('euro_netti', 0))} |")
        w("\n**Aggiudicatari per importo nella misura** (i primi 10, come scritti in BDNCP):\n\n| aggiudicatari | CIG | M€ |\n|---|---|---|")
        for k, v in sorted(per_agg.items(), key=lambda kv: -kv[1][1])[:10]:
            w(f"| {cella(k, 80)} | {n(v[0])} | {mi(v[1])} |")
        w("\n## 3. Pubblicità degli atti [V]\n")
        if pvl:
            w(f"- **Piattaforme di pubblicità legale (PVL):** {n(int(pvl['cig']))} CIG del soggetto in BDNCP (tutti i settori), {n(int(pvl['in_pvl']))} ({pvl['pct_in_pvl'].replace('.', ',')} %) con una scheda sulle PVL, {n(int(pvl['con_link']))} ({pvl['pct_link'].replace('.', ',')} %) con il link agli atti; per importo, {pvl['pct_importo_link'].replace('.', ',')} % con link ([sistemi e documenti](/progetto/sistemi-documenti/), esiti `esiti/pvl-link-cig/`).")
        else:
            w("- **PVL:** il soggetto non compare nella misura delle piattaforme di pubblicità legale.")
        if sis:
            w("- **Piattaforme di e-procurement dichiarate nei link:** " + "; ".join(f"{r['dominio']} ({n(int(r['n_cig']))} CIG)" for r in sis) + ".")
        if at:
            w(f"- **Amministrazione o Società trasparente:** URL dichiarato ad ANAC `{at.get('at_url_dichiarato') or '—'}`, risposta HTTP {at.get('http') or '—'}, esito della visita {at.get('esito_l4js') or at.get('classe') or '—'} (`{p_at.relative_to(R)}`).")
        w("\n## 4. Accesso civico: posto nelle campagne\n")
        if prog:
            w(f"- **Programmazione attuale** (prima richiesta singola, poi una al mese): {prog['richieste']} richieste, {n(int(prog['documenti']))} documenti, campagne {prog['campagne']}, dal {data_it(prog['prima'])} al {data_it(prog['ultima'])} ([campagne](/progetto/campagne-accesso-civico-ict/)).")
            if ev:
                w("- **Negli scenari del [vincolo dei 4 mesi](/progetto/campagne-accesso-civico-ict/#vincolo-4-mesi)** (richieste, documenti della richiesta più pesante, mese dell'ultima, CIG solo nell'elenco o rinviati): "
                  + "; ".join(f"{k}: {v['richieste']} richieste, max {v['max_doc']} documenti, mese {v['mese_finale']}"
                              + (f", {v['cig_solo_elenco']} CIG solo nell'elenco" if v.get('cig_solo_elenco') else "")
                              + (f", {v['cig_rinviati']} CIG rinviati" if v.get('cig_rinviati') else "") for k, v in ev.items()) + ".")
        elif esc:
            w(f"- **Nessuna richiesta:** {n(int(esc['voci']))} voci delle campagne ({esc['campagne']}) escluse per «{esc['motivo']}», {mi(float(esc['importo']))} M€. L'esclusione è registrata come problema ([R93](/progetto/raccomandazioni/)); la via alternativa è l'accesso civico verso l'amministrazione vigilante o affidante, per i documenti che detiene.")
        else:
            w("- Il soggetto non compare nelle campagne.")
        w(f"""
## 5. Limiti

- Universo ICT e stati dell'imbuto 0.3.4: la precisione degli inclusi certi è misurata solo su campione; gli «incerti» sono il lavoro delle campagne.
- Il pagato non c'è: SIOPE copre le amministrazioni, non le società; i bilanci non separano la spesa ICT.
- Aggiudicatari e oggetti sono quelli scritti in BDNCP, senza correzioni.
- Rendiconto **automatico**: i numeri cambiano a ogni giro; le versioni precedenti restano nella storia di git.

## 6. Come si rifà

```console
nice .venv/bin/python tools/verifiche/rendiconti_soggetti.py {data}
```

Ingressi con sha256 in `esiti/{data}/rendiconti-soggetti/{slug}.json`: {', '.join(f'`{k}`' for k in ingressi)}.

## Registro delle revisioni

| versione | data | modifica |
|---|---|---|""")
        for v in REGISTRO:
            w(f"| {v[0]} | {v[1]} | {v[2]} |")
        (dsito / f"{slug}.md").write_text("\n".join(o) + "\n", encoding="utf-8")
        indice.append((slug, nome, concl, len(cc), tot))
        print(f"{slug}: {len(cc)} CIG, {mi(tot)} M€, ambito {concl}")
    o = [f'''---
title: "Rendiconti automatici per soggetto"
date: {data}
description: "Per i soggetti che si sottraggono alla trasparenza (società escluse dall'accesso civico o con rischio alto di diniego) un rendiconto generato in automatico dai dati già del progetto e ripubblicato a ogni giro. Prototipo {VERSIONE}."
---

**Prototipo {VERSIONE} del {data_it(data)}** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86), estensione in [#90](https://github.com/mxmap-it/analisi-spesa-ict/issues/90) · proposta per Fabio. Quando l'accesso civico non si applica (società quotate e loro controllate) o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene dai dati pubblici. Ogni rendiconto è generato da `tools/verifiche/rendiconti_soggetti.py` con l'elenco in `config/rendiconti-soggetti.yaml` e non contiene testo scritto a mano.

| soggetto | ambito dell'accesso civico | CIG ICT | M€ |
|---|---|---|---|''']
    for slug, nome, concl, k, tot in indice:
        o.append(f"| [{nome}](/rendiconti/soggetti/{slug}/) | {concl} | {n(k)} | {mi(tot)} |")
    (dsito / "_index.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("uscite in", dsito.relative_to(R), "e", desiti.relative_to(R))


if __name__ == "__main__":
    main()
