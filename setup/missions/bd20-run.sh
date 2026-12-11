#!/usr/bin/env bash
# Mission bd20 (Dec 11): add reel 182 SPEC to the board (slot Sat Dec 12, 1 PM PKT), save the spec-method story-reel template,
# then Puck VO + extra icons for reel 183 DEBUG (same world, new backdrops).
set -u
M=bd20; J=jobs/bd20.json; LOG=setup/missions/$M-run.log; MADE=2026-12-11
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/p /tmp/pack.zip; mkdir -p /tmp/p
curl -fsSL --retry 3 "https://search.clickup-sg.com/workspaces/9018822343/files/NDLHH8mJfbaN74g1Yo-99zmeQxz_1f4bG0g0fGQS9eY" -o /tmp/pack.zip < /dev/null || say "pack download FAILED"
unzip -qo /tmp/pack.zip -d /tmp/p && say "pack ok $(stat -c%s /tmp/pack.zip) bytes"
if [ -d /tmp/p/templates/studio ]; then mkdir -p studio/story-reels; cp -r /tmp/p/templates/studio/. studio/; say "templates saved: $(cd /tmp/p/templates && find . -type f | wc -l) files"; else say "NO templates in pack"; fi
if [ -f studio/TEMPLATES.md ] && ! grep -q "SPEC-METHOD.md" studio/TEMPLATES.md; then
  printf '\n## Story reel: Spec-method world (added Dec 11)\n\n- `studio/story-reels/SPEC-METHOD.md`: beat-for-beat "If AI does X, I bet you are doing it wrong" method reel in my brand (dreamy glass backdrops, cloud wipe, prompt + keycaps, roast card, orbiting 6 steps, Claude list, node canvas, keyword CTA). Code + assets in `studio/story-reels/spec-method/` (uses `studio/list-reels/engine`). First used on reel 182 (SPEC).\n' >> studio/TEMPLATES.md
  say "TEMPLATES.md pointer added"
else say "TEMPLATES.md pointer already there or file missing"; fi
D=dashboard/files/$MADE; mkdir -p "$D"
N_ALL=$(node -p "require('./$J').length")
ok=0
for i in $(seq 0 $((N_ALL-1))); do
  g() { node -e 'const d=require("./'$J'")[+process.argv[1]];console.log(d[process.argv[2]])' $i "$1" < /dev/null; }
  ID=$(g id); KEY=$(g key); S=/tmp/p/$ID
  if ! head -c 12 "$S/$ID.mp4" 2>/dev/null | grep -q ftyp; then say "$ID mp4 missing or not a video"; continue; fi
  if [ "$(head -c 2 $S/thumb.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb not JPEG"; continue; fi
  if grep -lq 'u2800' $S/c/*.txt; then say "$ID captions have a literal u2800, skipped"; continue; fi
  cp "$S/$ID.mp4" "$D/$ID.mp4"
  node dashboard/add.mjs --type reel --id "$ID" --title "$(g title)" --made $MADE --main "files/$MADE/$ID.mp4" --captions "$S/c" --thumb "$S/thumb.jpg" \
    --duration "$(g dur)" --style "$(g style)" --note "$(g note)" < /dev/null 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const d=require("./'$J'")[+process.argv[1]];const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
    const p=b.pieces.find(x=>x.id===d.id); if(!p){console.log("no piece "+d.id);process.exit(1);}
    const label=`DM reply (when someone comments ${d.key})`; p.copy=p.copy||{};
    for(const plat of ["instagram","tiktok"]){const arr=(p.copy[plat]=p.copy[plat]||[]);const j=arr.findIndex(e=>/^DM reply/.test(e.label));const e={label,text:d.dm};if(j>=0)arr[j]=e;else arr.push(e);}
    p.dm={keyword:d.key,text:d.dm}; p.slot=d.slot; p.note=`POST ${d.slot}. `+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");
    fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n"); console.log("DM + slot "+d.id+" | "+d.slot+" | main "+(p.files||{}).main);' $i < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
say "REELS ADDED $ok of $N_ALL"
if [ "$ok" -gt 0 ]; then
  node -e 'const d=require("./'$J'");console.log("\n## Dec 12 (added Dec 11)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z0-9]+\)$/,"")})`).join("\n"))' >> instagram/reels/SCHEDULE.md
  node -e 'const d=require("./'$J'");console.log("\n## Reels Dec 11 (spec-method world)\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z0-9]+\)$/,"")} (style ${x.style})`).join("\n"))' >> instagram/USED.md
fi
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio instagram "$LOG"; git commit -qm "mission $M: reel 182 SPEC on the board + spec-method template"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: board log" || true
push
# ---- part 2: voice + icons for reel 183 DEBUG ----
V=/tmp/sh8; rm -rf $V; mkdir -p $V/vo $V/icon
for i in bandage hourglass crosshair terminal git-pull-request list-ordered scan-search code-xml; do
  curl -fsSL --max-time 20 "https://cdn.jsdelivr.net/npm/lucide-static@latest/icons/$i.svg" -o $V/icon/$i.svg < /dev/null && say "OK icon $i" || { rm -f $V/icon/$i.svg; say "FAIL icon $i"; }
done
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh8.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
cp /tmp/tts/*.wav $V/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $V/vo | tee -a "$LOG"
cd /tmp && zip -qr sh8-assets.zip sh8 && mkdir -p /tmp/up_sh8 && cp sh8-assets.zip /tmp/up_sh8/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh8-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh8 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
