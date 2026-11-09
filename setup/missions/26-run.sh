#!/usr/bin/env bash
# Mission 26, run by Brain on GitHub (Nov 9, 12:45): secrets check, Gemini 3.8 voice for MiroFish, free music pull, both uploaded to ClickUp.
set -u
M=26; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
[ -n "${GEMINI_API_KEY:-}" ] && say "SECRET GEMINI_API_KEY: present" || say "SECRET GEMINI_API_KEY: missing"
[ -n "${CLICKUP_TOKEN:-}" ] && say "SECRET CLICKUP_TOKEN: present" || say "SECRET CLICKUP_TOKEN: missing"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
python3 scripts/music_pull.py 2>&1 | tee -a "$LOG"
bash setup/missions/upload_music.sh mirofish "$LOG"
echo "26 · $(date -u +%Y-%m-%d) · Gemini 3.8 voice + free music for MiroFish to the ClickUp inbox (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A music setup/missions/DONE.md
git commit -qm "mission 26: voice + music for mirofish"
git add "$LOG"; git commit -qm "mission 26: run log"
push
