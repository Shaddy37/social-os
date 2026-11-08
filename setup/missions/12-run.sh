#!/usr/bin/env bash
# Mission 12, run by Brain on GitHub (Shadab, Nov 8: "lets make a fb system like we made substack ig and linkedin in my os").
# Adds the Facebook groups lane: facebook/ (README, PLAYBOOK, GROUPS, RESEARCH, USED, LEARNED, RESULTS, library, engine, the gold
# replica), /fb, AGENTS law 29, GEMINI law 13, README and package.json wiring. No paid run, no posting.
# Commits ONLY if the files it edits are the ones Brain read, every anchor lands, fb:selftest and selftest say ALL PASS.
# The render of the gold replica is a soft proof: logged, and the PNG is committed when it renders.
set -u
M=12; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
for pair in AGENTS.md=4d7a1e02d74a6766afcedfad81e7d96719a33eb9 GEMINI.md=676e247de724538c6b6d1b04389f24f14a8bb4dd README.md=bad4cf8e784605f8921491ec2ffc66753a480413 instagram/README.md=9f4f9a8590e34a40512604283e537b2d85767854 brand/LEARNED.md=a243013041a5f6210eaa8fc7426a0202e2a6d645 package.json=c0b9b527fcb6d9d42a377cf07f5d3fd348dbd476; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none)
  if [ "$have" != "$want" ]; then say "CHANGED $f is $have, Brain built on $want"; stop "a file changed since Brain read it ($f)"; fi; say "same    $f"; done
[ -e facebook ] && stop "facebook/ already exists"
[ -e .agent/workflows/fb.md ] && stop ".agent/workflows/fb.md already exists"
cp -r setup/missions/12/files/. . || stop "copying the files"
TAIL=30 run node setup/missions/12-fix.mjs; echo "$OUT" | grep -q "MISSION 12 FIX: ALL APPLIED" || stop "the anchored edits"
for f in facebook/engine/*.mjs; do node --check "$f" || stop "syntax of $f"; done
node -e 'JSON.parse(require("fs").readFileSync("package.json","utf8"))' || stop "package.json is not valid JSON"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=40 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"; R_FB=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=5 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
R_RENDER="not run"
G=facebook/posts/_gold-card-4
if TAIL=8 run npx playwright install --with-deps chromium; then
  if TAIL=10 run node facebook/engine/render.mjs $G; then R_RENDER="light FITS"; else R_RENDER="light rendered with FAIL lines (see above)"; fi
  [ -f $G/out/card.png ] && cp $G/out/card.png facebook/library/gold/replica-card-4.png && cp $G/out/layout.json facebook/library/gold/replica-card-4.layout.json
  if TAIL=10 run node facebook/engine/render.mjs $G --theme dark; then R_RENDER="$R_RENDER, dark FITS"; else R_RENDER="$R_RENDER, dark with FAIL lines"; fi
  [ -f $G/out/card-dark.png ] && cp $G/out/card-dark.png facebook/library/gold/replica-card-4-dark.png
else R_RENDER="chromium install failed (render on a PC: npm run fb:render -- $G)"; fi
rm -rf setup/missions/12/files
echo "12 · $(date -u +%Y-%m-%d) · Facebook groups lane: facebook/, /fb, law 29, x-card engine, judge + selftest (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 12: Facebook groups lane (law 29, /fb, x-card engine, judge and selftest)"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 12 REPORT"; say "fb:selftest: $R_FB"; say "selftest:    $R_SELF"; say "render:      $R_RENDER"; say "pushed:      $R_PUSH"
git add "$LOG"; git commit -qm "mission 12: run log"
push
