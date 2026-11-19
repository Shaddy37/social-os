#!/usr/bin/env bash
# Mission 98 (Thu Nov 19 late morning): LinkedIn "10 GitHub repos that make Claude videos look expensive".
# Animated before/after (owner asked: GIF + MP4 + still like the Nov 15 post), new headshot in footer, all captions + 5 hooks.
set -u
M=98; LOG=setup/missions/$M-run.log; D=setup/missions/98
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m98.zip "$URL"; then say "zip $(stat -c %s /tmp/m98.zip) bytes"; unzip -oq /tmp/m98.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-19/li-10-repos.gif dashboard/files/2026-11-19/li-10-repos.mp4 dashboard/files/2026-11-19/li-10-repos-still.png dashboard/assets/thumbs/li-2026-11-19-10-repos.png $D/apply98.cjs $D/copy98.json linkedin/posts/2026-11-19-10-repos/linkedin.txt; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply98.cjs 2>&1 | tee -a "$LOG"
  node -e "JSON.parse(require('fs').readFileSync('dashboard/board.json','utf8'));console.log('board.json valid')" 2>&1 | tee -a "$LOG"
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs linkedin/posts/2026-11-19-10-repos/linkedin.txt 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "98 · $(date -u +%Y-%m-%d) · LinkedIn Nov 19: 10 GitHub repos for Claude motion graphics (animated GIF+MP4+still) + 5 hooks + repurposes" >> setup/missions/DONE.md
  git add -A linkedin dashboard setup/missions/98 setup/missions/DONE.md; git commit -qm "mission 98: LinkedIn Nov 19 10 repos animated + captions"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 98: run log"; push
