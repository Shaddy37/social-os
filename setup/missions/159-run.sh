#!/usr/bin/env bash
# Push the MP4 carousel engine (runtime, 42 hero cover motions, Dec 2 to Jan 12 carousel sources) into studio/mp4-carousels.
set -u
M=159; W=mp4engine; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then
  unzip -oq /tmp/b.zip -d . && say "unzipped $(ls studio/mp4-carousels | wc -l) entries"
  echo "$M · $(date -u +%Y-%m-%d) · MP4 carousel engine + 42 hero motions pushed to studio/mp4-carousels" >> setup/missions/DONE.md
  git add -A studio/mp4-carousels setup/missions/DONE.md; git commit -qm "mission $M: MP4 carousel engine"; say COMMITTED
else say "DOWNLOAD FAILED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
