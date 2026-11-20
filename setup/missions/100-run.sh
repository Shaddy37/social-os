#!/usr/bin/env bash
# Mission 100 (Fri Nov 20): 2 IG singles (my screen time honestly, stop typing make it better) + USED rows.
set -u
M=100; LOG=setup/missions/$M-run.log; D=setup/missions/100
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m100.zip "$URL"; then say "zip $(stat -c %s /tmp/m100.zip) bytes"; unzip -oq /tmp/m100.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-20/ig-screen-time.png dashboard/files/2026-11-20/ig-make-it-better.png dashboard/assets/thumbs/ig-2026-11-20-screen-time.png dashboard/assets/thumbs/ig-2026-11-20-make-it-better.png $D/apply100.cjs $D/pieces100.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply100.cjs 2>&1 | tee -a "$LOG"
  echo "100 · $(date -u +%Y-%m-%d) · Nov 20 IG singles (screen time, make it better)" >> setup/missions/DONE.md
  git add -A dashboard instagram setup/missions/100 setup/missions/DONE.md; git commit -qm "mission 100: Nov 20 IG singles"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 100: run log"; push
