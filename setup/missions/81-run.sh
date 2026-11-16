#!/usr/bin/env bash
# Mission 81 (Nov 16): 2 FB group memes on the board (Claude 'You're absolutely right!', Developer logic), retire the old Nov 16 FB pair, save his meme refs + facebook/MEMES.md.
set -u
M=81; LOG=setup/missions/$M-run.log; D=setup/missions/81
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m81.zip "$URL"; then say "zip $(stat -c %s /tmp/m81.zip) bytes"; unzip -oq /tmp/m81.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-16/fb-meme-claude-right.png dashboard/files/2026-11-16/fb-meme-dev-logic.png dashboard/assets/thumbs/fb-2026-11-16-meme-claude-right.png dashboard/assets/thumbs/fb-2026-11-16-meme-dev-logic.png facebook/MEMES.md; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
say "REFS $(ls facebook/library/meme-refs/2026-11-16 2>/dev/null | wc -l)"
if [ "$OK" = 1 ]; then node $D/apply81.cjs 2>&1 | tee -a "$LOG"
  echo "81 · $(date -u +%Y-%m-%d) · FB memes (Claude absolutely right, Developer logic) on the board + meme refs + MEMES.md" >> setup/missions/DONE.md
  git add -A facebook dashboard setup/missions/81 setup/missions/DONE.md; git commit -qm "mission 81: FB memes on the board + meme refs"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 81: run log"; push
