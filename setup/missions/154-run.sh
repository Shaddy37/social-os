#!/usr/bin/env bash
set -u
M=154; LOG=setup/missions/$M-run.log; : > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=studio/logos/avatars; mkdir -p $D; NEW=""; F=0
for o in coollabsio Dokploy dokku caprover basecamp opendatalab PaddlePaddle tesseract-ocr datalab-to allenai hesreallyhim wshobson musistudio SuperClaude-Org siteboon aquasecurity projectdiscovery gitleaks trufflesecurity semgrep zaproxy suno-ai facebookresearch multimodal-art-projection ace-step OpenTalker fudan-generative-vision TMElyralab bytedance KwaiVGI VAST-AI-Research codecrafters-io public-apis freeCodeCamp donnemartin jwasham TheAlgorithms langfuse promptfoo comet-ml confident-ai Arize-ai appwrite pocketbase parse-community InsForge nhost PostHog umami-software matomo-org rybbit-io openreplay Openpanel-dev strapi TryGhost payloadcms directus decaporg abi AntonOsika firecrawl Nutlope trycua openinterpreter simular-ai OthersideAI obsproject ShareX CapSoftware HandBrake audacity mltframework yt-dlp jianchang512 Huanshere junegunn jesseduffield BurntSushi sharkdp starship ajeetdsouza atuinsh eza-community Shubhamsaboo punkpeye e2b-dev steven2358 actualbudget firefly-iii we-promise ghostfolio knadh resend mjmlio postalserver mautic mermaid-js jgraph mingrammer plantuml localsend gorhill pi-hole AdguardTeam keepassxreboot huginn kestra-io activepieces windmill-labs triggerdotdev louislam portainer IceWhaleTech gethomepage getumbrel google-ai-edge mlc-ai alibaba a-ghorbani mastra-ai hoppscotch usebruno Kong mountain-loop httpie; do
  if curl -fsSL "https://github.com/$o.png?size=240" -o "$D/$o.png"; then NEW="$NEW $o.png"; else say "FAIL $o"; F=$((F+1)); fi
done
say "fetched $(echo $NEW | wc -w), failed $F"
(cd $D && zip -q /tmp/avatars5.zip $NEW) && say "zip $(stat -c %s /tmp/avatars5.zip)"
curl -fsS -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/avatars5.zip;filename=avatars-mp4-b5.zip" "https://api.clickup.com/api/v2/task/z8ygbxweyb/attachment" -o /tmp/up.json && say "uploaded: $(node -e 'const j=require("/tmp/up.json");console.log(j.url||j.id||"?")')" || say "UPLOAD FAILED"
echo "$M · $(date -u +%Y-%m-%d) · GitHub avatars for MP4 carousels Dec 17 to Jan 12" >> setup/missions/DONE.md
git add -A $D setup/missions/DONE.md; git commit -qm "mission $M: avatars batch 5"; say COMMITTED
git add "$LOG"; git commit -qm "mission $M: run log"; push
