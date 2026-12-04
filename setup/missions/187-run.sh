#!/usr/bin/env bash
# Mission 187 (Fri Dec 4): Friday's LinkedIn caption, Charlie-style rewrite on the board (visual unchanged).
set -u
M=187; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1; P=linkedin/posts/2026-12-04-startup-16
say "== caption checks"; node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; [ "${PIPESTATUS[0]}" = 0 ] || OK=0
node scripts/slop-scan.mjs $P/linkedin.txt 2>&1 | tail -4 | tee -a "$LOG" >/dev/null
cp dashboard/board.json /tmp/board.before.json
[ "$OK" = 1 ] && { node $D/apply187.cjs 2>&1 | tee -a "$LOG" >/dev/null; [ "${PIPESTATUS[0]}" = 0 ] || OK=0; }
[ "$OK" = 1 ] && { npm run -s linkcheck > /tmp/lc.out 2>&1; tail -2 /tmp/lc.out | head -1 | tee -a "$LOG" >/dev/null; grep -q "failing 0" /tmp/lc.out || OK=0; }
if [ "$OK" = 1 ]; then echo "187 · $(date -u +%Y-%m-%d) · Fri startup 16 caption: Charlie-style rewrite on the board" >> setup/missions/DONE.md
  git add dashboard/board.json setup/missions/DONE.md; git commit -qm "mission $M: Friday caption, Charlie-style rewrite on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED (board restored)"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
