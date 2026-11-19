#!/usr/bin/env bash
# Mission rv66 (Nov 19): reel 59 (Anthropic record IPO, Paper Halftone, due Thu Nov 19) + reel 60 (Lisa Su, Editorial Poster with text on cards, due Fri Nov 20). One push.
set -u
M=rv66; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
SHA=3764331bb58e3f8838423faeb021e52d3cc18c1dbc27f983d0065c1196448cf5
URL=$(head -1 jobs/rv66-links.txt | tr -d '\r\n ')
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
  echo "rv66 · $(date -u +%Y-%m-%d) · reels 59-60 on the board (59 due Thu Nov 19, 60 due Fri Nov 20); no name pill rule" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv66-links.txt 2>/dev/null; rm -f jobs/rv66-links.txt
git add -A instagram dashboard brand setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv66: reels 59-60 on the board"
push
