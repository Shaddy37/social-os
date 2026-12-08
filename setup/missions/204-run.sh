#!/usr/bin/env bash
# Mission 204 (Wed Dec 9): pixel Claude pet Drop. Charlie OS world GIF + Charlie OS caption (prompt only on Substack), FB/Note/X/Pinterest tabs, and the Substack issue card with the one-shot paste kit. Package li204.zip on task z8ygby0gjq.
set -u
M=204; W=li204; LOG=setup/missions/$M-run.log; D=setup/missions/204; T=z8ygby0gjq; P=linkedin/posts/2026-12-09-pixel-claude-pet
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-09/li-pixel-claude-pet.gif dashboard/files/2026-12-09/li-pixel-claude-pet-still.png dashboard/assets/thumbs/li-2026-12-09-pixel-claude-pet.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/pixel-claude-pet.gif $P/pixel-claude-pet.png $P/_build/v1.html $P/_build/a/face.png dashboard/files/substack/2026-12-09-pixel-claude-pet/02-ARTICLE-TO-PASTE.html dashboard/files/substack/2026-12-09-pixel-claude-pet/images/cover.gif $D/apply204.cjs $D/copy204.json $D/pieces.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-09 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply204.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "204 · $(date -u +%Y-%m-%d) · Wed Dec 9: pixel Claude pet Drop (Charlie OS world GIF + Charlie OS caption, prompt on Substack) + FB, Note, X, Pinterest tabs + Substack issue card with the one-shot kit." >> setup/missions/DONE.md
  git add -A linkedin dashboard substack/ALL-ISSUES.md $D setup/missions/DONE.md; git commit -qm "mission $M: Wed Dec 9 pixel Claude pet Drop + Substack issue on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard substack/ALL-ISSUES.md 2>/dev/null; rm -rf $P; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
