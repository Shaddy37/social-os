#!/usr/bin/env bash
# Mission 85 (Nov 17): fix the 2 slop-scan flags on today's LinkedIn post and add its X tab. No zip.
set -u
M=85; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/85/fix85.cjs 2>&1 | tee -a "$LOG"
node scripts/slop-scan.mjs linkedin/posts/2026-11-17-use-cases/linkedin.txt 2>&1 | tail -15 | tee -a "$LOG"; say "slop-scan exit ${PIPESTATUS[0]}"
echo "85 · $(date -u +%Y-%m-%d) · LinkedIn Nov 17 caption: one ask, shorter fold, X tab" >> setup/missions/DONE.md
git add -A linkedin dashboard setup/missions/85 setup/missions/DONE.md; git commit -qm "mission 85: LinkedIn Nov 17 caption fixes + X tab"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 85: run log"; push
