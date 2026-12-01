#!/usr/bin/env bash
# Mission rl7 (Dec 1): avatars for 4 list reels (VIBE SANDBOX DOCS RESEARCH) + Puck VO (4 requests).
set -u
M=rl7; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl7; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in 21st-dev Alibaba-NLP BuilderIO CatchTheTornado Filimoa Fission-AI Future-House GrapesJS InternLM ItzCrazyKns JaidedAI LearningCircuit Nutlope PaddlePaddle SakanaAI SamuelSchmidgall ToolJet Ucas-HaoranWei Unstructured-IO abi abiosoft abshkbh allenai apple assafelovic binary-husky bmad-code-org boxlite-ai buildermethods bytecodealliance bytedance camel-ai caprover cloudflare coleam00 coollabsio datalab-to deepseek-ai denoland docling-project dyad-sh dzhng e2b-dev engineer-man extism facebookresearch firecracker-microvm firecrawl getomni-ai github imskyleen jgm jina-ai jsvine judge0 kaixindelele lima-vm microsoft mindee miurla moby mozilla nickscamara nocodb ocrmypdf onlook-dev opendatalab pdf2htmlEX plasmicapp puckeditor py-pdf pymupdf rashadphz refinedev searxng stackblitz stanford-oval supabase superagent-ai tesseract-ocr wasmerio webstudio-is zaidmukaddam; do
  if curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2 3; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"; sleep 20
done
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl7-assets.zip rl7 && mkdir -p /tmp/up_rl7 && cp rl7-assets.zip /tmp/up_rl7/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl7-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl7 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
