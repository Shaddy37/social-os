#!/usr/bin/env bash
# Mission 25, run by Brain on GitHub (Nov 9, 12:20): music pipe v2 (upload to ClickUp, nothing in git) + remove mission 24's audio files.
set -u
M=25; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
git rm -rq music/inbox 2>/dev/null && say "REMOVED music/inbox (audio stays out of git)"
grep -qx 'music/inbox/' .gitignore 2>/dev/null || echo 'music/inbox/' >> .gitignore
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
bash setup/missions/upload_music.sh mirofish "$LOG"
echo "25 · $(date -u +%Y-%m-%d) · Music pipe v2: picks upload to the ClickUp Music Inbox task, audio out of git (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music .gitignore setup/missions/DONE.md
git commit -qm "mission 25: music pipe v2, audio out of git"
git add "$LOG"; git commit -qm "mission 25: run log"
push
