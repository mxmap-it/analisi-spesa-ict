#!/usr/bin/env bash
# Cron giornaliero dopo le metriche (06:40): rigenera il cruscotto ANAC, ricostruisce il sito e pubblica il cruscotto
# (pagina, dati) con tutto ciò che la ricostruzione cambia in docs/ (indici, feed RSS, sitemap).
# 28/12/2026: la ricostruzione gira in un worktree pulito di origin/main più i due file del cruscotto, non nel clone:
# prima docs/ del clone restava modificato (indici, feed, sitemap mai committati) e il `git stash pop` di sync_server.sh
# andava in conflitto alla prima PR che ricostruiva il sito. Il commit è limitato ai percorsi del cruscotto e a docs/:
# ciò che è nell'indice del clone (git add di una sessione) non viene più committato.
# Dopo questa correzione, una volta sola sul server: `git checkout -- docs/` per togliere le modifiche dei giri precedenti.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
mkdir -p lavoro
exec 8>lavoro/.lock-git          # stesso lucchetto di tools/sync_server.sh
flock -w 900 8 || { echo "pubblica_cruscotto: lucchetto lavoro/.lock-git occupato" >&2; exit 1; }
errore() { echo "pubblica_cruscotto: $*" >&2; exit 1; }
F=(sito/content/enti/anac-cruscotto.md sito/static/dati/anac-cruscotto.json)
W=lavoro/pubblica-cruscotto-wt
.venv/bin/python tools/cruscotto_anac.py || errore "cruscotto_anac.py fallito"
git fetch -q origin || errore "fetch fallito"
git worktree remove --force "$W" 2>/dev/null; rm -rf "$W"; git worktree prune
git worktree add -q --detach "$W" origin/main || errore "worktree non creato"
for f in "${F[@]}"; do cp "$f" "$W/$f" || errore "copia di $f fallita"; done
# sito/data/ non è in git: come in tools/costruisci_sito.sh, il registro dei problemi si copia lì; senza, la pagina
# rendiconti/anac-2026-10-problemi uscirebbe vuota
mkdir -p "$W/sito/data" && cp "$W/report/anac/problemi.yaml" "$W/sito/data/anac_problemi.yaml" || errore "registro dei problemi assente"
(cd "$W" && hugo --source sito --minify --cleanDestinationDir >/dev/null 2>&1) || errore "hugo fallito"
git -C "$W" add -A -- "${F[@]}" docs
if ! git -C "$W" diff --cached --quiet -- "${F[@]}" docs; then
  git -C "$W" commit -qm "Cruscotto ANAC: misura del $(date +%F) (#23)" -- "${F[@]}" docs || errore "commit fallito"
  git -C "$W" push -q origin HEAD:main || errore "push fallito (main avanzato nel frattempo?): si riprova al prossimo giro"
fi
git worktree remove --force "$W"
# i due file del cruscotto sono ora nel commit pushato: si ripristinano nel clone prima di riallinearlo
git checkout -q -- "${F[@]}" 2>/dev/null
git pull -q --rebase --autostash || errore "pull del clone fallito: riallineare a mano"
