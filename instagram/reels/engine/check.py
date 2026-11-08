"""The reel judge. You never grade your own reel: this does.
Run: python instagram/reels/engine/check.py <final.mp4> <caption.txt> vo|text
Prints PASS lines and FIX lines. Do exactly the FIX, render, check again (law 9)."""
import sys, os, re, json, subprocess
def probe(p):
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)
    v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in j['streams'] if s['codec_type'] == 'audio']
    return v, a, float(j['format']['duration'])
def lufs(p):
    e = subprocess.run(['ffmpeg', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); return float(m[-1]) if m else None
BANNED = ['\u2014', '\u2013', 'leverage', 'utilize', 'game-changer', 'game changer', 'delve', "let's dive in", 'what do you think?',
          'dm me', 'link in bio for price', 'pakistan', 'desi', '#fyp', '#explore', '#reels']
def run(mp4, cap, kind):
    fails = []
    v, a, dur = probe(mp4)
    if (int(v['width']), int(v['height'])) != (1080, 1920): fails.append(f"FIX size is {v['width']}x{v['height']}, must be 1080x1920")
    fps = eval(v['r_frame_rate'])
    if abs(fps - 30) > 0.1: fails.append(f'FIX fps is {fps}, must be 30')
    lo, hi = (40, 65) if kind == 'vo' else (10, 35)
    if not lo <= dur <= hi: fails.append(f'FIX length {dur:.1f}s, a {kind} reel is {lo} to {hi}s (PLAYBOOK 3)')
    if not a: fails.append('FIX no audio track: master it with master.py')
    else:
        L = lufs(mp4)
        if kind == 'vo' and (L is None or abs(L + 16) > 1.5): fails.append(f'FIX loudness {L} LUFS, target -16: run master.py ... vo')
        if kind == 'text' and (L is None or not -30 <= L <= -18): fails.append(f'FIX loudness {L} LUFS, keep text reels between -30 and -18: run master.py ... text')
    t = open(cap, encoding='utf-8').read(); low = t.lower(); l1 = t.split('\n')[0]
    if len(l1) > 125: fails.append(f'FIX caption line 1 is {len(l1)} chars, max 125 (keywords + hook)')
    tags = re.findall(r'#\w+', t)
    if not 3 <= len(tags) <= 5: fails.append(f'FIX {len(tags)} hashtags, use 3 to 5')
    for b in BANNED:
        # whole words only (Nov 8: "desi" was matching inside "design")
        if re.search(r"(?<![a-z0-9])" + re.escape(b) + r"(?![a-z0-9])", low): fails.append(f'FIX caption has banned "{b}"')
    if '\n\n' in t: fails.append('FIX empty line in caption: blank lines must carry U+2800 so Instagram keeps them')
    for f in fails: print(f)
    if not fails: print(f'PASS {os.path.basename(mp4)}: 1080x1920, 30 fps, {dur:.1f}s, loudness ok, caption ok')
    return not fails
if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        here = os.path.dirname(os.path.abspath(__file__)); import tempfile
        tmp = tempfile.mkdtemp(); bad = os.path.join(tmp, 'bad.txt')
        open(bad, 'w', encoding='utf-8').write('x' * 130 + '\n\n#a #b #c #d #e #f \u2014 leverage\n')
        v = os.path.join(tmp, 'v.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=c=white:s=1080x1350:r=25:d=3', v], check=True)
        ok = run(v, bad, 'vo'); print('SELFTEST', 'PASS (judge caught the bad reel)' if not ok else 'FAIL (judge missed it)')
    else:
        sys.exit(0 if run(sys.argv[1], sys.argv[2], sys.argv[3]) else 1)
