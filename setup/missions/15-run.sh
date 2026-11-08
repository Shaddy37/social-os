#!/usr/bin/env bash
# Mission 15, run by Brain on GitHub: Facebook study round 2 targets, a report label fix, the caption length warning from the study.
# Commits ONLY if the 3 files are the ones Brain read, the results are byte-exact to what Brain tested, fb:selftest + selftest say ALL PASS.
set -u
M=15; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
for pair in scripts/fb-study.mjs=6e79639bc94e922a8f7f2e43cca9abe057531d90 facebook/engine/check.mjs=0f8fbd40e267c1f720e091f537e6134ece0cc720 facebook/study/targets.json=c73b972125579bd89e2962d34c73a41fc36a39f3; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none)
  if [ "$have" != "$want" ]; then say "CHANGED $f is $have, Brain built on $want"; stop "a file changed since Brain read it ($f)"; fi; say "same    $f"; done
TAIL=3 run python3 setup/missions/15-edit.py; echo "$OUT" | grep -q "EDIT 15: DONE" || stop "the edits"
for pair in scripts/fb-study.mjs=73811f1ac9d074377ffdf33ca1f05435e40d6ae2 facebook/engine/check.mjs=5e58a372f1f38c3a6915ad63e6b3f20657ba4aee facebook/study/targets.json=5cec460758a857330cba9d64431e3d515bdd3f5b; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f"); [ "$have" = "$want" ] || stop "$f is not byte-exact ($have)"; say "exact   $f"; done
for f in scripts/fb-study.mjs facebook/engine/check.mjs; do node --check "$f" || stop "syntax of $f"; done
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"
for m in pages groups; do TAIL=3 run node scripts/scrape.mjs facebook-$m study --dry; echo "$OUT" | grep -q "^plan" || stop "the facebook-$m dry run"; done
echo "15 · $(date -u +%Y-%m-%d) · Facebook study round 2 targets, report label fix, caption length from the study (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 15: Facebook study round 2 targets, report label fix, caption length from the study"
say ""; say "MISSION 15 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission 15: run log"
push
