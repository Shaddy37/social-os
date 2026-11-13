#!/usr/bin/env bash
# Mission 59 (Nov 13): Facebook Daily 3 + Arena v2 templates with 3D props (no emojis in static visuals), Nov 13 posts into the library,
# brand/NO-EMOJI.md (reels exempt), LEARNED + DAILY-3 + USED + RESULTS rows.
set -u
M=59; LOG=setup/missions/$M-run.log; SHA=b24f4d7bb7f808114c8cb3a0ccd7ea8ffba053a3b0b818674bdbfc2e35368710
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/fbos.zip "$(head -1 jobs/fb-url.txt)"
GOT=$(sha256sum /tmp/fbos.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/fbos; mkdir -p /tmp/fbos; unzip -oq /tmp/fbos.zip -d /tmp/fbos
  bash /tmp/fbos/install.sh 2>&1 | tee -a "$LOG"
  ls facebook/engine/arena facebook/engine/arena/as facebook/library/posts/2026-11-13-daily3 facebook/library/posts/2026-11-13-claude-meetings | tee -a "$LOG"
  tail -4 facebook/USED.md | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
rm -f jobs/fb-url.txt; git rm -q --cached jobs/fb-url.txt 2>/dev/null
echo "59 · $(date -u +%Y-%m-%d) · FB Daily 3 + Arena v2 + Nov 13 posts" >> setup/missions/DONE.md
git add -A facebook brand jobs setup/missions/DONE.md; git commit -qm "mission 59: FB Daily 3 + Arena v2 installed"
git add "$LOG"; git commit -qm "mission 59: run log"
push
