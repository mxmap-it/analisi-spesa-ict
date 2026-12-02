#!/usr/bin/env bash
# Acquisizione dei documenti per i CIG PNRR 1.1/1.2 incerti mai passati per L0-L6 (#86, decisione di Fabio 2/12/2026).
# Riusa gli strumenti del residuo S6 (#57, #73) sullo stesso modello di residuo_s6.sh:
#   0 ingresso     pnrr12_ingresso.py   -> lavoro/pnrr12/ingresso.csv (+ cf.json); L0-L1 già fatti dall'imbuto
#   1 L3           piattaforme_cig.py   link PVL (documenti_di_gara_link)            -> out/FINITO.txt
#   2 MePA         mepa_cig.py          vetrina pubblica con browser headless        -> out/FINITO-mepa.txt
#   3 ingresso L4  pnrr12_ingresso.py --l4  residuo dopo L3, link svuotato          -> l4-ingresso.csv
#   4 L4           at_cig.py            sezioni «Bandi di gara e contratti» in AT    -> l4/FINITO.txt
#   5 L4-js        at_cig_js.py         pagine AT quasi vuote con browser; Difesa 1-5 -> l4-js/FINITO-{1-js,2-difesa}.txt
#   6 L3 notte     piattaforme_cig.py   host AT esclusi da robots.txt, solo ORE_AT (21-7) -> out/FINITO-at.txt
# L5 (ricerca con modello) e L6 (annotatori) NON partono da qui: a fine L3-L4 tools/verifiche/pnrr12_avanzamento.py
# scrive lavoro/pnrr12/residuo-l5l6.csv e lo segnala in STATO.md; decide Fabio.
# Regole (AGENTS.md §3-4): UA da browser con URL del progetto, >= 5 s per host (PAUSA_HOST), robots.txt rispettato
# tranne le sezioni AT (art. 9 d.lgs. 33/2013: solo ORE_AT, robots.txt archiviato come evidenza), mai login/CAPTCHA/
# proxy; nice -n 15; pochi host insieme (HOST_PARALLELI=4) perché girano anche i browser di visibilita-pa;
# guardia disco GUARDIA_GB (15, come residuo_s6); un solo job pesante: la passata duckdb dei CF è solo nell'ingresso.
# Ripartibile e idempotente: se gira già esce (flock); ogni fase lascia il suo FINITO e non riparte; STOP-disco ferma.
# Progresso: lavoro/pnrr12/STATO.md e esiti/<data>/acquisizione/pnrr12-avanzamento.json, aggiornati ogni 10 minuti.
# Avvio (come mxmap.it): cd ~/analisi-spesa-ict && setsid nohup bash tools/acquisizione/pnrr12.sh >> lavoro/pnrr12/pnrr12.log 2>&1 &
# Ripresa automatica, riga da far mettere a Fabio nel crontab di mxmap.it (i cron si riattivano solo con il suo ok):
#   */30 * * * * cd ~/analisi-spesa-ict && bash tools/acquisizione/pnrr12.sh >> lavoro/pnrr12/pnrr12.log 2>&1
set -u
cd "$(dirname "$0")/../.."
D=lavoro/pnrr12; mkdir -p $D
exec 9>$D/lock; flock -n 9 || exit 0
export SPESAICT_BASE=$PWD HOST_PARALLELI=${HOST_PARALLELI:-4} PAUSA_HOST=${PAUSA_HOST:-5} GUARDIA_GB=${GUARDIA_GB:-15}
PY=".venv/bin/python"
stato() { $PY tools/verifiche/pnrr12_avanzamento.py >> $D/avanzamento.log 2>&1; }
log() { echo "$(date +%FT%T) $*" >> $D/pnrr12.log; }
ls $D/*/STOP-disco.txt >/dev/null 2>&1 && { log "STOP-disco presente: esco"; exit 0; }
( exec 9>&-; while sleep 600; do stato; done ) & AGG=$!
trap 'kill $AGG 2>/dev/null; stato' EXIT

if [ ! -f $D/ingresso.csv ]; then
  log "fase 0: ingresso"; free -g >> $D/pnrr12.log
  nice -n 15 $PY tools/acquisizione/pnrr12_ingresso.py $D > $D/ingresso.log 2>&1 || { log "ingresso fallito"; exit 1; }
fi
stato
export CF_JSON=$PWD/$D/cf.json
if [ ! -f $D/out/FINITO.txt ]; then
  log "fase 1: L3"; nice -n 15 $PY tools/acquisizione/piattaforme_cig.py $D/ingresso.csv $D/out >> $D/l3.log 2>&1
  [ -f $D/out/FINITO.txt ] || { log "L3 non finito (riprende al prossimo giro)"; exit 0; }
fi
if [ ! -f $D/out/FINITO-mepa.txt ]; then
  log "fase 2: MePA"; nice -n 15 $PY tools/acquisizione/mepa_cig.py $D/out >> $D/mepa.log 2>&1 && date +%FT%T > $D/out/FINITO-mepa.txt
  [ -f $D/out/FINITO-mepa.txt ] || { log "MePA non finito"; exit 0; }
fi
if [ ! -f $D/l4-ingresso.csv ]; then
  log "fase 3: ingresso L4"; nice -n 15 $PY tools/acquisizione/pnrr12_ingresso.py $D --l4 >> $D/pnrr12.log 2>&1 || exit 1
fi
if [ ! -f $D/l4/FINITO.txt ]; then
  log "fase 4: L4"; nice -n 15 $PY tools/acquisizione/at_cig.py $D/l4-ingresso.csv $D/l4 >> $D/l4.log 2>&1
  [ -f $D/l4/FINITO.txt ] || { log "L4 non finito"; exit 0; }
fi
if [ ! -f $D/l4-js/FINITO-2-difesa.txt ]; then
  log "fase 5: L4-js"
  L4_DIR=$D/l4 L4JS_DIR=$D/l4-js L4JS_INGRESSO=$D/l4-ingresso.csv BROWSER=1 \
    nice -n 15 $PY tools/acquisizione/at_cig_js.py >> $D/l4-js.log 2>&1
  [ -f $D/l4-js/FINITO-2-difesa.txt ] || { log "L4-js non finito"; exit 0; }
fi
h=$(date +%-H)
if [ ! -f $D/out/FINITO-at.txt ] && { [ "$h" -ge 21 ] || [ "$h" -lt 7 ]; }; then
  log "fase 6: L3 notte (host AT esclusi da robots.txt)"
  FINE_FILE=FINITO-at.txt nice -n 15 $PY tools/acquisizione/piattaforme_cig.py $D/ingresso.csv $D/out >> $D/l3-notte.log 2>&1
fi
log "giro finito"
