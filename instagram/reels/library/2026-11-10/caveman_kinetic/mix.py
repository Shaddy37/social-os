"""Sound for the caveman kinetic reel. Run from the repo root: python instagram/reels/library/2026-11-10/caveman_kinetic/mix.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
m = Mix(55.4)
m.add_file(os.path.join(A, 'caveman_bed.mp3'), 0.0, 0.12, fade_out=1.6)
m.add_file(os.path.join(A, 'caveman_vo.wav'), 0.0, 1.0)
for t in [5.35, 8.05, 14.15, 25.05, 35.15, 42.4, 47.8, 51.05]: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.20)
m.add(0.12, sfx_pop(), 0.16); m.add(8.5, sfx_tick(2200), 0.4)
for i in range(16): m.add(8.4 + i * 0.1, sfx_tick(1500 + i * 40, 0.02), 0.18)
m.add(10.2, sfx_chime(), 0.2); m.add(11.5, sfx_pop(520, 260, 0.12), 0.18)
m.add(15.6, sfx_pop(700, 380, 0.07), 0.15); m.add(19.45, sfx_pop(700, 380, 0.07), 0.15); m.add(21.6, sfx_chime(), 0.2); m.add(23.9, sfx_pop(760, 420, 0.07), 0.18)
for t in [27.98, 28.62, 29.3]: m.add(t, sfx_tick(1800, 0.03), 0.35)
m.add(31.4, sfx_chime(), 0.22); m.add(35.6, sfx_pop(700, 380, 0.07), 0.15); m.add(38.74, sfx_chime(), 0.22); m.add(37.7, sfx_tick(2000), 0.3)
m.add(42.75, sfx_pop(700, 380, 0.07), 0.15); m.add(44.3, sfx_pop(700, 380, 0.07), 0.15)
for a in [48.25, 49.95]:
    for k in range(6): m.add(a + k * 0.07, sfx_click(int(a * 10) + k), 0.35)
m.add(25.3, sfx_pop(700, 380, 0.07), 0.15)
for k in range(12): m.add(25.5 + k * 0.09, sfx_click(300 + k), 0.3)
m.add(26.65, sfx_chime(), 0.22); m.add(26.7, sfx_pop(760, 420, 0.07), 0.16)
m.add(51.15, sfx_chime(), 0.25); m.add(51.9, sfx_pop(700, 380, 0.07), 0.15)
m.save(os.path.join(A, 'caveman_mix.wav')); print('mixed')
