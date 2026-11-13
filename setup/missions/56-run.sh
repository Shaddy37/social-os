#!/usr/bin/env bash
# Mission 56 (Nov 13): reel 47 "7 Claude Code shortcuts" voiceover (Gemini 3.8 TTS Puck, jobs/tts.json) + real docs screenshots.
set -u
M=56; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
ls -la /tmp/tts 2>/dev/null | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/docshots.mjs jobs/docshots.json /tmp/tts 2>&1 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "56 · $(date -u +%Y-%m-%d) · reel 47 VO + docs shots" >> setup/missions/DONE.md
git add scripts/docshots.mjs jobs/docshots.json setup/missions/DONE.md "$LOG"; git commit -qm "mission 56: reel 47 VO + docs shots"
push
