#!/usr/bin/env bash
# Mission 218 (Sat Dec 12, 23:30 PKT): Sun Dec 13 LinkedIn = 3 Leaks Draining Your Claude Limit (Charlie OS leaky-bucket world GIF). Shadab clicked "Board it for Sun Dec 13". Also marks the 4 Levels post as posted on Dec 12 (Shadab: "i skipped the nano bana and posted the 4 levels"). Package li218.zip on task z8ygby0wka.
set -u
M=218; W=li218; LOG=setup/missions/$M-run.log; D=setup/missions/218; T=z8ygby0wka; P=linkedin/posts/2026-12-13-bucket-leaks
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-13/li-claude-limit-leaks.gif dashboard/files/2026-12-13/li-claude-limit-leaks-still.png dashboard/assets/thumbs/li-2026-12-13-claude-limit-leaks.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/claude-limit-leaky-bucket.gif $P/claude-limit-leaky-bucket.png $P/_build/v1.html $P/_build/face.png $P/_build/logos/substack.svg $D/apply218.cjs $D/copy218.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
python3 -c "import hashlib,re;p='$P';h=hashlib.sha256(open(p+'/linkedin.txt','rb').read()).hexdigest();r=open(p+'/review.md').read();open(p+'/review.md','w').write(re.sub(r'^post-sha: .*$','post-sha: '+h,r,flags=re.M));print('review stamped',h[:12])" | tee -a "$LOG"
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-13 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply218.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "218 · $(date -u +%Y-%m-%d) · Sun Dec 13 3 Leaks Draining Your Claude Limit on the board (Charlie OS leaky-bucket world GIF, Charlie caption). 4 Levels marked posted Dec 12." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Sun Dec 13 Claude limit leaky bucket on the board, 4 Levels posted Dec 12" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard 2>/dev/null; git clean -fdq $P $D dashboard/files/2026-12-13 dashboard/assets/thumbs 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
