"""Sound for the gstack kinetic reel. Run from the repo root:
python instagram/reels/library/2026-11-08/gstack_kinetic/mix.py
Needs work/audio/gstack_vo.wav (Puck take) and work/audio/gstack_bed.mp3 (the bed). Writes work/audio/gstack_mix.wav."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
m = Mix(58.0)
m.add_file(os.path.join(A, 'gstack_bed.mp3'), 0.0, 0.12, fade_out=1.6)
m.add_file(os.path.join(A, 'gstack_vo.wav'), 0.0, 1.0)
for t in [4.45, 9.4, 21.8, 37.8, 46.8, 52.7, 55.1]: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.20)   # scene changes
m.add(0.12, sfx_pop(), 0.16); m.add(4.9, sfx_tick(2200), 0.4)
for i in range(14): m.add(6.1 + i * 0.1, sfx_tick(1500 + i * 40, 0.02), 0.18)                                  # star counter
m.add(7.6, sfx_chime(), 0.2)
for t in [12.47, 13.59, 14.66, 16.07, 17.11, 18.37]: m.add(t - 0.04, sfx_pop(700, 380, 0.07), 0.15)              # role cards
for i in range(6): m.add(19.9 + i * 0.12, sfx_tick(2000, 0.02), 0.3)                                             # commands flip in
for t in [23.44, 27.32, 31.38, 35.05]:
    for k in range(5): m.add(t + k * 0.07, sfx_click(int(t * 10) + k), 0.35)                                    # typing
m.add(39.9, sfx_pop(520, 260, 0.12), 0.18); m.add(43.4, sfx_chime(), 0.22)
for t in [47.18, 48.40, 49.24, 49.75]: m.add(t - 0.04, sfx_pop(760, 420, 0.07), 0.15)
m.add(50.75, sfx_tick(2200), 0.45); m.add(51.62, sfx_tick(2400), 0.45)
for k in range(8): m.add(53.0 + k * 0.06, sfx_click(k), 0.3)
m.add(55.2, sfx_chime(), 0.25)
m.save(os.path.join(A, 'gstack_mix.wav')); print('mixed')
