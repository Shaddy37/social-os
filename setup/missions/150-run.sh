#!/usr/bin/env bash
set -u
M=150; LOG=setup/missions/$M-run.log; : > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=studio/logos/avatars; mkdir -p $D; NEW=""
for o in google-gemini OpenHands cline QwenLM charmbracelet Kilo-Org harry0703 remotion-dev hpcaitech Wan-Video zai-org Tencent-Hunyuan Lightricks debpalash myshell-ai fishaudio resemble-ai nari-labs SWivid hexgrad ChatGPTNextWeb Mintplex-Labs CherryHQ chatboxai khoj-ai toeverything usememos laurent22 siyuan-note logseq outline TriliumNext AUTOMATIC1111 upscayl xinntao danielgatis Acly shadcn-ui shadcn dyad-sh stackblitz VoltAgent Leonxlnx addyosmani JuliusBrussee; do
  if curl -fsSL "https://github.com/$o.png?size=240" -o "$D/$o.png"; then say "ok $o"; NEW="$NEW $o.png"; else say "FAIL $o"; fi
done
(cd $D && zip -q /tmp/avatars3.zip $NEW) && say "zip $(stat -c %s /tmp/avatars3.zip)"
curl -fsS -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/avatars3.zip;filename=avatars-mp4-b3.zip" "https://api.clickup.com/api/v2/task/z8ygbxweyb/attachment" -o /tmp/up.json && say "uploaded: $(node -e 'const j=require("/tmp/up.json");console.log(j.url||j.id||"?")')" || say "UPLOAD FAILED"
echo "$M · $(date -u +%Y-%m-%d) · more GitHub avatars for MP4 carousels batch 2" >> setup/missions/DONE.md
git add -A $D setup/missions/DONE.md; git commit -qm "mission $M: avatars batch 3"; say COMMITTED
git add "$LOG"; git commit -qm "mission $M: run log"; push
