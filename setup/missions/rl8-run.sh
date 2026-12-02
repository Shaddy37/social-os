#!/usr/bin/env bash
# Mission rl8 (Dec 2): avatars for 5 list reels (AIVIDEO MUSIC 3D AVATAR GUARD) + Puck VO (5 requests).
set -u
M=rl8; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl8; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in ASLP-lab AiuniAI Anjok07 Arize-ai Audio-AGI DepthAnything Doubiiu Fantasy-AMAP Francis-Rings Giskard-AI IAHispano JailbreakBench Kedreamix Lightricks MeiGen-AI MooreThreads NVIDIA NVIDIA-NeMo OWASP Omni-Avatar OpenTalker PKU-YuanGroup Picsart-AI-Research RVC-Project Rudrabha SandAI-org SkyworkAI Stability-AI TMElyralab Tencent-Hunyuan TencentARC VAST-AI-Research Wan-Video Zejun-Yang ZiqiaoPeng aigc-apps aigc3d ali-vilab antgroup ashawkey audacity blender buaacyw bytedance cisco-ai-defense confident-ai deadbits declare-lab deezer facebookresearch fudan-generative-vision genmoai google graphdeco-inria guardrails-ai guoyww hao-ai-lab haoheliu hpcaitech invariantlabs-ai jixiaozhong kijai librosa lipku liu00222 lllyasviel magenta meta-llama microsoft msoedov multimodal-art-projection musescore naver nerfstudio-project nomadkaraoke openai playcanvas pmndrs protectai riffusion sonic-pi-net sparkjsdev splx-ai spotify stepfun-ai suno-ai threestudio-project thu-ml tldrsec utkusen whylabs yerfor zai-org; do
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
cd /tmp && zip -qr rl8-assets.zip rl8 && mkdir -p /tmp/up_rl8 && cp rl8-assets.zip /tmp/up_rl8/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl8-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl8 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
