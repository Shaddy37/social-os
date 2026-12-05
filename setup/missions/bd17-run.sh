#!/usr/bin/env bash
# Mission bd17 (Dec 5): add reel 174 (TRAFFIC, skills story reel) and reel 175 (CREW, agent map story reel) to the board,
# and save both templates (studio/story-reels/SKILLS3.md + skills3.py, AGENTS6.md + agents6.py, with their assets).
set -u
M=bd17; J=jobs/bd17.json; LOG=setup/missions/$M-run.log; MADE=2026-12-05
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/p /tmp/pack.zip; mkdir -p /tmp/p
curl -fsSL --retry 3 "https://search.clickup-sg.com/workspaces/9018822343/files/wVmjXx9yYGezCg9p5aeFOM3ynWx4k5Ins8uIXyezqDQ" -o /tmp/pack.zip < /dev/null || say "pack download FAILED"
unzip -qo /tmp/pack.zip -d /tmp/p && say "pack ok $(stat -c%s /tmp/pack.zip) bytes"
if [ -d /tmp/p/templates/studio ]; then cp -r /tmp/p/templates/studio/. studio/; say "templates saved: $(cd /tmp/p/templates && find . -type f | wc -l) files"; else say "NO templates in pack"; fi
if [ -f studio/TEMPLATES.md ] && ! grep -q "SKILLS3.md" studio/TEMPLATES.md; then
  printf '\n## Story reels: Skills (added Dec 5)\n\n- `studio/story-reels/SKILLS3.md`: dark UI, big top captions with gradient boxes, a SKILL.md folder that opens into the real repo card, one mini demo per claim. Engine `studio/story-reels/skills3.py`, assets in `studio/story-reels/skills3-assets/`. First used on reel 174 (TRAFFIC).\n' >> studio/TEMPLATES.md
  say "TEMPLATES.md skills pointer added"
else say "TEMPLATES.md skills pointer already there or file missing"; fi
if [ -f studio/TEMPLATES.md ] && ! grep -q "AGENTS6.md" studio/TEMPLATES.md; then
  printf '\n## Story reels: Agent map (added Dec 5)\n\n- `studio/story-reels/AGENTS6.md`: light dotted-grid system map, agent pool of pixel bots, camera flies into each agent card, then a mini demo per agent, bottom outlined captions. Engine `studio/story-reels/agents6.py`, assets in `studio/story-reels/agents6-assets/`. First used on reel 175 (CREW).\n' >> studio/TEMPLATES.md
  say "TEMPLATES.md agent map pointer added"
else say "TEMPLATES.md agent map pointer already there or file missing"; fi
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
  node -e 'const d=require("./'$J'");console.log("\n## Jan 4 (added Dec 5)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z0-9]+\)$/,"")})`).join("\n"))' >> instagram/reels/SCHEDULE.md
  node -e 'const d=require("./'$J'");console.log("\n## Reels Dec 5 (skills + agent map story reels)\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z0-9]+\)$/,"")} (style ${x.style})`).join("\n"))' >> instagram/USED.md
fi
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio instagram "$LOG"; git commit -qm "mission $M: reels 174 TRAFFIC + 175 CREW on the board + skills3 and agents6 story-reel templates"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push
