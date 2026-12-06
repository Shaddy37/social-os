#!/usr/bin/env bash
# Mission 196 (Mon Dec 7): the first Drop (linkedin/PROMPT-DROP.md): LinkedIn Wrapped 2026 in Claude Code, tested on Shadab's real export.
# Also teaches scripts/li-gate.mjs "Framework: drop" (line 1 up to 60, one Substack link in the body is fine). Package li196.zip on task z8ygby02kv.
set -u
M=196; W=li196; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
python3 -c 'import PIL;print("pillow",PIL.__version__)' 2>&1 | tee -a "$LOG"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
python3 $D/patch-gate.py 2>&1 | tee -a "$LOG"; grep -q 'Framework: drop' scripts/li-gate.mjs || { say "GATE PATCH FAILED"; OK=0; }
node -e '
const fs=require("fs");const f="linkedin/TASTE-LOG.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("Drop format (Dec 6 evening)")){const add="## 2026-12-06 (evening)\n- LEARNED, Drop format (Dec 6 evening): a Drop = a WORKING thing lots of people want right now (Hamza Khalid Zelva prompt drop, r30), tested before posting, free on Substack. NOT about Shadab'\''s own projects. Weekly: 3 to 4 Drops, 2 Charlie, 1 Lara (Lara can be anyone'\''s real story).\n- FIRST DROP: LinkedIn Wrapped 2026 in Claude Code (prompt card + phone cycling the real Wrapped slides from Shadab'\''s export). Layout prompt-card-phone, frame app-ui.\n\n";s=s.replace(/\n## 2026-12-06\n/,"\n"+add+"## 2026-12-06\n");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in dashboard/files/2026-12-07/li-linkedin-wrapped.gif dashboard/files/2026-12-07/li-linkedin-wrapped-still.png dashboard/assets/thumbs/li-2026-12-07-linkedin-wrapped.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/wrapped-drop.gif $P/wrapped-drop.png $P/_build/v1.html $P/_build/face.png $P/_substack/substack-post.md $P/_substack/wrapped.mp4 $D/apply196.cjs $D/copy196.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run npm run -s gate:selftest
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-07 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "196 · $(date -u +%Y-%m-%d) · Mon Dec 7: first Drop, LinkedIn Wrapped 2026 in Claude Code (prompt card + real Wrapped GIF, Substack post copy) + FB, Substack, X, Pinterest tabs; gate learns Framework: drop." >> setup/missions/DONE.md
  git add -A linkedin dashboard scripts/li-gate.mjs $D setup/missions/DONE.md; git commit -qm "mission $M: Mon Dec 7 first Drop on the board + gate learns drop" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files linkedin/TASTE-LOG.md scripts/li-gate.mjs 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
