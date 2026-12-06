#!/usr/bin/env bash
# Mission 201 (Mon Dec 7): retry of 200. Line 2 was 57 chars (caption check max 55), now 53: "Paste one prompt. Get a GIF and MP4 from your export."
# Same v5 package otherwise (headline + line 1, mascot, slower eased swipe, no kicker strip). Caption check is advisory here (Drop format), the gate decides.
set -u
M=201; W=li201; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
node -e '
const fs=require("fs");const f="linkedin/TASTE-LOG.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("Drop card v5")){s=s.replace("- \"Act like a pro designer\"","- Drop card v5 (Dec 7, 12:10 AM): no small kicker strip on top (\"2026 WRAPPED\" looked bad); headlines say the outcome plainly like top creators (\"Make your own LinkedIn Wrapped in Claude Code\"), never a clever line (\"LinkedIn won'\''t give you a Wrapped. Claude Code will.\" rejected); phone mockups swipe SLOW: about 1.75 s per screen with an eased slide; show the tool'\''s mascot or logo crisp in the headline.\n- \"Act like a pro designer\"");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in $P/linkedin.txt $P/hooks.txt $P/wrapped-drop.gif $P/wrapped-drop.png $P/_build/v1.html $P/review.md $D/copy196.json dashboard/files/2026-12-07/li-linkedin-wrapped.gif dashboard/assets/thumbs/li-2026-12-07-linkedin-wrapped.png; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
head -2 $P/linkedin.txt | tee -a "$LOG"
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" | tail -8; say "(caption check above is advisory for the Drop format)"
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "201 · $(date -u +%Y-%m-%d) · Mon Dec 7 Drop v5 on the board: headline + line 1 'Make your own LinkedIn Wrapped in Claude Code', mascot, slower eased swipe, no kicker strip." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Drop v5 on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard linkedin $D 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
