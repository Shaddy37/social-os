#!/usr/bin/env bash
# Mission 63 (Nov 14): 2 Facebook group x-cards (Gemini 4 Hydrogen news + keeping Claude opinion; Arena look paused),
# LinkedIn GIF v2 (no tomorrow block) on the board WITH captions under every tab key (rule 0), DAILY-3 / LEARNED / USED notes.
set -u
M=63; LOG=setup/missions/$M-run.log; SHA=e15b774e3d181012a155d2207cbe447c88d8386717ce551dee29a90859310464
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/b63.zip "$(head -1 jobs/m63-url.txt)"
GOT=$(sha256sum /tmp/b63.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/b63; mkdir -p /tmp/b63; unzip -oq /tmp/b63.zip -d /tmp/b63
  bash /tmp/b63/install.sh 2>&1 | tee -a "$LOG"
  node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
const C=JSON.parse(fs.readFileSync("linkedin/posts/2026-11-14-one-shot-reel/captions.json","utf8"));
const id="li-2026-11-14-one-shot-reel";const p=b.pieces.find(x=>x.id===id);
if(!p){console.log("CHECK FAIL no piece",id);process.exit(0)}
const pick=k=>/linkedin/i.test(k)?C.linkedin:/substack/i.test(k)?C.substack_note:/facebook|^fb/i.test(k)?C.facebook:/^x$|^x_|twitter/i.test(k)?C.x:/pinterest|pin/i.test(k)?C.pinterest:C.linkedin;
p.copy=p.copy||{};p.copy.linkedin=C.linkedin;for(const k of Object.keys(p.status||{}))p.copy[k]=pick(k);
fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");
for(const k of Object.keys(p.status))console.log("CHECK li caption blocks",k,(p.copy[k]||[]).length);
fs.writeFileSync("linkedin/posts/2026-11-14-one-shot-reel/caption.txt",C.linkedin.map(x=>"----- "+x.label+" -----\n"+x.text).join("\n\n")+"\n");' 2>&1 | tee -a "$LOG"
  node -e '
const fs=require("fs");const b=JSON.parse(fs.readFileSync("dashboard/board.json","utf8"));
for(const id of ["fb-2026-11-14-gemini-receipts","fb-2026-11-14-gemini-take","li-2026-11-14-one-shot-reel"]){const q=b.pieces.find(x=>x.id===id);if(!q){console.log("FINAL FAIL missing",id);continue}
 const keys=Object.keys(q.status);const empty=keys.filter(k=>!(q.copy[k]||[]).length);const m=q.files.main.replace(/^.*?files\//,"dashboard/files/");
 console.log("FINAL",id,"| tabs",keys.join(","),"| empty caption tabs:",empty.length?empty.join(","):"none","| file",fs.existsSync(m),"| thumb",fs.existsSync("dashboard/"+q.thumb))}' 2>&1 | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
rm -f jobs/m63-url.txt; git rm -q --cached jobs/m63-url.txt 2>/dev/null
echo "63 · $(date -u +%Y-%m-%d) · FB x-cards Gemini + LI GIF v2 with captions" >> setup/missions/DONE.md
git add -A facebook linkedin dashboard jobs setup/missions/DONE.md; git commit -qm "mission 63: FB x-cards + LinkedIn GIF v2 installed with captions"
git add "$LOG"; git commit -qm "mission 63: run log"
push
