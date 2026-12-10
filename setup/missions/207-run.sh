#!/usr/bin/env bash
# Mission 207 (Sat Dec 12): Nano Banana 3 cheat sheet, Charlie OS. Cheat sheet GIF with a live demo per feature card + Charlie OS caption (hook 1), FB, Note, X, Pinterest tabs. Package li207.zip on task z8ygby0q48.
set -u
M=207; W=li207; LOG=setup/missions/$M-run.log; D=setup/missions/207; T=z8ygby0q48; P=linkedin/posts/2026-12-12-nano-banana-3
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-12/li-nano-banana-3.gif dashboard/files/2026-12-12/li-nano-banana-3-still.png dashboard/assets/thumbs/li-2026-12-12-nano-banana-3.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/nano-banana-3.gif $P/nano-banana-3.png $P/_build/v1.html $P/_build/a/face.png $D/apply207.cjs $D/copy207.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-12 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply207.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "207 · $(date -u +%Y-%m-%d) · Sat Dec 12: Nano Banana 3 cheat sheet (Charlie OS cheat sheet GIF, live demo per card + Charlie OS caption) + FB, Note, X, Pinterest tabs." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Sat Dec 12 Nano Banana 3 cheat sheet on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard 2>/dev/null; rm -rf $P dashboard/files/2026-12-12/li-nano-banana-3* dashboard/assets/thumbs/li-2026-12-12-nano-banana-3.png; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
