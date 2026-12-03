#!/usr/bin/env bash
# Mission 183 (Fri Dec 4): paid vs free day. LinkedIn = startup 16 GIF. FB profile, Substack Note, X, Pinterest = AI 12 (Threads text in the ai12 folder).
# Saves the post folder + build. Stops (no commit) if li:check, board.json or linkcheck fails.
set -u
M=183; W=li183; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzuw1; P=linkedin/posts/2026-12-04-startup-16
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-04/li-startup-16.gif dashboard/files/2026-12-04/li-startup-16-still.png dashboard/files/2026-12-04/oss-ai-12.gif dashboard/files/2026-12-04/oss-ai-12-still.png dashboard/assets/thumbs/li-2026-12-04-startup-16.png dashboard/assets/thumbs/oss-2026-12-04-ai-12.png $P/linkedin.txt $P/brief.txt $P/ai12/threads.txt $P/_build/startup16.html $P/_build/ai12.html $P/_build/face.png $D/apply183.cjs $D/copy183.json scripts/li-visual-check.mjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node $D/apply183.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "183 · $(date -u +%Y-%m-%d) · Fri Dec 4: startup 16 for LinkedIn, AI 12 for FB, Substack Note, X, Pinterest (+ Threads text) on the board" >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Fri Dec 4 paid vs free (startup 16 LinkedIn, AI 12 elsewhere)" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
