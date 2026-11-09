#!/usr/bin/env bash
# Mission 21, run by Brain on GitHub (Nov 9, 10:47): Shadab: "we are not adding simply templates to use them again a proper
# system why would i post same tv reel again make sure that new agent add assets proper animations like you".
set -u
M=21; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
python3 setup/missions/21-edit.py 2>&1 | tee -a "$LOG"
echo "21 · $(date -u +%Y-%m-%d) · Reels are made fresh every time: director loop in START-HERE, library = study only (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram AGENTS.md setup/missions/DONE.md
git commit -qm "mission 21: every reel made fresh, the director loop, library = study only"
git add "$LOG"; git commit -qm "mission 21: run log"
push
