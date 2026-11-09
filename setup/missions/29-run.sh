#!/usr/bin/env bash
# Mission 29, run by Brain on GitHub (Shadab, Nov 9, 16:20: "done with tweeter cards for now ... make some memes and yes make meme about
# jensen ... JENSEN! THATS NOT WHAT WE MEANT BY CHINESE MODELS!!!!!!!"). The meme look gets its engine (meme.html + render.mjs),
# post 3 (jensen-chinese-models) is rendered with a real CC BY-SA photo and real logos, judged, packed, and gets a public link.
set -u
M=29; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
S=facebook/posts/2026-11-09-jensen-chinese-models
for pair in facebook/engine/render.mjs=1508fb351defe38af6c6a532219a7b89f39608a5 facebook/engine/check.mjs=1df9bab0fa51f15b511325c9b6ac843b50f98fc0 facebook/engine/pack.mjs=5b9f9767a5eb67e8c5dc8085764ddeecfa67d2dd; do
  f=${pair%%=*}; want=${pair#*=}; have=$(git hash-object "$f" 2>/dev/null || echo none); [ "$have" = "$want" ] || stop "$f changed since Brain read it ($have)"; say "same    $f"; done
for f in $S facebook/engine/meme.html; do [ -e "$f" ] && stop "$f already exists"; done
cp -r setup/missions/29/files/. . || stop "copying the files"
TAIL=2 run python3 setup/missions/29-edit.py; echo "$OUT" | grep -q "EDIT 29: DONE" || stop "the render edit"
[ "$(git hash-object facebook/engine/render.mjs)" = "18b984a0535a9a59f9973403639baea19f418b41" ] || stop "render.mjs is not byte-exact"
node --check facebook/engine/render.mjs || stop "syntax of render.mjs"
python3 - <<'PY' || stop "the LEARNED entry"
f = 'facebook/LEARNED.md'; s = open(f, encoding='utf-8').read(); a = '## 2026-11-08 (17:48)'
assert s.count(a) == 1, 'anchor'
new = ("## 2026-11-09 (16:20) · X-style cards paused, memes now, bigger topics\n"
 "- His words: \"done with tweeter cards for now because your topics are not good if you gave me good content then do and make some memes and yes make meme about jensen hong the uesterday news that his gf was chinese spy so a meme set here us were afraid of chinese ai models like deepseek, kimi etc so lets make a meme in this context JENSEN! THATS NOT WHAT WE MEANT BY CHINESE MODELS!!!!!!!\"\n"
 "- The rules: (1) No new x-cards until he asks again: memes are the main look. (2) Topics were too small (changelog details, a settings file). Pick news the whole AI world is already talking about (a CEO, a scandal, a price war, a model everyone uses), then the joke. (3) A meme = a real photo (free license, credited on the image) + one setup line + his punchline, his words when he gives them. (4) Real people: only what reputable outlets report, \"alleged\" stays alleged, never a private person's face.\n"
 "- Enforced: engine/meme.html + render.mjs (the meme look), post 3 jensen-chinese-models, /fb picks memes first.\n\n")
open(f, 'w', encoding='utf-8').write(s.replace(a, new + a)); print('LEARNED ok')
PY
TAIL=4 run node scripts/logos.mjs --github MoonshotAI:kimi --github QwenLM:qwen
node -e 'const fs=require("fs");const p=process.argv[1];const c=JSON.parse(fs.readFileSync(p));c.logos=c.logos.filter(n=>fs.existsSync("brand/assets/logos/"+n));fs.writeFileSync(p,JSON.stringify(c,null,2)+"\n");console.log("logos: "+c.logos.join(", "))' $S/card.json | tee -a "$LOG"
UA="linkedin-os-brain/1.0 (https://github.com/Shaddy37; image for a credited meme)"
for u in "https://commons.wikimedia.org/wiki/Special:FilePath/Jensen_Huang_Stanford_2026-04-30_010_(cropped).jpg?width=1200" "https://commons.wikimedia.org/wiki/Special:FilePath/Jensen_huang_stanford_2026-04-30_010.jpg?width=1400"; do
  curl -sfL -m 60 -A "$UA" -o $S/jensen.jpg "$u" && file $S/jensen.jpg | grep -qi jpeg && { say "PHOTO $u ($(file -b $S/jensen.jpg | cut -c1-80))"; break; }; rm -f $S/jensen.jpg; done
[ -s $S/jensen.jpg ] || stop "the photo download"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "playwright"
TAIL=4 run node facebook/engine/render.mjs $S; echo "$OUT" | grep -q "^FITS" || stop "the render"
cat $S/out/layout.json | tee -a "$LOG"
TAIL=12 run node facebook/engine/check.mjs $S; echo "$OUT" | grep -q "^READY" || stop "the judge"
TAIL=6 run node facebook/engine/pack.mjs $S; echo "$OUT" | grep -q "^PACKED" || stop "the pack"
P=facebook/library/posts/2026-11-09-jensen-chinese-models/card.png
mkdir -p facebook/library/drafts; cp "$P" facebook/library/drafts/2026-11-09-jensen-chinese-models.png
r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$P" https://freeimage.host/api/1/upload)
u=$(echo "$r" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).image.url||"")}catch{console.log("")}})')
case "$u" in https://*) say "LINK freeimage $P $u"; echo "| $(date -u +%F) | $P | freeimage | $u |" >> facebook/library/SHARE.md ;; *) say "upload FAIL: ${r:0:120}" ;; esac
echo "29 · $(date -u +%Y-%m-%d) · Facebook: meme engine (meme.html + render.mjs), post 3 jensen-chinese-models packed + public link, LEARNED: memes first (run by Brain on GitHub)" >> setup/missions/DONE.md
rm -rf setup/missions/29/files
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 29: Facebook meme engine + post 3 (jensen-chinese-models)"
say ""; say "MISSION 29 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission 29: run log"
push
