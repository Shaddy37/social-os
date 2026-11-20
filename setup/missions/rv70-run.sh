#!/usr/bin/env bash
# Mission rv70 (Fri Nov 20): Puck VO for reel 68 (10 worlds, one paper plane). To the ClickUp inbox task.
set -u
M=rv70; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv70 · $(date -u +%Y-%m-%d) · VO r68" >> setup/missions/DONE.md
git add jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv70: VO r68"
push
