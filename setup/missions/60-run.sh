#!/usr/bin/env bash
# Mission 60 (Nov 13): put the 4 Nov 13 Facebook cards on the Pantheon board (they were in the library but not on the dashboard).
set -u
M=60; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node dashboard/add-fb.mjs jobs/fb-board.json 2>&1 | tee -a "$LOG"
ls -la dashboard/files/2026-11-13 | tee -a "$LOG"
echo "60 · $(date -u +%Y-%m-%d) · 4 FB cards on the board" >> setup/missions/DONE.md
git add -A dashboard jobs/fb-board.json setup/missions/DONE.md; git commit -qm "mission 60: Nov 13 Facebook cards on the board"
git add "$LOG"; git commit -qm "mission 60: run log"
push
