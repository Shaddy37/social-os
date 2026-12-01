# Put the sticker headshot into each tweet card, overwrite the board files, fix alt text + thumbnails.
import json, os
from PIL import Image, ImageDraw
D = 'setup/missions/179/cards'
rects = json.load(open(D + '/avatar.json')); spec = json.load(open(D + '/spec.json'))
face = Image.open('brand/assets/face.png').convert('RGB'); w, h = face.size; m = min(w, h)
face = face.crop(((w - m) // 2, 0, (w - m) // 2 + m, m))
raw = open('dashboard/board.json').read(); board = json.loads(raw); by = {}
second = raw.split('\n')[1] if '\n' in raw else ''
IND = (len(second) - len(second.lstrip(' '))) or None
for p in board['pieces']:
    mf = (p.get('files') or {}).get('main', '')
    by[os.path.basename(mf).replace('.png', '')] = p
for c in spec:
    x, y, s = [round(v) for v in rects[c['slug']]]
    k = 4; big = face.resize((s * k, s * k), Image.LANCZOS)
    mask = Image.new('L', (s * k, s * k), 0); ImageDraw.Draw(mask).ellipse((0, 0, s * k - 1, s * k - 1), fill=255)
    av = Image.new('RGBA', (s * k, s * k), (0, 0, 0, 0)); av.paste(big, (0, 0), mask); av = av.resize((s, s), Image.LANCZOS)
    im = Image.open(f"{D}/{c['slug']}.png").convert('RGB'); im.paste(av, (x, y), av)
    dst = f"dashboard/files/{c['day']}/{c['slug']}.png"; im.save(dst, optimize=True)
    os.makedirs('/tmp/up', exist_ok=True); im.save(f"/tmp/up/{c['slug']}.png", optimize=True)
    p = by.get(c['slug'])
    if p:
        p['alt'] = c['alt']; p['note'] = (p.get('note') or '') + ' | Dec 1: re-made as a real X post by Shadab Shams (@shadabshams), sticker headshot, no invented persona.'
        t = p.get('thumb')
        if t:
            tp = 'dashboard/' + t.lstrip('/')
            if os.path.exists(os.path.dirname(tp)):
                th = im.copy(); th.thumbnail((480, 600)); th.save(tp, quality=86) if tp.lower().endswith(('.jpg', '.jpeg')) else th.save(tp)
        print('FIXED', p['id'], dst)
    else:
        print('NO BOARD PIECE for', c['slug'], '(file written anyway)', dst)
open('dashboard/board.json', 'w').write(json.dumps(board, ensure_ascii=False, indent=IND) + ('\n' if raw.endswith('\n') else ''))
