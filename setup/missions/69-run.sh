#!/usr/bin/env bash
# Mission 69 (Nov 15): Agora gets a daily checklist (one box per post, per platform, from the owner's daily plan) and a MISSED list
# (earlier days, grouped by the day it was due: post today / move to a day / I posted it / skip). New status "skipped", new field "due".
set -u
M=69; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
b.plan=b.plan||{instagram:{reel:2,carousel:1,single:1},facebook:{reel:2,carousel:1,single:1,linkedin:1},facebook_group:{facebook:2},linkedin:{linkedin:1},x:{x:3,linkedin:1},substack_note:{linkedin:1},tiktok:{reel:2,carousel:1},youtube:{reel:2},pinterest:{reel:2,carousel:1,single:1,linkedin:1}};
b.manual=b.manual||{};
const held=b.pieces.filter(p=>p.made==="2026-11-14"&&(p.type==="linkedin"||p.type==="substack")&&Object.values(p.status||{}).some(s=>s!=="posted"&&s!=="skipped"));
held.forEach(p=>{p.due="2026-11-16"});
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");
console.log("PLAN set:",Object.entries(b.plan).map(([k,v])=>k+" "+Object.values(v).reduce((a,c)=>a+c,0)).join(", "));
console.log("HELD FOR MON NOV 16:",held.map(p=>p.id).join(", ")||"none");' 2>&1 | tee -a "$LOG"
node setup/missions/69-apply.cjs 2>&1 | tee -a "$LOG"
echo "69 · $(date -u +%Y-%m-%d) · dashboard: daily checklist + missed posts (post today / move / skip)" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 69: daily checklist + missed posts on the dashboard"
git add "$LOG"; git commit -qm "mission 69: run log"
push
