#!/usr/bin/env bash
# Mission rv60 (Nov 18): reels 56 (OpenAI, no face) + 57 (Anthropic IPO, Paper Halftone) on the board, due Wed Nov 18.
# Also: Glass Fintech removed from the OS, REEL-HOOKS.md (hooks + retention, no face), USED / LEARNED / STYLES rows. One push.
set -u
M=rv60; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
SHA=7978665213d519099ee1304f311cecb68dc9ea96e47735c8dfd1dec36b6188d7
URL=$(head -1 jobs/rv60-links.txt | tr -d '\r\n ')
OK=0
for i in 1 2 3 4 5; do
  curl -fsSL --retry 3 -o /tmp/pk.zip "$URL" && GOT=$(sha256sum /tmp/pk.zip | cut -d' ' -f1) || GOT=none
  if [ "$GOT" = "$SHA" ]; then OK=1; break; fi
  say "try $i: sha $GOT"; sleep 5
done
if [ $OK = 1 ]; then
  say "ZIP OK"
  rm -rf /tmp/pk && mkdir -p /tmp/pk && unzip -q /tmp/pk.zip -d /tmp/pk
  bash /tmp/pk/install.sh 2>&1 | tee -a "$LOG"
  echo "rv60 · $(date -u +%Y-%m-%d) · reels 56-57 on the board, due Wed Nov 18; Glass Fintech retired; REEL-HOOKS" >> setup/missions/DONE.md
else
  say "ZIP FAILED, nothing installed"
fi
git rm -q --cached jobs/rv60-links.txt 2>/dev/null; rm -f jobs/rv60-links.txt
git add -A instagram dashboard brand setup/missions/DONE.md "$LOG" jobs 2>/dev/null
git commit -qm "mission rv60: reels 56-57 on the board (due Wed Nov 18), Glass Fintech retired, REEL-HOOKS"
push
