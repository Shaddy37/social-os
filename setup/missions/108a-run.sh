#!/usr/bin/env bash
# Mission 108a (Sat Nov 21): zip the LinkedIn headshot (headc.png from the gold certificates post) + real lab logos
# (simple-icons) and upload to the ClickUp Music Inbox task so Brain can build the AI roadmap GIF.
set -u
M=108a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/k/si /tmp/k/img
cp posts/2026-11-06-claude-certificates/src/headc.png /tmp/k/img/headc.png && say "headc $(stat -c %s /tmp/k/img/headc.png)"
cp posts/2026-11-06-claude-certificates/src/deco.js /tmp/k/img/deco.js && say "deco.js ok"
ls posts/2026-11-06-claude-certificates/src/logos | tee -a "$LOG"
cp -r posts/2026-11-06-claude-certificates/src/logos /tmp/k/certlogos
for s in nvidia meta youtube anthropic openai googlegemini deepseek claude googledeepmind xai mistralai huggingface; do
  if curl -fsSL -o /tmp/k/si/$s.svg "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then say "SI $s $(stat -c %s /tmp/k/si/$s.svg)"; else rm -f /tmp/k/si/$s.svg; say "SI-MISS $s"; fi
done
for o in karpathy 3b1b google-deepmind meta-llama; do curl -fsSL -o /tmp/k/img/av-$o.png "https://github.com/$o.png?size=240" && say "AV $o $(stat -c %s /tmp/k/img/av-$o.png)" || say "AV-MISS $o"; done
(cd /tmp/k && zip -qr /tmp/kit-108a.zip .) && say "zip $(stat -c %s /tmp/kit-108a.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/kit-108a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED kit-108a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 108a: run log"; push
