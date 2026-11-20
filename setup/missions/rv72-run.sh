#!/usr/bin/env bash
# Mission rv72 (Fri Nov 20): DM + comment packs for every reel (58 to 68) on the board, DM PACK panel in the drawer.
set -u
M=rv72; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 setup/missions/rv72/make_packs.py 2>&1 | tee -a "$LOG"
if [ -s setup/missions/rv72/packs.json ]; then
  node setup/missions/rv72/apply-packs.mjs 2>&1 | tee -a "$LOG"
  node -e 'const b=require("./dashboard/board.json");const r=b.pieces.filter(p=>/^reel-(5[89]|6[0-8])$/.test(p.id));console.log("reels on board 58-68: "+r.length+", with pack: "+r.filter(p=>p.pack&&p.pack.length).length);for(const p of r)console.log(p.id+" due "+(p.due||"-")+" pack "+((p.pack||[]).length)+" txt "+require("fs").existsSync("dashboard/"+((p.files||{}).pack||"x")))' 2>&1 | tee -a "$LOG"
  echo "rv72 · $(date -u +%Y-%m-%d) · DM + comment packs for reels 58-68, DM PACK panel" >> setup/missions/DONE.md
else
  say "PACKS FAILED, nothing installed"
fi
git add -A instagram dashboard setup/missions "$LOG" 2>/dev/null
git commit -qm "mission rv72: DM packs for reels 58-68 on the board"
push
