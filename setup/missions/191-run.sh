#!/usr/bin/env bash
# Mission 191 (Sat Dec 5): retry of mission 190 (8 free Hugging Face courses roadmap).
# 190 stopped on: Pillow missing on the runner (picture check NOT MEASURED) and the slop scan still marking body links red,
# which contradicts the Dec 4 decision (linkedin/FRAMEWORKS.md, li-gate.mjs FRAME_FROM: full link list inline is allowed, exactly 1 link = warning).
# This run: installs Pillow, aligns dashboard/assets/slopscan.js with the gate, logs the taste decision, then the same steps as 190.
set -u
M=191; W=li190; LOG=setup/missions/$M-run.log; D=setup/missions/190; T=z8ygbxzztf; P=linkedin/posts/2026-12-05-hf-courses
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
python3 -c 'import PIL;print("pillow",PIL.__version__)' 2>&1 | tee -a "$LOG"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
# slop scan: same body-link rule as the gate since Dec 4 (Shadab: "when I paste links in the body, that post gets me more views")
node -e '
const fs=require("fs");const f="dashboard/assets/slopscan.js";let s=fs.readFileSync(f,"utf8");
const old="    if (links) add(\x27red\x27, \x27Link in the post body\x27, \x27Move it to C1, never a preview card\x27, links + \x27 link(s)\x27);";
const neu="    // Dec 4 (Shadab, from his own analytics): the full link list inline is allowed (9,323 and 5,639 impressions). Exactly one link = warning (0.49x).\n    if (links === 1) add(\x27amber\x27, \x27Exactly one link in the body\x27, \x27Give the full list inline, or move it to C1\x27, \x271 link\x27);\n    else if (links > 1) add(\x27ok\x27, \x27Links inline\x27, \x27\x27, links + \x27 links\x27);";
if(s.includes(old)){s=s.replace(old,neu);fs.writeFileSync(f,s);console.log("slopscan.js: body links follow the Dec 4 rule")}else if(s.includes("Exactly one link in the body")){console.log("slopscan.js already patched")}else{console.log("slopscan.js: rule line NOT FOUND");process.exit(1)}' 2>&1 | tee -a "$LOG" || OK=0
# taste log (VISUALS.md step 0.4)
node -e '
const fs=require("fs");const f="linkedin/TASTE-LOG.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("## 2026-12-05")){const add="## 2026-12-05\n- REJECTED: a transcript table (document frame) for the 8 Hugging Face courses: \"make image like better visuls on how charlie make\".\n- APPROVED: Charlie-style roadmap (r18): a dark road with numbered pins, 8 pastel level cards with 3 checklist rows each, START HERE marker, a finish card, a dot driving the road in the GIF (\"this better\"). Layout levels-roadmap, frame diagram.\n- LEARNED: the GIF opens on the finished frame (hold frames first), so the feed preview is never an empty road.\n\n";s=s.replace(/\n## 2026-12-02/,"\n"+add+"## 2026-12-02");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
for f in dashboard/files/2026-12-05/li-hf-courses.gif dashboard/files/2026-12-05/li-hf-courses-still.png dashboard/assets/thumbs/li-2026-12-05-hf-courses.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/hf-courses.gif $P/hf-courses.png $P/_build/v1.html $P/_build/face.png $D/apply190.cjs $D/copy190.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && { npm run -s gate:selftest 2>&1 | tail -4 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply190.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "191 · $(date -u +%Y-%m-%d) · Sat Dec 5: 8 free Hugging Face courses roadmap (LinkedIn, links inline) + FB, Substack Note, X, Pinterest tabs on the board; slop scan follows the Dec 4 body-links rule" >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Sat Dec 5 Hugging Face courses roadmap on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files dashboard/assets/slopscan.js linkedin/TASTE-LOG.md 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
