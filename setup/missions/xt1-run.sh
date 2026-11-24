#!/usr/bin/env bash
# 270 text-only X posts (3 a day: 19:00, 21:00 humor (22:00 through Feb 22, the Ruben visual owns 21:00), 23:00), Jan 13 to Apr 12 2027. One piece per post, tab x only.
# Bundle (270 thumbs, 90 day files, pieces json, 41 x/ day files with the 22:00 shift) is the xt1-bundle.zip attachment on the inbox task.
set -u
M=xt1; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("xt1-bundle.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then say "zip $(stat -c %s /tmp/b.zip) bytes"; unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
[ -s "$D/pieces-$M.json" ] || { say "MISSING pieces-$M.json"; OK=0; }
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  node $D/apply.cjs $D/pieces-$M.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  if [ "$R2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · 270 text-only X posts on the board, 3 a day, Jan 13 to Apr 12 (humor 22:00 through Feb 22)" >> setup/missions/DONE.md
    git add -A dashboard x $D setup/missions/DONE.md; git commit -qm "mission $M: 270 X text posts on the board"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files dashboard/assets x 2>/dev/null; git clean -fdq dashboard/files dashboard/assets x 2>/dev/null; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
