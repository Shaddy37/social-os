#!/usr/bin/env bash
# Mission sh3 (Dec 5): Puck VO + real GitHub avatars for the skills story reel "If you have a website, use these 3 Claude skills" (keyword TRAFFIC).
set -u
M=sh3; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh3; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo
for o in coreyhaines31 AgriciDaniel zubair-trabzada anthropics; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
get() { curl -fsSL --max-time 25 "$1" -o "$2" < /dev/null && say "OK $2 $(stat -c%s "$2")" || say "FAIL $1"; }
for i in claude github google perplexity googlegemini instagram; do get "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$i.svg" $D/logo/$i.svg; done
for r in coreyhaines31/marketingskills AgriciDaniel/claude-seo zubair-trabzada/geo-seo-claude; do
  curl -fsSL --max-time 20 "https://api.github.com/repos/$r" < /dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print('STARS', d['full_name'], d['stargazers_count'], d['forks_count'], (d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG" || say "stars FAIL $r"
done
say "avatars $(ls $D/gh | wc -l)"
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-sh3.json jobs/tts.json
rm -rf /tmp/tts
timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -4 | tee -a "$LOG"
cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo $D/logo $D/gh | tee -a "$LOG"
cd /tmp && zip -qr sh3-assets.zip sh3 && mkdir -p /tmp/up_sh3 && cp sh3-assets.zip /tmp/up_sh3/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh3-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh3 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
