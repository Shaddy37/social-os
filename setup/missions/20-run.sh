#!/usr/bin/env bash
# Mission 20, run by Brain on GitHub (Nov 9, 10:29): ship the Clean Your TV reel into the library with its real assets,
# gstack + Claude Code cloud v2 (watermark + CTA), the lessons, and the OS pieces new owners need (COMPONENTS, splice_cta).
set -u
M=20; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
python3 setup/missions/20-edit.py 2>&1 | tee -a "$LOG"
D=instagram/reels/library/2026-11-10/cleantv_kinetic; A=$D/as; G=brand/assets/logos; N=0; F=0
get() { mkdir -p "$(dirname "$2")"; if curl -sfL -m 60 -o "$2" "$1" && [ -s "$2" ]; then N=$((N+1)); say "GOT $2"; else F=$((F+1)); say "FAIL $2 <- $1"; fi; }
CY=https://raw.githubusercontent.com/Gathin23/cleanyourtv/294d3d59dc2514e69fed557f46c1ecdfb87a95ec
get $CY/docs/card.jpg $A/card.jpg
get $CY/docs/focus-2-up-netflix.png $A/home.png
get $CY/themes/aurora/screenshot.jpg $A/aurora.jpg
get $CY/docs/trending-badge.png $A/trending.png
get $CY/docs/banner.png $A/banner.png
get "https://avatars.githubusercontent.com/u/94786511?v=4" $A/gathin.png
# page = the Kinetic template + this reel's own styles, plus the engine snapshot, brand, face and logos
python3 - "$D" <<'PY' 2>&1 | tee -a "$LOG"
import io, sys
d = sys.argv[1]; t = io.open('instagram/reels/kinetic/template/reel.html', encoding='utf-8').read()
x = io.open(d + '/extra.css', encoding='utf-8').read(); assert '</style>' in t
t = t.replace('</style>', x + '</style>', 1).replace('<div id="wm">aifloxium.online</div>', '<div id="wm">@shadabdoai</div>')
io.open(d + '/reel.html', 'w', encoding='utf-8', newline='\n').write(t); print('PAGE OK cleantv_kinetic')
c = io.open(d + '/caption.txt', encoding='utf-8').read()
io.open(d + '/youtube.txt', 'w', encoding='utf-8', newline='\n').write('TITLE:\nClaude Code removed the ads from a smart TV (Clean Your TV, how to do it)\n\nDESCRIPTION:\n' + c.rstrip('\n') + '\n\nAI label (Altered or synthetic content): ON (AI voiceover)\n')
print('YOUTUBE OK')
PY
cp instagram/reels/kinetic/core_a.js instagram/reels/kinetic/core_b.js instagram/reels/kinetic/template/stars.js $D/; cp brand/video-brand.js $D/brand.js
mkdir -p $A; [ -f brand/assets/face.png ] && cp brand/assets/face.png $A/face.png || say "NO FACE: owner adds brand/assets/face.png"
for f in claude claudecode github; do [ -f $G/$f.svg ] && cp $G/$f.svg $A/ || say "NO LOGO $f"; done
# the real before / after screens and the press strip, cut out of the repo's own card.jpg (screen only, no bezel)
pip install -q pillow >/dev/null 2>&1
python3 - "$A" <<'PY' 2>&1 | tee -a "$LOG"
import sys
from PIL import Image
a = sys.argv[1]; im = Image.open(f'{a}/card.jpg').convert('RGB')
im.crop((82, 834, 748, 1188)).resize((892, 476), Image.LANCZOS).save(f'{a}/before.jpg', quality=92)
im.crop((850, 840, 1526, 1186)).resize((892, 476), Image.LANCZOS).save(f'{a}/after.jpg', quality=92)
im.crop((60, 320, 1540, 660)).save(f'{a}/featured.jpg', quality=92)
print('CROPS OK before.jpg after.jpg featured.jpg')
PY
echo "20 · $(date -u +%Y-%m-%d) · Clean Your TV reel + assets ($N, $F failed), gstack/cloud v2, splice_cta.py, COMPONENTS.md, lessons (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram brand setup/missions/DONE.md
git commit -qm "mission 20: Clean Your TV reel + real assets ($N, $F failed), gstack/cloud v2, OS components + CTA re-cut tool, lessons"
say ""; say "MISSION 20 REPORT: assets $N got, $F failed"
git add "$LOG"; git commit -qm "mission 20: run log"
push
