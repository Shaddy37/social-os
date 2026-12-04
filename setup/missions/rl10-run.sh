#!/usr/bin/env bash
# Mission rl10 (Dec 4): Puck VO for the UNLIMITED explainer reel (1 request).
set -u
M=rl10; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl10; rm -rf $D; mkdir -p $D/gh
for o in anthropics; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null || say "avatar FAIL $o"; done
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[0]))'
timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl10-assets.zip rl10 && mkdir -p /tmp/up_rl10 && cp rl10-assets.zip /tmp/up_rl10/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl10-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl10 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
