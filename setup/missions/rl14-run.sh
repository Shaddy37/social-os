#!/usr/bin/env bash
# Mission rl14 (Dec 4): avatars + Puck VO for ANALYTICS, EMAIL, UPTIME, PAYMENTS, UIKIT (new worlds batch 3). Lite model first (flash quota used today).
set -u
M=rl14; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl14; rm -rf $D; mkdir -p $D/gh $D/vo
bad=0; for o in InvoicePlane PostHog SigNoz Swetrix TwiN akaunting arp242 axllent bluewave-labs chakra-ui electerious emilkowalski flexprice getlago getsentry grafana henrygd heroui-inc juspay killbill knadh louislam lucide-icons magicuidesign mantinedev matomo-org mautic medusajs mjmlio motiondivision netdata novuhq openmeterio openreplay openstatusHQ plausible polarsource postalserver radix-ui resend rybbit-io saadeghi saleor shadcn-ui tabler tailwindlabs tremorlabs umami-software useplunk usesend; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o $D/gh/$o.png < /dev/null || { bad=$((bad+1)); say "avatar FAIL $o"; }; done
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
cd /tmp && zip -qr rl14-assets.zip rl14 && mkdir -p /tmp/up_rl14 && cp rl14-assets.zip /tmp/up_rl14/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl14-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl14 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
