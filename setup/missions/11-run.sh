#!/usr/bin/env bash
# Mission 11, run by Brain on GitHub (Shadab, Nov 5: "SCRAPE MORE OF HIS STYLES").
# Adds the history pull (a creator's older Instagram posts, about $0.027 for 100), the history study and the numbered image
# sheets, so Brain can look at every post instead of guessing. No paid Apify run here.
# Commits ONLY if the files it replaces are the ones Brain built on, the 11 and 09 proofs pass, verify 03 matches and
# selftest says ALL PASS. The log always. The pull itself is a brain run (jobs/run.json), on Shadab's word.
set -u
M=11; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
# the files this mission replaces must be the exact ones Brain built on (no one else's work gets overwritten)
for pair in scripts/scrape.mjs=0a46b36f2b5cdd89c03fcf9155f2cff6a39e95ba data/apify.json=d00ec4593e65636dea307f6df7203ef476735b63 jobs/README.md=f16fcf5d59f2dc148e8f1e05224d1c2c5ff9ff4a; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none)
  if [ "$have" != "$want" ]; then say "CHANGED $f is $have, Brain built on $want"; stop "a file changed since Brain read it ($f)"; fi; say "same    $f"; done
cp -r setup/missions/11/files/. . || stop "copying the files"
for f in scripts/scrape.mjs scripts/history.mjs; do node --check "$f" || stop "syntax of $f"; done
python3 -c "import ast,sys; ast.parse(open('scripts/sheets.py').read())" || stop "syntax of scripts/sheets.py"
node -e 'JSON.parse(require("fs").readFileSync("data/apify.json","utf8"))' || stop "data/apify.json is not valid JSON"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=20 run node setup/missions/11/test.mjs; echo "$OUT" | grep -q "MISSION 11 TEST: ALL PASS" || stop "the 11 proofs"; R_11=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=3 run node setup/missions/09/test.mjs; echo "$OUT" | grep -q "MISSION 09 TEST: ALL PASS" || stop "the 09 proofs"; R_09=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=3 run node setup/verify.mjs 03; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "verify 03"
TAIL=3 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
rm -rf setup/missions/11/files
echo "11 · $(date -u +%Y-%m-%d) · Instagram history pull + history study + numbered image sheets (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 11: Instagram history pull, history study, numbered image sheets"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 11 REPORT"; say "11 proofs: $R_11"; say "09 proofs: $R_09"; say "selftest:  $R_SELF"; say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 11: run log"
push
