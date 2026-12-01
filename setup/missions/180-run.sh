#!/usr/bin/env bash
# Mission 180 (Tue Dec 1 evening): LinkedIn Wed Dec 2 "99 video styles for Claude Code" (Lemo-Opuscar).
# Saves the post folder + bespoke build, puts it on the board for Dec 2 with every caption, and installs the LinkedIn visual gate
# (scripts/li-visual-check.mjs, npm run li:check) so a code block, a wrong face, a dark page or a missing Substack footer fails.
set -u
M=180; W=li180; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzfrb; P=linkedin/posts/2026-12-02-lemo-opuscar
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-02/li-lemo-opuscar.gif dashboard/files/2026-12-02/li-lemo-opuscar-still.png dashboard/assets/thumbs/li-2026-12-02-lemo-opuscar.png $P/linkedin.txt $P/_build/v1.html $P/_build/face.png $D/apply180.cjs $D/copy180.json scripts/li-visual-check.mjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json; cp package.json /tmp/package.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node -e 'const f="package.json",p=JSON.parse(require("fs").readFileSync(f,"utf8"));p.scripts=p.scripts||{};p.scripts["li:check"]="node scripts/li-visual-check.mjs";require("fs").writeFileSync(f,JSON.stringify(p,null,2)+"\n");console.log("npm script li:check added")'
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node $D/apply180.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "180 · $(date -u +%Y-%m-%d) · LinkedIn Dec 2: 99 video styles for Claude Code (Lemo-Opuscar GIF + still) + 5 hooks + DM + repurposes; LinkedIn visual gate npm run li:check" >> setup/missions/DONE.md
  git add -A linkedin dashboard scripts/li-visual-check.mjs package.json $D setup/missions/DONE.md; git commit -qm "mission $M: LinkedIn Dec 2 Lemo-Opuscar on the board + li:check visual gate" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; cp /tmp/package.before.json package.json; git checkout -- dashboard/files 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
