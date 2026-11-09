# v3 mix (Nov 9): Gemini 3.8 Puck voice + SFX, then the free CC0 bed (Cinematic Lofi Beat, from 15 s) ducked under the voice.
import sys, subprocess
sys.path.insert(0, 'instagram/reels/engine')  # run from the repo root
from eng import *
D_ = 'instagram/reels/library/2026-11-10/mirofish_kinetic'  # vo.wav = Gemini Puck take (48 kHz mono), bed.mp3 = the music pick
D = 50.0
m = Mix(D)
m.add_file(D_ + '/vo.wav', 0.0, 1.0)
for t in [4.4, 9.5, 13.7, 17.25, 21.25, 23.75, 29.1, 31.95, 33.9, 38.95, 42.3]: m.add(t - 0.08, sfx_whoosh(0.34, seed=int(t * 10)), 0.2)
for t in [0.02, 0.8, 1.5, 2.3, 5.6, 21.6, 22.6, 25.3, 25.9, 26.4, 26.9, 34.1, 34.6, 35.7, 36.3, 38.15, 46.0]: m.add(t, sfx_pop(700, 380, 0.07), 0.18)
for t in [0.05, 0.5, 0.95, 1.4, 1.85, 2.3, 2.75]: m.add(t, sfx_tick(2000, 0.02), 0.1)
for i in range(20): m.add(11.1 + i * 0.05, sfx_tick(1500 + (i % 5) * 120, 0.015), 0.11)
for t in [14.6, 15.8, 16.4]: m.add(t + 0.35, sfx_boom(0.25), 0.16)
for t in [17.0, 32.75]: m.add(t, sfx_click(3), 0.45)
for i in range(4):
    for k in range(2): m.add(17.9 + i * 0.5 + k * 0.25, sfx_tick(1700, 0.02), 0.1)
for i in range(11): m.add(25.2 + i * 0.31, sfx_tick(1500, 0.02), 0.1)
for i in range(4): m.add(36.4 + i * 0.55, sfx_click(20 + i), 0.3)
for i in range(13): m.add(40.6 + i * 0.1, sfx_tick(1800 - i * 50, 0.02), 0.09)
m.add(43.3, sfx_whoosh(0.3, 4), 0.18); m.add(44.5, sfx_whoosh(0.25, 5), 0.22)
m.add(46.0, sfx_chime(), 0.18)
m.save(D_ + '/vosfx.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '15', '-t', str(D), '-i', D_ + '/bed.mp3', '-ac', '1', '-ar', '48000',
                '-af', f'afade=t=in:d=0.05,afade=t=out:st={D-1.6}:d=1.6,volume=0.16', D_ + '/bed.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', D_ + '/bed.wav', '-i', D_ + '/vosfx.wav', '-filter_complex',
                '[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=mono[b];[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=mono,asplit[sc][v];'
                '[b][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[bd];[bd][v]amix=inputs=2:duration=longest:normalize=0[out]',
                '-map', '[out]', '-ar', '48000', D_ + '/mix.wav'], check=True)
print('mixed')
