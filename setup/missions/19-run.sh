#!/usr/bin/env bash
# Mission 19, run by Brain on GitHub (Nov 9): wire in Kinetic-as-default, the sellable reel system, and the real assets
# of the Nov 9 reels (binary files the connector cannot push: downloaded from their public sources here).
set -u
M=19; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
python3 setup/missions/19-edit.py 2>&1 | tee -a "$LOG"
L=instagram/reels/library/2026-11-10; G=brand/assets/logos; N=0; F=0
get() { mkdir -p "$(dirname "$2")"; if curl -sfL -m 60 -o "$2" "$1" && [ -s "$2" ]; then N=$((N+1)); say "GOT $2"; else F=$((F+1)); say "FAIL $2 <- $1"; fi; }
CV=https://raw.githubusercontent.com/JuliusBrussee/caveman/3dc497a7f858c774d6e15b25e8c6120ef3a0eda8/docs/assets
get $CV/caveman-logo-banner.png $L/caveman_kinetic/as/cavbanner.png
get $CV/star-history.png $L/caveman_kinetic/as/star.png
get $CV/dancing-rock.svg $L/caveman_kinetic/as/rock.svg
get $CV/learn-report.png $L/caveman_kinetic/as/learn.png
get $CV/caveman-demo.gif $L/caveman_kinetic/as/demo.gif
get "https://avatars.githubusercontent.com/u/104168679?v=4" $L/caveman_kinetic/as/julius.png
get https://raw.githubusercontent.com/gilbarbara/logos/main/logos/cloudflare-icon.svg $L/cloudflare_audit_kinetic/as/cloudflare.svg
HZ=https://raw.githubusercontent.com/YangzeLiu/what-does-a-harness-buy/ae47f036733b86de26c036b0008cf41851211c8d/assets/fig1a_tokens.png
get $HZ $L/harness_kinetic/as/fig1a.png
get $HZ $L/assets/harness_fig1a_tokens.png
mkdir -p brand/assets
if [ ! -f brand/assets/face.png ]; then S=$(git ls-files | grep -m1 'profile-sticker.png' || true); [ -n "$S" ] && cp "$S" brand/assets/face.png && say "FACE from $S" || say "NO FACE FOUND: owner adds brand/assets/face.png"; fi
for d in caveman_kinetic cloudflare_audit_kinetic harness_kinetic; do
  mkdir -p $L/$d/as; [ -f brand/assets/face.png ] && cp brand/assets/face.png $L/$d/as/face.png
  for f in claude claudecode codex github opencode deepseek; do [ -f $G/$f.svg ] && cp $G/$f.svg $L/$d/as/; done
done
# caveman + Cloudflare pages = the gold gstack page + each reel's own styles (extra.css), @handle watermark, split engine
python3 - <<'PY' 2>&1 | tee -a "$LOG"
import io
G = io.open('instagram/reels/library/2026-11-08/gstack_kinetic/reel.html', encoding='utf-8').read()
for d in ['caveman_kinetic', 'cloudflare_audit_kinetic']:
    base = 'instagram/reels/library/2026-11-10/' + d + '/'
    x = io.open(base + 'extra.css', encoding='utf-8').read(); h = G
    for a, b in [('</style>', x + '</style>'), ('<div id="wm">aifloxium.online</div>', '<div id="wm">@shadabdoai</div>'),
                 ('<script src="reel.js"></script>', '<script src="core_a.js"></script><script src="reel.js"></script><script src="core_b.js"></script>')]:
        assert a in h, (d, a); h = h.replace(a, b, 1)
    io.open(base + 'reel.html', 'w', encoding='utf-8', newline='\n').write(h); print('PAGE OK', d)
PY
rm -f $L/caveman_kinetic/extra.css $L/cloudflare_audit_kinetic/extra.css
# engine snapshot + brand into each Kinetic reel folder (kept as copies so engine changes never break old reels)
for d in caveman_kinetic cloudflare_audit_kinetic harness_kinetic; do cp instagram/reels/kinetic/core_a.js instagram/reels/kinetic/core_b.js $L/$d/; done
cp instagram/reels/kinetic/template/reel.html instagram/reels/kinetic/template/stars.js $L/harness_kinetic/; cp brand/video-brand.js $L/harness_kinetic/brand.js
# caveman: the demo GIF frames the reel plays, and the Learn report crop for the end card
sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; pip install -q pillow >/dev/null 2>&1
A=$L/caveman_kinetic/as; mkdir -p $A/demo $A/dm
if ffmpeg -v error -y -i $A/demo.gif -vsync 0 $A/demo/f%03d.png; then
python3 - "$A" <<'PY' 2>&1 | tee -a "$LOG"
import sys
from PIL import Image
a = sys.argv[1]
for i in list(range(14, 87, 2)) + [87, 95, 102, 108, 115, 122, 130, 137, 144, 151, 158, 165, 173, 180, 185]:
    Image.open(f'{a}/demo/f{i:03d}.png').convert('RGB').save(f'{a}/dm/{i}.jpg', quality=92)
im = Image.open(f'{a}/learn.png').convert('RGB'); h = im.crop((30, 40, 600, 205)); s = im.crop((30, 520, 600, 700))
c = Image.new('RGB', (570, h.height + s.height + 10), 'white'); c.paste(h, (0, 0)); c.paste(s, (0, h.height + 10)); c.save(f'{a}/learn_cta.png')
print('FRAMES + LEARN CROP OK')
PY
rm -rf $A/demo; else say "FAIL ffmpeg frames"; fi
echo "19 · $(date -u +%Y-%m-%d) · Reels: Kinetic default, Classic on hold, START-HERE/STYLES/OWNER-SETUP wired, $N assets ($F failed) (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram brand .agent AGENTS.md setup/missions/DONE.md
git commit -qm "mission 19: Kinetic default, sellable reel system wired in, Nov 9 reel assets ($N, $F failed)"
say ""; say "MISSION 19 REPORT: assets $N got, $F failed"
git add "$LOG"; git commit -qm "mission 19: run log"
push
