#!/usr/bin/env bash
# Mission 92 (Wed Nov 18 morning): LinkedIn "630 free Grok Bots" static PNG + all captions, a better hook with 5 options in the notes,
# and the carousel fix (drawer crashed on carousels: files.slides array / slides number).
set -u
M=92; LOG=setup/missions/$M-run.log; D=setup/missions/92
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cp $D/fix92.cjs /tmp/fix92.cjs
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m92.zip "$URL"; then say "zip $(stat -c %s /tmp/m92.zip) bytes"; unzip -oq /tmp/m92.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
cp /tmp/fix92.cjs $D/fix92.cjs
for f in dashboard/files/2026-11-18/li-grok-bots.png dashboard/assets/thumbs/li-2026-11-18-grok-bots.png $D/apply92.cjs $D/copy92.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply92.cjs 2>&1 | tee -a "$LOG"
  node $D/fix92.cjs 2>&1 | tee -a "$LOG"
  node --check dashboard/assets/app.js 2>&1 | tee -a "$LOG" && say "app.js syntax OK"
  F=$(ls linkedin/posts/2026-11-18-grok-bots/*.txt 2>/dev/null | grep -i linkedin | head -1); [ -n "$F" ] && [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs "$F" 2>&1 | tail -12 | tee -a "$LOG"; }
  echo "92 · $(date -u +%Y-%m-%d) · LinkedIn Nov 18: 630 free Grok Bots (static PNG) + 5 hook options + carousel drawer fix" >> setup/missions/DONE.md
  git add -A linkedin dashboard .agent setup/missions/92 setup/missions/DONE.md; git commit -qm "mission 92: LinkedIn Nov 18 Grok Bots, hook menu, carousel fix"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 92: run log"; push
