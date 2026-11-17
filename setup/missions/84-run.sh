#!/usr/bin/env bash
# Mission 84 (Nov 17 morning): LinkedIn for Tue Nov 17, GIF "27 Claude Code use cases" (6 fact-checked) + captions under every tab (LinkedIn post + C1 + C2, FB profile, Substack Note, X, Pinterest).
set -u
M=84; LOG=setup/missions/$M-run.log; D=setup/missions/84
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m84.zip "$URL"; then say "zip $(stat -c %s /tmp/m84.zip) bytes"; unzip -oq /tmp/m84.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-17/li-use-cases.gif dashboard/files/2026-11-17/li-use-cases.mp4 dashboard/files/2026-11-17/li-use-cases-still.png dashboard/assets/thumbs/li-2026-11-17-use-cases.png linkedin/posts/2026-11-17-use-cases/linkedin.txt linkedin/posts/2026-11-17-use-cases/c1.txt $D/piece84.json $D/apply84.cjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then node $D/apply84.cjs 2>&1 | tee -a "$LOG"
  [ -f scripts/slop-scan.mjs ] && { node scripts/slop-scan.mjs linkedin/posts/2026-11-17-use-cases/linkedin.txt 2>&1 | tail -15 | tee -a "$LOG"; say "slop-scan exit ${PIPESTATUS[0]}"; }
  printf '\n## Nov 17 morning (Shadab): periodic table rejected ("not a perfect thing"). Headline must say what the post is in his words ("27 Claude Code use cases"). Use a grouped use-case sheet, not a gimmick structure.\n' >> brand/LEARNED.md
  echo "84 · $(date -u +%Y-%m-%d) · LinkedIn Nov 17: 27 Claude Code use cases GIF (6 fact-checked) + all captions" >> setup/missions/DONE.md
  git add -A linkedin dashboard brand setup/missions/84 setup/missions/DONE.md; git commit -qm "mission 84: LinkedIn Nov 17 use cases on the board"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 84: run log"; push
