#!/usr/bin/env bash
# Mission fb32, run by Brain on GitHub (Shadab, Nov 10, 20:58: "gave a meme version without tweeter card style to post on x means simple
# image like why would i post tweeter card on tweeter"). render.mjs --bare: the plain meme (no head strip, no setup line) as out/x.png,
# for the 5 memes so far, public links in facebook/library/SHARE.md, the tweet text in each folder's x.txt. Facebook logs are not touched.
set -u
M=fb32; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
P=facebook/posts; SL="2026-11-10-fable-test-cat 2026-11-10-fable-distracted 2026-11-10-fable-drake 2026-11-10-fable-fermat 2026-11-09-jensen-chinese-models"
for pair in facebook/engine/meme.html=7f417876a83259c770b54d109f23f35e74364eab facebook/engine/render.mjs=18b984a0535a9a59f9973403639baea19f418b41; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none); [ "$have" = "$want" ] || stop "$f changed since Brain read it ($have)"; say "same    $f"; done
for s in $SL; do [ -f $P/$s/card.json ] || stop "$s has no card.json"; done
cp -r setup/missions/fb32/files/. . || stop "copying the files"
TAIL=2 run python3 setup/missions/fb32-edit.py; echo "$OUT" | grep -q "EDIT fb32: DONE" || stop "the engine edits"
[ "$(git hash-object facebook/engine/meme.html)" = "5aeeb3a988e1c59e45cc407bdd63395236d866c9" ] || stop "meme.html is not byte-exact"
[ "$(git hash-object facebook/engine/render.mjs)" = "37ce169b7b63ac84346e8b2e0e4e012183439e40" ] || stop "render.mjs is not byte-exact"
node --check facebook/engine/render.mjs || stop "syntax of render.mjs"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "playwright"
mkdir -p facebook/library/x
for s in $SL; do F=$P/$s
  TAIL=4 run node facebook/engine/render.mjs $F --bare; echo "$OUT" | grep -q "^FITS" || stop "the X render of $s"
  cat $F/out/layout.json | tee -a "$LOG"
  cp $F/out/x.png facebook/library/x/$s.png
  r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$F/out/x.png" https://freeimage.host/api/1/upload)
  u=$(echo "$r" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).image.url||"")}catch{console.log("")}})')
  case "$u" in https://*) say "LINK x $s $u"; echo "| $(date -u +%F) | facebook/library/x/$s.png | freeimage | $u |" >> facebook/library/SHARE.md ;; *) say "upload FAIL $s: ${r:0:120}" ;; esac
done
echo "fb32 · $(date -u +%Y-%m-%d) · Plain X versions of the 5 memes (render --bare, library/x/, x.txt), public links (run by Brain on GitHub)" >> setup/missions/DONE.md
rm -rf setup/missions/fb32/files
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission fb32: plain X versions of the 5 memes"
say ""; say "MISSION fb32 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission fb32: run log"
push
