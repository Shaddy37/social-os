#!/usr/bin/env bash
# Mission 75 (Nov 15, 10:30 PM): owner sees the planner (files pulled) but /scroll is 404, because his running server
# process predates the /scroll route. Move the page under dashboard/assets (served by every server version) and point
# the sidebar link, the /scroll route and the agent rules at it. Works after a page refresh, no restart needed.
set -u
M=75; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
[ -f dashboard/scroll.html ] && git mv dashboard/scroll.html dashboard/assets/scroll.html && say "moved scroll.html to dashboard/assets/"
sed -i "s#path.join(dir, 'scroll.html')#path.join(dir, 'assets', 'scroll.html')#" dashboard/server.mjs
sed -i 's#href="/scroll"#href="/assets/scroll.html"#' dashboard/index.html
sed -i 's#dashboard/scroll.html#dashboard/assets/scroll.html#g; s#localhost:4321/scroll#localhost:4321/assets/scroll.html#g' .agent/rules/02-linkedin-2026.md .agent/rules/03-writing-2026.md .agent/workflows/caption.md
node --check dashboard/server.mjs && say "SERVER SYNTAX OK"
say "server route -> $(grep -c \"'assets', 'scroll.html'\" dashboard/server.mjs) | sidebar link -> $(grep -c 'href=\"/assets/scroll.html\"' dashboard/index.html) | rules pointing at new path: $(grep -l 'dashboard/assets/scroll.html' .agent/rules/*.md .agent/workflows/caption.md | wc -l)"
PORT=4399 node dashboard/server.mjs > /tmp/srv.log 2>&1 & SP=$!
sleep 2
say "GET /assets/scroll.html: $(curl -s -o /tmp/s.html -w '%{http_code}' localhost:4399/assets/scroll.html) marker $(grep -c 'THE SCROLL' /tmp/s.html) | GET /scroll: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/scroll) | /assets/slopscan.js: $(curl -s -o /dev/null -w '%{http_code}' localhost:4399/assets/slopscan.js)"
kill $SP 2>/dev/null
echo "75 · $(date -u +%Y-%m-%d) · The Scroll moved to /assets/scroll.html" >> setup/missions/DONE.md
git add -A dashboard .agent setup/missions/DONE.md; git commit -qm "mission 75: The Scroll served from /assets"
git add "$LOG"; git commit -qm "mission 75: run log"
push
