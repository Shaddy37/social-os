#!/usr/bin/env python3
"""Frame a real GitHub screenshot the way Shadab's best Threads post looked (Obscura, 857 likes):
the README sits in a rounded window with a soft shadow on a dark slate backdrop with a white glow.

npm run threads:frame -- <in.png> <out.png> [--crop x,y,w,h] [--size 1440x1080]
Never edit the screenshot content itself: crop and frame only (the picture must stay the real page).
"""
import sys
from PIL import Image, ImageDraw, ImageFilter


def backdrop(w, h):
    bg = Image.new('RGB', (w, h), (38, 42, 48))
    glow = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(glow)
    r = int(max(w, h) * 0.55)
    cx, cy = int(w * 0.82), int(h * 0.08)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.45))
    white = Image.new('RGB', (w, h), (236, 238, 241))
    return Image.composite(white, bg, glow)


def frame(src, dst, crop=None, size=(1440, 1080), radius=22):
    shot = Image.open(src).convert('RGB')
    if crop:
        x, y, cw, ch = crop
        shot = shot.crop((x, y, x + cw, y + ch))
    W, H = size
    maxw, maxh = int(W * 0.78), int(H * 0.80)
    s = min(maxw / shot.width, maxh / shot.height)
    shot = shot.resize((int(shot.width * s), int(shot.height * s)), Image.LANCZOS)
    out = backdrop(W, H)
    x0, y0 = (W - shot.width) // 2, (H - shot.height) // 2
    shadow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle([x0, y0 + 14, x0 + shot.width, y0 + shot.height + 14], radius, fill=150)
    shadow = shadow.filter(ImageFilter.GaussianBlur(28))
    out = Image.composite(Image.new('RGB', (W, H), (10, 12, 16)), out, shadow)
    mask = Image.new('L', shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, shot.width - 1, shot.height - 1], radius, fill=255)
    out.paste(shot, (x0, y0), mask)
    ImageDraw.Draw(out).rounded_rectangle([x0, y0, x0 + shot.width - 1, y0 + shot.height - 1], radius, outline=(120, 126, 136), width=2)
    out.save(dst, optimize=True)
    return dst


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    crop = size = None
    if '--crop' in a:
        crop = tuple(int(v) for v in a[a.index('--crop') + 1].split(','))
    if '--size' in a:
        size = tuple(int(v) for v in a[a.index('--size') + 1].split('x'))
    print('FRAMED', frame(a[0], a[1], crop, size or (1440, 1080)))
