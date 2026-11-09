#!/usr/bin/env bash
# Mission 23, run by Brain on GitHub (Nov 9, 12:40): MiroFish Kinetic reel assets + page, own-voice docs wired, USED/LEARNED rows.
set -u
M=23; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
pip install -q pillow numpy >/dev/null 2>&1
D=instagram/reels/library/2026-11-10/mirofish_kinetic; A=$D/as; N=0; F=0
get() { mkdir -p "$(dirname "$2")"; if curl -sfL -m 60 -o "$2" "$1" && [ -s "$2" ]; then N=$((N+1)); say "GOT $2"; else F=$((F+1)); say "FAIL $2 <- $1"; fi; }
MF=https://raw.githubusercontent.com/666ghj/MiroFish/7657031ac01184afe2cb220f5ee3545573b5e843/static/image
for i in 1 2 3 4 5 6; do get "$MF/Screenshot/%E8%BF%90%E8%A1%8C%E6%88%AA%E5%9B%BE$i.png" $A/s$i.png; done
get "$MF/MiroFish_logo_compressed.jpeg" $A/logo.jpeg
get "https://avatars.githubusercontent.com/u/110395318?v=4" $A/ghj.png
python3 - "$A" <<'PY' 2>&1 | tee -a "$LOG"
import sys, os
import numpy as np
from PIL import Image
a = sys.argv[1]
for i in range(1, 7):
    p = f'{a}/s{i}.png'
    if os.path.exists(p): Image.open(p).convert('RGB').save(f'{a}/s{i}.jpg', quality=88)
im = Image.open(f'{a}/logo.jpeg').convert('RGB'); lg = im.copy(); lg.thumbnail((1800, 1800)); lg.save(f'{a}/logo.jpg', quality=90)
W, H = im.size
ic = np.asarray(im.crop((0, 0, int(W * 0.405), H))).astype(int)
al = np.where(ic.min(2) > 238, 0, 255).astype('uint8')
out = Image.fromarray(np.dstack([ic.astype('uint8'), al]), 'RGBA'); out = out.crop(out.getbbox()); out.thumbnail((700, 700)); out.save(f'{a}/mfish.png')
print('JPGS + LOGO + ICON OK')
PY
cp instagram/reels/kinetic/core_a.js instagram/reels/kinetic/core_b.js instagram/reels/kinetic/motion.js instagram/reels/kinetic/template/stars.js $D/; cp brand/video-brand.js $D/brand.js
[ -f brand/assets/face.png ] && cp brand/assets/face.png $A/face.png
python3 - "$D" <<'PY' 2>&1 | tee -a "$LOG"
import io, sys, os
d = sys.argv[1]; t = io.open('instagram/reels/kinetic/template/reel.html', encoding='utf-8').read()
x = io.open(d + '/extra.css', encoding='utf-8').read()
io.open(d + '/reel.html', 'w', encoding='utf-8', newline='\n').write(t.replace('</style>', x + '</style>', 1)); print('PAGE OK mirofish_kinetic')
ok = miss = 0
def app(path, text, mark):
    global ok, miss
    if not os.path.exists(path): print('MISS', path); miss += 1; return
    s = io.open(path, encoding='utf-8').read()
    if mark in s: print('SKIP', path); return
    io.open(path, 'a', encoding='utf-8', newline='\n').write(('' if s.endswith('\n') else '\n') + text + '\n'); print('EDIT', path); ok += 1
app('instagram/USED.md', '\n### Nov 9 · MiroFish Kinetic (own voice)\n- Motifs used: real graph hook with launch post + SIMULATED REPLIES pops, seed files dropping into the real upload screen, Twitter-like / Reddit-like SIM cards filling with agents, post/reply/like/repost pills + counting round chip, rehearsal (masks) vs crystal ball (strike).\n- CTA used: "Send this to the friend who launches without testing."', 'MiroFish Kinetic (own voice)')
app('brand/LEARNED.md', '\n- Nov 9 · Own voice works: a phone memo cleaned with engine/own_voice.py passed QA (voice clear over bed at 0.085). Map phrases with the probe trick before writing captions; phone takes split phrases in odd places. See instagram/reels/OWN-VOICE.md.\n- Nov 9 · One cursor, one cursorTo per frame: two calls in the same frame and the later one hides the first. Gate by time.', 'Own voice works')
app('instagram/reels/START-HERE.md', '\n## Owner records the voice?\nFollow OWN-VOICE.md (clean, probe, caption per phrase). Example: library/2026-11-10/mirofish_kinetic.', 'OWN-VOICE.md (clean, probe')
print(f'EDITS ok={ok} miss={miss}')
PY
echo "23 · $(date -u +%Y-%m-%d) · MiroFish Kinetic on the owner's voice: $N assets ($F failed), page, own-voice docs wired (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram brand setup/missions/DONE.md
git commit -qm "mission 23: MiroFish reel assets ($N, $F failed) + page, own-voice docs, USED/LEARNED rows"
say ""; say "MISSION 23 REPORT: assets $N got, $F failed"
git add "$LOG"; git commit -qm "mission 23: run log"
push
