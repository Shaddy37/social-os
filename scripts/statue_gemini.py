"""Greek marble statue versions of Shadab's own photos (stickers/photos), for the dashboard (Nov 12, 2026).
Needs the GEMINI_API_KEY secret. Lists the image-capable Gemini models on the key, then tries them in order until one returns an image.
Writes dashboard/assets/statue-<name>.png. Real face only: the model edits his real photo, never invents a person (law 11)."""
import base64, json, os, sys, urllib.request, urllib.error
key = os.environ.get('GEMINI_API_KEY', '')
if not key: print('NO GEMINI_API_KEY secret'); sys.exit(0)
BASE = 'https://generativelanguage.googleapis.com/v1beta'
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'x-goog-api-key': key}), timeout=60))
try:
    models = [m for m in get(BASE + '/models?pageSize=200').get('models', []) if 'generateContent' in m.get('supportedGenerationMethods', [])]
except Exception as e:
    print('MODEL LIST FAIL', e); models = []
names = [m['name'].split('/')[-1] for m in models]
print('MODELS', ', '.join(names))
pref = [n for n in names if 'image' in n and 'imagen' not in n]
pref.sort(key=lambda n: (('pro' not in n), ('preview' in n), n), reverse=False)
for fallback in ['gemini-3-pro-image-preview', 'gemini-2.5-flash-image', 'gemini-2.5-flash-image-preview']:
    if fallback not in pref: pref.append(fallback)
print('TRY', pref)
STYLE = ('Turn the man in this photo into a classical Greek statue carved from white Carrara marble. Keep his exact face, beard, hairstyle, '
         'head angle and the exact pose and hand gesture (if he is pointing, keep the arm and finger pointing the same way). Add a thin laurel wreath '
         'and a draped marble toga over one shoulder. Polished marble with soft veins, museum lighting from the upper left, gentle shadows. '
         'Plain flat warm ivory background (#F4EFE6) with nothing else in the frame. No text, no logos, no frame, no pedestal label.')
JOBS = [('r1', 'stickers/photos/r1.jpg'), ('c1', 'stickers/photos/c1.jpg'), ('f1', 'stickers/photos/f1.jpg'), ('r3', 'stickers/photos/r3.jpg')]
os.makedirs('dashboard/assets', exist_ok=True); ok = 0
for name, path in JOBS:
    img = base64.b64encode(open(path, 'rb').read()).decode()
    done = False
    for model in pref:
        body = {'contents': [{'role': 'user', 'parts': [{'text': STYLE}, {'inline_data': {'mime_type': 'image/jpeg', 'data': img}}]}],
                'generationConfig': {'responseModalities': ['IMAGE', 'TEXT']}}
        req = urllib.request.Request(f'{BASE}/models/{model}:generateContent', data=json.dumps(body).encode(),
                                     headers={'x-goog-api-key': key, 'Content-Type': 'application/json'})
        try: r = json.load(urllib.request.urlopen(req, timeout=240))
        except urllib.error.HTTPError as e: print('FAIL', name, model, e.code, e.read()[:200].decode('utf-8', 'ignore')); continue
        except Exception as e: print('FAIL', name, model, e); continue
        parts = [p for c in r.get('candidates', []) for p in c.get('content', {}).get('parts', [])]
        data = [p.get('inline_data') or p.get('inlineData') for p in parts if (p.get('inline_data') or p.get('inlineData'))]
        if not data: print('NO IMAGE', name, model, json.dumps(r)[:200]); continue
        out = f'dashboard/assets/statue-{name}.png'; open(out, 'wb').write(base64.b64decode(data[-1]['data']))
        print('STATUE OK', name, model, os.path.getsize(out), 'bytes'); ok += 1; done = True; break
    if not done: print('STATUE MISSING', name)
print('STATUES', ok, 'of', len(JOBS))
