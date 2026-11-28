#!/usr/bin/env bash
# Mission rl2 (Nov 28): GitHub avatars for the PYTHON, TERMINAL, STACK list reels + Gemini Puck VO (3 requests).
set -u
M=rl2; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=/tmp/rl2; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in 567-labs Arize-ai BerriAI BurntSushi D4Vinci Delgan Significant-Gravitas Textualize activepieces agno-agi ajeetdsouza aristocratos astral-sh atuinsh browser-use cli comet-ml confident-ai crewAIInc dandavison deepset-ai duckdb encode eza-community fastapi getzep ghostty-org google gradio-app jesseduffield jqlang junegunn langchain-ai langflow-ai langfuse langgenius letta-ai marimo-team mastra-ai mem0ai modelcontextprotocol neovim ohmyzsh pola-rs promptfoo pydantic run-llama scrapy sharkdp simstudioai stanfordnlp starship streamlit sxyazi tmux topoteretes tqdm unclecode vercel zellij-org; do
  if curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tee -a "$LOG"; sleep 25
done
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl2-assets.zip rl2 && mkdir -p /tmp/up_rl2 && cp rl2-assets.zip /tmp/up_rl2/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl2-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl2 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
