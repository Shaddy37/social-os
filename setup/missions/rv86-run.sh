#!/usr/bin/env bash
# Mission rv86 (Tue Nov 24): reels 74-82 + 83-98 on the board. 96/97/98 = Code List (EDIT/REPO/THUMB freebies), 92 In this town (TOWN). Replaces rv80.
set -u
M=rv86; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/rv86-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  if curl -fsSL --retry 3 -o /tmp/pk.zip "$URL"; then
    say "try $i: $(stat -c %s /tmp/pk.zip) bytes, $(file -b /tmp/pk.zip | cut -c1-40)"
    rm -rf /tmp/pk && mkdir -p /tmp/pk
    if unzip -q /tmp/pk.zip -d /tmp/pk 2>/dev/null && grep -q 'pk/d/install.sh' /tmp/pk/install.sh 2>/dev/null; then OK=1; break; fi
  else say "try $i: download failed"; fi
  sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv86 · $(date -u +%Y-%m-%d) · reels 74-98 on the board (Code List 96-98, In this town 92)" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv86-links.txt 2>/dev/null; rm -f jobs/rv86-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv86: reels 74-98 on the board"
push
