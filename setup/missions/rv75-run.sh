#!/usr/bin/env bash
# Mission rv75 (Sat Nov 21): real Claude Code docs screenshots for reels 69-73 (rv74 voices are done; playwright was missing there). To the ClickUp inbox task.
set -u
M=rv75; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv75 · $(date -u +%Y-%m-%d) · docs shots r69-r73" >> setup/missions/DONE.md
git add setup/missions/DONE.md "$LOG"; git commit -qm "mission rv75: docs shots r69-r73"
push
