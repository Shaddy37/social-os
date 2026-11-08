#!/usr/bin/env bash
# Mission 13, run by Brain on GitHub: the x-card proportions matched to the 100K gold card, then the replica render.
# Commits ONLY if card.html is the one mission 12 shipped, the result is byte-exact to what Brain tested, fb:selftest says
# ALL PASS and both renders (light + dark) FIT. The replica PNGs go to facebook/library/gold/.
set -u
M=13; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
F=facebook/engine/card.html
have=$(git hash-object $F 2>/dev/null || echo none)
[ "$have" = "bbafbd5c48d7016595b7c97734e870abfeecfe0e" ] || stop "card.html changed since mission 12 ($have)"
TAIL=5 run node setup/missions/13-fix.mjs; echo "$OUT" | grep -q "MISSION 13 FIX: ALL APPLIED" || stop "the anchored edits"
have=$(git hash-object $F); say "card.html now $have"
[ "$have" = "c1257b3804d80cc156bee42d7c34f31e5bd534ba" ] || stop "card.html is not byte-exact to what Brain tested"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=4 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "chromium install"
G=facebook/posts/_gold-card-4
TAIL=10 run node facebook/engine/render.mjs $G || stop "the light render does not fit"
cat $G/out/layout.json | tee -a "$LOG"
mkdir -p facebook/library/gold
cp $G/out/card.png facebook/library/gold/replica-card-4.png; cp $G/out/layout.json facebook/library/gold/replica-card-4.layout.json
TAIL=10 run node facebook/engine/render.mjs $G --theme dark || stop "the dark render does not fit"
cp $G/out/card-dark.png facebook/library/gold/replica-card-4-dark.png
echo "13 · $(date -u +%Y-%m-%d) · x-card proportions matched to the gold, replica rendered light + dark (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 13: x-card proportions matched to the gold, replica-card-4 light + dark"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 13 REPORT"; say "render: light + dark FIT"; say "pushed: $R_PUSH"
git add "$LOG"; git commit -qm "mission 13: run log"
push
