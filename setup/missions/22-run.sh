#!/usr/bin/env bash
# Mission 22, run by Brain on GitHub (Nov 9, 11:15): the motion library goes into the engine and the template,
# punch-word captions in core_b, HOOKS.md wired into the loop, the motion demo's real assets downloaded.
set -u
M=22; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
pip install -q pillow numpy >/dev/null 2>&1
python3 setup/missions/22-edit.py 2>&1 | tee -a "$LOG"
D=instagram/reels/library/2026-11-10/motion_demo; A=$D/as; N=0; F=0
get() { mkdir -p "$(dirname "$2")"; if curl -sfL -m 60 -o "$2" "$1" && [ -s "$2" ]; then N=$((N+1)); say "GOT $2"; else F=$((F+1)); say "FAIL $2 <- $1"; fi; }
MF=https://raw.githubusercontent.com/666ghj/MiroFish/7657031ac01184afe2cb220f5ee3545573b5e843/static/image
get "$MF/Screenshot/%E8%BF%90%E8%A1%8C%E6%88%AA%E5%9B%BE2.png" $A/s2.png
get "$MF/MiroFish_logo_compressed.jpeg" $A/logo.jpeg
get "https://avatars.githubusercontent.com/u/110395318?v=4" $A/ghj.png
python3 - "$A" <<'PY' 2>&1 | tee -a "$LOG"
import sys
import numpy as np
from PIL import Image
a = sys.argv[1]
Image.open(f'{a}/s2.png').convert('RGB').save(f'{a}/s2.jpg', quality=88)
im = Image.open(f'{a}/logo.jpeg').convert('RGB'); W, H = im.size
ic = np.asarray(im.crop((0, 0, int(W * 0.405), H))).astype(int)
al = np.where(ic.min(2) > 238, 0, 255).astype('uint8')
out = Image.fromarray(np.dstack([ic.astype('uint8'), al]), 'RGBA'); out = out.crop(out.getbbox()); out.thumbnail((700, 700)); out.save(f'{a}/mfish.png')
print('ICON + SCREENSHOT OK')
PY
cp instagram/reels/kinetic/core_a.js instagram/reels/kinetic/core_b.js instagram/reels/kinetic/motion.js instagram/reels/kinetic/template/stars.js $D/; cp brand/video-brand.js $D/brand.js
[ -f brand/assets/face.png ] && cp brand/assets/face.png $A/face.png; [ -f brand/assets/logos/claude.svg ] && cp brand/assets/logos/claude.svg $A/
python3 - "$D" <<'PY' 2>&1 | tee -a "$LOG"
import io, sys
d = sys.argv[1]; t = io.open('instagram/reels/kinetic/template/reel.html', encoding='utf-8').read()
x = io.open(d + '/extra.css', encoding='utf-8').read()
io.open(d + '/reel.html', 'w', encoding='utf-8', newline='\n').write(t.replace('</style>', x + '</style>', 1)); print('PAGE OK motion_demo')
PY
echo "22 · $(date -u +%Y-%m-%d) · Motion library (13 pieces) in the engine + template, punch words, HOOKS.md, motion demo ($N assets, $F failed) (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram scripts setup/missions/DONE.md
git commit -qm "mission 22: motion library in engine + template, punch words, HOOKS.md wired, motion demo assets ($N, $F failed)"
say ""; say "MISSION 22 REPORT: assets $N got, $F failed"
git add "$LOG"; git commit -qm "mission 22: run log"
push
