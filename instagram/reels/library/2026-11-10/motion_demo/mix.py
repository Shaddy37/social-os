"""Sound for the motion demo (effects only, no voice, no bed). Run from the repo root."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
m = Mix(31.5)
for t in [3.4, 7, 10.4, 13.4, 16.4, 19.4, 22.6, 25.4, 28.2]: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.3)
for t in [0.9, 1.35, 1.8, 2.25, 7.6, 8.6, 9.5, 11.6, 18.0, 30.2]: m.add(t, sfx_pop(700, 380, 0.07), 0.25)
for t in [1.1, 1.5, 1.9, 2.3, 2.6, 2.9]: m.add(t, sfx_tick(2000, 0.02), 0.18)
m.add(5.25, sfx_click(3), 0.6)
for i in range(26): m.add(10.7 + i * 0.05, sfx_tick(1500 + (i % 5) * 120, 0.015), 0.16)
for i in range(5): m.add(13.9 + i * 0.3, sfx_click(20 + i), 0.4)
for i in range(20): m.add(16.6 + i * 0.1, sfx_tick(1800 - i * 50, 0.02), 0.14)
for t in [19.8, 20.3, 20.8, 21.3, 21.8]: m.add(t, sfx_tick(1600, 0.03), 0.35)
m.add(24.1, sfx_whoosh(0.5, 9, 0.01, 0.08), 0.35); m.add(24.7, sfx_boom(0.5), 0.3)
m.add(27.1, sfx_chime(), 0.25); m.add(29.0, sfx_whoosh(0.3, 4), 0.25); m.add(29.9, sfx_whoosh(0.25, 5), 0.3)
m.save(os.path.join(A, 'motion_demo_mix.wav')); print('mixed')
