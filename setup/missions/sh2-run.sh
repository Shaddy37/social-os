#!/usr/bin/env bash
# Mission sh2 (Dec 5): Puck VO + fonts + real logos for the docu story reel "The side project that became Claude Code" (keyword START).
set -u
M=sh2; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh2; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo $D/fonts
for o in bcherny anthropics github; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
get() { curl -fsSL --max-time 25 "$1" -o "$2" < /dev/null && say "OK $2 $(stat -c%s "$2")" || say "FAIL $1"; }
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/claude.svg" $D/logo/claude.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/anthropic.svg" $D/logo/anthropic.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/github.svg" $D/logo/github.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/applemusic.svg" $D/logo/applemusic.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/instagram.svg" $D/logo/instagram.svg
F=https://raw.githubusercontent.com/google/fonts/main/ofl
get "$F/anton/Anton-Regular.ttf" $D/fonts/Anton-Regular.ttf
get "$F/bebasneue/BebasNeue-Regular.ttf" $D/fonts/BebasNeue-Regular.ttf
get "$F/instrumentserif/InstrumentSerif-Italic.ttf" $D/fonts/InstrumentSerif-Italic.ttf
get "$F/instrumentserif/InstrumentSerif-Regular.ttf" $D/fonts/InstrumentSerif-Regular.ttf
get "$F/leaguegothic/LeagueGothic-Regular.ttf" $D/fonts/LeagueGothic-Regular.ttf
get "$F/leaguegothic/LeagueGothic%5Bwdth%5D.ttf" $D/fonts/LeagueGothic-wdth.ttf
get "$F/oswald/Oswald%5Bwght%5D.ttf" $D/fonts/Oswald-wght.ttf
get "$F/bigshoulders/BigShoulders%5Bopsz,wght%5D.ttf" $D/fonts/BigShoulders.ttf
get "$F/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf" $D/fonts/JetBrainsMono-wght.ttf
say "avatars $(ls $D/gh | wc -l) fonts $(ls $D/fonts | wc -l)"
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh2.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -4 | tee -a "$LOG"
cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo $D/logo $D/fonts | tee -a "$LOG"
cd /tmp && zip -qr sh2-assets.zip sh2 && mkdir -p /tmp/up_sh2 && cp sh2-assets.zip /tmp/up_sh2/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh2-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh2 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
