#!/usr/bin/env bash
# Mission 210 (Fri Dec 11, re-run of 209 with the 80% fact): Learn AI for Free in 2027 Drop. Playlist GIF + Donnelly caption (hook 1), FB, Note, X, Pinterest tabs. Package li210.zip on task z8ygby0r6g.
set -u
M=210; W=li210; LOG=setup/missions/$M-run.log; D=setup/missions/209; T=z8ygby0r6g; P=linkedin/posts/2026-12-11-free-ai-path-2027
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-11/li-free-ai-path-2027.gif dashboard/files/2026-12-11/li-free-ai-path-2027-still.png dashboard/assets/thumbs/li-2026-12-11-free-ai-path-2027.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/free-ai-path-2027.gif $P/free-ai-path-2027.png $P/_build/v1.html $P/_build/a/face.png $D/apply209.cjs $D/copy209.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
python3 -c "import hashlib,re;p='$P';h=hashlib.sha256(open(p+'/linkedin.txt','rb').read()).hexdigest();r=open(p+'/review.md').read();open(p+'/review.md','w').write(re.sub(r'^post-sha: .*$','post-sha: '+h,r,flags=re.M));print('review stamped',h[:12])" | tee -a "$LOG"
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-11 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply209.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "210 · $(date -u +%Y-%m-%d) · Fri Dec 11: Learn AI for Free in 2027 Drop (playlist GIF, 10 free courses + Donnelly caption) + FB, Note, X, Pinterest tabs." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Fri Dec 11 Learn AI for Free in 2027 Drop on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard 2>/dev/null; rm -rf $P dashboard/files/2026-12-11/li-free-ai-path-2027* dashboard/assets/thumbs/li-2026-12-11-free-ai-path-2027.png; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
