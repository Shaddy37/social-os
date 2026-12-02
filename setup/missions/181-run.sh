#!/usr/bin/env bash
# Mission 181 (Wed Dec 2): LinkedIn Thu Dec 3 "My AI agent kept making me the same pyramid graphic" on the board. Built from linkedin/kit, gated by npm run li:check.
# Saves the post folder + build and puts it on the board for Thu Dec 3 with every caption. Stops (no commit) if li:check, board.json or linkcheck fails.
set -u
M=181; W=li181; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzkm3; P=linkedin/posts/2026-12-03-agent-checks
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-03/li-agent-checks.gif dashboard/files/2026-12-03/li-agent-checks-still.png dashboard/assets/thumbs/li-2026-12-03-agent-checks.png $P/linkedin.txt $P/_build/v1.html $P/_build/face.png $D/apply181.cjs $D/copy181.json scripts/li-visual-check.mjs linkedin/kit/base.css linkedin/TASTE-LOG.md; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs linkedin/posts/2026-12-02-lemo-opuscar
[ "$OK" = 1 ] && run node $D/apply181.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "181 · $(date -u +%Y-%m-%d) · LinkedIn Dec 3: My AI agent kept making me the same pyramid graphic (System Reveal, GIF + still) + 5 hooks + repurposes; built from linkedin/kit, li:check red 0; kit + TASTE-LOG + GOLD added" >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: LinkedIn Dec 3 agent checks on the board + linkedin/kit, TASTE-LOG, GOLD" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files linkedin 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
