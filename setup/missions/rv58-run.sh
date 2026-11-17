#!/usr/bin/env bash
# Mission rv58 (Nov 17): Puck VO for reels 56 (OpenAI agents escaped + California lawsuit) and 57 (Anthropic IPO) + source docshots + logos + Rob Bonta photo.
set -u
M=rv58; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
for s in openai huggingface anthropic claude jfrog nasdaq; do
  for br in develop master; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/$br/icons/$s.svg" -o "/tmp/tts/logo_$s.svg" && { say "GOT logo $s"; break; }; done
  [ -s "/tmp/tts/logo_$s.svg" ] || { rm -f "/tmp/tts/logo_$s.svg"; say "MISS logo $s"; }
done
for o in openai huggingface anthropics; do curl -fsSL "https://github.com/$o.png?size=256" -o "/tmp/tts/av_$o.png" && say "GOT avatar $o"; done
python3 - <<'PY' 2>&1 | tee -a "$LOG"
import json,urllib.request
for t,n in [('Rob_Bonta','bonta')]:
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/api/rest_v1/page/summary/'+t,headers={'User-Agent':'social-os/1.0'})))
        u=(r.get('originalimage') or r.get('thumbnail') or {}).get('source')
        print('IMG',n,u)
        if u:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'social-os/1.0'})).read()
            open('/tmp/tts/photo_'+n+'.'+u.split('.')[-1].split('?')[0].lower(),'wb').write(d);print('GOT photo',n,len(d))
    except Exception as e: print('MISS photo',n,e)
PY
ls -la /tmp/tts 2>/dev/null | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/docshots.mjs jobs/docshots.json /tmp/tts 2>&1 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv58 · $(date -u +%Y-%m-%d) · VO reels 56-57 + sources" >> setup/missions/DONE.md
git add jobs/docshots.json jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv58: VO reels 56-57 + sources"
push
