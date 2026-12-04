#!/usr/bin/env bash
# Mission rl15 (Dec 4): avatars + Puck VO for AUTH, SEARCH, SUPPORT, DATABASE (new worlds batch 4). Lite model first (flash quota used today).
set -u
M=rl15; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl15; rm -rf $D; mkdir -p $D/gh $D/vo
bad=0; for o in abhinavxd authelia baserow beekeeper-studio casdoor chartdb chatwoot dbeaver dbgate drawdb-io freescout-help-desk goauthentik keycloak logto-io manticoresoftware mathesar-foundation meilisearch nocodb opensearch-project oramasearch ory osTicket papercups-io paradedb pocket-id quickwit-oss sqlitebrowser supertokens teableio teamhanko typesense uvdesk valeriansaliou vrana zammad zitadel; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o $D/gh/$o.png < /dev/null || { bad=$((bad+1)); say "avatar FAIL $o"; }; done
say "avatars $(ls $D/gh | wc -l), failed $bad"
cp jobs/tts.json /tmp/all.json
N=$(node -p 'require("/tmp/all.json").jobs.length')
for i in $(seq 0 $((N-1))); do
  rm -rf /tmp/tts
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
  cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
done
cp /tmp/all.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl15-assets.zip rl15 && mkdir -p /tmp/up_rl15 && cp rl15-assets.zip /tmp/up_rl15/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl15-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl15 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
