#!/usr/bin/env bash
# Mission 64 (Nov 14): captions for the LinkedIn GIF piece under EVERY tab key (mission 63 had a placeholder captions file). Text only.
set -u
M=64; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
const C=JSON.parse(fs.readFileSync("linkedin/posts/2026-11-14-one-shot-reel/captions.json","utf8"));
const id="li-2026-11-14-one-shot-reel";const p=b.pieces.find(x=>x.id===id);
if(!p){console.log("FAIL no piece",id);process.exit(0)}
const pick=k=>/linkedin/i.test(k)?C.linkedin:/substack/i.test(k)?C.substack_note:/facebook|^fb/i.test(k)?C.facebook:/^x$|^x_|twitter/i.test(k)?C.x:/pinterest|pin/i.test(k)?C.pinterest:C.linkedin;
p.copy=p.copy||{};p.copy.linkedin=C.linkedin;for(const k of Object.keys(p.status||{}))p.copy[k]=pick(k);
p.note="GIF v2 ready. Post text about 1000 characters. Paste the Substack link into C1 and the SKILL reply once the guide is live.";
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");
fs.writeFileSync("linkedin/posts/2026-11-14-one-shot-reel/caption.txt",C.linkedin.map(x=>"----- "+x.label+" -----\n"+x.text).join("\n\n")+"\n");
const keys=Object.keys(p.status);const empty=keys.filter(k=>!(p.copy[k]||[]).length);
for(const k of keys)console.log("CAPTIONS",k,(p.copy[k]||[]).length,"blocks");
console.log("FINAL",id,"| tabs",keys.join(","),"| empty caption tabs:",empty.length?empty.join(","):"none","| file",fs.existsSync(p.files.main.replace(/^.*?files\//,"dashboard/files/")),"| thumb",fs.existsSync("dashboard/"+p.thumb),"| post chars",C.linkedin[0].text.length);' 2>&1 | tee -a "$LOG"
echo "64 · $(date -u +%Y-%m-%d) · LinkedIn GIF captions on every tab" >> setup/missions/DONE.md
git add -A linkedin dashboard setup/missions/DONE.md; git commit -qm "mission 64: LinkedIn GIF captions on every tab"
git add "$LOG"; git commit -qm "mission 64: run log"
push
