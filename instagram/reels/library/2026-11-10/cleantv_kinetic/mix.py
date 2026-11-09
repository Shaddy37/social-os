"""Sound for the Clean Your TV Kinetic reel. Run from the repo root: python instagram/reels/library/2026-11-10/cleantv_kinetic/mix.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
m = Mix(58.4)
m.add_file(os.path.join(A, 'cleantv_bed.mp3'), 0.0, 0.12, fade_out=1.6)
m.add_file(os.path.join(A, 'cleantv_vo.wav'), 0.0, 1.0)
for t in [6.85, 11.55, 16.85, 25.3, 31.5, 38.0, 44.3, 50.7, 54.6]: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.20)
for t in [0.9, 4.0, 7.45, 9.9, 12.45, 14.0, 17.0, 17.9, 18.8, 25.45, 29.25, 31.75, 32.15, 32.55, 33.0, 41.45, 47.0, 49.1, 50.9, 51.25, 51.4, 51.6, 51.8, 52.4, 55.2]: m.add(t, sfx_pop(700, 380, 0.07), 0.15)
m.add(11.75, sfx_whoosh(1.2, 3, 0.01, 0.12), 0.22)                     # the before/after wipe
for i in range(11): m.add(4.1 + i * 0.1, sfx_tick(1500 + i * 40, 0.02), 0.14)   # 8.6M counter
for i in range(13): m.add(21.2 + i * 0.1, sfx_tick(1400 + i * 50, 0.02), 0.16)  # 25 apps off
for i in range(12): m.add(27.9 + i * 0.1, sfx_tick(1500 + i * 40, 0.02), 0.14)  # stars
def typing(t0, d, n):
    for i in range(n): m.add(t0 + d * i / n, sfx_click(int(t0 * 100) + i), 0.22)
typing(18.85, 0.8, 9); typing(20.25, 0.9, 10); typing(23.2, 0.7, 7); typing(44.45, 0.75, 9); typing(45.45, 0.7, 8); typing(46.5, 1.4, 12)
for t in [39.7, 39.95, 40.2, 40.45, 40.7, 40.95, 41.2]: m.add(t, sfx_click(int(t * 10)), 0.4)  # 7 taps on Build
for t in [34.95, 35.6, 36.63]: m.add(t, sfx_tick(1800, 0.03), 0.35)
m.add(32.6, sfx_chime(), 0.2); m.add(29.3, sfx_chime(), 0.18); m.add(42.85, sfx_tick(2200), 0.4); m.add(53.1, sfx_tick(1200), 0.4)
m.save(os.path.join(A, 'cleantv_mix.wav')); print('mixed')
