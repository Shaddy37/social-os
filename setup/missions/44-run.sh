#!/usr/bin/env bash
# Mission 44 (Nov 12, 18:10 PKT): Gemini 3.8 TTS (Puck) voiceovers for reel 45 (claude-seo) and reel 46 (rea-video)
# from jobs/tts.json, then upload the WAVs to the ClickUp inbox task (jobs/music.json clickup_task).
set -u
M=44; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
ls -la /tmp/tts 2>/dev/null | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "44 · $(date -u +%Y-%m-%d) · VO for reels 45 + 46 (run by Brain on GitHub)" >> setup/missions/DONE.md
git add setup/missions/DONE.md "$LOG"; git commit -qm "mission 44: run log"
push
