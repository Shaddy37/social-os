#!/usr/bin/env bash
# Mission rv89: add '10 Claude animation styles that went viral' (viashaan style, Gemini Puck voice only, no music, 18s) to the board. Due 2026-11-29.
set -u
M=rv89; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || { say "TASK FETCH FAILED"; OK=0; }
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes(process.argv[1])).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")' "$1"; }
MAIN=$(url rv89-main.mp4); COVER=$(url rv89-cover.jpg); PIN=$(url rv89-pin.jpg); PACK=$(url rv89-pack.zip)
say "urls: main=${MAIN:+yes} cover=${COVER:+yes} pin=${PIN:+yes} pack=${PACK:+yes}"
[ -n "$MAIN" ] && [ -n "$PACK" ] || OK=0
if [ $OK = 1 ]; then
  rm -rf /tmp/pk && mkdir -p /tmp/pk
  if { curl -fsSL -o /tmp/pk.zip "$PACK" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/pk.zip "$PACK"; } && unzip -oq /tmp/pk.zip -d /tmp/pk && [ -f /tmp/pk/c/instagram.txt ]; then say "PACK OK"; else say "PACK FAILED"; OK=0; fi
fi
if [ $OK = 1 ]; then
  N=$(node -e 'const b=require("./dashboard/board.json");console.log(Math.max(0,...b.pieces.map(p=>+((p.id.match(/^reel-(\d+)$/)||[0,0])[1])))+1)')
  ID=reel-$N; say "next id: $ID"
  node dashboard/add.mjs --id "$ID" --type reel --title "$N 10 Claude animation styles that went viral" --made 2026-11-28 --main "$MAIN" --cover "$COVER" --pin "$PIN" --captions /tmp/pk/c --thumb /tmp/pk/thumb.jpg --duration 18 --style 'Phone Frame List' --note 'viashaan-style recreation in my colors: 10 code-made mini animations in a phone frame, list on the left, 6-card CTA grid. Gemini Puck voice + whooshes only, NO music: add your own track before posting. Post Nov 29.' 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const f="dashboard/board.json";const b=JSON.parse(fs.readFileSync(f,"utf8"));
    const p=b.pieces.find(x=>x.id===process.argv[1]); if(!p){console.log("NOT ADDED");process.exit(1);}
    p.due="2026-11-29";
    fs.writeFileSync(f,JSON.stringify(b,null,1)+"\n"); console.log("due set (due) 2026-11-29 for "+p.id+" | platforms "+Object.keys(p.status||{}).join(","));
  ' "$ID" 2>&1 | tee -a "$LOG"; A=${PIPESTATUS[0]}
  if [ -f dashboard/linkcheck.mjs ]; then timeout 600 node dashboard/linkcheck.mjs 2>&1 | tail -5 | tee -a "$LOG"; fi
  if [ "$A" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · $ID 10 Claude animation styles (voice only) on the board, due Nov 29" >> setup/missions/DONE.md
    git add -A dashboard setup/missions/DONE.md; git commit -qm "mission $M: $ID 10 Claude animation styles on the board"; say "COMMITTED"
  else say "NOT COMMITTED"; fi
else say "NOTHING INSTALLED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
