#!/usr/bin/env bash
# Mission 47 (Nov 12, 22:50 PKT): Greek marble statue versions of Shadab's pointing photos for the Greek dashboard.
# Commits dashboard/assets/statue-*.png and uploads them to the ClickUp inbox task so Brain can check them.
set -u
M=47; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/statue_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/statues; cp dashboard/assets/statue-*.png /tmp/statues/ 2>/dev/null && bash setup/missions/upload_clickup.sh /tmp/statues "$LOG"
echo "47 · $(date -u +%Y-%m-%d) · Greek statue images for the dashboard (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A dashboard/assets setup/missions/DONE.md; git commit -qm "mission 47: Greek statue images"
git add "$LOG"; git commit -qm "mission 47: run log"
push
