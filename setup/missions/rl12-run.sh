#!/usr/bin/env bash
# Mission rl12 (Dec 4): avatars + Puck VO for TOKENS, TRACE, TEAM, CUT, FILES (new worlds batch).
set -u
M=rl12; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl12; rm -rf $D; mkdir -p $D/gh $D/vo
bad=0; for o in 0xfurai AgentOps-AI Aider-AI Anjok07 Arize-ai BerriAI BloopAI Cinnamon ClipsAI Fission-AI FlagOpen Giskard-AI HKUDS HandBrake Helicone KDE Maciek-roboblog MinishLab Mintplex-Labs OpenCut-app OpenShot Portkey-AI QwenLM RayVentura SciPhi-AI SubtitleEdit VoltAgent WyattBlue anomalyco bmad-code-org ccusage charmbracelet chroma-core coderamp-labs comet-ml confident-ai contains-studio dagger evidentlyai eyaltoledano github google-gemini harry0703 huggingface humanlayer infiniflow junhoyeo kbwo khoj-ai lancedb langfuse lm-sys lmnr-ai lst97 m-bain m1guelpf maximhq mean00 michaelfeil microsoft mifi milvus-io mlflow mltframework modelscope mufeedvh musistudio mutonby neuml olive-editor openai openlit oraios promptfoo qdrant rtk-ai smtg-ai stravu traceloop vibrantlabsai weaviate wshobson yamadashy zilliztech zylon-ai; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o $D/gh/$o.png < /dev/null || { bad=$((bad+1)); say "avatar FAIL $o"; }; done
say "avatars $(ls $D/gh | wc -l), failed $bad"
cp jobs/tts.json /tmp/all.json
N=$(node -p 'require("/tmp/all.json").jobs.length')
for i in $(seq 0 $((N-1))); do
  rm -rf /tmp/tts
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
  cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
done
cp /tmp/all.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl12-assets.zip rl12 && mkdir -p /tmp/up_rl12 && cp rl12-assets.zip /tmp/up_rl12/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl12-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl12 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
