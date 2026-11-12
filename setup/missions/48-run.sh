#!/usr/bin/env bash
# Mission 48 (Nov 12, 23:00 PKT): hand Brain the raw material for dashboard v2.
# Uploads his pointing photos, profile sticker, the current board.json and the data/me studies to the ClickUp inbox task.
set -u
M=48; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/m48
cp stickers/photos/*.jpg /tmp/m48/ 2>/dev/null
find . -name 'profile-sticker*.png' -not -path './node_modules/*' | head -3 | while read f; do cp "$f" /tmp/m48/; say "sticker: $f"; done
cp dashboard/board.json /tmp/m48/board-current.json 2>/dev/null
cd data/me && zip -q /tmp/m48/data-me.zip *.json *.md && cd - >/dev/null
ls -la /tmp/m48 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/m48 "$LOG"
echo "48 · $(date -u +%Y-%m-%d) · sent photos + stats to Brain for dashboard v2" >> setup/missions/DONE.md
git add setup/missions/DONE.md "$LOG"; git commit -qm "mission 48: run log"
push
