"""Line timings for a voiceover take. Run: python instagram/reels/engine/timing.py <vo.wav> [script.txt]
script.txt = the transcript, one spoken line per line (the same lines you separated with [medium pause]).
Prints (start, end, "line") rows ready to paste into the reel's L = [...] list.
If the speech regions do not match the line count it prints the raw regions: map them by ear
(or with Brain's transcription at tenth-second precision) and split long regions at the short gaps."""
import sys, re, subprocess
def regions(path, noise='-36dB', d=0.2):
    err = subprocess.run(['ffmpeg', '-i', path, '-af', f'silencedetect=noise={noise}:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    dur = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', err).groups()[2]) + 60 * float(re.search(r'Duration: (\d+):(\d+)', err).groups()[1])
    ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    sil = list(zip(ss, se + [dur] * (len(ss) - len(se))))
    out, cur = [], 0.0
    for a, b in sil:
        if a - cur > 0.12: out.append((round(cur, 2), round(a, 2)))
        cur = b
    if dur - cur > 0.12: out.append((round(cur, 2), round(dur, 2)))
    return out, dur
if __name__ == '__main__':
    regs, dur = regions(sys.argv[1])
    print(f'# duration {dur:.2f}s  ->  DUR = {dur + 0.9:.1f}')
    lines = [l.strip() for l in open(sys.argv[2], encoding='utf-8')] if len(sys.argv) > 2 else []
    lines = [re.sub(r'\[[^\]]+\]', '', l).strip() for l in lines if l.strip()]
    if lines:
        for d in (0.2, 0.3, 0.4, 0.5):
            regs, _ = regions(sys.argv[1], d=d)
            if len(regs) == len(lines): break
    if lines and len(regs) == len(lines):
        for (a, b), l in zip(regs, lines): print(f' ({a:.2f}, {b:.2f}, "{l}"),')
    else:
        if lines: print(f'# {len(regs)} speech regions vs {len(lines)} lines: map by hand')
        for a, b in regs: print(f' ({a:.2f}, {b:.2f}, ""),')
