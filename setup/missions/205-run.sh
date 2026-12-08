#!/usr/bin/env bash
# Mission 205 (Tue Dec 8): Instagram warm-up month for the new account @shadabdo.ai. Board plan = 1 reel + 1 carousel or single a day
# (Dec 8 to Jan 7), then the normal plan comes back by itself. Patches app.js + plan.js with a 'post' slot (carousel OR single).
set -u
M=205; LOG=setup/missions/$M-run.log; D=setup/missions/205
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node $D/apply205.cjs
[ "$OK" = 1 ] && run node --check dashboard/assets/app.js
[ "$OK" = 1 ] && run node --check dashboard/assets/plan.js
[ "$OK" = 1 ] && run node -e 'const B=JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));if(!B.warmup||!B.warmup.plan.instagram)throw new Error("no warmup");console.log("board.json valid, warmup",B.warmup.from,"to",B.warmup.until,JSON.stringify(B.warmup.plan.instagram))'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "205 · $(date -u +%Y-%m-%d) · Instagram warm-up for @shadabdo.ai: board plan 1 reel + 1 carousel or single a day, Dec 8 to Jan 7, then the full plan returns by itself." >> setup/missions/DONE.md
  rm -f dashboard/board.json.bak
  git add -A dashboard/assets/app.js dashboard/assets/plan.js dashboard/board.json dashboard/README.md $D setup/missions/DONE.md; git commit -qm "mission $M: Instagram warm-up month on the board (1 reel + 1 carousel or single a day)" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard 2>/dev/null; rm -f dashboard/board.json.bak; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
