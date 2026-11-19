#!/usr/bin/env bash
# Mission rv65 (Nov 19): reel 60 Lisa Su VO v2 + Wikimedia Commons photos, throttled (rv64 hit HTTP 429). Upload to the Music Inbox task.
set -u
M=rv65; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
cat > /tmp/commons.py <<'PY'
import json, urllib.request, urllib.parse, time
UA={'User-Agent':'social-os-bot/1.0 (https://github.com/Shaddy37; boyshaddy107@gmail.com) python-urllib'}
def fetch(u,tries=5):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e:
            print('retry',k,str(e)[:60]); time.sleep(12*(k+1))
    return None
def api(params):
    q='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({**params,'format':'json'}); b=fetch(q); return json.loads(b) if b else {}
def get(title,out):
    r=api({'action':'query','titles':title,'prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':1600})
    try: p=list(r['query']['pages'].values())[0]; ii=p['imageinfo'][0]
    except Exception: print('MISS',title); return
    md=ii.get('extmetadata',{}); g=lambda k:(md.get(k,{}).get('value','') or '').replace('\n',' ')[:120]
    time.sleep(4); data=fetch(ii.get('thumburl') or ii['url'])
    if not data: print('FAIL',title); return
    open('/tmp/tts/'+out,'wb').write(data)
    print('PHOTO',out,'|',title,'|',ii.get('width'),'x',ii.get('height'),'|',g('LicenseShortName'),'|',g('Artist'),'|',len(data)); time.sleep(5)
r=api({'action':'query','list':'categorymembers','cmtitle':'Category:Lisa Su','cmtype':'file','cmlimit':60})
files=[m['title'] for m in r.get('query',{}).get('categorymembers',[])]
print('CATEGORY',len(files)); [print(' -',f) for f in files]
for n,t in enumerate(files):
    if n<3: continue
    get(t,'su%02d.jpg'%n)
for t,o in [('File:Jensen Huang 20231109.jpg','jh1.jpg')]: get(t,o)
for q,o in [('AMD Ryzen 7 1800X','ryzen'),('PlayStation 5 console','ps5')]:
    r=api({'action':'query','list':'search','srsearch':q,'srnamespace':6,'srlimit':3}); time.sleep(3)
    for k,h in enumerate(r.get('query',{}).get('search',[])[:2]): get(h['title'],'%s%d.jpg'%(o,k))
PY
python3 /tmp/commons.py 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv65 · $(date -u +%Y-%m-%d) · reel 60 VO v2 + Commons photos" >> setup/missions/DONE.md
git add jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv65: reel 60 VO v2 + photos"
push
