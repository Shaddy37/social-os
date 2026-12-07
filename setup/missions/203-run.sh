#!/usr/bin/env bash
# Mission 203 (Mon Dec 7, 10:17 AM PKT): Log Substack article (Make Your Own 2026 LinkedIn Wrapped in Claude Code) onto the board as POSTED with live URL https://shadabdoai.substack.com/p/make-your-own-2026-linkedin-wrapped.
# Does NOT touch LinkedIn/social post cards (Shadab updated links manually).
set -u
M=203; W=sb203; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygby02kv
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/substack/2026-12-07-linkedin-wrapped/02-ARTICLE-TO-PASTE.html dashboard/files/substack/2026-12-07-linkedin-wrapped/images/cover.jpg $D/pieces.json $D/apply203.cjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node $D/apply203.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "203 · $(date -u +%Y-%m-%d) · Substack article (Make Your Own 2026 LinkedIn Wrapped in Claude Code) logged to board as POSTED (https://shadabdoai.substack.com/p/make-your-own-2026-linkedin-wrapped)." >> setup/missions/DONE.md
  git add -A dashboard/board.json dashboard/files/substack/2026-12-07-linkedin-wrapped substack/issues/2026-12-07-linkedin-wrapped substack/ALL-ISSUES.md $D setup/missions/DONE.md
  git commit -qm "mission $M: log Substack LinkedIn Wrapped article as posted" && say "COMMITTED"
else
  cp /tmp/board.before.json dashboard/board.json
  git checkout -- dashboard/board.json substack/ALL-ISSUES.md 2>/dev/null
  say "NOT COMMITTED"
fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
