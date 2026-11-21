#!/usr/bin/env bash
# Mission 108b (Sat Nov 21): zip the repost sticker photos + headshot so Brain can render the C2 repost image.
set -u
M=108b; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/s/photos /tmp/s/brand
cp stickers/photos/*.jpg /tmp/s/photos/ && say "photos $(ls /tmp/s/photos | tr '\n' ' ')"
cp brand/assets/headshot.jpg /tmp/s/brand/ 2>/dev/null && say "headshot ok" || say "no headshot.jpg"
grep -rl "repost-" posts/*/post.json 2>/dev/null | tail -5 | tee -a "$LOG"
grep -rh "repost-[0-9]" posts dashboard/board.json 2>/dev/null | grep -o "repost-[0-9]" | tail -6 | tr '\n' ' ' | sed 's/^/recent: /' | tee -a "$LOG"; echo >> "$LOG"
(cd /tmp/s && zip -qr /tmp/st-108b.zip .) && say "zip $(stat -c %s /tmp/st-108b.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/st-108b.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED st-108b.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 108b: run log"; push
