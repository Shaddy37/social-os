"""One-time setup for the reel engine. Run: python instagram/reels/engine/setup.py
Installs nothing by itself: it checks Python packages and ffmpeg, downloads the 3 brand fonts
(Inter Tight, Inter, JetBrains Mono, all OFL from github.com/google/fonts) and converts the
real logos in brand/assets/logos to PNG."""
import os, sys, shutil, urllib.request, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
missing = []
for mod in ('PIL', 'numpy', 'cairosvg'):
    try: __import__(mod)
    except ImportError: missing.append(mod)
if missing:
    print('MISSING python packages:', missing)
    print('FIX: pip install -r instagram/reels/engine/requirements.txt'); sys.exit(1)
if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
    print('MISSING ffmpeg. FIX (Windows): winget install Gyan.FFmpeg   then open a new terminal'); sys.exit(1)
from eng import WORK, LOGO_SVG, logo
FONTS = {
    'InterTight[wght].ttf': 'https://github.com/google/fonts/raw/main/ofl/intertight/InterTight%5Bwght%5D.ttf',
    'Inter[opsz,wght].ttf': 'https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf',
    'JetBrainsMono[wght].ttf': 'https://github.com/google/fonts/raw/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf',
}
fd = os.path.join(WORK, 'fonts'); os.makedirs(fd, exist_ok=True)
for fn, url in FONTS.items():
    p = os.path.join(fd, fn)
    if not os.path.exists(p):
        print('downloading', fn); urllib.request.urlretrieve(url, p)
n = 0
for f in os.listdir(LOGO_SVG):
    name, ext = os.path.splitext(f)
    if ext in ('.svg', '.png'):
        try: logo(name, 64); n += 1
        except Exception as ex: print('logo skipped', f, ex)
print(f'READY. fonts in {fd}, {n} logos cached. Next: python instagram/reels/engine/check.py --selftest')
