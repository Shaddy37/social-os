#!/usr/bin/env bash
# Mission 09, run by Brain on GitHub (Shadab, Nov 5: "apify is costing me too much in 2 days 1 dollars ... try going for less ...
# if i paste some creators that i want to post like them can you scrape them at low cost see their posts how they post").
# Lands: the Apify budget guard ($2 a month, $0.25 a run, read from Apify before every run), npm run spend (where the money went),
# cheap Instagram creator pulls (12 posts a creator, about $0.003), npm run study (how they post, no AI), smaller trend pulls.
# No paid Apify run happens here: the proofs use a fake Apify (setup/missions/09/mock-apify.mjs). The one real call is the free spend read.
# Commits ONLY if the files land, the 09 proofs pass, verify 03 matches and selftest says ALL PASS. The log always.
set -u
M=09; LOG=setup/missions/$M-run.log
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
TAIL=30 run bash -c 'cd setup/missions/09/files && find . -type f | sort'
cp -r setup/missions/09/files/. . || stop "copy the files"
git rm -rq setup/missions/09/files || stop "clear the bundle"
TAIL=3 run node setup/missions/09/make-fixtures.mjs || stop "the test files"
TAIL=20 run node setup/missions/09-fix.mjs || stop "the edits"
for f in scripts/lib/apify.mjs scripts/scrape.mjs scripts/spend.mjs scripts/study.mjs; do node --check "$f" || stop "syntax of $f"; done
TAIL=40 run node setup/missions/09/test.mjs; echo "$OUT" | grep -q "MISSION 09 TEST: ALL PASS" || stop "the 09 proofs"; R_TEST=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=3 run node setup/verify.mjs 03; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "verify 03"
TAIL=6 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
# the one real Apify call: read this month's bill (free). Never a paid run here.
if [ -n "${APIFY_TOKEN:-}" ]; then TAIL=40 run node scripts/spend.mjs; R_SPEND=$(echo "$OUT" | grep -E "^(month|FAIL)" | head -n 1)
else R_SPEND="no APIFY_TOKEN in this run, the bill was not read"; say "$R_SPEND"; fi
printf '\n- Nov 5: Apify on a budget. His words: "apify is costing me too much in 2 days 1 dollars it is too much try going for less". The guard reads the real month from Apify before every paid run: $2 a month, $0.25 a run, big pulls cut to fit. Cheapest actor per job (Instagram: 12 posts a creator for about $0.003). His history pull (250 posts) is done once, never again. npm run spend shows where it went. Creators he wants to post like go in data/study.json, then npm run study.\n' >> brand/LEARNED.md
echo "09 · $(date -u +%Y-%m-%d) · Apify budget guard (\$2 a month, \$0.25 a run), npm run spend, cheap Instagram creator pulls, npm run study (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 09: Apify budget guard, spend report, cheap Instagram creator pulls, creator study"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 09 REPORT"; say "proofs:    $R_TEST"; say "selftest:  $R_SELF"; say "spend:     $R_SPEND"; say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 09: run log"
push
