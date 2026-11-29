#!/usr/bin/env bash
# Mission rl5 (Nov 29): avatars for VIDEO, CONNECT, CLAUDE list reels + Puck VO (3 requests).
set -u
M=rl5; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl5; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in 3b1b BloopAI BrowserMCP ChromeDevTools ComposioHQ FFmpeg GLips HandBrake KDE Maciek-roboblog ManimCommunity MarkusPfundstein OpenMontageInc RayVentura SuperClaude-Org VoltAgent WyattBlue Zulko ahujasid anthropics awslabs cloudflare dagger davila7 digitalsamba disler exa-labs eyaltoledano firecrawl github hangwin harry0703 hesreallyhim heygen-com idosal korotovsky m-bain makenotion microsoft mifi mltframework modelcontextprotocol mongodb-js motion-canvas musistudio neondatabase nizos obsproject oraios remotion-dev sirmalloc siteboon slopus smtg-ai sooperset stravu tavily-ai taylorwilsdon upstash wshobson yt-dlp zcaceres zilliztech; do
  if curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"; sleep 20
done
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl5-assets.zip rl5 && mkdir -p /tmp/up_rl5 && cp rl5-assets.zip /tmp/up_rl5/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl5-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl5 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
