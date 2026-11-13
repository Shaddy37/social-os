#!/usr/bin/env bash
# Mission 57 (Nov 13): install reel 47 into the OS. Kinetic = new DEFAULT style (gold library/2026-11-13/r47_kinetic),
# Cream Cut version recipe (cream-cut/gold/r47_*), STYLES.md, RETENTION-LIST-REEL.md, USED.md row, board piece with captions + thumb.
set -u
M=57; LOG=setup/missions/$M-run.log; SHA=24f2ad1d5df011ddda1eb6b6aa275c59e5817e9071f9c82a919643fd39434616
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/r47os.zip "$(head -1 jobs/r47-links.txt)"
GOT=$(sha256sum /tmp/r47os.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/r47os; mkdir -p /tmp/r47os; unzip -oq /tmp/r47os.zip -d /tmp/r47os
  bash /tmp/r47os/install.sh 2>&1 | tee -a "$LOG"
  ls instagram/reels/library/2026-11-13/r47_kinetic instagram/reels/cream-cut/gold | tee -a "$LOG"
  grep -n "DEFAULT" instagram/reels/STYLES.md | head -3 | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
sed -i '1d' jobs/r47-links.txt
echo "57 · $(date -u +%Y-%m-%d) · reel 47 Kinetic + Cream Cut, Kinetic default again" >> setup/missions/DONE.md
git add -A instagram dashboard jobs setup/missions/DONE.md; git commit -qm "mission 57: reel 47 installed, Kinetic default"
git add "$LOG"; git commit -qm "mission 57: run log"
push
