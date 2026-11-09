#!/usr/bin/env bash
# Mission 32 (Nov 9, 18:20): batch 1 of the 200-reel sprint, 5 Puck voices + 2 CC0 beds to the ClickUp Music Inbox.
set -u
M=32; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
bash setup/missions/upload_music.sh b1 "$LOG"
echo "32 · $(date -u +%Y-%m-%d) · batch 1 voices (r25-r29) + 2 beds (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music setup/missions/DONE.md; git commit -qm "mission 32: batch 1 voices + beds"
git add "$LOG"; git commit -qm "mission 32: run log"
push
