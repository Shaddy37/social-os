#!/usr/bin/env bash
# Mission tts4: Gemini 3.8 TTS (Puck) lines for the '10 Claude animation styles' reel. One WAV per line, uploaded to the ClickUp inbox task.
set -u
M=tts4; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
ls -la /tmp/tts 2>&1 | tee -a "$LOG"
if ls /tmp/tts/*.wav >/dev/null 2>&1; then
  cd /tmp/tts && zip -q tts4-anim-voice.zip *.wav && cd - >/dev/null
  mkdir -p /tmp/up && cp /tmp/tts/tts4-anim-voice.zip /tmp/up/
  bash setup/missions/upload_clickup.sh /tmp/up "$LOG" || say "UPLOAD HAD FAILURES"
else say "NO WAV MADE"; fi
echo "$M · $(date -u +%Y-%m-%d) · Gemini Puck lines for 10 Claude animation styles reel" >> setup/missions/DONE.md
git add "$LOG" setup/missions/DONE.md; git commit -qm "mission $M: run log"; push
