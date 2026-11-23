#!/usr/bin/env bash
# 15 viral-style FB memes, 3 a day Dec 4 to 8 (5 a day with batch 2). Plus: park the 22 fact/contrarian cards from mission 124 as OPTIONAL BACKUP (Shadab, Nov 24: keep them, may or may not use).
set -u
M=125; W=fb7; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then say "zip $(stat -c %s /tmp/b.zip) bytes"; unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
[ -s "$D/fb-spec.json" ] || { say "MISSING fb-spec.json"; OK=0; }
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  node dashboard/add-fb.mjs $D/fb-spec.json 2>&1 | tee -a "$LOG"
  node $D/check.cjs $D/fb-spec.json $D/used.txt 2>&1 | tee -a "$LOG"; RC=${PIPESTATUS[0]}
  node $D/optional.cjs 2>&1 | tee -a "$LOG"; RC2=${PIPESTATUS[0]}
  if [ "$RC" = 0 ] && [ "$RC2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · FB viral memes: 15, Dec 4 to 8 (5 a day); 22 fact/contrarian cards parked as optional backup" >> setup/missions/DONE.md
    git add -A dashboard facebook $D setup/missions/DONE.md; git commit -qm "mission $M: 15 viral memes + cards parked as backup"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; git checkout -- facebook/USED.md 2>/dev/null; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
