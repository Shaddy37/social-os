#!/usr/bin/env bash
# Mission rv94: add 3 reels to the board. Charlie-style 20 AI creator tools (Tue Dec 1), 8 free tools replace SaaS bill (Wed Dec 2), 8 free Mac apps (Wed Dec 2).
set -u
M=rv94; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || { say "TASK FETCH FAILED"; git add "$LOG"; git commit -qm "mission $M: run log"; push; exit 0; }
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes(process.argv[1])).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")' "$1"; }
ADDED=0; IDS=""
add_one() {
  local P=$1 TITLE=$2 DUE=$3 DUR=$4 STYLE=$5 NOTE=$6
  local MAIN COVER PIN PACK
  MAIN=$(url $P-main.mp4); COVER=$(url $P-cover.jpg); PIN=$(url $P-pin.jpg); PACK=$(url $P-pack.zip)
  say "$P urls: main=${MAIN:+yes} cover=${COVER:+yes} pin=${PIN:+yes} pack=${PACK:+yes}"
  [ -n "$MAIN" ] && [ -n "$PACK" ] || { say "$P SKIPPED (missing files)"; return; }
  rm -rf /tmp/pk && mkdir -p /tmp/pk
  if { curl -fsSL -o /tmp/pk.zip "$PACK" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/pk.zip "$PACK"; } && unzip -oq /tmp/pk.zip -d /tmp/pk && [ -f /tmp/pk/c/instagram.txt ]; then say "$P PACK OK"; else say "$P PACK FAILED"; return; fi
  local N ID
  N=$(node -e 'const b=require("./dashboard/board.json");console.log(Math.max(0,...b.pieces.map(p=>+((p.id.match(/^reel-(\d+)$/)||[0,0])[1])))+1)')
  ID=reel-$N; say "$P next id: $ID"
  node dashboard/add.mjs --id "$ID" --type reel --title "$N $TITLE" --made 2026-11-28 --main "$MAIN" --cover "$COVER" --pin "$PIN" --captions /tmp/pk/c --thumb /tmp/pk/thumb.jpg --duration "$DUR" --style "$STYLE" --note "$NOTE" 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const f="dashboard/board.json";const b=JSON.parse(fs.readFileSync(f,"utf8"));
    const p=b.pieces.find(x=>x.id===process.argv[1]); if(!p){console.log("NOT ADDED "+process.argv[1]);process.exit(1);}
    p.due=process.argv[2];
    fs.writeFileSync(f,JSON.stringify(b,null,1)+"\n"); console.log("due set (due) "+process.argv[2]+" for "+p.id+" | platforms "+Object.keys(p.status||{}).join(","));
  ' "$ID" "$DUE" 2>&1 | tee -a "$LOG"
  [ "${PIPESTATUS[0]}" = 0 ] && { ADDED=$((ADDED+1)); IDS="$IDS $ID"; }
}
add_one rv94 "20 best free AI tools for creators, sorted by what you make" 2026-12-01 31 "Charlie Dock" "Charlie Hills style: rolling star total 912,989, 20 real logos into a collection dock (images, video, voice, audio), slot-machine hero card, row picker ending. Live stars Nov 28. Stand-in Puck voice, no music (add your own). Send-to-a-creator CTA."
add_one rv95 "8 free tools that replace your startup's SaaS bill" 2026-12-02 39 "Sansser Cards" "Sansser style: invoice hook (8 paid tools struck, total cancelled, 8 FREE SWAPS stamp), real logos, live stars Nov 28, INSTEAD OF tag, custom animation per tool, Supabase last. Stand-in Puck voice, no music (add your own). Which one first CTA."
add_one rv96 "8 free Mac apps that should come built in" 2026-12-02 31 "Sansser Cards" "Sansser style: Mac desktop hook with dock bounce, real app icons from each repo, live stars Nov 28, custom macOS animation per app, IINA last. Stand-in Puck voice, no music (add your own). Save for your next Mac CTA."
say "ADDED $ADDED:$IDS"
if [ -f dashboard/linkcheck.mjs ]; then timeout 600 node dashboard/linkcheck.mjs 2>&1 | tail -5 | tee -a "$LOG"; fi
if [ "$ADDED" -gt 0 ]; then
  echo "$M · $(date -u +%Y-%m-%d) ·$IDS on the board (creators Dec 1, SaaS bill + Mac apps Dec 2)" >> setup/missions/DONE.md
  git add -A dashboard setup/missions/DONE.md; git commit -qm "mission $M:$IDS on the board"; say "COMMITTED"
else say "NOTHING INSTALLED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
