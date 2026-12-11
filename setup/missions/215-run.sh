#!/usr/bin/env bash
# Mission 215 (Sat Dec 12): Add 3 MUST-POST IG pieces for tomorrow (AI personality 2x2 single + AI vs daily coffee Substack carousel + How I See AI Coding Users 8-slide carousel), keeping existing Dec 12 pieces intact. Package ig215.zip on task z8ygby0vbb.
set -u
M=215; W=ig215; LOG=setup/missions/$M-run.log; D=setup/missions/215; T=z8ygby0vbb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in \
  dashboard/files/2026-12-12/ig-personality-options-ai.png \
  dashboard/files/2026-12-12/sc-ai-vs-daily-coffee/s01.png \
  dashboard/files/2026-12-12/sc-ai-vs-daily-coffee/s02.png \
  dashboard/files/2026-12-12/sc-ai-vs-daily-coffee/s03.png \
  dashboard/files/2026-12-12/sc-ai-vs-daily-coffee/s04.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s01.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s02.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s03.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s04.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s05.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s06.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s07.png \
  dashboard/files/2026-12-12/sc-ai-coding-users/s08.png \
  dashboard/assets/thumbs/ig-2026-12-12-personality-options-ai.jpg \
  dashboard/assets/thumbs/ig-2026-12-12-ai-vs-daily-coffee-substack.jpg \
  dashboard/assets/thumbs/ig-2026-12-12-how-i-see-ai-coding-users.jpg \
  $D/apply215.cjs $D/copy215.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi
done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node $D/apply215.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "215 · $(date -u +%Y-%m-%d) · Sat Dec 12 MUST IG pack: Personality options in AI single + AI vs daily coffee (Substack $0/day) carousel + How I See AI Coding Users 8-slide carousel (existing Dec 12 posts kept)." >> setup/missions/DONE.md
  git add -A dashboard instagram/USED.md $D setup/missions/DONE.md
  git commit -qm "mission $M: Sat Dec 12 MUST IG single + 2 carousels on the board" && say "COMMITTED"
else
  cp /tmp/board.before.json dashboard/board.json
  git checkout -- dashboard instagram/USED.md 2>/dev/null
  rm -rf dashboard/files/2026-12-12/ig-personality-options-ai.png dashboard/files/2026-12-12/sc-ai-vs-daily-coffee dashboard/files/2026-12-12/sc-ai-coding-users dashboard/assets/thumbs/ig-2026-12-12-personality-options-ai.jpg dashboard/assets/thumbs/ig-2026-12-12-ai-vs-daily-coffee-substack.jpg dashboard/assets/thumbs/ig-2026-12-12-how-i-see-ai-coding-users.jpg $D
  say "NOT COMMITTED"
fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
