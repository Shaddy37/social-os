#!/usr/bin/env bash
# Mission 91 (Nov 18): X Radar in the dashboard (/assets/radar.html, radar-engine.mjs, radar-cli.mjs), sidebar link, live smoke test on the real free sources.
set -u
M=91; LOG=setup/missions/$M-run.log; D=setup/missions/91
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
if curl -fsSL -o /tmp/m91.zip "$(tr -d '[:space:]' < $D/url.txt)"; then say "zip $(stat -c %s /tmp/m91.zip) bytes"; unzip -oq /tmp/m91.zip -d . && say unzipped; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/radar-engine.mjs dashboard/radar-cli.mjs dashboard/server.mjs dashboard/assets/radar.html dashboard/radar/config.json $D/patch91.cjs; do [ -s "$f" ] && say "OK $f $(stat -c %s $f)" || { say "MISSING $f"; OK=0; }; done
node --check dashboard/radar-engine.mjs && node --check dashboard/radar-cli.mjs && node --check dashboard/server.mjs && say "FINAL syntax ok" || OK=0
if [ "$OK" = 1 ]; then
  node $D/patch91.cjs 2>&1 | tee -a "$LOG"
  say "--- live scan (real sources, no keys) ---"
  timeout 150 node dashboard/radar-cli.mjs --print 2>&1 | tail -22 | tee -a "$LOG"
  (RADAR=off node dashboard/server.mjs > /tmp/srv.log 2>&1 &) ; sleep 3; head -3 /tmp/srv.log | tee -a "$LOG"
  for u in / /assets/radar.html /radar /assets/comments.html /api/radar/items; do say "GET $u $(curl -s -o /dev/null -w '%{http_code}' http://localhost:4321$u)"; done
  say "ITEMS $(curl -s http://localhost:4321/api/radar/items | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const j=JSON.parse(s);console.log(j.clusters.length+" stories, hot "+j.clusters.filter(x=>x.score>=j.hotScore).length+" | top: "+j.clusters.slice(0,3).map(x=>x.score+" "+x.title.slice(0,60)).join(" || "))})')"
  say "TOPIC $(curl -s -m 60 -X POST http://localhost:4321/api/radar/topic -H 'content-type: application/json' -d '{"q":"Jensen Huang"}' | head -c 400)"
  say "DRAFT-NOKEY $(curl -s -m 30 -X POST http://localhost:4321/api/radar/draft -H 'content-type: application/json' -d '{"id":"nope"}' | head -c 160)"
  say "SIDEBAR $(grep -c 'assets/radar.html' dashboard/index.html)"
  rm -rf dashboard/radar/data
  echo "91 · $(date -u +%Y-%m-%d) · X Radar (free sources, alerts, 280-char drafts) + sidebar" >> setup/missions/DONE.md
  git add -A dashboard .gitignore .env.example x/README.md $D setup/missions/DONE.md; git commit -qm "mission 91: X Radar in the dashboard"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 91: run log"; push
