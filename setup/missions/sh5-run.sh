#!/usr/bin/env bash
# Mission sh5 (Dec 6): Puck VO + real GitHub avatars and logos for the showcase reel "7 free repos that give Claude Code the powers it's missing" (keyword UPGRADE).
set -u
M=sh5; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh5; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo
for o in microsoft upstash musistudio slopus ccusage oraios BloopAI anthropics; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
for i in claude github googlechrome openrouter deepseek googlegemini mistralai apple android upstash; do
  ok=0
  for v in latest 13.21.0 11.15.0 9.21.0; do
    if curl -fsSL --max-time 25 "https://cdn.jsdelivr.net/npm/simple-icons@$v/icons/$i.svg" -o $D/logo/$i.svg < /dev/null; then say "OK logo $i ($v) $(stat -c%s $D/logo/$i.svg)"; ok=1; break; fi
  done
  [ $ok = 1 ] || { rm -f $D/logo/$i.svg; say "FAIL logo $i"; }
done
for r in microsoft/playwright-mcp upstash/context7 musistudio/claude-code-router slopus/happy ccusage/ccusage oraios/serena BloopAI/vibe-kanban; do
  curl -fsSL --max-time 20 "https://api.github.com/repos/$r" < /dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print('STARS', d['full_name'], d['stargazers_count'], d['forks_count'], (d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG" || say "stars FAIL $r"
done
say "avatars $(ls $D/gh | wc -l) logos $(ls $D/logo | wc -l)"
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh5.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -4 | tee -a "$LOG"
cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr sh5-assets.zip sh5 && mkdir -p /tmp/up_sh5 && cp sh5-assets.zip /tmp/up_sh5/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh5-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh5 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
