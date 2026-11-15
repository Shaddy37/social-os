#!/usr/bin/env bash
# Mission rv52 (Nov 15): Puck VO for reels 52 (Demis Hassabis, Orbit Dial) and 53 (Dartmouth 1956, Paper Halftone)
# plus real source screenshots (Nobel press release, DeepMind blog, Wikipedia, the 1955 Dartmouth proposal). Everything lands on the ClickUp inbox task.
set -u
M=rv52; LOG=setup/missions/$M-run.log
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
echo "rv52 · $(date -u +%Y-%m-%d) · VO reels 52-53 + source shots" >> setup/missions/DONE.md
git add jobs/docshots.json jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv52: VO reels 52-53 + source shots"
push
