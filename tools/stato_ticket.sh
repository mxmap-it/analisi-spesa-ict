#!/bin/bash
# uso: stato_ticket.sh <numero> <Todo|In Progress|Done>
# Se il ticket non è ancora sulla board (progetto 1 di mxmap-it) lo aggiunge prima (#78, 7/12/2026: #78 mancava).
# Serve un gh autenticato con lo scope «project» (sul server: utente ubuntu).
set -u
N=$1; S=$2; P=1; O=mxmap-it; REPO=mxmap-it/analisi-spesa-ict
F=PVTSSF_lADOEYrgLM4Bo0y9zhnTFWw
case "$S" in Todo) OPT=f75ad846;; "In Progress") OPT=47fc9ee4;; Done) OPT=98236657;; *) echo "stato sconosciuto: $S" >&2; exit 2;; esac
PID=$(gh project view $P --owner $O --format json --jq .id) || exit 1
# La board è dell'organizzazione: più repository possono avere lo stesso numero, si filtra anche per repository.
ITEM=$(gh project item-list $P --owner $O --limit 1000 --format json \
  --jq ".items[]|select(.content.number==$N and .content.repository==\"$REPO\")|.id") || exit 1
if [ "$(printf '%s\n' "$ITEM" | grep -c .)" -gt 1 ]; then
  echo "#$N: più schede di $REPO sulla board, nessuna modifica" >&2; exit 1
fi
if [ -z "$ITEM" ]; then
  ITEM=$(gh project item-add $P --owner $O --url "https://github.com/$REPO/issues/$N" --format json --jq .id) || exit 1
  echo "#$N aggiunto alla board"
fi
gh project item-edit --id "$ITEM" --project-id "$PID" --field-id $F --single-select-option-id $OPT >/dev/null && echo "#$N -> $S"
