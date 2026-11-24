#!/usr/bin/env bash
# Fetch real GitHub org/user avatars (logos) for the MP4 carousels, commit them to studio/logos/avatars and send a zip to the ClickUp Music Inbox task.
set -u
M=147; LOG=setup/missions/$M-run.log; : > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=studio/logos/avatars; mkdir -p $D
for o in ollama open-webui ggml-org janhq Comfy-Org lllyasviel invoke-ai openai coqui-ai anomalyco Aider-AI continuedev microsoft rasbt karpathy mlabonne dair-ai NirDiamant huggingface anthropics; do
  if curl -fsSL "https://github.com/$o.png?size=240" -o "$D/$o.png"; then say "ok $o $(stat -c %s $D/$o.png)"; else say "FAIL $o"; fi
done
(cd $D && zip -q /tmp/avatars-mp4.zip *.png) && say "zip $(stat -c %s /tmp/avatars-mp4.zip)"
curl -fsS -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/avatars-mp4.zip;filename=avatars-mp4.zip" "https://api.clickup.com/api/v2/task/z8ygbxweyb/attachment" -o /tmp/up.json && say "uploaded: $(node -e 'const j=require("/tmp/up.json");console.log(j.url||j.id||"?")')" || say "UPLOAD FAILED"
echo "$M · $(date -u +%Y-%m-%d) · real GitHub avatars for MP4 carousels (studio/logos/avatars)" >> setup/missions/DONE.md
git add -A $D setup/missions/DONE.md; git commit -qm "mission $M: GitHub avatars"; say COMMITTED
git add "$LOG"; git commit -qm "mission $M: run log"; push
