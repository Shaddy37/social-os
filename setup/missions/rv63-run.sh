#!/usr/bin/env bash
# Mission rv63 (Fri Nov 20): reel 59 (Gemini 4 Neon vs GPT-6.2 Astra, Fight Card NEW) + reel 60 (Linus Torvalds, Editorial Poster) on the board, due Fri Nov 20.
# Captions for every reel tab + alt + thumbs, USED rows, STYLES Fight Card, engines, library folders. Zip checked by content.
set -u
M=rv63; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/rv63-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  if curl -fsSL --retry 3 -o /tmp/pk.zip "$URL"; then
    say "try $i: $(stat -c %s /tmp/pk.zip) bytes, $(file -b /tmp/pk.zip | cut -c1-40)"
    rm -rf /tmp/pk && mkdir -p /tmp/pk
    if unzip -q /tmp/pk.zip -d /tmp/pk 2>/dev/null && grep -q 'reel-60' /tmp/pk/install.sh 2>/dev/null; then OK=1; break; fi
  else say "try $i: download failed"; fi
  sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv63 · $(date -u +%Y-%m-%d) · reels 59 (Fight Card) + 60 (Linus) on the board, due Fri Nov 20" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv63-links.txt 2>/dev/null; rm -f jobs/rv63-links.txt
git add -A instagram dashboard setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv63: reels 59 + 60 on the board (due Fri Nov 20), Fight Card style"
push
