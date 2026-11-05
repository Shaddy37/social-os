#!/usr/bin/env bash
# Mission 07, run by Brain on GitHub (Nov 5): Mission 06's check flagged "read at" on the pyramid (a banned meta phrase). One word swap, then prove it.
set -u
M=07; LOG=setup/missions/$M-run.log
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
run node -e '
const fs=require("fs");let n=0;
for (const f of ["posts/2026-11-07-claude-six-layers-pyramid/ref-r20-pyramid.json","references/templates/ref-r20-pyramid.gold.json"]) {
  const j=JSON.parse(fs.readFileSync(f,"utf8")); const a="**You write it.** Read at every start", b="**You write it.** Loaded every time";
  if (j.layers[1].d!==a) { console.log("FAIL "+f+": layers[1].d is "+j.layers[1].d); process.exit(1); }
  j.layers[1].d=b; fs.writeFileSync(f, JSON.stringify(j,null,2)+"\n"); console.log("PASS "+f); n++; }' || stop "the edit"
TAIL=4 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "chromium"
TAIL=12 run node scripts/ref.mjs test ref-r20-pyramid || stop "test ref-r20-pyramid"
rm -rf posts/_test-ref-*
P=posts/2026-11-07-claude-six-layers-pyramid
TAIL=4 run node scripts/render.mjs $P
TAIL=60 run node scripts/check.mjs $P; R=$(echo "$OUT" | grep -oE '[0-9]+ passed, [0-9]+ failed' | tail -n 1)
echo "$OUT" | grep -q 'says "' && stop "a meta phrase is still on the graphic"
echo "07 · $(date -u +%Y-%m-%d) · pyramid: Loaded every time (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 07: pyramid layer 05 says Loaded every time"
say ""; say "MISSION 07 REPORT"; say "pyramid:   $R"; say "pushed:    $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission 07: run log"
push
