#!/usr/bin/env bash
# Mission 86 (Nov 17): owner rejected the hook. New: 9-word hook with a number, no video mention, Maya rehook, a copy-this trick per proof.
set -u
M=86; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/86/fix86.cjs 2>&1 | tee -a "$LOG"
node scripts/slop-scan.mjs linkedin/posts/2026-11-17-use-cases/linkedin.txt 2>&1 | tail -15 | tee -a "$LOG"; say "slop-scan exit ${PIPESTATUS[0]}"
printf '\n## Nov 17 (Shadab): "why your hooks are always bad". Hook = 8 to 10 words WITH a number. Never mention "a video" or the source in the hook. Line 2 must rehook (a twist, cost or surprise). Body gives the reader something to copy, keeps them to the last line.\n' >> brand/LEARNED.md
echo "86 · $(date -u +%Y-%m-%d) · LinkedIn Nov 17 rewrite: new hook + rehook + copy-this tricks" >> setup/missions/DONE.md
git add -A linkedin dashboard brand setup/missions/86 setup/missions/DONE.md; git commit -qm "mission 86: LinkedIn Nov 17 hook rewrite"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 86: run log"; push
