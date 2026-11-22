#!/usr/bin/env bash
# Mission rv82 (Sun Nov 22): Puck VO for reels 83-85 (DeepSeek day = Paper Halftone, context engineering = Swiss Editorial, Ollama vs LM Studio = Fight Card) + source screenshots + repo cards + logos. To the ClickUp inbox task.
set -u
M=rv82; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
for r in deepseek-ai/DeepSeek-R1 lmstudio-ai/lms ollama/ollama; do n=$(echo $r | tr '/' '_'); curl -fsSL -o /tmp/tts/og_$n.png "https://opengraph.githubassets.com/1/$r" && say "og $n ok" || say "og $n failed"; done
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
curl -fsSL -A "$UA" -o /tmp/tts/nvidia_logo.svg "https://upload.wikimedia.org/wikipedia/commons/2/21/Nvidia_logo.svg" && say "nvidia logo ok" || say "nvidia logo failed"
curl -fsSL -A "$UA" -o /tmp/tts/ds_avatar.png "https://github.com/deepseek-ai.png?size=400" && say "deepseek avatar ok" || say "deepseek avatar failed"
curl -fsSL -A "$UA" -o /tmp/tts/lms_avatar.png "https://github.com/lmstudio-ai.png?size=400" && say "lmstudio avatar ok" || say "lmstudio avatar failed"
curl -fsSL -A "$UA" -o /tmp/tts/karpathy.png "https://github.com/karpathy.png?size=460" && say "karpathy avatar ok" || say "karpathy avatar failed"
curl -fsSL -A "$UA" -o /tmp/tts/tobi.png "https://github.com/tobi.png?size=460" && say "tobi avatar ok" || say "tobi avatar failed"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv82 · $(date -u +%Y-%m-%d) · VO + shots r83-r85" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv82: VO + shots r83-r85"
push
