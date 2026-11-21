#!/usr/bin/env bash
# Mission rv74 (Sat Nov 21): Puck VO for reels 69-73 (evergreen Claude Code batch: skills, status line, output styles, permissions, GitHub Action) + docs shots. To the ClickUp inbox task.
set -u
M=rv74; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv74 · $(date -u +%Y-%m-%d) · VO r69-r73 + docs shots" >> setup/missions/DONE.md
git add jobs setup/missions/DONE.md "$LOG"; git commit -qm "mission rv74: VO r69-r73 + docs shots"
push
