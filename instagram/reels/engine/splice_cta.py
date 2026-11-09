"""Swap the last line (the CTA) of a finished voiceover reel without re-recording the whole take.

Why (Nov 9): the gstack and Claude Code cloud reels still said the banned "Follow for one AI tool update a day".
Brain records ONE new Puck line (PLAYBOOK 2, same Director's Notes), this script splices it in, then you change the
last CAPS group + the watermark in reel.js / reel.html, re-render, mux and master as usual.

Step 1, find the bed level that was used in the old mix (prints the gain):
    python instagram/reels/engine/splice_cta.py gain <old_mix.wav> <old_vo.wav> <bed.mp3>
Step 2, splice:
    python instagram/reels/engine/splice_cta.py splice <old_mix.wav> <old_vo.wav> <bed.mp3> <new_cta.wav> \
        <cut_s> <cta_from_s> <cta_to_s> <bed_gain> <new_dur_s> <out_prefix>
    cut_s       = a moment of silence just before the old CTA starts (ffmpeg silencedetect on the old VO)
    cta_from_s / cta_to_s = the spoken part of the new CTA file (trim its leading and trailing silence)
    new_dur_s   = the new DUR in reel.js (CTA end + about 0.8 s for the end card)
Writes <out_prefix>_mix.wav (mux this) and <out_prefix>_vo.wav (the new full take, keep it in work/audio).
The old mix is kept up to cut_s, then a 0.1 s crossfade into bed x gain + the new line, with the usual 1.6 s fade-out.
"""
import subprocess, sys, wave
import numpy as np

SR = 48000


def read(path, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, ch).copy()


def write(path, a):
    a = np.clip(a, -1, 1)
    w = wave.open(path, 'wb'); w.setnchannels(a.shape[1]); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype('<i2').tobytes()); w.close()


def fit(a, n):
    return a[:n] if len(a) >= n else np.vstack([a, np.zeros((n - len(a), a.shape[1]), np.float32)])


def gain(mix, vo, bed):
    m, v, b = read(mix, 1)[:, 0], read(vo, 1)[:, 0], read(bed, 1)[:, 0]
    n = min(len(m), len(v), len(b)); r = m[:n] - v[:n]; b = b[:n]; best = []
    for i in range(SR, n - SR, SR // 2):
        s = slice(i, i + SR // 4); bb = np.dot(b[s], b[s])
        if bb < 1e-6: continue
        g = np.dot(r[s], b[s]) / bb; best.append((np.sqrt(((r[s] - g * b[s]) ** 2).mean()), g))
    best.sort(); g = float(np.median([g for _, g in best[:8]]))
    print(f'bed gain about {g:.3f}'); return g


def splice(mix, vo, bed, cta, cut, c0, c1, g, dur, out):
    cut, c0, c1, g, dur = map(float, (cut, c0, c1, g, dur)); N = int(dur * SR); i = int(cut * SR); X = int(0.1 * SR)
    m = fit(read(mix), N); line = read(cta)[int(c0 * SR):int(c1 * SR)]
    fo = np.ones(N, np.float32); f0 = int((dur - 1.6) * SR); fo[f0:] = np.linspace(1, 0, N - f0)
    tail = fit(read(bed), N) * g * fo[:, None]; tail[i:i + len(line)] += line[:max(0, N - i)]
    o = np.zeros((N, 2), np.float32); o[:i] = m[:i]; ramp = np.linspace(0, 1, X)[:, None]
    o[i:i + X] = m[i:i + X] * (1 - ramp) + tail[i:i + X] * ramp; o[i + X:] = tail[i + X:]
    write(out + '_mix.wav', o)
    v = fit(read(vo, 1), N); v[i:] = 0; l1 = read(cta, 1)[int(c0 * SR):int(c1 * SR)]; v[i:i + len(l1)] = l1[:max(0, N - i)]
    write(out + '_vo.wav', v)
    print(f'new CTA spoken {cut:.2f} to {cut + len(line) / SR:.2f} s, DUR {dur}: set the last CAPS group to these times')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['gain'] and len(a) == 4: gain(*a[1:])
    elif a[:1] == ['splice'] and len(a) == 11: splice(*a[1:])
    else: print(__doc__); sys.exit(1)
