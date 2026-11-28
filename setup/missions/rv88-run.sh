#!/usr/bin/env bash
# Mission rv88: add '30 best Claude plugins' v2 (real GitHub avatars, sansser style, 56.5s) to the board. Due 2026-11-29.
set -u
M=rv88; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || { say "TASK FETCH FAILED"; OK=0; }
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes(process.argv[1])).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")' "$1"; }
MAIN=$(url rv88-main.mp4); COVER=$(url rv88-cover.jpg); PIN=$(url rv88-pin.jpg); PACK=$(url rv88-pack.zip)
say "urls: main=${MAIN:+yes} cover=${COVER:+yes} pin=${PIN:+yes} pack=${PACK:+yes}"
[ -n "$MAIN" ] && [ -n "$PACK" ] || OK=0
if [ $OK = 1 ]; then
  rm -rf /tmp/pk && mkdir -p /tmp/pk
  if { curl -fsSL -o /tmp/pk.zip "$PACK" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/pk.zip "$PACK"; } && unzip -oq /tmp/pk.zip -d /tmp/pk && [ -f /tmp/pk/c/instagram.txt ]; then say "PACK OK"; else say "PACK FAILED"; OK=0; fi
fi
if [ $OK = 1 ]; then
  N=$(node -e 'const b=require("./dashboard/board.json");console.log(Math.max(0,...b.pieces.map(p=>+((p.id.match(/^reel-(\d+)$/)||[0,0])[1])))+1)')
  ID=reel-$N; say "next id: $ID"
  node dashboard/add.mjs --id "$ID" --type reel --title "$N The 30 best Claude plugins, sorted by job" --made 2026-11-28 --main "$MAIN" --cover "$COVER" --pin "$PIN" --captions /tmp/pk/c --thumb /tmp/pk/thumb.jpg --duration 57 --style 'Sansser Grid' --note 'Sansser-style grid, real GitHub avatars for all 30, live stars (Nov 27, 4,348,262 total). Scratch voice (am_puck); swap to Gemini Puck later. Post Nov 29. Reel 3 (Charlie version, same topic) posted Nov 28, keep captions different.' 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const f="dashboard/board.json";const b=JSON.parse(fs.readFileSync(f,"utf8"));
    const p=b.pieces.find(x=>x.id===process.argv[1]); if(!p){console.log("NOT ADDED");process.exit(1);}
    const ref=b.pieces.filter(x=>x.type==="reel").reverse().find(x=>["due","due_date","dueDate"].some(k=>x[k]));
    const k=ref?["due","due_date","dueDate"].find(k=>ref[k]):"due"; p[k]="2026-11-29";
    fs.writeFileSync(f,JSON.stringify(b,null,1)+"\n"); console.log("due set ("+k+") 2026-11-29 for "+p.id+" | platforms "+Object.keys(p.status||{}).join(","));
  ' "$ID" 2>&1 | tee -a "$LOG"; A=${PIPESTATUS[0]}
  if [ -f dashboard/linkcheck.mjs ]; then timeout 600 node dashboard/linkcheck.mjs 2>&1 | tail -5 | tee -a "$LOG"; fi
  if [ "$A" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · $ID 30 best Claude plugins (v2 real logos) on the board, due Nov 29" >> setup/missions/DONE.md
    git add -A dashboard setup/missions/DONE.md; git commit -qm "mission $M: $ID 30 best Claude plugins on the board"; say "COMMITTED"
  else say "NOT COMMITTED"; fi
else say "NOTHING INSTALLED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
