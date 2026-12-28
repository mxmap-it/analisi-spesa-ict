#!/bin/bash
# Bandi dalla PVL ogni giorno (#97, richiesto da hermescenter/preferiamosoftwarelibero#7; ok di Fabio del 14/12/2026).
# Scarica gli avvisi fino a IERI (un giorno si chiude solo quando è finito: quello di oggi resterebbe incompleto)
# e rigenera lavoro/pvl/bandi/. Cron dell'utente mxmap.it:
#   20 5 * * * /home/mxmap.it/analisi-spesa-ict/tools/pvl_giornaliero.sh
set -uo pipefail
cd "${PVL_RADICE:-/home/mxmap.it/analisi-spesa-ict}" || exit 1   # PVL_RADICE solo per i test
mkdir -p log lavoro/pvl
exec 9>lavoro/pvl/.lock-giornaliero
flock -n 9 || exit 0
exec >>log/pvl-giornaliero.log 2>&1
echo "── $(date '+%F %T')"
ieri=$(date -d yesterday +%F)
# 28/12/2026: finestra fissa degli ultimi 30 giorni, non «ultimo ok + 1»: pvl_avvisi.py salta i giorni già «ok», quindi
# un giorno chiuso con «discrepanza» (anche se seguito da giorni ok) si riscarica, e senza stato.jsonl si parte comunque.
da=$(date -d "30 days ago" +%F)
.venv/bin/python tools/acquisizione/pvl_avvisi.py scarica --da "$da" --a "$ieri" --pausa 2 || echo "scarica fallito"
giorni() { grep '"giorno"' lavoro/pvl/stato.jsonl 2>/dev/null | grep $1 '"esito": "ok"' | sed -E 's/.*"giorno": "([0-9-]+)".*/\1/' | sort -u; }
aperti=$(comm -23 <(giorni -v) <(giorni ""))
[ -n "$aperti" ] && echo "giorni ancora non ok (discrepanza o errore): $(echo $aperti)"
.venv/bin/python tools/acquisizione/pvl_avvisi.py estrai-bandi
tail -n 3000 log/pvl-giornaliero.log > log/pvl-giornaliero.log.tmp && mv log/pvl-giornaliero.log.tmp log/pvl-giornaliero.log
