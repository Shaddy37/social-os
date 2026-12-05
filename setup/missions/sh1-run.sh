#!/usr/bin/env bash
# Mission sh1 (Dec 5): Puck VO + real logos for the showcase reel "7 free plugins that fix Claude Code's worst habits" (keyword FIX).
set -u
M=sh1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh1; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo
for o in obra anthropics DietrichGebert; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
get() { curl -fsSL --max-time 25 "$1" -o "$2" < /dev/null && say "OK $2 $(stat -c%s "$2")" || say "FAIL $1"; }
get "https://raw.githubusercontent.com/DietrichGebert/ponytail/main/assets/logo.png" $D/logo/ponytail.png
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/claude.svg" $D/logo/claude.svg
get "https://cdn.simpleicons.org/claude/D97757" $D/logo/claude_c.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/anthropic.svg" $D/logo/anthropic.svg
get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/instagram.svg" $D/logo/instagram.svg
say "avatars $(ls $D/gh | wc -l)"
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh1.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -4 | tee -a "$LOG"
cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo $D/logo | tee -a "$LOG"
cd /tmp && zip -qr sh1-assets.zip sh1 && mkdir -p /tmp/up_sh1 && cp sh1-assets.zip /tmp/up_sh1/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh1-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh1 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
