#!/usr/bin/env bash
# Mission 65 (Nov 14): the Substack guide for the public kinetic-reels skill (substack/issues/2026-11-14-kinetic-reels-guide) + its board piece with every caption block and the Substack-style header as thumbnail.
set -u
M=65; LOG=setup/missions/$M-run.log; SHA=c877e20fa0f3bb6b334f75f74331e7ccab8005091a5e71b0368a021eda23f0c8
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/b65.zip "$(head -1 jobs/m65-url.txt)"
GOT=$(sha256sum /tmp/b65.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/b65; mkdir -p /tmp/b65; unzip -oq /tmp/b65.zip -d /tmp/b65
  bash /tmp/b65/install.sh 2>&1 | tee -a "$LOG"
  ls substack/issues/2026-11-14-kinetic-reels-guide substack/issues/2026-11-14-kinetic-reels-guide/img | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
rm -f jobs/m65-url.txt; git rm -q --cached jobs/m65-url.txt 2>/dev/null
echo "65 · $(date -u +%Y-%m-%d) · Substack guide (kinetic-reels) on the board" >> setup/missions/DONE.md
git add -A substack dashboard jobs setup/missions/DONE.md; git commit -qm "mission 65: Substack guide on the board"
git add "$LOG"; git commit -qm "mission 65: run log"
push
