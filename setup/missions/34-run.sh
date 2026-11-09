#!/usr/bin/env bash
# Mission 34 (Nov 9, 19:20): gstack-light batch A, 2 Puck voices (r30 Matt Pocock skills, r31 Impeccable) to the ClickUp Music Inbox.
set -u
M=34; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "34 · $(date -u +%Y-%m-%d) · gstack-light voices r30 + r31 (run by Brain on GitHub)" >> setup/missions/DONE.md
git add setup/missions/DONE.md; git commit -qm "mission 34: voices r30 r31"
git add "$LOG"; git commit -qm "mission 34: run log"
push
