#!/usr/bin/env bash
# Mission 212: mark Fri Dec 11 Learn AI for Free in 2027 LinkedIn Drop as posted (Shadab, Dec 11 9:34 PKT: "done posted i commented").
set -u
M=212; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
cp dashboard/board.json /tmp/board.before.json
node -e '
const fs=require("fs");const F="dashboard/board.json";const b=JSON.parse(fs.readFileSync(F,"utf8"));
const marks=[["li-2026-12-11-free-ai-path-2027","linkedin"]];let bad=0;
for(const [id,ch] of marks){const p=b.pieces.find(q=>q.id===id);if(!p){console.log("MISSING piece",id);bad++;continue}
 p.status=p.status||{};p.posted=p.posted||{};p.status[ch]="posted";p.posted[ch]="2026-12-11";
 console.log("FINAL",id,"| status",JSON.stringify(p.status),"| posted",JSON.stringify(p.posted));}
fs.writeFileSync(F,JSON.stringify(b,null,1)+"\n");process.exit(bad?3:0);' 2>&1 | tee -a "$LOG"; [ "${PIPESTATUS[0]}" = 0 ] || OK=0
[ "$OK" = 1 ] && { node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")' 2>&1 | tee -a "$LOG"; }
node scripts/li-90.mjs status --for 2026-12-12 2>&1 | tee -a "$LOG" >/dev/null
if [ "$OK" = 1 ]; then
  echo "212 · $(date -u +%Y-%m-%d) · Fri Dec 11 Learn AI for Free in 2027 LinkedIn Drop marked posted." >> setup/missions/DONE.md
  git add -A dashboard/board.json setup/missions/DONE.md; git commit -qm "mission $M: Fri Dec 11 free AI path LinkedIn posted" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
