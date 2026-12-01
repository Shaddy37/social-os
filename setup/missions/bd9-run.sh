#!/usr/bin/env bash
# Mission bd9 (Dec 1): add reels 127-131 (PROMPTS MEMORY COMPUTER VOICE IMAGE) to the board:
# ClickUp main mp4 + thumb + captions from the Music Inbox task, DM reply + posting slot (Dec 12-14, 1 PM / 8 PM PKT), schedule + USED log. Linkcheck, commit.
set -u
M=bd9; J=jobs/bd9.json; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
N_ALL=$(node -p "require('./$J').length")
ok=0
for i in $(seq 0 $((N_ALL-1))); do
  g() { node -e 'const d=require("./'$J'")[+process.argv[1]];console.log(d[process.argv[2]])' $i "$1" < /dev/null; }
  ID=$(g id); KEY=$(g key)
  MAIN=$(url "$ID-$KEY.mp4"); TU=$(url "thumb-$ID.jpg"); CU=$(url "cap-$ID.zip")
  if [ -z "$MAIN" ] || [ -z "$TU" ] || [ -z "$CU" ]; then say "$ID MISSING main=${MAIN:+ok} thumb=${TU:+ok} cap=${CU:+ok}"; continue; fi
  rm -rf /tmp/t.jpg /tmp/c.zip /tmp/cz; curl -fsSL "$TU" -o /tmp/t.jpg < /dev/null; curl -fsSL "$CU" -o /tmp/c.zip < /dev/null; mkdir -p /tmp/cz && unzip -qo /tmp/c.zip -d /tmp/cz
  if [ "$(head -c 2 /tmp/t.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb not JPEG"; continue; fi
  node dashboard/add.mjs --type reel --id "$ID" --title "$(g title)" --made 2026-12-01 --main "$MAIN" --captions /tmp/cz/c --thumb /tmp/t.jpg \
    --duration "$(g dur)" --style "$(g style)" --note "$(g note)" < /dev/null 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const d=require("./'$J'")[+process.argv[1]];const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
    const p=b.pieces.find(x=>x.id===d.id); if(!p){console.log("no piece "+d.id);process.exit(1);}
    const label=`DM reply (when someone comments ${d.key})`; p.copy=p.copy||{};
    for(const plat of ["instagram","tiktok"]){const arr=(p.copy[plat]=p.copy[plat]||[]);const j=arr.findIndex(e=>/^DM reply/.test(e.label));const e={label,text:d.dm};if(j>=0)arr[j]=e;else arr.push(e);}
    p.dm={keyword:d.key,text:d.dm}; p.slot=d.slot; p.note=`POST ${d.slot}. `+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");
    fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n"); console.log("DM + slot "+d.id+" | "+d.slot);' $i < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
say "REELS ADDED $ok of $N_ALL"
node -e 'const d=require("./'$J'");console.log("\n## Dec 12 to Dec 14 (added Dec 1)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z]+\)$/,"")})`).join("\n"))' >> instagram/reels/SCHEDULE.md
node -e 'const d=require("./'$J'");console.log("\n## List reels Dec 1\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z]+\)$/,"")} (world ${x.style})`).join("\n"))' >> instagram/USED.md
printf '%s\n' '- reel-127 PROMPTS vault · reel-128 MEMORY pinboard · reel-129 COMPUTER rocket · reel-130 VOICE keyboard · reel-131 IMAGE level_map' >> studio/list-reels/WORLDS.md
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio/list-reels instagram "$LOG"; git commit -qm "mission $M: reels 127-131 on the board with thumbs, captions, DM replies and Dec 12-14 slots"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push
