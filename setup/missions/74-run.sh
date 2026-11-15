#!/usr/bin/env bash
# Mission 74 (Nov 15, 10:30 PM): the planner. Loads assets/plan.js after app.js, smoke-tests, logs the shelf.
set -u
M=74; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
[ -f dashboard/assets/plan.js ] || { say "plan.js missing, stopping"; git add "$LOG"; git commit -qm "mission 74: run log"; push; exit 0; }
node setup/missions/74-apply.cjs 2>&1 | tee -a "$LOG"
node --check dashboard/assets/plan.js && say "PLAN.JS SYNTAX OK" || say "PLAN.JS SYNTAX FAIL"
node --check dashboard/assets/app.js && say "APP.JS SYNTAX OK" || say "APP.JS SYNTAX FAIL"
PORT=4399 node dashboard/server.mjs > /tmp/srv.log 2>&1 & SP=$!
sleep 2
say "GET /assets/plan.js: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/assets/plan.js) | index loads it: $(curl -s localhost:4399/ | grep -c 'assets/plan.js') | /api/board: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/api/board) | /scroll: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/scroll)"
kill $SP 2>/dev/null
echo "74 · $(date -u +%Y-%m-%d) · planner: Plan buttons, week ahead, shelf, spread, reminders" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 74: planner wired into Pantheon"
git add "$LOG"; git commit -qm "mission 74: run log"
push
