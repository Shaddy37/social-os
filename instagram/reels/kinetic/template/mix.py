"""Sound for a Kinetic reel. Run from the repo root: python instagram/reels/library/<date>/<slug>/mix.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'engine'))
from eng import *
SLUG = os.path.basename(HERE)
DUR = 50.0                                   # TODO: same as DUR in reel.js
SCN = [6.0, 12.0, 18.0, 24.0, 30.0, 36.0, 42.0, 47.0]   # TODO: same as SCN in reel.js, without 0
m = Mix(DUR)
m.add_file(os.path.join(A, SLUG + '_bed.mp3'), 0.0, 0.12, fade_out=1.6)
m.add_file(os.path.join(A, SLUG + '_vo.wav'), 0.0, 1.0)
for t in SCN: m.add(t - 0.08, sfx_whoosh(0.36, seed=int(t * 10)), 0.20)
# TODO: a pop per card entry, ticks under counters, clicks per typed command, a chime on the hero number
m.add(0.2, sfx_pop(700, 380, 0.07), 0.15)
m.save(os.path.join(A, SLUG + '_mix.wav')); print('mixed', SLUG)
