#!/usr/bin/env bash
# Mission 55 (Nov 13): add reels 01 to 21 (memes, gstack, caveman...) and the Nov 13 pieces (T1-T4, LinkedIn one-shot) to the Pantheon board.
# Keeps every existing piece and tick. Bundle = thumbs + files/2026-11-13 + new-pieces.json + merge_new.py.
set -u
M=55; LOG=setup/missions/$M-run.log; SHA=cd746ccb0da4e0beded806102310003fc334bca413498594a4cd5bc8fa6ca95d
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/b.zip "$(head -1 jobs/board-url.txt)"
GOT=$(sha256sum /tmp/b.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then say "zip ok"; unzip -oq /tmp/b.zip -d dashboard/; python3 dashboard/merge_new.py 2>&1 | tee -a "$LOG"; else say "SHA MISMATCH $GOT"; fi
rm -f jobs/board-url.txt; git rm -q --cached jobs/board-url.txt 2>/dev/null
echo "55 · $(date -u +%Y-%m-%d) · board: reels 01-21 + Nov 13 pieces" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md jobs; git commit -qm "mission 55: reels 01-21 + Nov 13 pieces on the board"
git add "$LOG"; git commit -qm "mission 55: run log"
push
