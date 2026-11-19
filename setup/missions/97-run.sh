#!/usr/bin/env bash
# Mission 97 (Thu Nov 19): IG carousel "5 questions before you pick an AI model" (slides 1-8 new; slide 9 = the approved
# free-notes end card, copied unchanged from instagram/carousels/2026-11-17-ship-solo-2/s07.png) + 3 type-x posts.
set -u
M=97; LOG=setup/missions/$M-run.log; D=setup/missions/97
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m97.zip "$URL"; then say "zip $(stat -c %s /tmp/m97.zip) bytes"; unzip -oq /tmp/m97.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
END=instagram/carousels/2026-11-17-ship-solo-2/s07.png; C=dashboard/files/2026-11-19/carousel-pick-a-model
if [ -s "$END" ]; then cp "$END" $C/s09.png; cp "$END" instagram/carousels/2026-11-19-pick-a-model/s09.png; say "END CARD copied from $END ($(stat -c %s $END) bytes)"; else say "MISSING end card $END"; OK=0; fi
for f in $C/s01.png $C/s08.png $C/s09.png dashboard/assets/thumbs/ig-2026-11-19-carousel-pick-a-model.png dashboard/files/2026-11-19/ig-desk-explained.png dashboard/files/2026-11-19/ig-ai-replaced.png $D/apply97.cjs $D/applyx97.cjs $D/copy97.json $D/x97.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply97.cjs 2>&1 | tee -a "$LOG"
  node $D/applyx97.cjs 2>&1 | tee -a "$LOG"
  printf '\n## Nov 19 (Shadab): carousel end slide = the approved free-notes card (ship-solo-2 s07: avatar.png + sig.png), never an old headshot. Reuse it unchanged on every carousel.\n' >> brand/LEARNED.md
  echo "97 · $(date -u +%Y-%m-%d) · Nov 19 carousel pick-a-model + 3 X posts" >> setup/missions/DONE.md
  git add -A dashboard instagram brand setup/missions/97 setup/missions/DONE.md; git commit -qm "mission 97: Nov 19 carousel + X posts"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 97: run log"; push
