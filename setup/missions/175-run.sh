#!/usr/bin/env bash
# Add Shadab's real headshot to 4 X-style news cards, save them, and upload the finals to the ClickUp task.
set -u
M=175; W=xc175; LOG=setup/missions/$M-run.log; D=setup/missions/$M; OUT=facebook/posts/2026-11-29-xcards
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
{ curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; } && unzip -oq /tmp/b.zip -d . && say "unzipped" || say "DOWNLOAD/UNZIP FAILED"
python3 -c "import PIL" 2>/dev/null || pip install -q pillow 2>&1 | tail -1
python3 $D/face.py "$OUT" 2>&1 | tee -a "$LOG"
for f in "$OUT"/*.png; do R=$(curl -s -o /dev/null -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment"); say "upload $(basename $f) -> $R"; done
git add -A "$OUT" facebook/engine/xcard $D; git commit -qm "mission $M: X-style news cards with headshot" && say "COMMITTED"
git add "$LOG"; git commit -qm "mission $M: run log"; push
