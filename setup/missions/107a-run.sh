#!/usr/bin/env bash
# Mission 107a (Sat Nov 21): fetch real logos (simple-icons SVG + GitHub org avatars) for the LinkedIn system-reveal visual,
# zip, upload to the ClickUp Music Inbox task (z8ygbxweyb) so Brain can load them. Also writes live board counts to the log.
set -u
M=107a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/k/si /tmp/k/av
for s in clickup githubactions github x facebook pinterest substack instagram tiktok youtube linkedin googlegemini claude anthropic; do
  if curl -fsSL -o /tmp/k/si/$s.svg "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then say "SI $s $(stat -c %s /tmp/k/si/$s.svg)"; else rm -f /tmp/k/si/$s.svg; say "SI-MISS $s"; fi
done
for o in linkedin clickup github; do
  if curl -fsSL -o /tmp/k/av/$o.png "https://github.com/$o.png?size=240"; then say "AV $o $(stat -c %s /tmp/k/av/$o.png)"; else say "AV-MISS $o"; fi
done
curl -fsSL -o /tmp/k/si-data.json "https://cdn.jsdelivr.net/npm/simple-icons@latest/data/simple-icons.json" 2>/dev/null || curl -fsSL -o /tmp/k/si-data.json "https://cdn.jsdelivr.net/npm/simple-icons@latest/_data/simple-icons.json" 2>/dev/null
say "si-data $(stat -c %s /tmp/k/si-data.json 2>/dev/null)"
say "BOARD pieces $(node -p 'require("./dashboard/board.json").pieces.length')"
say "BOARD by type $(node -p 'JSON.stringify(require("./dashboard/board.json").pieces.reduce((a,p)=>{a[p.type]=(a[p.type]||0)+1;return a},{}))')"
say "MISSIONS run logs $(ls setup/missions/*-run.log | wc -l) | DONE lines $(wc -l < setup/missions/DONE.md)"
say "USED rows ig $(grep -c '^| 20' instagram/USED.md) | fb $(grep -c '^| 20' facebook/USED.md)"
say "LEARNED lines $(grep -c . brand/LEARNED.md) | REJECTED lines $(grep -c . brand/REJECTED.md)"
(cd /tmp/k && zip -qr /tmp/kit-107a.zip .) && say "zip $(stat -c %s /tmp/kit-107a.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/kit-107a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED kit-107a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 107a: run log"; push
