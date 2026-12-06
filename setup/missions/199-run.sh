#!/usr/bin/env bash
# Mission 199 (Sun Dec 6, 11:52 PM PKT): Shadab: "act like a pro designer... understand even one pixel".
# 1) Drop visual v4 after a pro pass (phone test at 390 px, one left edge, no widows, no overlaps, violet disc behind the orange slide, logos off the headline).
# 2) New standing rule: linkedin/DESIGN-QA.md (the pro designer pass) + pointer in VISUALS.md + taste log.
set -u
M=199; W=li199; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
node -e '
const fs=require("fs");
let v=fs.readFileSync("linkedin/VISUALS.md","utf8");
if(!v.includes("DESIGN-QA.md")){v+="\n\n## The pro designer pass (Shadab, Dec 6, 2026)\nBefore ANY LinkedIn visual is shown to Shadab, run linkedin/DESIGN-QA.md: the phone test at 390 px, the 1-second test, one left edge, no widows, no overlaps, colour contrast, faded background logos, frame 1 = thumbnail. A visual that fails one check is not shown.\n";fs.writeFileSync("linkedin/VISUALS.md",v);console.log("VISUALS.md: pro pass pointer added")}
const f="linkedin/TASTE-LOG.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("pro designer pass")){s=s.replace("- Drop card v3","- \"Act like a pro designer\" (Dec 6, 11:52 PM): every visual now gets the pro designer pass (linkedin/DESIGN-QA.md) before Shadab sees it. First fixes it caught on the Drop card: a sticker covering prompt text, orphan words, orange on orange, a faded logo behind the headline.\n- Drop card v3");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in linkedin/DESIGN-QA.md $P/wrapped-drop.gif $P/wrapped-drop.png $P/_build/v1.html $P/review.md dashboard/files/2026-12-07/li-linkedin-wrapped.gif dashboard/assets/thumbs/li-2026-12-07-linkedin-wrapped.png; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "199 · $(date -u +%Y-%m-%d) · Mon Dec 7 Drop visual v4 (pro pass) + linkedin/DESIGN-QA.md (the pro designer pass, standing rule)." >> setup/missions/DONE.md
  git add -A linkedin dashboard setup/missions/DONE.md; git commit -qm "mission $M: Drop visual v4 + DESIGN-QA.md" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard linkedin 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
