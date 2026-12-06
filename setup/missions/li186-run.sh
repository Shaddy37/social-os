#!/usr/bin/env bash
# Fetch real example diagrams (diagram-design, MIT), screenshot them, zip, upload to the ClickUp board task. Board untouched.
set -u
M=li186; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
RAW=https://raw.githubusercontent.com/cathrynlavery/diagram-design/main
mkdir -p /tmp/src
for n in $(node -p 'require("./setup/missions/li186/list.json").join(" ")'); do curl -fsSL "$RAW/skills/diagram-design/assets/$n.html" -o /tmp/src/$n.html || say "FETCH FAIL $n"; done
curl -fsSL "$RAW/assets/logo.png" -o /tmp/src/logo.png || say "LOGO FAIL"
curl -fsSL "$RAW/assets/logo.svg" -o /tmp/src/logo.svg || true
curl -fsSL "$RAW/LICENSE" -o /tmp/src/LICENSE.txt || true
curl -fsSL "https://api.github.com/repos/cathrynlavery/diagram-design" -o /tmp/src/repo.json && node -e 'const r=require("/tmp/src/repo.json");console.log("REPO stars",r.stargazers_count,"forks",r.forks_count,"license",r.license&&r.license.spdx_id,"desc",r.description)' | tee -a "$LOG"
head -3 /tmp/src/LICENSE.txt | tee -a "$LOG"
mkdir -p /tmp/pw && cd /tmp/pw && npm init -y >/dev/null 2>&1 && npm i -s playwright@1.49.1 >/dev/null 2>&1 && npx -y playwright@1.49.1 install --with-deps chromium >/dev/null 2>&1; cd - >/dev/null
NODE_PATH=/tmp/pw/node_modules node setup/missions/li186/shots.cjs 2>&1 | tee -a "$LOG"
cp /tmp/src/logo.* /tmp/src/repo.json /tmp/src/LICENSE.txt /tmp/dd/ 2>/dev/null
cd /tmp/dd && zip -q -r /tmp/dd-stills.zip . ; cd - >/dev/null
say "ZIP $(du -h /tmp/dd-stills.zip | cut -f1) files $(ls /tmp/dd | wc -l)"
R=$(curl -sS -X POST "https://api.clickup.com/api/v2/task/$T/attachment" -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/dd-stills.zip;filename=li186-dd-stills.zip")
say "UPLOAD $(echo "$R" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const j=JSON.parse(s);console.log("id="+j.id+" title="+j.title)}catch(e){console.log("raw="+s.slice(0,200))}})')"
echo "$M · $(date -u +%Y-%m-%d) · diagram-design example stills fetched for OSS card" >> setup/missions/DONE.md
git add "$LOG" setup/missions/DONE.md setup/missions/li186; git commit -qm "mission $M: run log"; push
