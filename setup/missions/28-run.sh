#!/usr/bin/env bash
# Mission 28 (Nov 9, 16:55): Gemini Puck voices for the EGM and Copilot-local reels + 2 free CC0 beds, all to the ClickUp inbox.
set -u
M=28; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
bash setup/missions/upload_music.sh nov9b "$LOG"
echo "28 · $(date -u +%Y-%m-%d) · Voices (egm, copilot) + 2 CC0 beds to the ClickUp inbox (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music setup/missions/DONE.md
git commit -qm "mission 28: voices + beds for egm and copilot reels"
git add "$LOG"; git commit -qm "mission 28: run log"
push
