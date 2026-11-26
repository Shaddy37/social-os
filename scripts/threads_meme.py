#!/usr/bin/env python3
"""Threads meme engine v2: pencil stick figures with REAL AI logo heads (Shadab's meme style, like
"Current condition of Ai in 2026", 107 likes). White background, short lines over each figure, a name under each.

npm run threads:meme -- threads/memes/<slug>.json <out.png>

Spec, layout "lineup" (default): {"figures": [FIGURE, ...]}  (2 to 6 figures)
Spec, layout "panels":           {"layout": "panels", "panels": [{"title": "What I asked", "figures": [FIGURE, ...]}, {...}]}  (2 panels, 1 to 3 figures each)
FIGURE = {"logo": "openai.svg" | "me", "name": "OpenAI", "lines": ["Our smartest", "model ever."],
          "bold": false, "pose": "present|shrug|point|laptop|down|run", "face": "plain|happy|sad|shock|smug"}
"me" draws a plain human head (the dev) with the given face. Logos come from brand/assets/logos (real files only:
never draw or generate a logo).
"""
import io, json, os, random, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INK = (34, 34, 34)


def font(size, bold=False):
    for p in (f"/usr/share/fonts/truetype/liberation/LiberationSans-{'Bold' if bold else 'Regular'}.ttf",
              f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",
              f"C:/Windows/Fonts/arial{'bd' if bold else ''}.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def logo(name, size):
    p = os.path.join(ROOT, 'brand/assets/logos', name)
    if not os.path.exists(p):
        sys.exit(f'FAIL  logo not found: {p} (add the real file first)')
    if p.endswith('.svg'):
        return Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_width=size, output_height=size))).convert('RGBA')
    im = Image.open(p).convert('RGBA'); im.thumbnail((size, size)); return im


class Pencil:
    def __init__(self, img):
        self.img, self.d = img, ImageDraw.Draw(img)

    def line(self, pts, w=6):
        o = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            for i in range(15):
                t = i / 14
                o.append((x1 + (x2 - x1) * t + random.uniform(-1.6, 1.6), y1 + (y2 - y1) * t + random.uniform(-1.6, 1.6)))
        self.d.line(o, fill=INK, width=w, joint='curve')

    def text_c(self, x, y, s, f):
        self.d.text((x - self.d.textlength(s, font=f) / 2, y), s, font=f, fill=INK)


def face(p, x, y, r, kind):
    d = p.d; e = r * 0.32; ey = y - r * 0.15; er = max(4, r * 0.07)
    for sx in (-1, 1):
        if kind == 'shock':
            d.ellipse([x + sx * e - er * 1.6, ey - er * 1.6, x + sx * e + er * 1.6, ey + er * 1.6], outline=INK, width=4)
        else:
            d.ellipse([x + sx * e - er, ey - er, x + sx * e + er, ey + er], fill=INK)
    my, mw = y + r * 0.35, r * 0.38
    if kind == 'happy':
        d.arc([x - mw, my - mw * 0.8, x + mw, my + mw * 0.5], 20, 160, fill=INK, width=5)
    elif kind == 'sad':
        d.arc([x - mw, my - mw * 0.1, x + mw, my + mw * 1.0], 200, 340, fill=INK, width=5)
        d.line([(x + e, ey + er * 2), (x + e + 2, ey + r * 0.55)], fill=(90, 140, 220), width=5)
    elif kind == 'shock':
        d.ellipse([x - mw * 0.35, my - mw * 0.3, x + mw * 0.35, my + mw * 0.5], outline=INK, width=5)
    elif kind == 'smug':
        d.line([(x - mw, my + 4), (x + mw, my - 10)], fill=INK, width=5)
    else:
        d.line([(x - mw * 0.8, my), (x + mw * 0.8, my)], fill=INK, width=5)


def figure(p, f, x, hy, r, text_top, s):
    img, d = p.img, p.d
    pose = f.get('pose', 'present')
    if pose == 'laptop':
        hy += int(90 * s)
    d.ellipse([x - r, hy - r, x + r, hy + r], fill='white', outline=INK, width=6)
    if f['logo'] == 'me':
        face(p, x, hy, r, f.get('face', 'plain'))
    else:
        lg = logo(f['logo'], int(r * 1.37)); img.paste(lg, (x - lg.width // 2, hy - lg.height // 2), lg)
    nb, sh, hip = hy + r, hy + r + 50 * s, hy + r + 230 * s
    L = lambda pts, w=6: p.line([(int(a), int(b)) for a, b in pts], w)
    if pose == 'laptop':
        L([(x, nb), (x, nb + 150 * s)])
        L([(x, nb + 150 * s), (x + 110 * s, nb + 150 * s), (x + 110 * s, nb + 290 * s)])
        L([(x, sh), (x + 120 * s, sh + 70 * s)])
        d.rectangle([x + 95 * s, sh + 10 * s, x + 200 * s, sh + 85 * s], outline=INK, width=5)
        L([(x + 70 * s, sh + 95 * s), (x + 230 * s, sh + 95 * s)], 5)
        foot = nb + 290 * s
    else:
        L([(x, nb), (x, hip)])
        arms = {'present': [[(x, sh), (x - 85 * s, sh + 120 * s)], [(x, sh), (x + 95 * s, sh - 60 * s)]],
                'shrug': [[(x, sh), (x - 70 * s, sh + 40 * s), (x - 110 * s, sh - 40 * s)], [(x, sh), (x + 70 * s, sh + 40 * s), (x + 110 * s, sh - 40 * s)]],
                'point': [[(x, sh), (x - 70 * s, sh + 130 * s)], [(x, sh), (x + 140 * s, sh + 10 * s)]],
                'down': [[(x, sh), (x - 45 * s, sh + 160 * s)], [(x, sh), (x + 45 * s, sh + 160 * s)]],
                'run': [[(x, sh), (x - 100 * s, sh + 60 * s)], [(x, sh), (x + 90 * s, sh - 70 * s)]]}.get(pose)
        for a in arms:
            L(a)
        if pose == 'run':
            L([(x, hip), (x - 110 * s, hip + 120 * s)]); L([(x, hip), (x + 60 * s, hip + 90 * s), (x + 40 * s, hip + 170 * s)])
        else:
            L([(x, hip), (x - 70 * s, hip + 170 * s)]); L([(x, hip), (x + 70 * s, hip + 170 * s)])
        foot = hip + 170 * s
    tf = font(int(40 * s), f.get('bold', False)); y = text_top
    for ln in f.get('lines', []):
        p.text_c(x, y, ln, tf); y += int(52 * s)
    if f.get('lines'):
        p.line([(x + 8, y + 14), (x - 4, hy - r - 20)], 4)
    p.text_c(x, int(foot + 25 * s), f['name'], font(int(46 * s), True))


def render(spec, out, seed=7):
    random.seed(seed)
    if spec.get('layout') == 'panels':
        panels = spec['panels']
        if len(panels) != 2:
            sys.exit('FAIL  panels layout needs exactly 2 panels')
        W, H = 1600, 1100
        img = Image.new('RGB', (W, H), 'white'); p = Pencil(img)
        p.line([(W // 2, 40), (W // 2, H - 40)], 5)
        for k, pn in enumerate(panels):
            figs = pn['figures']
            if not 1 <= len(figs) <= 3:
                sys.exit('FAIL  1 to 3 figures per panel')
            x0 = k * W // 2
            p.text_c(x0 + W // 4, 50, pn['title'], font(50, True))
            for i, f in enumerate(figs):
                x = int(x0 + (W // 2) * (i + 0.5) / len(figs))
                figure(p, f, x, 470, 78 if len(figs) > 1 else 92, 170, 0.82 if len(figs) > 1 else 0.95)
        img.save(out, optimize=True); return out
    figs = spec['figures']
    if not 2 <= len(figs) <= 6:
        sys.exit('FAIL  use 2 to 6 figures')
    n = len(figs); W, H = max(1500, 300 * n), 1050
    img = Image.new('RGB', (W, H), 'white'); p = Pencil(img)
    r, s = (95, 1.0) if n <= 3 else (75, 0.8)
    for i, f in enumerate(figs):
        figure(p, f, int(W * (i + 0.5) / n), 420, r, 150, s)
    img.save(out, optimize=True); return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    print('MEME', render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2]))
