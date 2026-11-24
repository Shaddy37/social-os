#!/usr/bin/env bash
# IG redo week 7 (Jan 5 to 12, 8 days): remove old singles+carousels (never posted), add 16 singles + 8 carousels in the Pascio real-object style. Singles keep X tabs (19:00 / 23:00).
set -u
M=141; W=px7; FROM=2027-01-05; TO=2027-01-12; LOG=setup/missions/$M-run.log; D=setup/missions/$M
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
  node $D/swap.cjs pre $D/pieces-$W.json $FROM $TO 2>&1 | tee -a "$LOG"; R1=${PIPESTATUS[0]}
  node $D/apply.cjs $D/pieces-$W.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  node $D/swap.cjs post $D/pieces-$W.json $FROM $TO 2>&1 | tee -a "$LOG"; R3=${PIPESTATUS[0]}
  if [ "$R1$R2$R3" = 000 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · IG redo week 7 ($FROM to $TO): 16 singles + 8 carousels, Pascio real-object style. IG redo complete Nov 24 to Jan 12" >> setup/missions/DONE.md
    git add -A dashboard instagram $D setup/missions/DONE.md; git commit -qm "mission $M: IG redo week 7 on the board"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; cp /tmp/used.before.md instagram/USED.md 2>/dev/null; say "NOT COMMITTED (problems above: $R1$R2$R3)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
