"""Own-voice pipeline (Nov 9, 2026): turn a phone voice memo into a clean, tight reel voiceover, then map it for captions.
Use it when the owner records the script (no TTS credits, or they want their own voice). Needs ffmpeg + numpy + soundfile.
  python instagram/reels/engine/own_voice.py clean  raw.m4a  vo.wav       # denoise, EQ, de-ess, compress, -16 LUFS, tighten pauses
  python instagram/reels/engine/own_voice.py probe  vo.wav   probe.wav    # every phrase + 2 s gap, plus probe.json (where each phrase sits)
Then transcribe probe.wav with tenth-second timestamps: each line starts at a phrase in probe.json, which gives you the real
start/end of every phrase in vo.wav. Put those times in CAPS (one caption group per phrase, '@t' anchors on the punch words).
Pauses: 0.55 s after the hook line, 0.42 s after full stops, 0.32 s elsewhere, speech starts at 0.13 s."""
import json, subprocess, sys
import numpy as np, soundfile as sf
CHAIN = ('highpass=f=85,lowpass=f=13000,afftdn=nf=-25,equalizer=f=220:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.0:g=3,'
         'equalizer=f=9000:t=q:w=1.4:g=1.5,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,'
         'alimiter=limit=0.9,loudnorm=I=-16:TP=-1.5:LRA=9')
def phrases(x, sr, gap=0.25, drop=38):
    h = int(sr * 0.02); n = len(x) // h
    db = 20 * np.log10(np.array([np.sqrt((x[i*h:(i+1)*h] ** 2).mean()) for i in range(n)]) + 1e-9)
    loud = db > db.max() - drop; segs = []; i = 0
    while i < n:
        if loud[i]:
            j = i
            while j < n and (loud[j] or (j + int(gap / .02) < n and loud[j:j + int(gap / .02)].any())): j += 1
            segs.append([i * .02, j * .02]); i = j
        else: i += 1
    return [s for s in segs if s[1] - s[0] > 0.15]
def clean(src, dst):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-ac', '1', '-ar', '48000', '-af', CHAIN, dst + '.tmp.wav'], check=True)
    x, sr = sf.read(dst + '.tmp.wav'); segs = phrases(x, sr); out = [np.zeros(int(sr * 0.13))]
    rng = np.random.default_rng(1); tone = lambda s: rng.normal(0, 10 ** (-62 / 20), int(sr * s))
    for k, (a, b) in enumerate(segs):
        a = max(0, a - 0.04); b = min(len(x) / sr, b + 0.06); out.append(x[int(a * sr):int(b * sr)])
        if k < len(segs) - 1: out.append(tone(0.55 if k == 0 else 0.42 if (segs[k + 1][0] - b) > 0.6 else 0.32))
    out.append(tone(0.4)); sf.write(dst, np.concatenate(out), sr); print('clean', dst, round(sum(len(o) for o in out) / sr, 2), 's')
def probe(src, dst):
    x, sr = sf.read(src); segs = phrases(x, sr, gap=0.2); out = []; m = []; t = 0.0
    for a, b in segs:
        m.append({'probe_start': round(t, 2), 'start': round(a, 2), 'end': round(b, 2)}); out += [x[int(a * sr):int(b * sr)], np.zeros(sr * 2)]; t += b - a + 2
    sf.write(dst, np.concatenate(out), sr); json.dump(m, open(dst.rsplit('.', 1)[0] + '.json', 'w'), indent=1); print(len(m), 'phrases ->', dst)
if __name__ == '__main__':
    {'clean': clean, 'probe': probe}[sys.argv[1]](sys.argv[2], sys.argv[3])
