#!/usr/bin/env bash
# Mission 180a (Wed Dec 2): Dec 2 LinkedIn post text -> Shadab's POV version (approved 9:24 AM PKT).
set -u
M=180a; LOG=setup/missions/$M-run.log; D=setup/missions/$M; P=linkedin/posts/2026-12-02-lemo-opuscar
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -15 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
run node $D/apply180a.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "180a · $(date -u +%Y-%m-%d) · LinkedIn Dec 2 post text swapped to Shadab's POV version" >> setup/missions/DONE.md
  git add -A dashboard/board.json $P $D setup/missions/DONE.md; git commit -qm "mission $M: Dec 2 LinkedIn POV text on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- $P 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
