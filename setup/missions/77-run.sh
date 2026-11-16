#!/usr/bin/env bash
# Mission 77 (Nov 16): pull the approved white IG singles (zip at a short-lived link), put them on the board, write the singles style rules.
set -u
M=77; LOG=setup/missions/$M-run.log; D=setup/missions/77
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(cat $D/url.txt); OK=1
if curl -fsSL -o /tmp/m77.zip "$URL"; then say "zip $(stat -c %s /tmp/m77.zip) bytes"; unzip -oq /tmp/m77.zip -d . && say "unzipped"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-16/ig-my-team.png dashboard/files/2026-11-16/ig-weekend-saas.png dashboard/assets/thumbs/ig-2026-11-16-my-team.png dashboard/assets/thumbs/ig-2026-11-16-weekend-saas.png instagram/library/props/laptop-open-dark.png instagram/library/props/headphones-black.png; do
  if [ -s "$f" ]; then say "IMG $f $(node -e 'const b=require("fs").readFileSync(process.argv[1]);console.log(b.readUInt32BE(16)+"x"+b.readUInt32BE(20))' "$f")"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then node $D/apply77.cjs 2>&1 | tee -a "$LOG"
  cp $D/SINGLES-STYLE.md instagram/SINGLES-STYLE.md
  cat $D/learned.md >> brand/LEARNED.md
  cat $D/used.md >> instagram/USED.md
  echo "77 · $(date -u +%Y-%m-%d) · white IG singles (my team, weekend SaaS) on the board, singles style rules" >> setup/missions/DONE.md
  git add -A instagram dashboard brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 77: white IG singles on the board + SINGLES-STYLE rules"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 77: run log"; push
