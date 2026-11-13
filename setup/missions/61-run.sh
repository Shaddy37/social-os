#!/usr/bin/env bash
# Mission 61 (Nov 13): the 4 Facebook group pieces had captions under copy.facebook but their tab is facebook_group,
# so the dashboard showed no captions. Copy them to every platform key the piece has.
set -u
M=61; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
say "how index.html reads captions:"; grep -o "copy[^;]\{0,80\}" dashboard/index.html | head -8 | tee -a "$LOG"
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
const ids=["fb-2026-11-13-keep-one","fb-2026-11-13-claude-meetings","fb-2026-11-13-bingo","fb-2026-11-13-tier"];
for(const id of ids){const p=b.pieces.find(x=>x.id===id);if(!p){console.log("MISSING",id);continue}
 const src=(p.copy||{}).facebook||[];p.copy=p.copy||{};
 for(const k of Object.keys(p.status||{})){p.copy[k]=src}
 p.copy.facebook_group=src;p.copy.facebook=src;
 console.log("FIXED",id,"platforms:",Object.keys(p.status).join(","),"| caption blocks:",src.length,"| keys:",Object.keys(p.copy).join(","))}
const ex=b.pieces.find(x=>x.copy&&Object.keys(x.status||{}).includes("facebook_group")&&!ids.includes(x.id));
console.log("other group piece copy keys:",ex?Object.keys(ex.copy).join(","):"none");
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");' 2>&1 | tee -a "$LOG"
echo "61 · $(date -u +%Y-%m-%d) · FB group captions on the board" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 61: FB group captions visible"
git add "$LOG"; git commit -qm "mission 61: run log"
push
