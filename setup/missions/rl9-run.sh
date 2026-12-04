#!/usr/bin/env bash
# Mission rl9 (Dec 4): avatars for 5 list reels (VISION ROBOT TRADE SLIDES GPU) + Puck VO (5 requests).
set -u
M=rl9; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl9; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in AI4Finance-Foundation AILab-CVC AgibotTech ArduPilot CVHub520 DLR-RM Dao-AILab EricLBuehler Farama-Foundation FormidableLabs HKUDS HumanSignal IDEA-Research InternLM LMCache Lumiwealth MarkFzp NVIDIA NVlabs OpenBMB OpenGVLab PX4 Paper2Poster Physical-Intelligence QuantConnect QwenLM TA-Lib THU-MIG TauricResearch TheRobotStudio akfamily allweonedev anthropics autowarefoundation b4rtaz beancount bitsandbytes-foundation bulletphysics carla-simulator ccxt commaai cvat-ai dora-rs excalidraw exo-explore facebookresearch freqtrade gnab goldmansachs google-ai-edge google-deepmind hakimel haotian-liu huggingface hugohe3 hummingbot icip-cas impress isaac-sim jesse-ai kernc kvcache-ai lyogavin marp-team mementum microsoft ml-explore mudler nautechsystems octo-models open-mmlab openai opencv pipipi-pikachu plantuml pmorissette polakowo pollen-robotics presenton quantopian quarto-dev ranaroussi real-stanford roboflow ros2 scanny sgl-project skypilot-org slidevjs stefan-jansen tonyzhaozh turboderp-org typst ultralytics unitreerobotics virattt vllm-project vnpy voxel51 wilsonfreitas; do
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
cd /tmp && zip -qr rl9-assets.zip rl9 && mkdir -p /tmp/up_rl9 && cp rl9-assets.zip /tmp/up_rl9/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl9-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl9 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
