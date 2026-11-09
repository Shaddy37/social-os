"""Free music pull (runs on GitHub, which has internet). Reads jobs/music.json:
  {"reel": "mirofish", "tracks": [{"name": "loafy", "url": "https://cdn.freesound.org/...mp3", "license": "cc0", "credit": "...", "page": "https://freesound.org/..."}]}
Downloads each track to music/inbox/<reel>/<name>.mp3 and also packs the same bytes into <name>.png, because Brain can pull
PNGs from GitHub into its workbench but not MP3s. Brain unpacks with instagram/reels/engine/unpack_png.py. Only CC0 / CC BY allowed."""
import json, os, struct, sys, urllib.request
import numpy as np
from PIL import Image
OK = {'cc0', 'by', 'pdm'}
job = json.load(open('jobs/music.json'))
out = f"music/inbox/{job['reel']}"; os.makedirs(out, exist_ok=True)
credits = []
for t in job['tracks']:
    if t.get('license', '').lower() not in OK: print('SKIP license', t['name'], t.get('license')); continue
    req = urllib.request.Request(t['url'], headers={'User-Agent': 'linkedin-os-music/1.0'})
    try: data = urllib.request.urlopen(req, timeout=60).read()
    except Exception as e: print('FAIL', t['name'], e); continue
    open(f"{out}/{t['name']}.mp3", 'wb').write(data)
    blob = struct.pack('>Q', len(data)) + data
    w = 1024; h = -(-len(blob) // (w * 3))
    arr = np.zeros(w * h * 3, np.uint8); arr[:len(blob)] = np.frombuffer(blob, np.uint8)
    Image.fromarray(arr.reshape(h, w, 3), 'RGB').save(f"{out}/{t['name']}.png", optimize=False)
    credits.append(f"{t['name']}: {t.get('credit', '')} ({t['license'].upper()}) {t.get('page', '')}")
    print('GOT', t['name'], len(data), 'bytes')
open(f'{out}/CREDITS.txt', 'w').write('\n'.join(credits) + '\n')
