#!/bin/bash
# Bandi dalla PVL ogni giorno (#97, richiesto da hermescenter/preferiamosoftwarelibero#7; ok di Fabio del 14/12/2026).
# Scarica gli avvisi fino a IERI (un giorno si chiude solo quando è finito: quello di oggi resterebbe incompleto)
# e rigenera lavoro/pvl/bandi/. Cron dell'utente mxmap.it:
#   20 5 * * * /home/mxmap.it/analisi-spesa-ict/tools/pvl_giornaliero.sh
set -uo pipefail
cd /home/mxmap.it/analisi-spesa-ict || exit 1
mkdir -p log
exec 9>lavoro/pvl/.lock-giornaliero
flock -n 9 || exit 0
exec >>log/pvl-giornaliero.log 2>&1
echo "── $(date '+%F %T')"
ieri=$(date -d yesterday +%F)
ultimo=$(grep '"esito": "ok"' lavoro/pvl/stato.jsonl | sed -E 's/.*"giorno": "([0-9-]+)".*/\1/' | sort | tail -1)
da=$(date -d "${ultimo:-$ieri} +1 day" +%F)
if [[ "$da" < "$ieri" || "$da" == "$ieri" ]]; then
  .venv/bin/python tools/acquisizione/pvl_avvisi.py scarica --da "$da" --a "$ieri" --pausa 2 || echo "scarica fallito"
fi
.venv/bin/python tools/acquisizione/pvl_avvisi.py estrai-bandi
tail -n 3000 log/pvl-giornaliero.log > log/pvl-giornaliero.log.tmp && mv log/pvl-giornaliero.log.tmp log/pvl-giornaliero.log
