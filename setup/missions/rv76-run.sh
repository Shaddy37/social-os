#!/usr/bin/env bash
# Mission rv76 (Sat Nov 21): reels 69-73 (Kinetic Docs v2, Claude Code skills / status line / output styles / permissions / GitHub Action) on the board with DM packs, due Wed Nov 25 to Fri Nov 27.
set -u
M=rv76; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/rv76-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  if curl -fsSL --retry 3 -o /tmp/pk.zip "$URL"; then
    say "try $i: $(stat -c %s /tmp/pk.zip) bytes, $(file -b /tmp/pk.zip | cut -c1-40)"
    rm -rf /tmp/pk && mkdir -p /tmp/pk
    if unzip -q /tmp/pk.zip -d /tmp/pk 2>/dev/null && grep -q 'reel-73' /tmp/pk/install.sh 2>/dev/null; then OK=1; break; fi
  else say "try $i: download failed"; fi
  sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv76 · $(date -u +%Y-%m-%d) · reels 69-73 (Kinetic Docs v2) on the board with DM packs, due Nov 25-27" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv76-links.txt 2>/dev/null; rm -f jobs/rv76-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv76: reels 69-73 on the board (due Nov 25-27)"
push
