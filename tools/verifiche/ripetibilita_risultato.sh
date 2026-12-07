#!/usr/bin/env bash
# Prova di ripetibilità del risultato parziale da clone pulito (#78, 7/12/2026), complementare a ripetibilita.sh
# (catena ANAC fino a ict.csv, 19/11) e clone_pulito_fonti.sh (fonti e società ICT pubbliche, 20/11).
# 1. clona il repository (solo ciò che è in git, commit corrente) in lavoro/ripetibilita-risultato/<data>/repo e collega
#    l'archivio del server (append-only, content-addressed: si legge soltanto) e la .venv;
# 2. ripristina gli ingressi di lavoro/ dal registro config/ingressi-lavoro.yaml (git e archivio, con sha256): ict.csv
#    0.3.4, codici fiscali, residuo L0-L6, PNRR; lo stato finale NON si ripristina: si rifà al passo 3 e si confronta;
# 3. rifà la catena del risultato parziale e confronta ogni uscita con quella pubblicata (sha256 dei byte; per i .gz
#    anche il contenuto decompresso):
#      perimetro_via6.py -> imbuto_spostamenti.py (stato finale) -> incerti_fuori_elenco.py ->
#      campagne_accesso_civico_ict.py -> risultato_parziale.py -> dati_aperti_risultato.py
#    L3, L4 e via 6 sono letture di un modello linguistico: si rileggono dagli esiti versionati, non si rifanno.
# Uso (sul server, come mxmap.it, un job pesante alla volta; ~15-30 minuti, poca memoria):
#   tools/verifiche/ripetibilita_risultato.sh [AAAA-MM-GG degli esiti da confrontare, default 2026-12-07]
# Esito: lavoro/ripetibilita-risultato/<oggi>/esito.txt, copiato in esiti/<oggi>/ripetibilita-risultato/esito.txt
set -u
O=$(cd "$(dirname "$0")/../.." && pwd)
GIORNO=${1:-2026-12-07}
DATA=${RIP_DATA:-$(date +%F)}
D=$O/lavoro/ripetibilita-risultato/$DATA
E=$D/esito.txt
rm -rf "$D/repo"; mkdir -p "$D"
: > "$E"
riga() { echo "$*" | tee -a "$E"; }
riga "prova di ripetibilità del risultato parziale da clone pulito, $(date -Is), commit $(git -C "$O" rev-parse --short HEAD), esiti del $GIORNO"
git clone -q "$O" "$D/repo" || exit 1
cd "$D/repo"
ln -s "$O/archivio" archivio
ln -s "$O/.venv" .venv
PY=.venv/bin/python
N="nice -n 15 ionice -c3"

riga "== 2. ingressi di lavoro/ dal registro"
$N $PY tools/ingressi_lavoro.py ripristina > "$D/ripristina.log" 2>&1
grep -E "ripristinato|MANCA|DIVERSO" "$D/ripristina.log" | sed 's#^MANCA lavoro/cig_completo#non serve a questa catena: lavoro/cig_completo#' | tee -a "$E"
rm -f lavoro/imbuto/stati-finali.csv.gz   # si rifà, non si ripristina
for f in lavoro/imbuto/ict.csv lavoro/inhouse/cig-cf.csv.gz lavoro/residuo-s6/ingresso.csv; do
  [ -s "$f" ] && riga "ingresso $f $(sha256sum "$f" | cut -c1-16)…" || riga "MANCA     $f"
done

riga "== 3. catena del risultato parziale"
confronta() {  # confronta <file relativo>: sha256 dei byte e, per i .gz, contenuto decompresso
  local a=$1 b=$O/$1
  if [ ! -f "$a" ]; then riga "MANCA     $1"; return; fi
  if cmp -s "$a" "$b"; then riga "identico  $1  $(sha256sum "$a" | cut -c1-16)…"; return; fi
  if [[ $a == *.gz ]] && cmp -s <(zcat "$a") <(zcat "$b"); then riga "uguale    $1 (contenuto; byte del gzip diversi)"; return; fi
  riga "DIVERSO   $1"
}
passo() { local n=$1; shift; echo "$(date -Is) $n" >> "$D/tempi.log"; $N "$@" > "$D/$n.log" 2>&1 || riga "ERRORE    $n (vedi $D/$n.log)"; }
passo p1-perimetro $PY tools/verifiche/perimetro_via6.py "$GIORNO"
confronta esiti/$GIORNO/imbuto/perimetro-via6/perimetro-cig.csv
confronta esiti/$GIORNO/imbuto/perimetro-via6/scartati.csv
passo p2-spostamenti $PY tools/verifiche/imbuto_spostamenti.py "$GIORNO"
confronta lavoro/imbuto/stati-finali.csv.gz
confronta esiti/$GIORNO/imbuto/spostamenti/finale.csv.gz
confronta esiti/$GIORNO/imbuto/spostamenti/spostamenti.csv.gz
confronta esiti/$GIORNO/imbuto/spostamenti/riepilogo.md
passo p3-fuori-elenco $PY tools/verifiche/incerti_fuori_elenco.py "$GIORNO"
confronta esiti/$GIORNO/accesso-civico/incerti-fuori-elenco.csv.gz
passo p4-campagne $PY tools/verifiche/campagne_accesso_civico_ict.py "$GIORNO"
confronta esiti/$GIORNO/accesso-civico/campagne/richieste.csv.gz
confronta esiti/$GIORNO/accesso-civico/campagne/scarti.csv
confronta esiti/$GIORNO/accesso-civico/campagne/enti.csv
passo p5-risultato $PY tools/verifiche/risultato_parziale.py "$GIORNO"
confronta esiti/$GIORNO/risultato-parziale/riepilogo.md
confronta esiti/$GIORNO/risultato-parziale/riepilogo.json
for g in forbice composizione produttori anni enti importi campagne; do   # grafici del rendiconto 1.2 e i loro dati
  confronta sito/static/img/risultato-parziale/$g.svg
  confronta sito/static/dati/risultato-parziale/grafici/$g.csv
done
passo p6-dati-aperti $PY tools/verifiche/dati_aperti_risultato.py "$GIORNO"
for f in contratti.csv.gz dizionario.csv riepilogo.json LICENZA.txt SHA256SUMS; do confronta sito/static/dati/risultato-parziale/$f; done
confronta sito/content/dati/risultato-parziale.md
riga "fine $(date -Is)"
mkdir -p "$O/esiti/$DATA/ripetibilita-risultato" && cp "$E" "$O/esiti/$DATA/ripetibilita-risultato/esito.txt"
# «MANCA lavoro/cig_completo» del ripristino non conta: questa catena non lo legge (11 GB, si rigenera con anac_integrita.py)
grep -q "DIVERSO\|^MANCA     \|ERRORE" "$E" && exit 1 || exit 0
