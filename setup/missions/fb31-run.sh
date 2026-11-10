#!/usr/bin/env bash
# Mission fb31, run by Brain on GitHub (Shadab, Nov 10, 20:30: "make me some meme post like kanji low on best topic").
# meme.html learns classic templates (labels placed on the template), 3 Fable 5.2 memes on Woman Yelling At Cat, Distracted Boyfriend
# and Drake (templates pulled from imgflip's public API), rendered, judged, packed, and public links in facebook/library/SHARE.md.
set -u
M=fb31; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
P=facebook/posts; SL="fable-test-cat fable-distracted fable-drake"
for pair in facebook/engine/meme.html=09ed632cf433bb38ba0d17dd8bdd1aa44959f936 facebook/engine/pack.mjs=8593b8d61164ddf4558f437a0fa593b908ce662a facebook/engine/render.mjs=18b984a0535a9a59f9973403639baea19f418b41; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none); [ "$have" = "$want" ] || stop "$f changed since Brain read it ($have)"; say "same    $f"; done
for s in $SL; do [ -e $P/2026-11-10-$s ] && stop "$s already exists"; done
cp -r setup/missions/fb31/files/. . || stop "copying the files"
TAIL=2 run python3 setup/missions/fb31-edit.py; echo "$OUT" | grep -q "EDIT fb31: DONE" || stop "the meme.html edit"
[ "$(git hash-object facebook/engine/meme.html)" = "7f417876a83259c770b54d109f23f35e74364eab" ] || stop "meme.html is not byte-exact"
curl -sf -m 60 https://api.imgflip.com/get_memes -o /tmp/memes.json || stop "the imgflip template list"
for s in $SL; do
  name=$(node -p "require('./$P/2026-11-10-$s/post.json').template")
  url=$(node -e 'const j=require("/tmp/memes.json");const n=process.argv[1].toLowerCase();const m=(j.data&&j.data.memes||[]).find(x=>x.name.toLowerCase()===n);console.log(m?m.url+" "+m.width+"x"+m.height:"")' "$name")
  [ -n "$url" ] || stop "imgflip has no template named $name"
  curl -sfL -m 60 -o $P/2026-11-10-$s/template.jpg "${url%% *}" && file $P/2026-11-10-$s/template.jpg | grep -qiE 'jpeg|png' || stop "downloading $name"
  say "TEMPLATE $s: $name ${url#* } ${url%% *}"
done
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "playwright"
mkdir -p facebook/library/drafts
for s in $SL; do F=$P/2026-11-10-$s
  TAIL=4 run node facebook/engine/render.mjs $F; echo "$OUT" | grep -q "^FITS" || stop "the render of $s"
  cat $F/out/layout.json | tee -a "$LOG"
  TAIL=12 run node facebook/engine/check.mjs $F; echo "$OUT" | grep -q "^READY" || stop "the judge on $s"
  TAIL=4 run node facebook/engine/pack.mjs $F; echo "$OUT" | grep -q "^PACKED" || stop "the pack of $s"
  C=$F/out/card.png; cp $C facebook/library/drafts/2026-11-10-$s.png
  r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$C" https://freeimage.host/api/1/upload)
  u=$(echo "$r" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).image.url||"")}catch{console.log("")}})')
  case "$u" in https://*) say "LINK $s $u"; echo "| $(date -u +%F) | facebook/library/posts/2026-11-10-$s/card.png | freeimage | $u |" >> facebook/library/SHARE.md ;; *) say "upload FAIL $s: ${r:0:120}" ;; esac
done
echo "fb31 · $(date -u +%Y-%m-%d) · Facebook: classic meme templates in meme.html, 3 Fable 5.2 memes (cat, distracted, drake) packed + public links (run by Brain on GitHub)" >> setup/missions/DONE.md
rm -rf setup/missions/fb31/files
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission fb31: meme templates + 3 Fable 5.2 memes"
say ""; say "MISSION fb31 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission fb31: run log"
push
