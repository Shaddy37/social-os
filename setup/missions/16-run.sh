#!/usr/bin/env bash
# Mission 16, run by Brain on GitHub (Shadab, Nov 8, 17:48: "make me one post to post on fb rn and keep working fixing and making the fb system more better").
# Post 1 packed + logged (fb:pack), the list-card look, the line-1 warning from the study, timestamped study pulls + round 1 archived,
# docs. Commits ONLY if every file is the one Brain read, fb:selftest + selftest say ALL PASS and the pack says PACKED.
set -u
M=16; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
S=facebook/posts/2026-11-08-claude-dont-ask-again
for pair in facebook/engine/check.mjs=5e58a372f1f38c3a6915ad63e6b3f20657ba4aee facebook/engine/selftest.mjs=3508f4d390c062e8519fdcb22dc2d5cb5960370d facebook/engine/new.mjs=56d6693a69890bc1c88d57af3c837a0dd3c04075 facebook/engine/card.html=c1257b3804d80cc156bee42d7c34f31e5bd534ba scripts/fb-study.mjs=73811f1ac9d074377ffdf33ca1f05435e40d6ae2 package.json=fd5a06244090c22fa104deb9e09edb670183e1bb facebook/PLAYBOOK.md=e49950df145c019a8786fe27a2a2309b55a58c9d facebook/STUDY.md=904d73e9d2402934ba2957ac1e713eb9cf714ce8 facebook/README.md=8ee6c6f477bcd751ef54e65b8c76030141234224 facebook/LEARNED.md=619e4376b5551076d35245dc982a05fc171de5ca .agent/workflows/fb.md=b67bd8669f89ae95a899130757b0e394b068a7de facebook/USED.md=7dc1a5728fc5b2a5e7bd09f2d09b4c7f9ba54ef5 facebook/RESULTS.csv=de88cccd36ac11806257caf160e70a955c8a0037 $S/post.json=3642091092323047dc28b57c644eefefcda9674b $S/captions/v3.txt=0869f9b771541c8a40b6f891b6f83ee3c4c38591 facebook/library/drafts/2026-11-08-claude-dont-ask-again.png=482d7b820e8eb574938314698a079fa378ec2d65; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none)
  if [ "$have" != "$want" ]; then say "CHANGED $f is $have, Brain built on $want"; stop "a file changed since Brain read it ($f)"; fi; say "same    $f"; done
for f in facebook/engine/pack.mjs facebook/posts/_look-list-card facebook/study/archive facebook/library/posts/2026-11-08-claude-dont-ask-again; do [ -e "$f" ] && stop "$f already exists"; done
cp -r setup/missions/16/files/. . || stop "copying the files"
TAIL=3 run python3 setup/missions/16-edit-code.py; echo "$OUT" | grep -q "EDIT 16: CODE DONE" || stop "the code edits"
TAIL=3 run python3 setup/missions/16-edit-selftest.py; echo "$OUT" | grep -q "EDIT 16: SELFTEST DONE" || stop "the selftest edits"
for pair in facebook/engine/check.mjs=1df9bab0fa51f15b511325c9b6ac843b50f98fc0 facebook/engine/selftest.mjs=add860f0c7936673465bd4c12177202ec24128d6 facebook/engine/new.mjs=975990bbfcb8d59a1bfd18e8dbe467209023e9f4 facebook/engine/card.html=20a819c94df96264fea21c254f9032d8e866faf9 facebook/engine/pack.mjs=3a1b426c9b2dd5bd888189132677f82ecbf6894d scripts/fb-study.mjs=8d75c71316355008f7162d610f2274cf22a7cad8 package.json=01192b2daaeadf789e21f970c54e4328f362e34b $S/captions/v3.txt=77cb20211adcad125994b77d16dc55ecc5bd9aaf; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f"); [ "$have" = "$want" ] || stop "$f is not byte-exact to what Brain tested ($have)"; say "exact   $f"; done
TAIL=3 run python3 setup/missions/16-edit-docs.py; echo "$OUT" | grep -q "EDIT 16: DOCS DONE" || stop "the doc edits"
mkdir -p facebook/study/archive
git show b30dfa3:data/study-facebook.json > facebook/study/archive/round-1.json || stop "archiving round 1"
R1=$(node -e 'const j=require("./facebook/study/archive/round-1.json"); if(!(j.posts||[]).length) process.exit(1); console.log("round 1 archived: "+j.posts.length+" posts")') || stop "round 1 has no posts"; say "$R1"
for f in facebook/engine/*.mjs scripts/fb-study.mjs; do node --check "$f" || stop "syntax of $f"; done
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=40 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"; R_FB=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
TAIL=4 run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "selftest"; R_SELF=$(echo "$OUT" | grep -E "passed, [0-9]+ failed" | tail -n 1)
for m in pages groups; do TAIL=3 run node scripts/scrape.mjs facebook-$m study --dry; echo "$OUT" | grep -q "^plan" || stop "the facebook-$m dry run"; done
mkdir -p data/raw; if git fetch -q origin brain-data; then git archive origin/brain-data | tar -x -C data/raw; fi
TAIL=3 run node scripts/scrape.mjs facebook-report study; echo "$OUT" | grep -q "^report" || stop "the merged report"; R_REPORT=$(echo "$OUT" | grep "^report" | tail -n 1)
grep -A9 "What the top quarter" data/study-facebook.md | tee -a "$LOG"
R_LOOK="not rendered"
if TAIL=3 run npx playwright install --with-deps chromium; then
  mkdir -p facebook/library/looks; L=facebook/posts/_look-list-card
  if TAIL=4 run node facebook/engine/render.mjs $L; then cp $L/out/card.png facebook/library/looks/list-card.png; R_LOOK="light FITS"; else R_LOOK="light FAIL"; fi
  cat $L/out/layout.json 2>/dev/null | tee -a "$LOG"
  if TAIL=4 run node facebook/engine/render.mjs $L --theme dark; then cp $L/out/card-dark.png facebook/library/looks/list-card-dark.png; R_LOOK="$R_LOOK, dark FITS"; else R_LOOK="$R_LOOK, dark FAIL"; fi
fi
TAIL=12 run node facebook/engine/pack.mjs $S; echo "$OUT" | grep -q "^PACKED" || stop "packing post 1"
TAIL=12 run node facebook/engine/check.mjs $S; R_CHECK=$(echo "$OUT" | tail -n 1)
rm -rf setup/missions/16/files
echo "16 · $(date -u +%Y-%m-%d) · Facebook: post 1 packed (fb:pack), list-card look, line-1 warning, timestamped study pulls + round 1 archive (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 16: Facebook post 1 packed, list-card look, fb:pack, study archive"
R_PUSH=$(git log --oneline -1)
say ""; say "MISSION 16 REPORT"; say "fb:selftest: $R_FB"; say "selftest:    $R_SELF"; say "report:      $R_REPORT"; say "list-card:   $R_LOOK"; say "post 1:      $R_CHECK"; say "pushed:      $R_PUSH"
git add "$LOG"; git commit -qm "mission 16: run log"
push
