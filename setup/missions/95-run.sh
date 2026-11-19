#!/usr/bin/env bash
# Mission 95 (Thu Nov 19 morning): 3 FB group posts with facebook_group + pinterest tabs, USED rows, and a list of what is still open from Nov 18.
set -u
M=95; LOG=setup/missions/$M-run.log; D=setup/missions/95
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m95.zip "$URL"; then say "zip $(stat -c %s /tmp/m95.zip) bytes"; unzip -oq /tmp/m95.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-19/fb-comment-ai-grok-list.png dashboard/files/2026-11-19/fb-gemini-neon-take.png dashboard/files/2026-11-19/fb-meme-chemistry-class.png $D/apply95.cjs $D/pieces95.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply95.cjs 2>&1 | tee -a "$LOG"
  echo "95 · $(date -u +%Y-%m-%d) · Nov 19 FB groups: comment-AI Grok list, Gemini Neon x-card, chemistry meme" >> setup/missions/DONE.md
  git add -A dashboard facebook setup/missions/95 setup/missions/DONE.md; git commit -qm "mission 95: Nov 19 FB group posts"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 95: run log"; push
