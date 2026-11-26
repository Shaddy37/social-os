#!/usr/bin/env python3
"""Threads meme engine v3: REAL meme templates (Drake, Distracted Boyfriend, Gru's Plan, Panik Kalm Panik, ...)
with AI/dev jokes. Shadab, Nov 26: no more one-format stick figures; every meme a known format, very relatable.

npm run threads:meme -- threads/memes/<date>-<slug>.json <out.png>
spec: {"date": "2026-11-27", "template": "drake", "texts": ["top slot", "bottom slot"], "top": "caption bar text (topbar templates)",
       "caption": "the one line posted on Threads"}
Templates + text slots: brand/assets/meme-templates/templates.json. Rules (threads/README.md): no template twice in 14 days,
no fake screenshots, no fake quotes from real people, no emojis in the image.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TDIR = os.path.join(ROOT, 'brand/assets/meme-templates')


def font(size):
    for p in ('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              'C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(d, text, f, w):
    out = []
    for para in text.split('\n'):
        cur = ''
        for word in para.split():
            t = (cur + ' ' + word).strip()
            if d.textlength(t, font=f) <= w or not cur:
                cur = t
            else:
                out.append(cur); cur = word
        out.append(cur)
    return out


def draw(img, text, cx, cy, w, size, style, rot):
    f = font(size); dark = style == 'dark'
    tmp = Image.new('RGBA', (int(w + 40), 3000), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    lines = wrap(d, text, f, w); lh = int(size * 1.15); y = 10
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.text(((w + 40 - tw) / 2, y), ln, font=f, fill='black' if dark else 'white',
               stroke_width=0 if dark else max(3, size // 11), stroke_fill='white' if dark else 'black')
        y += lh
    tmp = tmp.crop((0, 0, int(w + 40), y + 15))
    if rot:
        tmp = tmp.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(tmp, (int(cx - tmp.width / 2), int(cy - tmp.height / 2)))
    return max(d.textlength(ln, font=f) for ln in lines) <= w + 1


def topbar(img, text):
    size = max(46, img.width // 20); f = font(size); d = ImageDraw.Draw(img)
    lines = wrap(d, text, f, img.width - 80); h = len(lines) * int(size * 1.22) + 60
    out = Image.new('RGBA', (img.width, img.height + h), 'white'); d = ImageDraw.Draw(out); y = 30
    for ln in lines:
        d.text((40, y), ln, font=f, fill='black'); y += int(size * 1.22)
    out.alpha_composite(img, (0, h)); return out


def render(spec, out):
    T = json.load(open(os.path.join(TDIR, 'templates.json'), encoding='utf-8'))
    t = T.get(spec['template']) or sys.exit(f"FAIL  unknown template {spec['template']} (see templates.json)")
    img = Image.open(os.path.join(TDIR, t['file'])).convert('RGBA')
    if t.get('crop'):
        img = img.crop(tuple(t['crop']))
    s = t.get('scale', 1)
    if s != 1:
        img = img.resize((img.width * s, img.height * s), Image.LANCZOS)
    texts = spec.get('texts', [])
    if len(texts) > len(t['boxes']):
        sys.exit(f"FAIL  {spec['template']} has {len(t['boxes'])} text slots, spec gives {len(texts)}")
    for txt, (cx, cy, w, size, style, rot) in zip(texts, t['boxes']):
        if txt:
            draw(img, txt, cx, cy, w, size, style, rot)
    if t.get('topbar'):
        if not spec.get('top'):
            sys.exit(f"FAIL  {spec['template']} needs a 'top' caption")
        img = topbar(img, spec['top'])
    if img.width < 1080:
        r = 1080 / img.width; img = img.resize((1080, int(img.height * r)), Image.LANCZOS)
    img.convert('RGB').save(out, quality=92)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    print('MEME', render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2]))
