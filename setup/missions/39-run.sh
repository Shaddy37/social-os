#!/usr/bin/env bash
# Mission 39 (Nov 9, 21:55): retake of the r35 sign-off line on the lite model (flash hit the free-tier daily cap).
set -u
M=39; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
[ -d /tmp/tts ] && bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "39 · $(date -u +%Y-%m-%d) · r35 CTA retake (run by Brain on GitHub)" >> setup/missions/DONE.md
git add setup/missions/DONE.md; git commit -qm "mission 39: r35 CTA"
git add "$LOG"; git commit -qm "mission 39: run log"
push
