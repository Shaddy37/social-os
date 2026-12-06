#!/usr/bin/env bash
# Mission 197 (Sun Dec 6 night): Drop visual v2 for Mon Dec 7. Shadab: "The image does not get tension... phone mock-up is very subtle... steps look AI generated".
# New card: LinkedIn x Claude Code logo lockup, "LinkedIn won't give you a Wrapped. / Claude Code will.", a big LinkedIn-feed phone playing the real slides, the real summary card, no stage tiles. Caption unchanged.
set -u
M=197; W=li197; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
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
if(!s.includes("Drop card v2")){s=s.replace("- FIRST DROP: LinkedIn Wrapped 2026","- REJECTED: Drop card v1 (prompt card + small phone + 6 numbered stage tiles): \"The image does not get tension... the phone mock-up is very subtle... steps one, two, three, four are very AI generated\".\n- Drop card v2: brand logo lockup (LinkedIn x Claude Code) first, a tension headline (the hook itself), a BIG tilted phone showing the result inside the real app (a LinkedIn post), the real output card, bold Wrapped shapes behind. No numbered stage tiles.\n- FIRST DROP: LinkedIn Wrapped 2026");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in $P/wrapped-drop.gif $P/wrapped-drop.png $P/_build/v1.html $P/_build/logos/linkedin.svg $P/review.md dashboard/files/2026-12-07/li-linkedin-wrapped.gif dashboard/assets/thumbs/li-2026-12-07-linkedin-wrapped.png; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "197 · $(date -u +%Y-%m-%d) · Mon Dec 7 Drop: visual v2 (LinkedIn x Claude Code lockup, tension headline, LinkedIn-feed phone, real summary card)." >> setup/missions/DONE.md
  git add -A linkedin dashboard setup/missions/DONE.md; git commit -qm "mission $M: Drop visual v2 on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard linkedin 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
