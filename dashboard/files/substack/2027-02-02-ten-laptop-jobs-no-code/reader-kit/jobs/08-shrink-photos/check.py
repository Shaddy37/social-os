import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 08: small, private copies of big phone photos, ready to email or upload.
# Usage: python3 check.py BIG_PHOTOS_FOLDER SMALL_FOLDER [--max-edge 1600] [--max-kb 500] [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--') and not re.match(r'^\d+$', a)]; practice = '--practice' in sys.argv
def opt(n, d):
    return int(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
EDGE, KB = opt('--max-edge', 1600), opt('--max-kb', 500)
if len(args) < 2: die('give me the folder of big photos, then the folder of small copies.')
src, out = need_dir(args[0], 'big photos'), need_dir(args[1], 'small photos')
r = Report(f'Job 08, photos shrunk to {EDGE} px and under {KB} KB')
IMG = ('.jpg', '.jpeg', '.png', '.heic', '.heif', '.webp')
big = [p for p in files_in(src) if p.lower().endswith(IMG)]; before = {p: sha(p) for p in big}
small = [p for p in files_in(out) if not p.endswith('.md')]
stem = lambda p: os.path.splitext(os.path.basename(p))[0]
r.ok(sorted(map(stem, big)) == sorted(map(stem, small)), f'one small copy for each of the {len(big)} photos, same names', f'{len(big)} photos but {len(small)} small copies (missing: {sorted(set(map(stem, big)) - set(map(stem, small)))[:3]})', 'Make exactly one .jpg per photo, keeping the original name.')
infos = {p: jpeg_info(p) for p in small}
notj = [os.path.basename(p) for p, i in infos.items() if not i or not p.lower().endswith(('.jpg', '.jpeg'))]
r.ok(not notj, 'every copy is a real JPEG (opens anywhere, including Windows and old phones)', f'not JPEG: {notj[:3]}', 'Convert HEIC and PNG to .jpg.')
big_e = [f'{os.path.basename(p)} {i["width"]}x{i["height"]}' for p, i in infos.items() if i and max(i.get('width', 0), i.get('height', 0)) > EDGE]
r.ok(not big_e, f'no copy is wider or taller than {EDGE} px', f'{len(big_e)} copies are too big: {big_e[:2]}', f'Resize so the longest side is {EDGE} px, keeping the shape.')
heavy = [f'{os.path.basename(p)} {os.path.getsize(p)//1024} KB' for p in small if os.path.getsize(p) > KB * 1024]
r.ok(not heavy, f'every copy is under {KB} KB', f'{len(heavy)} copies are over {KB} KB: {heavy[:2]}', 'Lower the JPEG quality a little (80 is usually fine).')
gps = [os.path.basename(p) for p, i in infos.items() if i and i['exif'].get('GPS')]
r.ok(not gps, 'no copy contains GPS location data', f'{len(gps)} copies still contain your location: {gps[:3]}', 'Remove the GPS part of the photo data (keep the date if you like).')
rot = [os.path.basename(p) for p, i in infos.items() if i and i['exif'].get(0x0112, 1) not in (1, None)]
r.ok(not rot, 'no copy relies on a rotation flag (they will not appear sideways)', f'{len(rot)} copies may show sideways: {rot[:3]}', 'Rotate the pixels for real and set orientation to normal.')
r.ok(all(sha(p) == h for p, h in before.items()), 'the original photos are untouched', 'an original photo was changed', 'Restore it from your backup. The job must only write new copies.')
r.done()
