#!/usr/bin/env bash
# Mission rl6 (Dec 1): avatars for 5 list reels (PROMPTS MEMORY COMPUTER VOICE IMAGE) + Puck VO (5 requests).
set -u
M=rl6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl6; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in AUTOMATIC1111 Acly Agenta-AI Comfy-Org HKUDS Helicone HiDream-ai KoljaB LouisShark MemTensor MemoriLabs Mirix-AI NevaMind-AI OSU-NLP-Group QwenLM SWivid ScrapeGraphAI Skyvern-AI Stability-AI TEN-framework Tencent-Hunyuan TencentARC X-PLUG agiresearch ai-boost alphacep anthropics asgeirtj basicmachines-co black-forest-labs bmaltais browser-use browserbase browserless canopyai chaiNNer-org chroma-core circlemind-ai daijro dair-ai danielgatis danielmiessler doobidoo elder-plinius f fishaudio fixie-ai getmaxun getzep ggml-org google-gemini hexgrad index-tts instantX-research invoke-ai jina-ai jujumilk3 k2-fsa kyutai-labs lancedb langchain-ai langfuse langgptai letta-ai lightpanda-io linexjlin livekit lllyasviel magnitudedev mcmonkeyprojects mem0ai memvid microsoft milvus-io mishushakov modelscope moonshine-ai nanobrowser nari-labs openai ostris pgvector pipecat-ai promptfoo qdrant resemble-ai sczhou simular-ai steel-dev supermemoryai tencent-ailab thedotmack topoteretes trycua unclecode upscayl vocodedev weaviate x1xhlol xinntao zai-org; do
  if curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2 3 4; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"; sleep 20
done
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl6-assets.zip rl6 && mkdir -p /tmp/up_rl6 && cp rl6-assets.zip /tmp/up_rl6/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl6-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl6 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
