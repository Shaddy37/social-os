#!/usr/bin/env bash
# Mission 88 (Nov 17 evening): skip today's LinkedIn piece on every unposted tab. No zip.
set -u
M=88; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/88/fix88.cjs 2>&1 | tee -a "$LOG"
printf '\n## Nov 17 evening (Shadab): "i am not satisfied with this topic for linkedin". A fact-check of someone else'\''s viral list did not land. LinkedIn topics come from his own builds (rule 2), not other creators'\'' videos, unless he asks.\n' >> brand/LEARNED.md
echo "88 · $(date -u +%Y-%m-%d) · Nov 17 LinkedIn skipped (topic swap tomorrow)" >> setup/missions/DONE.md
git add -A dashboard brand setup/missions/88 setup/missions/DONE.md; git commit -qm "mission 88: skip Nov 17 LinkedIn"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 88: run log"; push
