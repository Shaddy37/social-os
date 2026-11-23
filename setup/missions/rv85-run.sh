#!/usr/bin/env bash
# Mission rv85 (Tue Nov 24): Puck VO for code-list reels W1-W3 + logos. To the ClickUp inbox task.
set -u
M=rv85; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
for a in google-gemini openai github; do curl -fsSL -A "$UA" -o /tmp/tts/av_$a.png "https://github.com/$a.png?size=460" && say "avatar $a ok" || say "avatar $a failed"; done
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv85 · $(date -u +%Y-%m-%d) · VO W1-W3" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv85: VO W1-W3"
push
