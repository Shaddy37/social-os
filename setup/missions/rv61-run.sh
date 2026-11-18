#!/usr/bin/env bash
# Mission rv61 (Nov 18): reel 58 Jensen Huang (Editorial Poster, NEW style, Puck VO, 50 s) on the board as reel-58, due Thu Nov 19.
# Captions for every reel tab + alt text + thumb, USED / STYLES rows, engine v2 (VO sync), library folder. One push.
# Retry: the ClickUp file came back with a different sha (re-served), so the zip is checked by content instead.
set -u
M=rv61; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN (retry), $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/rv61-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  if curl -fsSL --retry 3 -o /tmp/pk.zip "$URL"; then
    say "try $i: $(stat -c %s /tmp/pk.zip) bytes, $(file -b /tmp/pk.zip | cut -c1-60)"
    rm -rf /tmp/pk && mkdir -p /tmp/pk
    if unzip -q /tmp/pk.zip -d /tmp/pk 2>/dev/null && grep -q 'reel-58' /tmp/pk/install.sh 2>/dev/null; then OK=1; break; fi
  else say "try $i: download failed"; fi
  sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK ($(ls /tmp/pk/captions | wc -l) caption files)"
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv61 · $(date -u +%Y-%m-%d) · reel 58 Jensen (Editorial Poster) on the board, due Thu Nov 19" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"; head -c 300 /tmp/pk.zip | tr -cd '[:print:]\n' | tee -a "$LOG"; echo >> "$LOG"
fi
git rm -q --cached jobs/rv61-links.txt 2>/dev/null; rm -f jobs/rv61-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv61: reel 58 Jensen on the board (due Thu Nov 19), Editorial Poster style"
push
