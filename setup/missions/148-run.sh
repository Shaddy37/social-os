#!/usr/bin/env bash
set -u
M=148; LOG=setup/missions/$M-run.log; : > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=studio/logos/avatars; mkdir -p $D; NEW=""
for o in Significant-Gravitas langgenius browser-use FoundationAgents crewAIInc langchain-ai agno-agi camel-ai run-llama vercel chroma-core qdrant gradio-app streamlit pydantic mem0ai supabase immich-app nextcloud dani-garcia plausible AppFlowy-IO excalidraw penpot jitsi mattermost twentyhq documenso unclecode scrapy apify jina-ai docling-project ScrapeGraphAI morluto mattpocock affaan-m deepseek-ai multica-ai DietrichGebert ultraworkers Graphify-Labs garrytan stablyai; do
  if curl -fsSL "https://github.com/$o.png?size=240" -o "$D/$o.png"; then say "ok $o"; NEW="$NEW $o.png"; else say "FAIL $o"; fi
done
(cd $D && zip -q /tmp/avatars2.zip $NEW) && say "zip $(stat -c %s /tmp/avatars2.zip)"
curl -fsS -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/avatars2.zip;filename=avatars-mp4-b2.zip" "https://api.clickup.com/api/v2/task/z8ygbxweyb/attachment" -o /tmp/up.json && say "uploaded: $(node -e 'const j=require("/tmp/up.json");console.log(j.url||j.id||"?")')" || say "UPLOAD FAILED"
echo "$M · $(date -u +%Y-%m-%d) · 46 more GitHub avatars for MP4 carousels" >> setup/missions/DONE.md
git add -A $D setup/missions/DONE.md; git commit -qm "mission $M: avatars batch 2"; say COMMITTED
git add "$LOG"; git commit -qm "mission $M: run log"; push
