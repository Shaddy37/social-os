#!/usr/bin/env bash
# Mission rv65 (Fri Nov 20): Puck VO for reel 62 (Claude Code subagents) + real docs screenshots of code.claude.com/docs/en/sub-agents. All to the ClickUp inbox task.
set -u
M=rv65; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv65 · $(date -u +%Y-%m-%d) · VO r62 + subagent docs shots" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv65: VO r62 + docs shots"
push
