#!/usr/bin/env bash
# Mission 96 (Thu Nov 19): 2 IG singles (desk explained, what AI quietly replaced) + USED rows; notes the Instagram scraping pause.
set -u
M=96; LOG=setup/missions/$M-run.log; D=setup/missions/96
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m96.zip "$URL"; then say "zip $(stat -c %s /tmp/m96.zip) bytes"; unzip -oq /tmp/m96.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-19/ig-desk-explained.png dashboard/files/2026-11-19/ig-ai-replaced.png dashboard/assets/thumbs/ig-2026-11-19-desk-explained.png dashboard/assets/thumbs/ig-2026-11-19-ai-replaced.png $D/apply96.cjs $D/pieces96.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply96.cjs 2>&1 | tee -a "$LOG"
  say "PAUSE $(node -p 'require("./jobs/pause.json").apify_instagram_until') | brain.yml guard $(grep -c 'IG_PAUSE_UNTIL' .github/workflows/brain.yml)"
  printf '\n## Nov 19 (Shadab): Instagram showed "we detected bot activity". No Apify Instagram scraping until 2026-12-19 (jobs/pause.json). Rejected the Gemini Neon card-grid single; replaced with "what AI quietly replaced".\n' >> brand/LEARNED.md
  echo "96 · $(date -u +%Y-%m-%d) · Nov 19 IG singles (desk explained, AI replaced) + Instagram scraping paused to Dec 19" >> setup/missions/DONE.md
  git add -A dashboard instagram brand setup/missions/96 setup/missions/DONE.md; git commit -qm "mission 96: Nov 19 IG singles"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 96: run log"; push
