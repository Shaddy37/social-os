#!/usr/bin/env bash
# Mission 06, run by Brain on GitHub (Shadab clicked "Fix them", Nov 5): graphic words, chip sources, a missing logo, Goldman's Facebook post.
# No AI runs here. Commits ONLY if the edits land exactly, the 3 templates still pass, verify 03 matches and selftest says ALL PASS.
set -u
M=06; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
run node setup/missions/06-fix.mjs || stop "the edits"
run node setup/verify.mjs 03; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "verify 03"
TAIL=8 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=3 run npx playwright install --with-deps chromium || stop "chromium"
for T in ref-r21-iceberg ref-r20-pyramid ref-r25-versus; do TAIL=14 run node scripts/ref.mjs test $T || stop "test $T"; done
rm -rf posts/_test-ref-*
R_POSTS=""
for P in posts/2026-11-05-claude-limit-iceberg posts/2026-11-06-deepseek-superagent-versus posts/2026-11-07-claude-six-layers-pyramid posts/2026-11-04-goldman-claude-code; do
  TAIL=4 run node scripts/render.mjs $P
  TAIL=200 run node scripts/check.mjs $P; R_POSTS="$R_POSTS $(basename $P): $(echo "$OUT" | grep -oE 'SCORE [0-9]+/100' | tail -n 1), $(echo "$OUT" | grep -oE '[0-9]+ passed, [0-9]+ failed' | tail -n 1);"
done
echo "06 · $(date -u +%Y-%m-%d) · graphic words, chip sources, github logo, Goldman Facebook post (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 06: no meta words on the Nov 5-7 graphics, chip sources, github logo, Goldman Facebook post"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 06 REPORT"; say "selftest:  $R_SELF"; say "posts:    $R_POSTS"; say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 06: run log"
push
