#!/usr/bin/env bash
# Mission 49: install the Pantheon dashboard v2 (Greek theme, per-platform previews, captions, Oracle insights).
# Reads the one-time download link from jobs/dash-url.txt, checks sha256, unzips into dashboard/, upgrades board.json
# (keeps every tick), smoke-tests the server, screenshots every room with headless Chrome and uploads them to ClickUp.
set -u
M=49; LOG=setup/missions/$M-run.log; SHA=620064fccc64033c42b9c2e6c8fd9919a436576e985911200999b5911905e4c8
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(head -1 jobs/dash-url.txt)
curl -sSL --retry 3 -o /tmp/dash.zip "$URL" || { say "DOWNLOAD FAILED"; git add "$LOG"; git commit -qm "mission 49: log"; push; exit 0; }
GOT=$(sha256sum /tmp/dash.zip | cut -d' ' -f1)
if [ "$GOT" != "$SHA" ]; then say "SHA MISMATCH $GOT"; git add "$LOG"; git commit -qm "mission 49: log"; push; exit 0; fi
say "zip ok ($(stat -c%s /tmp/dash.zip) bytes)"
unzip -oq /tmp/dash.zip -d dashboard/
python3 dashboard/upgrade_v2.py 2>&1 | tee -a "$LOG"
node --check dashboard/assets/app.js && node --check dashboard/server.mjs && node --check dashboard/add.mjs && say "SYNTAX OK"
(node dashboard/server.mjs > /tmp/srv.log 2>&1 &); sleep 2
for u in / /api/board /api/stats /api/statues /assets/app.js /assets/thumbs/reel-45.jpg /files/2026-11-12/linkedin-route-map.gif; do say "$u $(curl -s -o /dev/null -w '%{http_code}' localhost:4321$u)"; done
mkdir -p /tmp/shots; CH=$(command -v google-chrome || command -v chromium || command -v chromium-browser)
shot() { "$CH" --headless=new --no-sandbox --hide-scrollbars --window-size=$2 --virtual-time-budget=6000 --screenshot=/tmp/shots/$1.png "http://localhost:4321/$3" >/dev/null 2>&1 && say "SHOT $1"; }
if [ -n "$CH" ]; then
 shot 1-agora 1500,2200 "#agora&day=2026-11-12"; shot 2-atelier 1500,1800 "#atelier"; shot 3-oracle 1500,4200 "#oracle"; shot 4-archive 1500,1600 "#archive"; shot 5-laws 1500,1700 "#laws"
 shot 6-li 1500,1000 "#agora&open=2026-11-12-li-certificates&pl=linkedin"; shot 7-reel-ig 1500,1000 "#atelier&open=reel-45&pl=instagram"; shot 8-carousel 1500,1000 "#atelier&open=2026-11-12-ig-carousel-certs&pl=instagram"; shot 9-x 1500,1000 "#atelier&open=2026-11-12-x-2&pl=x"; shot 10-fbgroup 1500,1000 "#atelier&open=2026-11-12-fb-locked&pl=facebook_group"
 bash setup/missions/upload_clickup.sh /tmp/shots "$LOG"
else say "no chrome on runner"; fi
echo "49 · $(date -u +%Y-%m-%d) · Pantheon dashboard v2 installed" >> setup/missions/DONE.md
git rm -q --cached jobs/dash-url.txt 2>/dev/null; rm -f jobs/dash-url.txt
git add -A dashboard setup/missions/DONE.md jobs; git commit -qm "mission 49: Pantheon dashboard v2 (Greek theme, previews, captions, Oracle)"
git add "$LOG"; git commit -qm "mission 49: run log"
push
