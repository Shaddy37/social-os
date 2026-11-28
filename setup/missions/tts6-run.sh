#!/usr/bin/env bash
# Mission tts6 (Nov 28): Gemini Puck voiceovers for the LEARN, COLLEGE, DESIGN list reels, one request per reel.
set -u
M=tts6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tee -a "$LOG"; sleep 25
done
cp /tmp/all.json jobs/tts.json
ls -la /tmp/tts 2>&1 | tee -a "$LOG"
if ls /tmp/tts/*.wav >/dev/null 2>&1; then
  cd /tmp/tts && zip -q tts6-voices.zip *.wav && cd - >/dev/null
  mkdir -p /tmp/up6 && cp /tmp/tts/tts6-voices.zip /tmp/up6/
  bash setup/missions/upload_clickup.sh /tmp/up6 "$LOG" || say "UPLOAD HAD FAILURES"
else say "NO WAV MADE"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
