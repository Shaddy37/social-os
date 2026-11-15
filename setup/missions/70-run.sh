#!/usr/bin/env bash
# Mission 70 (Nov 15, 9:08 PM): owner said "skip them": every piece due before 2026-11-15 that is still open on any platform gets
# status skipped on those platforms (kept on the board, reversible: click the chip to set it back to ready).
set -u
M=70; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));const CUT="2026-11-15",AT="2026-11-15T21:08";
let pieces=0,plats=0;
for(const p of b.pieces){const due=p.due||p.made;if(!(due<CUT))continue;const open=Object.keys(p.status||{}).filter(k=>p.status[k]!=="posted"&&p.status[k]!=="skipped");if(!open.length)continue;
 p.skipped=p.skipped||{};open.forEach(k=>{p.status[k]="skipped";p.skipped[k]=AT});pieces++;plats+=open.length;}
const still=b.pieces.filter(p=>(p.due||p.made)<CUT&&Object.values(p.status||{}).some(s=>s!=="posted"&&s!=="skipped")).length;
const held=b.pieces.filter(p=>p.due==="2026-11-16").map(p=>p.id);
fs.copyFileSync(F,F+".bak");fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");
console.log("FINAL skipped",pieces,"pieces,",plats,"platform posts | still missed:",still,"| kept for Mon Nov 16:",held.join(", "),"| board pieces",b.pieces.length);' 2>&1 | tee -a "$LOG"
echo "70 · $(date -u +%Y-%m-%d) · skipped every missed piece before Nov 15" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 70: missed pieces before Nov 15 skipped"
git add "$LOG"; git commit -qm "mission 70: run log"
push
