#!/usr/bin/env bash
# Mission 189 (Fri Dec 4): "Most people" = warning, links in the body allowed (full list), from Shadab's own analytics.
set -u
M=189; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/b189 && cp scripts/li-gate.mjs scripts/li-caption-check.mjs linkedin/FRAMEWORKS.md /tmp/b189/
B=$(node scripts/li-gate-selftest.mjs 2>&1 | tail -1); say "selftest before: $B"
OK=1; node $D/patch189.cjs 2>&1 | tee -a "$LOG" >/dev/null; [ "${PIPESTATUS[0]}" = 0 ] || OK=0
node --check scripts/li-gate.mjs 2>&1 | tee -a "$LOG" >/dev/null || OK=0
node --check scripts/li-caption-check.mjs 2>&1 | tee -a "$LOG" >/dev/null || OK=0
A=$(node scripts/li-gate-selftest.mjs 2>&1 | tail -1); say "selftest after:  $A"
[ "$A" = "$B" ] || { say "selftest changed: restoring the old gate"; OK=0; }
if [ "$OK" = 1 ]; then
  printf 'Most people use Claude like a search bar.\n\nHere are the 3 fixes (links inline):\n1. a https://github.com/a/b\n2. b https://github.com/c/d\n' > /tmp/t189.txt
  node scripts/li-caption-check.mjs /tmp/t189.txt 2>&1 | tee -a "$LOG" >/dev/null
  echo "- $M (Dec 4): Most people = warning; full link list allowed in the body from Dec 5 (one link = warning)" >> setup/missions/DONE.md
  git add scripts/li-gate.mjs scripts/li-caption-check.mjs linkedin/FRAMEWORKS.md $D setup/missions/DONE.md; git commit -qm "mission $M: Most people = warning, body links allowed (Shadab's own analytics)" && say "COMMITTED"
else
  cp /tmp/b189/li-gate.mjs scripts/; cp /tmp/b189/li-caption-check.mjs scripts/; cp /tmp/b189/FRAMEWORKS.md linkedin/; say "NOT COMMITTED (restored)"
fi
git add "$LOG"; git commit -qm "mission $M: run log"; push
