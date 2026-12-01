#!/usr/bin/env bash
# Re-make the fake-persona tweet memes as real X posts by Shadab Shams with the sticker headshot.
set -u
M=179; W=tw179; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; fi
python3 -c "import PIL" 2>/dev/null || pip install -q pillow 2>&1 | tail -1
cp dashboard/board.json /tmp/board.before.json
if python3 $D/apply.py 2>&1 | tee -a "$LOG" && node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"))' && npm run -s linkcheck 2>&1 | tail -3 | tee -a "$LOG"; then
  for f in /tmp/up/*.png; do curl -s -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment" -o /tmp/r.json; say "UP $(basename $f) $(node -e 'const r=require("/tmp/r.json");console.log((r.id||"no-id")+" "+(r.url||""))')"; done
  git add -A dashboard facebook $D; git commit -qm "mission $M: tweet memes as real X posts by Shadab Shams" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
