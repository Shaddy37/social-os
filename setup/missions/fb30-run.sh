#!/usr/bin/env bash
# Mission fb30, run by Brain on GitHub (Shadab, Nov 10, 09:30: "make me a paost for new model relesed fable 5.2 ... not a tweeter card ...
# few topic for fable 5.2 also this is 10 years advice from fable 5.2 also collect and make posts from yourself too").
# Facebook missions use the fb prefix from now on, so they never collide with the reel missions' numbers.
# 4 Fable 5.2 pieces: advice (photo-text), free week + benchmarks (photo-text), Fermat (meme, rendered here), daily driver (photo-text).
# Photo-text images live on ClickUp (post.json "image"); fb:pack now accepts that. meme.html learns fit "contain".
set -u
M=fb30; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
P=facebook/posts
for pair in facebook/engine/meme.html=0f5b65250c8ca5342bec837153e06ae1bb0ff572 facebook/engine/pack.mjs=5b9f9767a5eb67e8c5dc8085764ddeecfa67d2dd facebook/engine/render.mjs=18b984a0535a9a59f9973403639baea19f418b41 facebook/engine/check.mjs=1df9bab0fa51f15b511325c9b6ac843b50f98fc0; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none); [ "$have" = "$want" ] || stop "$f changed since Brain read it ($have)"; say "same    $f"; done
for s in fable-advice fable-free-week fable-fermat fable-daily-driver; do [ -e $P/2026-11-10-$s ] && stop "$s already exists"; done
cp -r setup/missions/fb30/files/. . || stop "copying the files"
TAIL=2 run python3 setup/missions/fb30-edit.py; echo "$OUT" | grep -q "EDIT 30: DONE" || stop "the engine edits"
[ "$(git hash-object facebook/engine/meme.html)" = "09ed632cf433bb38ba0d17dd8bdd1aa44959f936" ] || stop "meme.html is not byte-exact"
[ "$(git hash-object facebook/engine/pack.mjs)" = "8593b8d61164ddf4558f437a0fa593b908ce662a" ] || stop "pack.mjs is not byte-exact"
node --check facebook/engine/pack.mjs || stop "syntax of pack.mjs"
F=$P/2026-11-10-fable-fermat
curl -sfL -m 60 -A "linkedin-os-brain/1.0 (https://github.com/Shaddy37; public domain portrait for a meme)" -o $F/fermat.jpg "https://commons.wikimedia.org/wiki/Special:FilePath/Pierre_de_Fermat.jpg" && file $F/fermat.jpg | grep -qi jpeg || stop "the Fermat portrait"
say "PHOTO $(file -b $F/fermat.jpg | cut -c1-90)"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "playwright"
TAIL=4 run node facebook/engine/render.mjs $F; echo "$OUT" | grep -q "^FITS" || stop "the Fermat render"
cat $F/out/layout.json | tee -a "$LOG"
for s in fable-advice fable-free-week fable-fermat fable-daily-driver; do
  TAIL=12 run node facebook/engine/check.mjs $P/2026-11-10-$s; echo "$OUT" | grep -q "^READY" || stop "the judge on $s"
  TAIL=4 run node facebook/engine/pack.mjs $P/2026-11-10-$s; echo "$OUT" | grep -q "^PACKED" || stop "the pack of $s"
done
C=$F/out/card-dark.png; mkdir -p facebook/library/drafts; cp $C facebook/library/drafts/2026-11-10-fable-fermat.png
r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$C" https://freeimage.host/api/1/upload)
u=$(echo "$r" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).image.url||"")}catch{console.log("")}})')
case "$u" in https://*) say "LINK freeimage fable-fermat $u"; echo "| $(date -u +%F) | facebook/library/posts/2026-11-10-fable-fermat/card.png | freeimage | $u |" >> facebook/library/SHARE.md ;; *) say "upload FAIL: ${r:0:120}" ;; esac
echo "fb30 · $(date -u +%Y-%m-%d) · Facebook: 4 Fable 5.2 pieces packed (advice, free week, Fermat meme, daily driver), meme fit contain, pack takes ClickUp images (run by Brain on GitHub)" >> setup/missions/DONE.md
rm -rf setup/missions/fb30/files
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission fb30: 4 Fable 5.2 Facebook pieces packed + Fermat meme"
say ""; say "MISSION fb30 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission fb30: run log"
push
