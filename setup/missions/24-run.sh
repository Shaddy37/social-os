#!/usr/bin/env bash
# Mission 24, run by Brain on GitHub (Nov 9, 12:15): first free auto-music pull (Openverse CC0) for the MiroFish reel.
set -u
M=24; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
pip install -q pillow numpy >/dev/null 2>&1
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
ls -la music/inbox/mirofish 2>&1 | tee -a "$LOG"
echo "24 · $(date -u +%Y-%m-%d) · Free auto-music pipe (Openverse CC0/CC BY -> music/inbox, PNG handoff), first pull for MiroFish (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music setup/missions/DONE.md
git commit -qm "mission 24: free music pull for mirofish"
git add "$LOG"; git commit -qm "mission 24: run log"
push
