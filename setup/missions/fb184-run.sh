#!/usr/bin/env bash
# 5 FB group memes (700K pencil template + mom AI engineer) onto the board, Dec 4 to Dec 8. Linkcheck before commit.
set -u
M=fb184; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
pip install -q pillow >/dev/null 2>&1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
cp dashboard/board.json /tmp/board.before.json; cp facebook/USED.md /tmp/used.before.md
python3 setup/missions/fb184/add.py 2>&1 | tee -a "$LOG"; R=${PIPESTATUS[0]}
node dashboard/linkcheck.mjs > /tmp/lc.txt 2>&1; LC=$?; head -3 /tmp/lc.txt | tee -a "$LOG"
if [ "$R" = 0 ] && [ "$LC" = 0 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · 5 FB group memes Dec 4 to 8 (pencil template + mom)" >> setup/missions/DONE.md
  git add -A dashboard facebook/USED.md setup/missions/fb184 setup/missions/DONE.md; git commit -qm "mission $M: 5 FB group memes"; say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; cp /tmp/used.before.md facebook/USED.md; git checkout -- dashboard 2>/dev/null; say "NOT COMMITTED (add=$R linkcheck=$LC)"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
