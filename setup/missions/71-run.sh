#!/usr/bin/env bash
# Mission 71 (Nov 15, 10 PM): The Scroll. Wires dashboard/scroll.html into Pantheon (/scroll + sidebar link),
# smoke-tests the page, the scanner and the board, then scans the two latest LinkedIn captions.
set -u
M=71; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/71-apply.cjs 2>&1 | tee -a "$LOG"
node --check dashboard/server.mjs && say "SERVER SYNTAX OK" || say "SERVER SYNTAX FAIL"
node -e 'const m={exports:{}};new Function("module",require("fs").readFileSync("dashboard/assets/slopscan.js","utf8"))(m);const r=m.exports("I shipped 3 agents with Claude Code today.");console.log("SCANNER OK",typeof m.exports,"score",r.score)' 2>&1 | tee -a "$LOG"
PORT=4399 node dashboard/server.mjs > /tmp/srv.log 2>&1 & SP=$!
sleep 2
say "GET /scroll: $(curl -s -o /tmp/sc.html -w '%{http_code}' localhost:4399/scroll) | marker: $(grep -c 'THE SCROLL' /tmp/sc.html) | bytes: $(wc -c < /tmp/sc.html)"
say "GET /assets/slopscan.js: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/assets/slopscan.js)"
say "sidebar link on /: $(curl -s localhost:4399/ | grep -c 'href=\"/scroll\"')"
say "GET /api/board: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/api/board)"
kill $SP 2>/dev/null
say "--- slop scan on the latest LinkedIn captions ---"
for f in linkedin/posts/2026-11-14-one-shot-reel/caption.txt linkedin/posts/2026-11-15-20-animations/caption.txt; do
  if [ -f "$f" ]; then node scripts/slop-scan.mjs "$f" 2>&1 | tee -a "$LOG"; say "--- raw $f ---"; cat "$f" >> "$LOG"; echo >> "$LOG"; fi
done
echo "71 · $(date -u +%Y-%m-%d) · The Scroll page + slop scan wired into Pantheon" >> setup/missions/DONE.md
git add -A dashboard setup/missions/DONE.md; git commit -qm "mission 71: The Scroll wired into Pantheon"
git add "$LOG"; git commit -qm "mission 71: run log"
push
