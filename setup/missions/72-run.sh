#!/usr/bin/env bash
# Mission 72 (Nov 15, 10 PM): scanner fixes, then re-scan the Monday post and the Nov 15 post.
set -u
M=72; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/72-apply.cjs 2>&1 | tee -a "$LOG"
for f in linkedin/posts/2026-11-14-one-shot-reel/caption.txt linkedin/posts/2026-11-15-20-animations/caption.txt; do
  [ -f "$f" ] && node scripts/slop-scan.mjs "$f" 2>&1 | tee -a "$LOG"
done
echo "72 · $(date -u +%Y-%m-%d) · slop scan fixes" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 72: slop scan fixes"
git add "$LOG"; git commit -qm "mission 72: run log"
push
