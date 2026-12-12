#!/usr/bin/env bash
# Mission 217 (Sat Dec 12, 8:45 PKT): retry of 216. 216 failed the gate on idea.md (Format scored 2, max 1) and 6.6% missing from facts.txt. li213e fixes both. Shadab: "push it rn" + skip today's 90. Package li213e.zip on task z8ygby0t7h.
set -u
M=217; W=li213e; LOG=setup/missions/$M-run.log; D=setup/missions/213; T=z8ygby0t7h; P=linkedin/posts/2026-12-13-claude-code-4-levels
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
cp linkedin/daily-90.json /tmp/d90.before.json
node -e 'const j=JSON.parse(require("fs").readFileSync("linkedin/daily-90.json","utf8"));process.exit((j.skips||[]).some(s=>s.from<="2026-12-12"&&"2026-12-12"<=s.until)?0:1)' && say "skip for 2026-12-12 already logged" || node scripts/li-90.mjs skip --date 2026-12-12 --reason "Shadab call (Sat Dec 12 8:34 PKT, push it rn): board Sun Dec 13 before Saturday's 90. Log the real 90 tonight with done --date 2026-12-12." 2>&1 | tee -a "$LOG"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-13/li-claude-code-4-levels.gif dashboard/files/2026-12-13/li-claude-code-4-levels-still.png dashboard/assets/thumbs/li-2026-12-13-claude-code-4-levels.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/claude-code-4-levels.gif $P/claude-code-4-levels.png $P/_build/v1.html $P/_build/a/face.png $D/apply213.cjs $D/copy213.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
grep -q "Sun Dec 13" $D/apply213.cjs && say "board note: Sun Dec 13" || { say "OLD KIT (note not fixed)"; OK=0; }
grep -q "M5 12.5l4.5 4.5L19 7.5" $P/_build/v1.html && say "svg checks in build" || { say "OLD BUILD (tick glyphs)"; OK=0; }
grep -q "^6.6% |" $P/facts.txt && grep -q "^Format: 1 :" $P/idea.md && say "facts + idea fixed" || { say "OLD KIT (facts/idea)"; OK=0; }
cp dashboard/board.json /tmp/board.before.json
python3 -c "import hashlib,re;p='$P';h=hashlib.sha256(open(p+'/linkedin.txt','rb').read()).hexdigest();r=open(p+'/review.md').read();open(p+'/review.md','w').write(re.sub(r'^post-sha: .*$','post-sha: '+h,r,flags=re.M));print('review stamped',h[:12])" | tee -a "$LOG"
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-13 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply213.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "217 · $(date -u +%Y-%m-%d) · Sun Dec 13 The 4 Levels of Claude Code on the board (coded climber GIF, Donnelly caption). Sat Dec 12 90 skipped by Shadab's call so it could board early. Retry of 215/216." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: Sun Dec 13 4 Levels of Claude Code on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; cp /tmp/d90.before.json linkedin/daily-90.json; git checkout -- $P dashboard 2>/dev/null; git clean -fdq $P $D 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
