#!/usr/bin/env bash
# Read only scan: which FB memes are fake tweet cards, and where their source specs live.
set -u
M=178; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/178/scan.cjs 2>&1 | tee -a "$LOG"
say "--- files named like tweet memes"
find dashboard/files facebook -iname '*tweet*' 2>/dev/null | head -80 | tee -a "$LOG"
say "--- text files mentioning Senior Dev or senior_dev"
grep -rIl --exclude-dir=node_modules --exclude-dir=.git -i -e 'senior_dev' -e 'Senior Dev' . 2>/dev/null | head -40 | tee -a "$LOG"
git add "$LOG"; git commit -qm "mission $M: run log"; push
