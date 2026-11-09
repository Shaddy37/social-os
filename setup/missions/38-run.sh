#!/usr/bin/env bash
# Mission 38 (Nov 9, 21:40): gstack-light batch C, 2 Puck voices (r34 magpie, r35 anatomy) + 2 fresh CC0 beds to the ClickUp Music Inbox.
set -u
M=38; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
bash setup/missions/upload_music.sh b4 "$LOG"
echo "38 · $(date -u +%Y-%m-%d) · gstack-light voices r34 + r35 + 2 beds (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music setup/missions/DONE.md; git commit -qm "mission 38: voices r34 r35 + beds"
git add "$LOG"; git commit -qm "mission 38: run log"
push
