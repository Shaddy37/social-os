#!/usr/bin/env bash
# Mission rv61 (Nov 18): reel 58 Jensen Huang (Editorial Poster, NEW style, Puck VO, 50 s) on the board as reel-58, due Thu Nov 19.
# Captions for every reel tab (instagram, youtube, tiktok, facebook, pinterest) + alt text + thumb, USED / STYLES rows,
# engine v2 (VO sync) into instagram/reels/editorial-poster/engine/v2, library folder. One push.
set -u
M=rv61; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
SHA=5d638b33769dc016d917abf009ae35aedb582c3bdec5c2f2abf725278dc77a51
URL=$(head -1 jobs/rv61-links.txt | tr -d '\r\n ')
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
  echo "rv61 · $(date -u +%Y-%m-%d) · reel 58 Jensen (Editorial Poster) on the board, due Thu Nov 19" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv61-links.txt 2>/dev/null; rm -f jobs/rv61-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv61: reel 58 Jensen on the board (due Thu Nov 19), Editorial Poster style"
push
