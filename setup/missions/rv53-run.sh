#!/usr/bin/env bash
# Mission rv53 (Nov 15): install reels 52 (Demis Hassabis, Orbit Dial) + 53 (Dartmouth 1956, Paper Halftone)
# into the library and the board, due Mon Nov 16, plus USED / LEARNED / STYLES rows. One push.
set -u
M=rv53; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
SHA=fb53fa58aa96d287c96b661c80d853bc2b2c883be29ebd4bb0c23784ceef63ac
URL=$(head -1 jobs/rv53-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  curl -fsSL --retry 3 -o /tmp/pk.zip "$URL" && GOT=$(sha256sum /tmp/pk.zip | cut -d' ' -f1) || GOT=none
  if [ "$GOT" = "$SHA" ]; then OK=1; break; fi
  say "try $i: sha $GOT"; sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  rm -rf /tmp/pk && mkdir -p /tmp/pk && unzip -q /tmp/pk.zip -d /tmp/pk
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv53 · $(date -u +%Y-%m-%d) · reels 52-53 on the board, due Mon Nov 16" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv53-links.txt 2>/dev/null; rm -f jobs/rv53-links.txt
git add -A instagram dashboard brand setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv53: reels 52-53 on the board (due Mon Nov 16)"
push
