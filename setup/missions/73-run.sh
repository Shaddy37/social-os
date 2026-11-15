#!/usr/bin/env bash
# Mission 73 (Nov 15, 10 PM): Monday LinkedIn post rewritten to the Nov 2026 rules. Sync the board, scan it.
set -u
M=73; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/73-apply.cjs 2>&1 | tee -a "$LOG"
node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("BOARD JSON OK")' 2>&1 | tee -a "$LOG"
node scripts/slop-scan.mjs linkedin/posts/2026-11-14-one-shot-reel/caption.txt 2>&1 | tee -a "$LOG"
echo "73 · $(date -u +%Y-%m-%d) · Monday LinkedIn post rewritten, board synced" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 73: Monday LinkedIn captions synced to board"
git add "$LOG"; git commit -qm "mission 73: run log"
push
