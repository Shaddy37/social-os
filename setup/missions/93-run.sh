#!/usr/bin/env bash
# Mission 93 (Wed Nov 18): 2nd single "installed 20 AI agents, now they need a manager" (weekend-saas UI-card grid),
# 3 real X pieces (type x) so the X tile counts them, Substack article with all 20 Grok Bot repos, refreshed LinkedIn PNG.
set -u
M=93; LOG=setup/missions/$M-run.log; D=setup/missions/93
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m93.zip "$URL"; then say "zip $(stat -c %s /tmp/m93.zip) bytes"; unzip -oq /tmp/m93.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-18/ig-bot-manager.png dashboard/files/2026-11-18/li-grok-bots.png dashboard/assets/thumbs/ig-2026-11-18-bot-manager.png substack/articles/2026-11-18-grok-bots.md $D/apply93.cjs $D/pieces93.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply93.cjs 2>&1 | tee -a "$LOG"
  echo "93 · $(date -u +%Y-%m-%d) · Nov 18: single bot-manager, 3 X pieces, Substack Grok repos article" >> setup/missions/DONE.md
  git add -A dashboard instagram substack setup/missions/93 setup/missions/DONE.md; git commit -qm "mission 93: Nov 18 single, X pieces, Substack article"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 93: run log"; push
