#!/usr/bin/env bash
# Mission 68 (Nov 15): 2 FB group TEXT posts (crazy fact + contrarian take, owner's ask). No image cards (Arena + x-cards rejected).
set -u
M=68; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p dashboard/files/2026-11-15
for s in korea-ai-exam meituan-longcat; do cp dashboard/assets/thumbs/fb-2026-11-15-$s.svg dashboard/files/2026-11-15/fb-$s.svg; done
printf '\n- Nov 15: owner asked for group posts as "crazy fact + contrarian take". Made as plain TEXT posts (no card), 3 versions each, source in first comment.\n' >> facebook/LEARNED.md
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
const keys=Object.keys(b.routing||{});const type=keys.find(k=>/group/i.test(k))||keys.find(k=>/^fb|facebook/i.test(k))||"facebook";const plats=b.routing[type]||["facebook_group"];
const ex=b.pieces.map(p=>(p.files||{}).main||"").find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf("files/")):"";
const rd=f=>fs.existsSync(f)?fs.readFileSync(f,"utf8").trim():"";
const S=[{s:"korea-ai-exam",title:"FB group: top scorer admits AI took his exam (blame the exam)",alt:"Text post: South Korea tax exam top scorer, 397.5 of 400, admits AI cheating"},
{s:"meituan-longcat",title:"FB group: food delivery app ships a model 0.7 points behind Claude Opus 5",alt:"Text post: Meituan LongCat-2.5, 1.6T parameters, no Nvidia GPUs, MIT license"}];
const how="Plain TEXT post, no image. Post V1 in one group, V2 in the next, V3 in the third. Source goes in the first comment only where links are allowed. Reply to every comment in the first hour.";
for(const x of S){const src="facebook/library/posts/2026-11-15-"+x.s;const id="fb-2026-11-15-"+x.s;
 const blocks=["v1","v2","v3"].map((v,i)=>({label:"Version "+(i+1)+" (rotate across groups)",text:rd(src+"/"+v+".txt")})).filter(z=>z.text);
 const c=rd(src+"/comment.txt");if(c)blocks.push({label:"First comment (only where links are allowed)",text:c});
 const copy=Object.fromEntries([...plats,"facebook_group"].map(k=>[k,blocks]));
 const p={id,type,title:x.title,made:"2026-11-15",note:"Crazy fact + contrarian take. Text only.",format:"text",style:"Plain text (no card)",files:{main:pre+"files/2026-11-15/fb-"+x.s+".svg"},status:Object.fromEntries(plats.map(q=>[q,"ready"])),posted:{},copy,alt:x.alt,thumb:"assets/thumbs/"+id+".svg",how};
 const i=b.pieces.findIndex(q=>q.id===id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);
 console.log("FINAL",id,"| tabs",Object.keys(p.status).join(","),"| blocks",blocks.length,"| empty caption tabs:",empty.length?empty.join(","):"none","| file",fs.existsSync("dashboard/files/2026-11-15/fb-"+x.s+".svg"),"| thumb",fs.existsSync("dashboard/"+p.thumb));}
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");console.log("FINAL board pieces",b.pieces.length);' 2>&1 | tee -a "$LOG"
echo "68 · $(date -u +%Y-%m-%d) · 2 FB group text posts (Korea AI exam, Meituan LongCat)" >> setup/missions/DONE.md
git add -A facebook dashboard setup/missions/DONE.md; git commit -qm "mission 68: 2 FB group text posts on the board"
git add "$LOG"; git commit -qm "mission 68: run log"
push
