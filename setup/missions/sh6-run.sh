#!/usr/bin/env bash
# Mission sh6 (Dec 6): Puck VO x5 + real GitHub avatars, logos and live stars for reels 177-181 (PLAN, MERGE, SKILLS, AUDIT, SHORTS).
set -u
M=sh6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/sh6; rm -rf $D; mkdir -p $D/gh $D/vo $D/logo
for o in snarktank automazeio eyaltoledano bmad-code-org Fission-AI github trailofbits remotion-dev huggingface vercel-labs nextlevelbuilder anthropics gyoridavid mutonby elebumm Huanshere harry0703 microsoft biomejs semgrep gitleaks google unclecode GoogleChrome pa11y lycheeverse AgriciDaniel typst; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=460" -o $D/gh/$o.png < /dev/null || say "avatar FAIL $o"; done
for i in claude github git reddit youtube tiktok instagram react vercel huggingface googlechrome lighthouse markdown html5 typst biome semgrep playwright pexels; do
  ok=0
  for v in latest 13.21.0 11.15.0 9.21.0; do
    if curl -fsSL --max-time 25 "https://cdn.jsdelivr.net/npm/simple-icons@$v/icons/$i.svg" -o $D/logo/$i.svg < /dev/null; then say "OK logo $i ($v) $(stat -c%s $D/logo/$i.svg)"; ok=1; break; fi
  done
  [ $ok = 1 ] || { rm -f $D/logo/$i.svg; say "FAIL logo $i"; }
done
for r in snarktank/ai-dev-tasks automazeio/ccpm eyaltoledano/claude-task-master bmad-code-org/BMAD-METHOD Fission-AI/OpenSpec github/spec-kit trailofbits/skills remotion-dev/skills huggingface/skills vercel-labs/agent-skills nextlevelbuilder/ui-ux-pro-max-skill anthropics/skills gyoridavid/short-video-maker mutonby/openshorts elebumm/RedditVideoMakerBot Huanshere/VideoLingo harry0703/MoneyPrinterTurbo microsoft/playwright biomejs/biome semgrep/semgrep gitleaks/gitleaks google/osv-scanner anthropics/claude-code-action unclecode/crawl4ai GoogleChrome/lighthouse pa11y/pa11y lycheeverse/lychee AgriciDaniel/claude-seo typst/typst; do
  curl -fsSL --max-time 20 "https://api.github.com/repos/$r" < /dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print('STARS', d['full_name'], d['stargazers_count'], d['forks_count'], (d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG" || say "stars FAIL $r"
done
say "avatars $(ls $D/gh | wc -l) logos $(ls $D/logo | wc -l)"
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
for R in plan merge skills audit shorts; do
  cp jobs/tts-sh6-$R.json jobs/tts.json
  rm -rf /tmp/tts
  timeout 300 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
  cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
  sleep 20
done
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr sh6-assets.zip sh6 && mkdir -p /tmp/up_sh6 && cp sh6-assets.zip /tmp/up_sh6/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/sh6-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_sh6 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
