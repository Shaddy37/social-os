#!/usr/bin/env bash
# Upload the 4 finished X-style cards to the ClickUp task and log the attachment links.
set -u
M=176; LOG=setup/missions/$M-run.log; OUT=facebook/posts/2026-11-29-xcards; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
for f in "$OUT"/*.png; do curl -s -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment" -o /tmp/r.json; say "$(basename $f) $(node -e 'const r=require("/tmp/r.json");console.log((r.id||"no-id")+" "+(r.url||JSON.stringify(r).slice(0,200)))')"; done
git add "$LOG"; git commit -qm "mission $M: run log"; push
