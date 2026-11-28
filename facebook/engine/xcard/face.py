# Usage: python3 face.py OUT_DIR CARDS_DIR
# Paste Shadab's real headshot into the avatar circle of each X-style card (circle at x=64, y=56, 112px).
import sys, os, glob
from PIL import Image, ImageDraw
SRC = 'brand/assets/headshot.jpg'; X, Y, S = 64, 56, 112
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
face = Image.open(SRC).convert('RGB'); w, h = face.size; m = min(w, h)
face = face.crop(((w - m) // 2, max(0, (h - m) // 2 - m // 12), (w - m) // 2 + m, max(0, (h - m) // 2 - m // 12) + m))
k = 4; big = face.resize((S * k, S * k), Image.LANCZOS)
mask = Image.new('L', (S * k, S * k), 0); ImageDraw.Draw(mask).ellipse((0, 0, S * k - 1, S * k - 1), fill=255)
ring = Image.new('RGBA', (S * k, S * k), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, S * k - 1, S * k - 1), outline=(42, 42, 46, 255), width=3 * k)
av = Image.new('RGBA', (S * k, S * k), (0, 0, 0, 0)); av.paste(big, (0, 0), mask); av = Image.alpha_composite(av, ring).resize((S, S), Image.LANCZOS)
n = 0
for f in sorted(glob.glob((sys.argv[2] if len(sys.argv) > 2 else 'setup/missions/175/cards') + '/*.png')):
    im = Image.open(f).convert('RGB'); im.paste(av, (X, Y), av); im.save(os.path.join(OUT, os.path.basename(f)), optimize=True); n += 1; print('face added', os.path.basename(f))
print('cards done', n)
