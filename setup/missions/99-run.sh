#!/usr/bin/env bash
# Mission 99: repair dashboard/board.json (JSON broke when the local 'ticks' commit was rebased onto mission 98).
set -u
M=99; LOG=setup/missions/$M-run.log; D=setup/missions/99
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git fetch -q --unshallow 2>/dev/null || git fetch -q --depth=50 origin main 2>/dev/null
git log --oneline -4 -- dashboard/board.json | tee -a "$LOG"
node $D/fix99.cjs 2>&1 | tee -a "$LOG"
node -e "const b=JSON.parse(require('fs').readFileSync('dashboard/board.json','utf8'));console.log('FINAL CHECK board.json valid')" 2>&1 | tee -a "$LOG"
git diff --stat -- dashboard/board.json | tail -2 | tee -a "$LOG"
echo "99 · $(date -u +%Y-%m-%d) · repaired board.json after ticks merge" >> setup/missions/DONE.md
git add -A dashboard/board.json setup/missions/99 setup/missions/DONE.md; git commit -qm "mission 99: repair board.json"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 99: run log"; push
