#!/usr/bin/env bash
# Mission 90 (Nov 17 evening): X tabs for today's 2 FB memes. No zip.
set -u
M=90; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/90/fix90.cjs 2>&1 | tee -a "$LOG"
echo "90 · $(date -u +%Y-%m-%d) · Nov 17 FB memes on X too (X tabs)" >> setup/missions/DONE.md
git add -A dashboard setup/missions/90 setup/missions/DONE.md; git commit -qm "mission 90: X tabs for Nov 17 memes"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 90: run log"; push
