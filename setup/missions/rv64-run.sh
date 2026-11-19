#!/usr/bin/env bash
# Mission rv64 (Nov 19): reel 60 (Lisa Su, Editorial Poster): Puck VO, Wikimedia Commons photos (with licence log), logos. Upload to the Music Inbox task.
set -u
M=rv64; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
cat > /tmp/commons.py <<'PY'
import json, urllib.request, urllib.parse, sys
UA={'User-Agent':'social-os-bot/1.0 (github.com/Shaddy37)'}
def api(params):
    q='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({**params,'format':'json'})
    return json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA),timeout=40))
def info(title):
    r=api({'action':'query','titles':title,'prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':1800})
    p=list(r['query']['pages'].values())[0]
    if 'imageinfo' not in p: return None
    ii=p['imageinfo'][0]; md=ii.get('extmetadata',{})
    g=lambda k:(md.get(k,{}).get('value','') or '').replace('\n',' ')[:160]
    return {'title':title,'url':ii.get('thumburl') or ii['url'],'w':ii.get('width'),'h':ii.get('height'),'license':g('LicenseShortName'),'artist':g('Artist'),'credit':g('Credit')}
def get(title,out):
    i=info(title)
    if not i: print('MISS',title); return
    data=urllib.request.urlopen(urllib.request.Request(i['url'],headers=UA),timeout=60).read()
    open('/tmp/tts/'+out,'wb').write(data)
    print('PHOTO',out,'|',i['title'],'|',i['w'],'x',i['h'],'|',i['license'],'|',i['artist'],'|',len(data))
r=api({'action':'query','list':'categorymembers','cmtitle':'Category:Lisa Su','cmtype':'file','cmlimit':60})
files=[m['title'] for m in r['query']['categorymembers']]
print('CATEGORY Lisa Su:',len(files))
for n,t in enumerate(files): get(t,'su%02d.jpg'%n)
for t,o in [('File:Jensen Huang 20231109.jpg','jh1.jpg'),('File:Jensen Huang at Computex Taipei 20160531c.jpg','jh2.jpg')]: get(t,o)
for q,o in [('AMD Ryzen 7 1800X','ryzen'),('PlayStation 5 console','ps5'),('Xbox Series X console','xbox'),('AMD headquarters Santa Clara','amdhq')]:
    r=api({'action':'query','list':'search','srsearch':q,'srnamespace':6,'srlimit':3})
    for k,h in enumerate(r['query']['search'][:2]): get(h['title'],'%s%d.jpg'%(o,k))
PY
python3 /tmp/commons.py 2>&1 | tee -a "$LOG"
for s in amd intel nvidia playstation xbox; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/$s.svg" -o "/tmp/tts/logo4_$s.svg" && say "GOT logo $s" || say "NO logo $s"; done
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv64 · $(date -u +%Y-%m-%d) · reel 60 Lisa Su VO + Commons photos" >> setup/missions/DONE.md
git add jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv64: reel 60 VO + photos"
push
