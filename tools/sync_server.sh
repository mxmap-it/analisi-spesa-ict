#!/usr/bin/env bash
# Sul server: committa gli output prodotti dai job (esiti, atti, consumi), poi pull --rebase e push.
# Evita che i job in corso blocchino gli aggiornamenti del codice. Idempotente.
cd "$(dirname "$0")/.." || exit 1
mkdir -p lavoro stato
# 28/12/2026: lo lanciano il cron orario e i guardiani: un solo sync alla volta, con lo stesso lucchetto di pubblica_cruscotto.sh.
# Chi lo trova occupato aspetta fino a 15 minuti, poi esce senza fare nulla.
exec 8>lavoro/.lock-git
flock -w "${SYNC_ATTESA:-900}" 8 || exit 0
ERR=()
.venv/bin/python tools/annotazioni/esporta.py >/dev/null 2>&1
# Una cartella per volta: con un elenco unico, una sola cartella assente fa fallire tutto il git add (pathspec).
for p in report/metodo/llm/giro2 report/metodo/llm/imbuto-g1g3 report/metodo/llm/imbuto-revisione \
         report/metodo/llm/raffinamento report/metodo/llm/raffinamento-l4 report/metodo/llm/riproduzione dati esiti; do
  [ -e "$p" ] || continue
  git add -A -- "$p" || ERR+=("git add $p fallito")
done
if [ -e stato/claude-consumi.jsonl ]; then git add -f stato/claude-consumi.jsonl || ERR+=("git add stato/claude-consumi.jsonl fallito"); fi
git diff --cached --quiet || git commit -qm "Server: output dei job in corso (#55)" || ERR+=("commit fallito")
# Niente stash manuale: --autostash mette da parte e riapplica i file tracciati modificati (mai -u).
N0=$(git stash list | wc -l)
if ! { git pull -q --rebase --autostash && git push -q; }; then
  # 7/11/2026: per giorni il rebase falliva (file non tracciati sul server già committati altrove) e il clone divergeva in silenzio.
  git rebase --abort 2>/dev/null
  ERR+=("pull/push falliti: riallineare a mano (mai stash -u/clean)")
fi
U=$(git diff --name-only --diff-filter=U)
[ -n "$U" ] && ERR+=("file in conflitto dopo la riapplicazione dell'autostash: $(echo $U)")
[ "$(git stash list | wc -l)" -gt "$N0" ] && ERR+=("autostash non riapplicato: le modifiche locali sono in git stash list")
if [ ${#ERR[@]} -eq 0 ]; then
  rm -f stato/sync-ERRORE.txt
else
  { date -Is; git status -sb | head -1; printf '%s\n' "${ERR[@]}"; } > stato/sync-ERRORE.txt
fi
git log --oneline -1
