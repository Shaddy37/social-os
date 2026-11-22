#!/usr/bin/env bash
# Mission rv81 (Sun Nov 22): Puck VO for reels 79-82 (Ollama, Qwen Code, Codex AGENTS.md, Gemini CLI -> Antigravity CLI) + real GitHub/docs screenshots + repo cards + logos. To the ClickUp inbox task.
set -u
M=rv81; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
for r in ollama/ollama QwenLM/qwen-code google-gemini/gemini-cli openai/codex; do n=$(echo $r | tr '/' '_'); curl -fsSL -o /tmp/tts/og_$n.png "https://opengraph.githubassets.com/1/$r" && say "og $n ok" || say "og $n failed"; done
for s in ollama openai googlegemini qwen alibabacloud; do curl -fsSL -o /tmp/tts/si_$s.svg "https://cdn.simpleicons.org/$s" && say "logo $s ok" || say "logo $s failed"; done
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv81 · $(date -u +%Y-%m-%d) · VO + shots r79-r82" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv81: VO + shots r79-r82"
push
