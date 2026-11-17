#!/usr/bin/env bash
# Mission rv57 (Nov 17): install reels 54 (Craft Anything) + 55 (pixelfx), Kinetic, into the library and the board,
# due Tue Nov 17, plus USED / LEARNED / STYLES rows. One push.
set -u
M=rv57; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
SHA=cc98fc5787f5c77506d2bc52463e08aa6ce17d7b8c4546a5284560fc83990d91
URL=$(head -1 jobs/rv57-links.txt | tr -d '\r\n ')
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
  echo "rv57 · $(date -u +%Y-%m-%d) · reels 54-55 on the board, due Tue Nov 17" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv57-links.txt 2>/dev/null; rm -f jobs/rv57-links.txt
git add -A instagram dashboard brand setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv57: reels 54-55 on the board (due Tue Nov 17)"
push
