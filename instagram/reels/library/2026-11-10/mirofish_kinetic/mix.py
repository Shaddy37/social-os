import sys
sys.path.insert(0, 'instagram/reels/engine')  # run from the repo root
from eng import *
D_ = 'instagram/reels/library/2026-11-10/mirofish_kinetic'  # vo.wav = owner's cleaned take (own_voice.py), bed.wav = any light bed
D = 53.2
m = Mix(D)
m.add_file(D_ + '/vo.wav', 0.0, 1.0)
m.add_file(D_ + '/bed.wav', 0.0, 0.085, fade_out=1.6)
for t in [3.3, 8.0, 12.1, 17.6, 22.6, 25.4, 31.2, 34.7, 36.6, 42.5, 46.0]: m.add(t - 0.08, sfx_whoosh(0.34, seed=int(t * 10)), 0.22)
for t in [0.02, 0.8, 1.3, 1.8, 4.45, 23.0, 24.75, 26.85, 27.45, 28.05, 28.95, 36.8, 37.6, 38.6, 39.25, 41.4, 48.7]: m.add(t, sfx_pop(700, 380, 0.07), 0.2)
for t in [0.05, 0.45, 0.85, 1.25, 1.65, 2.05, 2.45]: m.add(t, sfx_tick(2000, 0.02), 0.12)
for i in range(22): m.add(10.2 + i * 0.05, sfx_tick(1500 + (i % 5) * 120, 0.015), 0.12)
for t in [12.9, 15.75, 16.45]: m.add(t + 0.35, sfx_boom(0.25), 0.18)
for t in [17.3, 35.75]: m.add(t, sfx_click(3), 0.5)
for i in range(4):
    for k in range(2): m.add(18.3 + i * 0.6 + k * 0.3, sfx_tick(1700, 0.02), 0.12)
for i in range(11): m.add(26.2 + i * 0.42, sfx_tick(1500, 0.02), 0.12)
for i in range(4): m.add(38.9 + i * 0.55, sfx_click(20 + i), 0.32)
for i in range(13): m.add(44.5 + i * 0.1, sfx_tick(1800 - i * 50, 0.02), 0.1)
m.add(46.6, sfx_whoosh(0.3, 4), 0.2); m.add(47.75, sfx_whoosh(0.25, 5), 0.25)
m.add(48.7, sfx_chime(), 0.2)
m.save(D_ + '/mix.wav'); print('mixed')
