"""Sound for the harness Kinetic reel. Run from the repo root: python instagram/reels/library/2026-11-10/harness_kinetic/mix.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
m = Mix(54.8)
m.add_file(os.path.join(A, 'harness_bed.mp3'), 0.0, 0.12, fade_out=1.6)
m.add_file(os.path.join(A, 'harness_vo.wav'), 0.0, 1.0)
for t in [6.75, 11.85, 19.55, 24.5, 29.05, 34.2, 39.1, 42.35, 47.25, 50.55]: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.20)
for t in [0.2, 1.6, 6.95, 8.9, 9.95, 12.1, 14.37, 15.74, 17.05, 17.75, 20.2, 20.35, 20.5, 30.6, 42.65, 43.5, 44.2, 44.95, 47.6, 47.8]: m.add(t, sfx_pop(700, 380, 0.07), 0.15)
m.add(4.6, sfx_chime(), 0.2); m.add(10.95, sfx_tick(900), 0.3)
for t in [21.88, 22.85, 23.80]: m.add(t, sfx_tick(1800, 0.03), 0.35)
for t in [25.2, 25.8, 26.4, 27.0]: m.add(t, sfx_click(int(t * 10)), 0.4)
for i in range(12): m.add(31.0 + i * 0.1, sfx_tick(1500 + i * 40, 0.02), 0.16)
for i, t in enumerate([34.29, 34.9, 35.4]): m.add(t, sfx_tick(1600 + i * 200), 0.25)
m.add(36.35, sfx_pop(760, 420, 0.07), 0.16); m.add(37.41, sfx_chime(), 0.22); m.add(39.15, sfx_pop(520, 260, 0.12), 0.18)
m.add(46.35, sfx_chime(), 0.2); m.add(48.0, sfx_tick(2200), 0.4); m.add(49.3, sfx_tick(2400), 0.4)
m.add(51.4, sfx_pop(700, 380, 0.07), 0.15); m.add(53.3, sfx_whoosh(0.3, 7), 0.3)
m.save(os.path.join(A, 'harness_kinetic_mix.wav')); print('mixed')
