#!/usr/bin/env bash
# Mission 100a (Fri Nov 20): GitHub has internet, the Brain sandbox does not. Fetch the real GitHub avatars/logos
# for the 30 repo owners in the "30 things to install in Claude Code" carousel, zip them, upload the zip to the
# ClickUp Music Inbox task (z8ygbxweyb) so Brain can load it. Nothing else changes.
set -u
M=100a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/av; N=0
for o in mattpocock obra DietrichGebert garrytan addyosmani msitarzewski nextlevelbuilder Leonxlnx pbakaus nexu-io tt-a1i Nutlope morluto firecrawl Graphify-Labs Panniantong Egonex-AI browser-use anthropics heygen-com OpenMontageInc hugohe3 coreyhaines31 obsidianmd affaan-m multica-ai JuliusBrussee thedotmack rtk-ai colbymchenry; do
  if curl -fsSL -o "/tmp/av/$o.png" "https://github.com/$o.png?size=240"; then N=$((N+1)); say "GOT $o $(stat -c %s /tmp/av/$o.png) bytes $(file -b --mime-type /tmp/av/$o.png)"; else say "FAIL $o"; fi
done
say "AVATARS $N / 30"
(cd /tmp/av && zip -q /tmp/avatars-100a.zip *.png) && say "zip $(stat -c %s /tmp/avatars-100a.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/avatars-100a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED avatars-100a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 100a: run log"; push
