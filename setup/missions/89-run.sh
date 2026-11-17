#!/usr/bin/env bash
# Mission 89 (Nov 17 evening): record 2 owner rule changes: LinkedIn topics from anywhere (overrides the mission 88 note), no reels on X. Takes reels' x tabs off the board.
set -u
M=89; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
printf '\n## Nov 17 evening (Shadab), REPLACES the note above: "linkedin topics comes from anywhere from anywhere no need to focus on myself anymore". Topics can be news, other builders, tools, research or viral demos. Credit the source in C1, never in the hook. And "i am not posting reels to the x anymore": X = LinkedIn rewrite + IG singles + memes/news.\n' >> brand/LEARNED.md
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));let n=0;
const rt=Object.keys(b.routing||{}).find(k=>/reel/.test(k));if(rt&&Array.isArray(b.routing[rt])&&b.routing[rt].includes("x")){b.routing[rt]=b.routing[rt].filter(k=>k!=="x");console.log("FINAL routing",rt,"x removed")}else console.log("FINAL routing",rt,"has no x:",JSON.stringify(rt?b.routing[rt]:null));
const t=new Date(Date.now()+5*36e5).toISOString().slice(0,10);
for(const p of b.pieces){if(p.type!==rt||!p.status||!("x" in p.status))continue;if(p.status.x==="posted"||(p.due||p.made)<t)continue;delete p.status.x;if(p.copy)delete p.copy.x;n++}
fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");console.log("FINAL upcoming reels with an x tab removed:",n);
const li=fs.readFileSync(".agent/rules/02-linkedin-2026.md","utf8");console.log("FINAL rules 02 updated:",/Topics come from anywhere/.test(li),"| x README no reels:",/NO reels on X/.test(fs.readFileSync("x/README.md","utf8")));' 2>&1 | tee -a "$LOG"
echo "89 · $(date -u +%Y-%m-%d) · rules: LinkedIn topics from anywhere, 8-10 word hooks with a number, no reels on X" >> setup/missions/DONE.md
git add -A dashboard brand setup/missions/DONE.md; git commit -qm "mission 89: owner rule changes recorded"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 89: run log"; push
