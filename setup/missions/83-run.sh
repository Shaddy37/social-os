#!/usr/bin/env bash
# Mission 83 (Nov 16 night): IG for Tue Nov 17 (2 white singles + carousel '5 more tools I use to ship apps solo' in the carousel 04 format) + carousel 'CLAUDE.md in 5 lines' for Wed Nov 18. No italics (Inter only). Props, logos, USED rows, SINGLES-STYLE override.
set -u
M=83; LOG=setup/missions/$M-run.log; D=setup/missions/83
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m83.zip "$URL"; then say "zip $(stat -c %s /tmp/m83.zip) bytes"; unzip -oq /tmp/m83.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-17/ig-ai-toolbox.png dashboard/files/2026-11-17/ig-vibe-starter.png dashboard/files/2026-11-17/carousel-ship-solo-2/01.png dashboard/files/2026-11-17/carousel-ship-solo-2/07.png dashboard/files/2026-11-18/carousel-claude-md/01.png dashboard/files/2026-11-18/carousel-claude-md/10.png dashboard/assets/thumbs/ig-2026-11-17-ai-toolbox.png dashboard/assets/thumbs/ig-2026-11-17-vibe-starter.png dashboard/assets/thumbs/ig-2026-11-17-carousel-ship-solo-2.png dashboard/assets/thumbs/ig-2026-11-18-carousel-claude-md.png instagram/library/props/toolbox-open-red.png brand/assets/logos/workers.svg; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then node $D/apply83.cjs 2>&1 | tee -a "$LOG"
  cat $D/used.md >> instagram/USED.md
  printf '\n## Nov 16 evening (Shadab): "why you are suddenly shifting to the italic font. Make sure to use the default font."\n- Never italics on any visual. Default font = Inter. Tools carousels use the carousel 04 format with real homepage screenshots.\n' >> brand/LEARNED.md
  echo "83 · $(date -u +%Y-%m-%d) · IG Nov 17 (2 singles + 5 more tools carousel) + Nov 18 CLAUDE.md carousel, no italics" >> setup/missions/DONE.md
  git add -A instagram dashboard brand setup/missions/83 setup/missions/DONE.md; git commit -qm "mission 83: IG Nov 17-18 on the board, no italics"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 83: run log"; push
