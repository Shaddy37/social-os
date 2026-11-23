#!/usr/bin/env bash
# Mission rv83 (Mon Nov 23): Puck VO for reels 86-88 (Hugging Face = Orbit Dial, llama.cpp = Paper Trail, OpenCode = Kinetic) + source shots + repo cards + logos. To the ClickUp inbox task.
set -u
M=rv83; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
for r in huggingface/transformers ggml-org/llama.cpp anomalyco/opencode; do n=$(echo $r | tr '/' '_'); curl -fsSL -o /tmp/tts/og_$n.png "https://opengraph.githubassets.com/1/$r" && say "og $n ok" || say "og $n failed"; done
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
for a in huggingface ggerganov ggml-org anomalyco sst meta-llama; do curl -fsSL -A "$UA" -o /tmp/tts/av_$a.png "https://github.com/$a.png?size=460" && say "avatar $a ok" || say "avatar $a failed"; done
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv83 · $(date -u +%Y-%m-%d) · VO + shots r86-r88" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv83: VO + shots r86-r88"
push
