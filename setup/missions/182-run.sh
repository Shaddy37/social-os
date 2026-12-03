#!/usr/bin/env bash
# Mission 182 (Thu Dec 3): Playwright 20 (Shadab posted it on LinkedIn) on the board with FB, Substack Note, X and Pinterest versions.
# Saves the post folder + build. Stops (no commit) if li:check, board.json or linkcheck fails.
set -u
M=182; W=li182; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzrf6; P=linkedin/posts/2026-12-03-playwright-20
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-03/li-playwright-20.gif dashboard/files/2026-12-03/li-playwright-20-still.png dashboard/assets/thumbs/li-2026-12-03-playwright-20.png $P/linkedin.txt $P/_build/playwright.html $P/_build/face.png $D/apply182.cjs $D/copy182.json scripts/li-visual-check.mjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node $D/apply182.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "182 · $(date -u +%Y-%m-%d) · Playwright 20 posted on LinkedIn Dec 3; FB, Substack Note, X, Pinterest versions on the board" >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Playwright 20 repurposes on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
