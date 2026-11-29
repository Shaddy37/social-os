# Usage: python3 face.py OUT_DIR CARDS_DIR
# Puts Shadab's sticker headshot (brand/assets/face.png, the cutout) into the avatar circle of each X-style card.
# Circle: x=64, y=56, 112px. Cutout sits on his violet-magenta-orange gradient with a white sticker ring.
import sys, os, glob
from PIL import Image, ImageDraw
SRC = 'brand/assets/face.png'; X, Y, S = 64, 56, 112
OUT = sys.argv[1]; CARDS = sys.argv[2] if len(sys.argv) > 2 else 'setup/missions/175/cards'
os.makedirs(OUT, exist_ok=True)
k = 4; B = S * k
def gradient(n):
    g = Image.new('RGB', (n, n)); px = g.load()
    stops = [(0.0, (109, 40, 217)), (0.55, (192, 38, 211)), (1.0, (234, 88, 12))]
    for yy in range(n):
        for xx in range(n):
            t = (xx + yy) / (2 * (n - 1))
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= t <= b:
                    u = (t - a) / (b - a); px[xx, yy] = tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3)); break
    return g
def avatar():
    im = Image.open(SRC)
    cut = im.mode in ('RGBA', 'LA', 'P')
    im = im.convert('RGBA')
    alpha = im.getchannel('A')
    if cut and alpha.getextrema()[0] < 250:
        bb = alpha.point(lambda a: 255 if a > 20 else 0).getbbox(); im = im.crop(bb)
        w, h = im.size; side = min(w, h); x0 = (w - side) // 2
        head = im.crop((x0, 0, x0 + side, side)).resize((int(B * 0.92), int(B * 0.92)), Image.LANCZOS)
        base = gradient(B).convert('RGBA'); base.alpha_composite(head, ((B - head.width) // 2, B - head.height + int(B * 0.04)))
        print('cutout mode', bb)
    else:
        w, h = im.size; m = min(w, h); base = im.crop(((w - m) // 2, 0, (w - m) // 2 + m, m)).resize((B, B), Image.LANCZOS)
        print('photo mode', im.size)
    mask = Image.new('L', (B, B), 0); ImageDraw.Draw(mask).ellipse((0, 0, B - 1, B - 1), fill=255)
    av = Image.new('RGBA', (B, B), (0, 0, 0, 0)); av.paste(base, (0, 0), mask)
    ImageDraw.Draw(av).ellipse((2, 2, B - 3, B - 3), outline=(255, 255, 255, 255), width=4 * k)
    return av.resize((S, S), Image.LANCZOS)
av = avatar(); av.resize((600, 600), Image.LANCZOS).save('/tmp/avatar-preview.png')
n = 0
for f in sorted(glob.glob(CARDS + '/*.png')):
    im = Image.open(f).convert('RGB'); im.paste(av, (X, Y), av); im.save(os.path.join(OUT, os.path.basename(f)), optimize=True); n += 1; print('face added', os.path.basename(f))
print('cards done', n)
