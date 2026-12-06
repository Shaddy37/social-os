#!/usr/bin/env bash
# Mission 198 (Sun Dec 6, 11:19 PM PKT): Drop visual v3 for Mon Dec 7. Shadab: "add the full prompt... no need for the box under the prompt... logos Charlie style".
# v3: the FULL prompt on the card, summary box removed, big faded LinkedIn + Claude Code logos in the background. Caption unchanged.
set -u
M=198; W=li198; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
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
if(!s.includes("Drop card v3")){s=s.replace("- FIRST DROP: LinkedIn Wrapped 2026","- Drop card v3 (Dec 6, 11:19 PM): put the FULL prompt on the card (readable), no extra box under it; brand logos go BIG and FADED in the background (Charlie style), never as small tiles in a row (\"looks awful\").\n- FIRST DROP: LinkedIn Wrapped 2026");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in $P/wrapped-drop.gif $P/wrapped-drop.png $P/_build/v1.html $P/review.md dashboard/files/2026-12-07/li-linkedin-wrapped.gif dashboard/assets/thumbs/li-2026-12-07-linkedin-wrapped.png; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "198 · $(date -u +%Y-%m-%d) · Mon Dec 7 Drop: visual v3 (full prompt, Charlie-style faded logos, no summary box)." >> setup/missions/DONE.md
  git add -A linkedin dashboard setup/missions/DONE.md; git commit -qm "mission $M: Drop visual v3 on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard linkedin 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
