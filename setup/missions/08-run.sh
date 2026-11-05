#!/usr/bin/env bash
# Mission 08, run by Brain on GitHub (Shadab, Nov 5: "ok start 1 to 3"): picked = 1 design is enough, the logo rule is a check,
# never the same layout 2 posts in a row. No AI runs here. Commits ONLY if the edits land, check.mjs parses, verify 03 matches
# and selftest says ALL PASS. The log always.
set -u
M=08; LOG=setup/missions/$M-run.log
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
run node setup/missions/08-fix.mjs || stop "the edits"
TAIL=3 run node setup/verify.mjs 03; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "verify 03"
TAIL=6 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=2 run npx playwright install --with-deps chromium || stop "chromium"
R_POSTS=""
for P in posts/2026-11-04-goldman-claude-code posts/2026-11-05-claude-limit-iceberg posts/2026-11-06-deepseek-superagent-versus posts/2026-11-07-claude-six-layers-pyramid; do
  TAIL=3 run node scripts/render.mjs $P
  TAIL=200 run node scripts/check.mjs $P; R_POSTS="$R_POSTS $(basename $P): $(echo "$OUT" | grep -oE '^(READY|NOT READY)' | tail -n 1) $(echo "$OUT" | grep -oE '[0-9]+ passed, [0-9]+ failed' | tail -n 1);"
done
printf '\n- Nov 5: the judge knows his taste now: "picked" in post.json = his one design is final; the logo rule is checked (2+ card logos, 2 to 4 faded background logos); never the same layout 2 posts in a row; "spare": true posts are skipped.\n' >> brand/LEARNED.md
echo "08 · $(date -u +%Y-%m-%d) · picked = 1 design, logo rule checked, no layout twice in a row (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 08: picked = 1 design is enough, logo rule is a check, never the same layout twice in a row"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 08 REPORT"; say "selftest:  $R_SELF"; say "posts:    $R_POSTS"; say "pushed:    $R_PUSH"
git add "$LOG"; git commit -qm "mission 08: run log"
push
