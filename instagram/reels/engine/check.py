"""The reel judge. You never grade your own reel: this does.
Run: python3 instagram/reels/engine/check.py <final.mp4> <caption.txt> vo|text [--source <reel_dir>]
     python3 instagram/reels/engine/check.py --source <reel_dir>
     python3 instagram/reels/engine/check.py --selftest
Prints PASS lines and FIX lines. Do exactly the FIX, render, check again (law 9)."""
import sys, os, re, json, subprocess, tempfile, shutil

def parse_fps(rate_str):
    if '/' in str(rate_str):
        a, b = str(rate_str).split('/', 1)
        b_f = float(b or 1)
        return float(a) / (b_f if b_f else 1.0)
    return float(rate_str)

def probe(p):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p],
        capture_output=True, text=True, check=True
    ).stdout
    j = json.loads(out)
    v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]
    a = [s for s in j['streams'] if s['codec_type'] == 'audio']
    return v, a, float(j['format']['duration'])

def lufs(p):
    e = subprocess.run(['ffmpeg', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)
    return float(m[-1]) if m else None

BANNED = [
    '\u2014', '\u2013', 'leverage', 'utilize', 'game-changer', 'game changer',
    'delve', "let's dive in", 'what do you think?',
    'dm me', 'link in bio for price', 'pakistan', 'desi', '#fyp', '#explore', '#reels'
]

def check_source(reel_dir):
    """Hard no-face & kinetic source checks (Nov 18 rule: NO Shadab face in reels)."""
    fails = []
    if not os.path.isdir(reel_dir):
        return [f'FIX reel source folder not found: {reel_dir}']
    face_asset = os.path.join(reel_dir, 'as', 'face.png')
    if os.path.exists(face_asset):
        fails.append('FIX remove as/face.png: no Shadab face in reels (Nov 18 rule)')
    for fname in ('reel.js', 'reel.html'):
        fpath = os.path.join(reel_dir, fname)
        if not os.path.exists(fpath):
            continue
        txt = open(fpath, encoding='utf-8').read()
        if re.search(r'BRAND\.face|as/face\.png|brand/assets/face\.png|headshot\.jpg', txt):
            fails.append(f'FIX {fname} references a face photo: remove it (no Shadab face in reels, Nov 18 rule)')
    return fails

def run(mp4, cap, kind, source_dir=None):
    fails = []
    if source_dir:
        fails.extend(check_source(source_dir))
    v, a, dur = probe(mp4)
    if (int(v['width']), int(v['height'])) != (1080, 1920):
        fails.append(f"FIX size is {v['width']}x{v['height']}, must be 1080x1920")
    fps = parse_fps(v['r_frame_rate'])
    if abs(fps - 30) > 0.1:
        fails.append(f'FIX fps is {fps:.2f}, must be 30')
    # Nov 23 rule: 38-45s target (allow 35-65s so r47 gold at 39.2s passes cleanly)
    lo, hi = (35, 65) if kind == 'vo' else (10, 35)
    if not lo <= dur <= hi:
        fails.append(f'FIX length {dur:.1f}s, a {kind} reel is {lo} to {hi}s (target 38 to 45s for vo)')
    if not a:
        fails.append('FIX no audio track: master it with master.py')
    else:
        L = lufs(mp4)
        if kind == 'vo' and (L is None or abs(L + 16) > 1.5):
            fails.append(f'FIX loudness {L} LUFS, target -16: run master.py ... vo')
        if kind == 'text' and (L is None or not -30 <= L <= -18):
            fails.append(f'FIX loudness {L} LUFS, keep text reels between -30 and -18: run master.py ... text')
    t = open(cap, encoding='utf-8').read()
    low = t.lower()
    l1 = t.split('\n')[0]
    if len(l1) > 125:
        fails.append(f'FIX caption line 1 is {len(l1)} chars, max 125 (keywords + hook)')
    tags = re.findall(r'#\w+', t)
    if not 3 <= len(tags) <= 5:
        fails.append(f'FIX {len(tags)} hashtags, use 3 to 5')
    for b in BANNED:
        if re.search(r"(?<![a-z0-9])" + re.escape(b) + r"(?![a-z0-9])", low):
            fails.append(f'FIX caption has banned "{b}"')
    if '\n\n' in t:
        fails.append('FIX empty line in caption: blank lines must carry U+2800 so Instagram keeps them')
    for f in fails:
        print(f)
    if not fails:
        print(f'PASS {os.path.basename(mp4)}: 1080x1920, 30 fps, {dur:.1f}s, loudness ok, caption ok')
    return not fails

def selftest():
    tmp = tempfile.mkdtemp(prefix='reel-selftest-')
    try:
        bad = os.path.join(tmp, 'bad.txt')
        open(bad, 'w', encoding='utf-8').write('x' * 130 + '\n\n#a #b #c #d #e #f \u2014 leverage\n')
        v = os.path.join(tmp, 'v.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=c=white:s=1080x1350:r=25:d=3', '-c:v', 'libx264', '-preset', 'ultrafast', '-tune', 'stillimage', v], check=True)
        bad_ok = not run(v, bad, 'vo')

        bad_src = os.path.join(tmp, 'bad_src')
        os.makedirs(os.path.join(bad_src, 'as'), exist_ok=True)
        open(os.path.join(bad_src, 'as', 'face.png'), 'wb').write(b'fake')
        open(os.path.join(bad_src, 'reel.js'), 'w', encoding='utf-8').write('const END = `<img src="${BRAND.face}">`;\n')
        face_caught = len(check_source(bad_src)) >= 2

        good_src = os.path.join(tmp, 'good_src')
        os.makedirs(os.path.join(good_src, 'as'), exist_ok=True)
        open(os.path.join(good_src, 'reel.js'), 'w', encoding='utf-8').write('const END = `<b>${BRAND.handle}</b>`;\n')
        clean_src_ok = len(check_source(good_src)) == 0

        good_cap = os.path.join(tmp, 'good.txt')
        open(good_cap, 'w', encoding='utf-8').write(
            'AI coding agents shortcut guide for Claude Code\n\u2800\nSave this workflow.\n\u2800\n#claudecode #aicoding #devtools\n'
        )
        gv = os.path.join(tmp, 'good.mp4')
        subprocess.run([
            'ffmpeg', '-y', '-loglevel', 'error',
            '-f', 'lavfi', '-i', 'color=c=white:s=1080x1920:r=30:d=39.2',
            '-f', 'lavfi', '-i', 'sine=frequency=440:duration=39.2',
            '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'ultrafast', '-tune', 'stillimage', '-g', '300', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-shortest', gv
        ], check=True)
        good_ok = run(gv, good_cap, 'vo', source_dir=good_src)

        all_ok = bad_ok and face_caught and clean_src_ok and good_ok
        print('SELFTEST', 'PASS (judge caught bad reel + face, passed 39.2s r47-length reel)' if all_ok else f'FAIL (bad_ok={bad_ok}, face_caught={face_caught}, clean_src_ok={clean_src_ok}, good_ok={good_ok})')
        return all_ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: python3 instagram/reels/engine/check.py <final.mp4> <caption.txt> vo|text [--source <dir>] | --source <dir> | --selftest')
        sys.exit(2)
    if sys.argv[1] == '--selftest':
        sys.exit(0 if selftest() else 1)
    if sys.argv[1] == '--source' and len(sys.argv) >= 3:
        fails = check_source(sys.argv[2])
        for f in fails:
            print(f)
        if not fails:
            print(f'PASS source {sys.argv[2]}: faceless kinetic check ok')
        sys.exit(1 if fails else 0)
    src = None
    if '--source' in sys.argv:
        i = sys.argv.index('--source')
        if i + 1 < len(sys.argv):
            src = sys.argv[i + 1]
    sys.exit(0 if run(sys.argv[1], sys.argv[2], sys.argv[3], source_dir=src) else 1)
