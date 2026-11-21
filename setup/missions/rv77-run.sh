#!/usr/bin/env bash
# Mission rv77 (Sat Nov 21): Puck VO for reel 74 (Boris Cherny's Claude Code setup, gstack-style Kinetic) + real thread screenshots + his public GitHub avatar. To the ClickUp inbox task.
set -u
M=rv77; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
curl -fsSL -o /tmp/tts/bc_github.png "https://github.com/bcherny.png?size=800" && say "github avatar ok" || say "github avatar failed"
curl -fsSL -A 'Mozilla/5.0' -o /tmp/tts/bc_x.jpg "https://unavatar.io/x/bcherny?fallback=false" && say "x avatar ok" || say "x avatar failed"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv77 · $(date -u +%Y-%m-%d) · VO + thread shots + avatar for reel 74 (Boris setup)" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv77: VO + assets r74"
push
