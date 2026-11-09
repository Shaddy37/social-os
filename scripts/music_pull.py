"""Free music pull (runs on GitHub, which has internet). Reads jobs/music.json:
  {"reel": "mirofish", "clickup_task": "<task id>", "tracks": [{"name": "loafy", "url": "https://cdn.freesound.org/...mp3",
    "license": "cc0", "credit": "...", "page": "https://freesound.org/..."}]}
Downloads each track to /tmp/music/<reel>/<name>.mp3 (audio never goes into git) and writes music/picks/<reel>.txt
(credits + licence). setup/missions/upload_music.sh then uploads the MP3s to the ClickUp Music Inbox task, where Brain
loads them. Only CC0 / CC BY / public domain allowed."""
import json, os, urllib.request
OK = {'cc0', 'by', 'pdm'}
job = json.load(open('jobs/music.json'))
tmp = f"/tmp/music/{job['reel']}"; os.makedirs(tmp, exist_ok=True); os.makedirs('music/picks', exist_ok=True)
lines = [f"Reel: {job['reel']}  (CC0 = no credit needed, CC BY = put the credit at the end of the caption)"]
for t in job['tracks']:
    lic = t.get('license', '').lower()
    if lic not in OK: print('SKIP license', t['name'], lic); continue
    req = urllib.request.Request(t['url'], headers={'User-Agent': 'linkedin-os-music/1.0'})
    try: data = urllib.request.urlopen(req, timeout=60).read()
    except Exception as e: print('FAIL', t['name'], e); continue
    fn = f"{job['reel']}_{t['name']}.mp3"; open(f'{tmp}/{fn}', 'wb').write(data)
    lines.append(f"{fn}: {t.get('credit', '')} | {lic.upper()} | {t.get('page', '')}")
    print('GOT', fn, len(data), 'bytes')
open(f"music/picks/{job['reel']}.txt", 'w').write('\n'.join(lines) + '\n')
print('TMP', tmp)
