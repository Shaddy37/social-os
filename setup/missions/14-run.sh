#!/usr/bin/env bash
# Mission 14, run by Brain on GitHub (Shadab, Nov 8: "gave me three version and i will share randomly ... yes use paid scraper ... make me a post too").
# 3 caption versions in the judge + selftest, groups by topic, the Facebook study (scripts/fb-study.mjs through scrape.mjs, no new workflow),
# 3 Facebook actors in data/apify.json, and the first sample piece rendered. No paid run here: the study runs later in the brain job.
# Commits ONLY if every edited file is the one Brain read, every edit lands byte-exact to what Brain tested, fb:selftest + selftest say
# ALL PASS and the dry runs plan.
set -u
M=14; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
for pair in facebook/engine/check.mjs=58b8a69072a5a924875962f8f427bf3f3e568a5e facebook/engine/selftest.mjs=e2821fff0c5db0332c9d035b60d3d5be052cbb19 facebook/engine/new.mjs=628b18ca67caff752f8a47390e24f23e22ad4fa1 facebook/PLAYBOOK.md=8866589374e24b59576fc789f1f0c6c44dbd4c7d facebook/README.md=11c32ed81ed8389dae267ef4a2bc263618a96653 facebook/GROUPS.md=d2a4df05748c800e4bbf0d7b2a8e3297186ae6df facebook/LEARNED.md=2271e29fe837dc3af08e852d52dc14ad18087f35 facebook/RESEARCH.md=eb1ff7e5e1dc5973113f6efa6b11924756250fa5 .agent/workflows/fb.md=dfcbad03d8e95457e3573920ca384ab2a47cb0fb scripts/scrape.mjs=2772f8e2eed21c736a9f982771c9c3e8b99f231b data/apify.json=0be1d1e4c29219128de0f7368b2ab918997397bc; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none)
  if [ "$have" != "$want" ]; then say "CHANGED $f is $have, Brain built on $want"; stop "a file changed since Brain read it ($f)"; fi; say "same    $f"; done
for f in scripts/fb-study.mjs facebook/study facebook/posts/2026-11-08-claude-dont-ask-again; do [ -e "$f" ] && stop "$f already exists"; done
cp -r setup/missions/14/files/. . || stop "copying the files"
TAIL=3 run python3 setup/missions/14-edit.py; echo "$OUT" | grep -q "EDIT 14: ENGINE DONE" || stop "the engine edits"
TAIL=3 run python3 setup/missions/14-edit-docs.py; echo "$OUT" | grep -q "EDIT 14: DOCS DONE" || stop "the doc edits"
for pair in facebook/engine/check.mjs=0f8fbd40e267c1f720e091f537e6134ece0cc720 facebook/engine/new.mjs=56d6693a69890bc1c88d57af3c837a0dd3c04075 facebook/engine/selftest.mjs=3508f4d390c062e8519fdcb22dc2d5cb5960370d facebook/PLAYBOOK.md=e49950df145c019a8786fe27a2a2309b55a58c9d facebook/README.md=8ee6c6f477bcd751ef54e65b8c76030141234224 facebook/GROUPS.md=f838500cb676e8ccff63c36fa82df1a820878737 facebook/RESEARCH.md=a24acc8a80363ccb25da49ea720475c6b9a7f225 facebook/LEARNED.md=619e4376b5551076d35245dc982a05fc171de5ca .agent/workflows/fb.md=b67bd8669f89ae95a899130757b0e394b068a7de; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f"); [ "$have" = "$want" ] || stop "$f is not byte-exact to what Brain tested ($have)"; say "exact   $f"; done
TAIL=20 run node setup/missions/14-fix.mjs; echo "$OUT" | grep -q "MISSION 14 FIX: ALL APPLIED" || stop "the anchored edits"
for f in facebook/engine/*.mjs scripts/fb-study.mjs scripts/scrape.mjs; do node --check "$f" || stop "syntax of $f"; done
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=40 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"; R_FB=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=4 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
for m in search pages groups; do TAIL=4 run node scripts/scrape.mjs facebook-$m study --dry; echo "$OUT" | grep -q "^plan" || stop "the facebook-$m dry run"; done
S=facebook/posts/2026-11-08-claude-dont-ask-again
R_SAMPLE="not rendered"
if TAIL=3 run npx playwright install --with-deps chromium; then
  if TAIL=6 run node facebook/engine/render.mjs $S; then mkdir -p facebook/library/drafts; cp $S/out/card.png facebook/library/drafts/2026-11-08-claude-dont-ask-again.png; R_SAMPLE="rendered, FITS"; else R_SAMPLE="render FAIL (see above)"; fi
fi
TAIL=20 run node facebook/engine/check.mjs $S; R_CHECK=$(echo "$OUT" | tail -n 1)
rm -rf setup/missions/14/files
echo "14 · $(date -u +%Y-%m-%d) · Facebook: 3 caption versions, groups by topic, the paid study (fb-study.mjs), sample piece 1 (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 14: Facebook 3 caption versions, topics, the study, sample piece 1"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 14 REPORT"; say "fb:selftest: $R_FB"; say "selftest:    $R_SELF"; say "sample:      $R_SAMPLE"; say "check:       $R_CHECK"; say "pushed:      $R_PUSH"
git add "$LOG"; git commit -qm "mission 14: run log"
push
