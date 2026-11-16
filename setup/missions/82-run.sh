#!/usr/bin/env bash
# Mission 82 (Nov 16 night): 2 FB group memes for Tue Nov 17 on the board (How I debug over the years, My app vs actual code) + MEMES.md.
set -u
M=82; LOG=setup/missions/$M-run.log; D=setup/missions/82
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m82.zip "$URL"; then say "zip $(stat -c %s /tmp/m82.zip) bytes"; unzip -oq /tmp/m82.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-17/fb-meme-debug-years.png dashboard/files/2026-11-17/fb-meme-app-vs-code.png dashboard/assets/thumbs/fb-2026-11-17-meme-debug-years.png dashboard/assets/thumbs/fb-2026-11-17-meme-app-vs-code.png; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then node $D/apply82.cjs 2>&1 | tee -a "$LOG"
  echo "82 · $(date -u +%Y-%m-%d) · Nov 17 FB memes (debug over the years, app vs code) on the board" >> setup/missions/DONE.md
  git add -A facebook dashboard setup/missions/82 setup/missions/DONE.md; git commit -qm "mission 82: Nov 17 FB memes on the board"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 82: run log"; push
