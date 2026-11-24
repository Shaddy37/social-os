#!/usr/bin/env bash
# 20 Ramon Frost style IG posts (16 singles + 4 carousels) as EXTRA posts, one a day Nov 25 to Dec 14. Nothing removed.
set -u
M=143; W=rf1; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then say "zip $(stat -c %s /tmp/b.zip) bytes"; unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
[ -s "$D/pieces-$W.json" ] || { say "MISSING pieces-$W.json"; OK=0; }
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json; cp instagram/USED.md /tmp/used.before.md 2>/dev/null
  node $D/apply.cjs $D/pieces-$W.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  if [ "$R2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · Ramon Frost style: 16 singles + 4 carousels as extra IG posts, Nov 25 to Dec 14" >> setup/missions/DONE.md
    git add -A dashboard instagram $D setup/missions/DONE.md; git commit -qm "mission $M: Ramon style extras on the board"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; cp /tmp/used.before.md instagram/USED.md 2>/dev/null; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
