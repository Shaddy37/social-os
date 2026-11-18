#!/usr/bin/env bash
# Mission 94 (Wed Nov 18): Substack article "630 free Grok Bots" as the SHIPPING.md one-shot kit (01 reading, 02 paste body, 03 txt, 04 title, images, placement, start-here, zip),
# riso cover with the real Grok mark. Board piece ss-2026-11-18-grok-bots opens the paste file.
set -u
M=94; LOG=setup/missions/$M-run.log; D=setup/missions/94
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m94.zip "$URL"; then say "zip $(stat -c %s /tmp/m94.zip) bytes"; unzip -oq /tmp/m94.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
K=dashboard/files/2026-11-18/substack-grok-bots
for f in $K/01-ARTICLE-READING-COPY.html $K/02-ARTICLE-TO-PASTE.html $K/03-ARTICLE-COPY.txt $K/04-TITLE-AND-SUBTITLE.txt $K/images/cover.jpg $K/images/repo-map.png $K/substack-grok-bots-kit.zip substack/issues/2026-11-18-grok-bots/02-ARTICLE-TO-PASTE.html dashboard/assets/thumbs/ss-2026-11-18-grok-bots.jpg $D/apply94.cjs $D/copy94.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply94.cjs 2>&1 | tee -a "$LOG"
  (cd $K && unzip -tq substack-grok-bots-kit.zip) 2>&1 | tail -1 | tee -a "$LOG"
  echo "94 · $(date -u +%Y-%m-%d) · Substack Grok Bots article kit (one-shot paste)" >> setup/missions/DONE.md
  git add -A dashboard substack setup/missions/94 setup/missions/DONE.md; git commit -qm "mission 94: Substack Grok Bots article kit"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 94: run log"; push
