#!/usr/bin/env bash
# Watermark text changes to @shadabshams. Restore the memes stamped by mission 170 to their originals (from git),
# then stamp every meme on the board (past + the whole coming month) with @shadabshams. New memes use the same default.
set -u
M=171; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git fetch -q --unshallow 2>/dev/null || git fetch -q --depth=200 2>/dev/null || true
python3 -m pip install -q pillow 2>&1 | tail -1 | tee -a "$LOG"
sed -i "s/'Shadab Shams')/'@shadabshams')/" facebook/engine/watermark.py
grep -q "'@shadabshams'" facebook/engine/watermark.py && say "default text now @shadabshams" || say "WARN default text not changed"
C=$(git log --format=%H -1 --grep='mission 170: watermark on FB group memes')
say "mission 170 commit: ${C:-not found}"
R=0
if [ -n "$C" ]; then
  git diff --name-only "$C^" "$C" -- dashboard/files > /tmp/stamped.txt
  while IFS= read -r f; do [ -n "$f" ] && git show "$C^:$f" > "$f" 2>/dev/null && R=$((R+1)); done < /tmp/stamped.txt
fi
say "restored originals: $R"
node $D/collect.cjs 2>&1 | tee -a "$LOG"
if [ -s /tmp/wm-list.txt ]; then
  tr '\n' '\0' < /tmp/wm-list.txt | WM_TEXT='@shadabshams' xargs -0 python3 facebook/engine/watermark.py > /tmp/wm-out.txt 2>/tmp/wm-err.txt
  say "WM margin $(grep -c '^margin' /tmp/wm-out.txt) | pill $(grep -c '^pill' /tmp/wm-out.txt) | skipped (already marked) $(grep -c '^skip' /tmp/wm-out.txt) | errors $(grep -c Error /tmp/wm-err.txt)"
  grep -v Deprecation /tmp/wm-err.txt | head -5 | tee -a "$LOG"
  grep '^skip' /tmp/wm-out.txt | head -5 | sed 's/^/WM /' | tee -a "$LOG"
  echo "$M · $(date -u +%Y-%m-%d) · meme watermark is now @shadabshams on every meme" >> setup/missions/DONE.md
  git add -A dashboard/files facebook/engine/watermark.py $D setup/missions/DONE.md; git commit -qm "mission $M: @shadabshams watermark on every meme"; say "COMMITTED"
else say "NOTHING FOUND, NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
