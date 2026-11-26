#!/usr/bin/env bash
# Threads th5 (Nov 26): the board said "No caption saved for this platform yet" on every Threads piece.
# Fix: Threads tab + mock + 500-char meter in app.js, add.mjs auto-loads Threads captions from --texts, backfill all Threads pieces.
set -u
M=th5; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
node scripts/patch-board-threads.mjs 2>&1 | tee -a "$LOG" | grep -q 'PATCH OK' || OK=0
node --check dashboard/assets/app.js && node --check dashboard/add.mjs && say "syntax ok" || { say "SYNTAX FAILED"; OK=0; }
[ "$OK" = 1 ] && { node scripts/threads-board-backfill.mjs 2>&1 | tee -a "$LOG"; }
node -e 'const b=require("./dashboard/board.json");const t=b.pieces.filter(p=>p.type==="threads");const w=t.filter(p=>p.copy&&p.copy.threads&&p.copy.threads[0].text);console.log("threads pieces with a caption: "+w.length+"/"+t.length);const s=w.find(p=>p.id.startsWith("2026-11-26"));if(s)console.log("sample: "+s.title+" | "+s.copy.threads[0].text.split("\n")[0]+" | alt: "+s.alt)' 2>&1 | tee -a "$LOG"
timeout 180 node scripts/board-check.mjs 2>&1 | tail -3 | tee -a "$LOG"
if [ "$OK" = 1 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · Threads captions on the board (Threads tab, mock, alt text, facts)" >> setup/missions/DONE.md
  git add dashboard/assets/app.js dashboard/add.mjs dashboard/board.json setup/missions/DONE.md
  git commit -qm "mission $M: Threads captions show on the board"; say "COMMITTED"
else say "NOT COMMITTED"; git checkout -- . 2>/dev/null; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
