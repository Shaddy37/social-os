#!/usr/bin/env bash
# Mission 65 (Nov 14): install reels 48-51, the four new styles (Paper Halftone, Glass Fintech, Orbit Dial, Swiss Editorial),
# into the library + the Pantheon board (captions + thumbs) + USED.md + brand/LEARNED.md + STYLES.md + the four-styles engine.
# (Retry of the reels part of mission 63, whose ClickUp download failed.)
set -u
M=65; LOG=setup/missions/$M-run.log; SHA=3c0457629b2e249bd58a21d822a59eb3b1d3253b1a6be2d807e47ea48fb183a6
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
GOT=none
for i in 1 2 3 4; do curl -sSL --retry 3 -o /tmp/r4851.zip "$(head -1 jobs/r48-51-links.txt)"; GOT=$(sha256sum /tmp/r4851.zip | cut -d' ' -f1); [ "$GOT" = "$SHA" ] && break; say "try $i got $GOT size $(stat -c %s /tmp/r4851.zip) $(head -c 120 /tmp/r4851.zip | tr -cd '[:print:]')"; sleep 15; done
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/r4851; mkdir -p /tmp/r4851; unzip -oq /tmp/r4851.zip -d /tmp/r4851
  bash /tmp/r4851/install.sh 2>&1 | tee -a "$LOG"
  node dashboard/add.mjs --id 2026-11-14-50-sundar-pichai-7-products --update yes --main "https://t9018822343.p.clickup-attachments.com/t9018822343/aac5c0a8-2986-554e-a625-b79acdd34668/50_sundar_seven_products_orbit_dial_v2.mp4?view=open" 2>&1 | tee -a "$LOG"
  node /tmp/r4851/verify.mjs 2>&1 | tee -a "$LOG"
  ls instagram/reels/library/2026-11-14 instagram/reels/four-styles | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
rm -f jobs/r48-51-links.txt
echo "65 · $(date -u +%Y-%m-%d) · reels 48-51, four new styles, on the board" >> setup/missions/DONE.md
git add -A instagram dashboard brand jobs setup/missions/DONE.md; git commit -qm "mission 65: reels 48-51 installed + on the board"
git add "$LOG"; git commit -qm "mission 65: run log"
push
