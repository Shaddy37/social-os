#!/usr/bin/env bash
# Mission 181b (Wed Dec 2): Shadab: "dont keep repeating same thing again and again, see from charlie hills design and learn his latest".
# Replaces the Dec 3 graphic with a new composition (airport security scene), adds frame + tiny-text rules to li:check, adds linkedin/CHARLIE-LATEST.md.
set -u
M=181b; W=li181b; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzkm3; P=linkedin/posts/2026-12-03-agent-checks
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then
  rm -f $P/_build/v1.html $P/_build/post.css $P/_build/brief.txt
  unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-03/li-agent-checks.gif dashboard/files/2026-12-03/li-agent-checks-still.png dashboard/assets/thumbs/li-2026-12-03-agent-checks.png $P/_build/v1.html $P/_build/post.css $P/brief.txt $D/apply181b.cjs scripts/li-visual-check.mjs linkedin/CHARLIE-LATEST.md linkedin/VISUALS.md; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node $D/apply181b.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "181b · $(date -u +%Y-%m-%d) · Dec 3 LinkedIn graphic rebuilt as an airport security scene (frame scene); li:check adds frame-vs-previous-post + 12px minimum text; CHARLIE-LATEST.md" >> setup/missions/DONE.md
  git add -A linkedin dashboard scripts/li-visual-check.mjs $D setup/missions/DONE.md; git commit -qm "mission $M: Dec 3 graphic rebuilt (new composition) + frame and tiny-text checks + CHARLIE-LATEST" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files linkedin scripts 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
