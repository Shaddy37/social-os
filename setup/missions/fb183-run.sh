#!/usr/bin/env bash
# Right group captions on the 9 new FB memes. Linkcheck before commit.
set -u
M=fb183; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cp dashboard/board.json /tmp/board.before.json
python3 setup/missions/fb183/fix.py 2>&1 | tee -a "$LOG"; R=${PIPESTATUS[0]}
node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")' 2>&1 | tee -a "$LOG"
if [ "$R" = 0 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · captions for the 9 new FB memes" >> setup/missions/DONE.md
  git add -A dashboard setup/missions/fb183 setup/missions/DONE.md; git commit -qm "mission $M: FB meme captions"; say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
