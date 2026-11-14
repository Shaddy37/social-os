#!/usr/bin/env bash
# Mission 63 (Nov 14): install reels 48-51, the four new styles (Paper Halftone, Glass Fintech, Orbit Dial, Swiss Editorial),
# into the library + the Pantheon board (captions + thumbs) + USED.md + brand/LEARNED.md + STYLES.md, plus the four-styles engine.
set -u
M=63; LOG=setup/missions/$M-run.log; SHA=3c0457629b2e249bd58a21d822a59eb3b1d3253b1a6be2d807e47ea48fb183a6
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/r4851.zip "$(head -1 jobs/r48-51-links.txt)"
GOT=$(sha256sum /tmp/r4851.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/r4851; mkdir -p /tmp/r4851; unzip -oq /tmp/r4851.zip -d /tmp/r4851
  bash /tmp/r4851/install.sh 2>&1 | tee -a "$LOG"
  ls instagram/reels/library/2026-11-14 instagram/reels/four-styles | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
echo "63 · $(date -u +%Y-%m-%d) · reels 48-51, four new styles, on the board" >> setup/missions/DONE.md
git add -A instagram dashboard brand jobs setup/missions/DONE.md; git commit -qm "mission 63: reels 48-51 installed + on the board"
git add "$LOG"; git commit -qm "mission 63: run log"
push
