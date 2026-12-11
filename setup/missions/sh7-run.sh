#!/usr/bin/env bash
# Mission sh7 (Dec 11): Puck VO + real logos and UI icons for reel 182 SPEC (script-method style reel).
set -u
M=sh7; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh7; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo $D/icon
for o in openai google-gemini anthropics; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
for i in claude anthropic googlegemini openai github; do
  ok=0
  for v in latest 13.21.0 11.15.0 9.21.0; do
    if curl -fsSL --max-time 25 "https://cdn.jsdelivr.net/npm/simple-icons@$v/icons/$i.svg" -o $D/logo/$i.svg < /dev/null; then say "OK logo $i ($v) $(stat -c%s $D/logo/$i.svg)"; ok=1; break; fi
  done
  [ $ok = 1 ] || { rm -f $D/logo/$i.svg; say "FAIL logo $i"; }
done
for i in message-square-text palette mouse-pointer-click bug shield-check rocket file-text flask-conical search folder circle-help check x triangle-alert user arrow-up sparkle mic plus list-checks circle-x; do
  curl -fsSL --max-time 20 "https://cdn.jsdelivr.net/npm/lucide-static@latest/icons/$i.svg" -o $D/icon/$i.svg < /dev/null && say "OK icon $i" || { rm -f $D/icon/$i.svg; say "FAIL icon $i"; }
done
for s in solid regular; do curl -fsSL --max-time 20 "https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.5.2/svgs/$s/hand-pointer.svg" -o $D/icon/hand-$s.svg < /dev/null && say "OK hand $s" || say "FAIL hand $s"; done
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh7.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr sh7-assets.zip sh7 && mkdir -p /tmp/up_sh7 && cp sh7-assets.zip /tmp/up_sh7/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh7-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh7 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
