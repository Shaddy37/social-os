#!/usr/bin/env python3
"""Threads meme engine: a lineup of pencil stick figures with REAL AI logo heads (Shadab's meme style, like
"Current condition of Ai in 2026", 107 likes). White background, short bubble lines, the name under each figure.

npm run threads:meme -- threads/memes/<slug>.json <out.png>
spec: {"figures": [{"logo": "openai.svg", "name": "OpenAI", "lines": ["Our smartest", "model ever."], "bold": false}, ...]}
Logos come from brand/assets/logos (real files only: never draw or generate a logo). 2 to 7 figures.
"""
import io, json, os, random, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INK = (34, 34, 34)
FONTS = ['/usr/share/fonts/truetype/liberation/LiberationSans-{}.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans{}.ttf', 'C:/Windows/Fonts/arial{}.ttf']


def font(size, bold=False):
    for pat in FONTS:
        p = pat.format('Bold' if bold else 'Regular') if 'liberation' in pat else pat.format('-Bold' if bold and 'dejavu' in pat else ('bd' if bold else '')) if 'arial' in pat else pat.format('-Bold' if bold else '')
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def logo(name, size):
    p = os.path.join(ROOT, 'brand/assets/logos', name)
    if not os.path.exists(p):
        sys.exit(f'FAIL  logo not found: {p} (add the real file first: npm run logos -- <name>)')
    if p.endswith('.svg'):
        return Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_width=size, output_height=size))).convert('RGBA')
    im = Image.open(p).convert('RGBA'); im.thumbnail((size, size)); return im


def render(spec, out, seed=7):
    random.seed(seed)
    figs = spec['figures']
    if not 2 <= len(figs) <= 7:
        sys.exit('FAIL  use 2 to 7 figures')
    col = 480 if len(figs) <= 3 else 300
    W, H = max(1500, col * len(figs)), 1050
    img = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(img)

    def wob(pts, w=6):
        o = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            for i in range(15):
                t = i / 14; o.append((x1 + (x2 - x1) * t + random.uniform(-1.6, 1.6), y1 + (y2 - y1) * t + random.uniform(-1.6, 1.6)))
        d.line(o, fill=INK, width=w, joint='curve')

    r = 95 if len(figs) <= 3 else 75
    for i, f in enumerate(figs):
        x = int(W * (i + 0.5) / len(figs)); hy = 420
        d.ellipse([x - r, hy - r, x + r, hy + r], fill='white', outline=INK, width=6)
        lg = logo(f['logo'], int(r * 1.37)); img.paste(lg, (x - lg.width // 2, hy - lg.height // 2), lg)
        wob([(x, hy + r), (x, hy + r + 230)])
        wob([(x, hy + r + 50), (x - 85, hy + r + 170)]); wob([(x, hy + r + 50), (x + 95, hy + r - 10)])
        wob([(x, hy + r + 230), (x - 70, hy + r + 400)]); wob([(x, hy + r + 230), (x + 70, hy + r + 400)])
        tf = font(40 if len(figs) <= 3 else 32, f.get('bold', False)); y = 150
        for ln in f['lines']:
            tw = d.textlength(ln, font=tf); d.text((x - tw / 2, y), ln, font=tf, fill=INK); y += 52
        wob([(x + 8, y + 18), (x - 4, hy - r - 22)], 4)
        nf = font(46 if len(figs) <= 3 else 36, True); tw = d.textlength(f['name'], font=nf)
        d.text((x - tw / 2, hy + r + 430), f['name'], font=nf, fill=INK)
    img.save(out, optimize=True)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    print('MEME', render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2]))
