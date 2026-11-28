#!/usr/bin/env bash
# Mission ws2: PLUGINS (reel-99) and STARS (reel-101) are already posted. Clear their slots, reflow the rest, sort SCHEDULE.md.
set -u
M=ws2; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const fs=require("fs");const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B));
const get=id=>b.pieces.find(p=>p.id===id);
for(const id of ["reel-99","reel-101"]){const p=get(id);if(p){delete p.slot;p.note=String(p.note||"").replace(/^POST [^.]*\.\s*/,"");p.note="Already posted (Shadab, Nov 27-28). "+p.note.replace(/^Already posted[^.]*\.\s*/,"");console.log("cleared "+id);}}
const plan=[["reel-100","Thu Dec 3, 8:00 PM PKT"],["reel-102","Fri Dec 4, 1:00 PM PKT"],["reel-103","Fri Dec 4, 8:00 PM PKT"],["reel-104","Sat Dec 5, 1:00 PM PKT"],["reel-105","Sat Dec 5, 8:00 PM PKT"],["reel-106","Sun Dec 6, 1:00 PM PKT"],["reel-107","Sun Dec 6, 8:00 PM PKT"]];
for(const [id,slot] of plan){const p=get(id);if(!p)continue;p.slot=slot;p.note="POST "+slot+". "+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");console.log(id+" -> "+slot);}
fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n");
const mon={Nov:10,Dec:11};const at=s=>{const m=s.match(/^\w+ (\w+) (\d+), (\d+):(\d+) (AM|PM)/);let h=+m[3]%12+(m[5]==="PM"?12:0);return Date.UTC(2026,mon[m[1]],+m[2],h,+m[4]);};
const rows=b.pieces.filter(p=>p.type==="reel"&&p.slot).sort((a,c)=>at(a.slot)-at(c.slot));
let md="# Reel posting slots (twice a day, 1:00 PM + 8:00 PM PKT)\n\nFrom dashboard/board.json. Post the reel at its slot, then send the DM reply (on the card) to everyone who comments the keyword.\n\n| slot | reel | keyword | DM link |\n|---|---|---|---|\n";
for(const p of rows){md+="| "+p.slot+" | "+p.id+" "+String(p.title).slice(0,60)+" | "+((p.dm||{}).keyword||"")+" | "+(((p.dm||{}).text||"").match(/https:\/\/\S+/)||[""])[0]+" |\n";}
fs.writeFileSync("instagram/reels/SCHEDULE.md",md);console.log("schedule rows "+rows.length);
' < /dev/null 2>&1 | tee -a "$LOG"
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; grep -E "failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard instagram/reels/SCHEDULE.md "$LOG"; git commit -qm "mission $M: slots reflowed"; say COMMITTED; else say "LINKCHECK not clean"; git checkout -- dashboard; git add "$LOG"; git commit -qm "mission $M: log"; fi
push
