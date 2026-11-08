"""Shared motion kit for every reel. Clean look only (Shadab, Nov 8, 10:56):
no progress bar, no dotted or logo background, no gradient caption pills, no confetti, no shake, no zoom punches.
Improve the kit here so every future reel inherits it. Never fork it inside one reel."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *

class BG:
    """Plain canvas: white #FFFFFF (light) or navy #0B1220 (dark). The extra args are kept so old scripts still run."""
    def __init__(self, color, dark=False, logos=(), alpha=0.0):
        self.base = Image.new('RGBA', (W, H), color + (255,))
    def draw(self, t):
        return self.base.copy()

def progress(fr, t, dur, stops, y=206, track=None):
    """OFF: Shadab removed the watched-progress line (Nov 8)."""
    return

def wipe(fr, t, t0, stops, d=0.5):
    """Scene change = a quick dip to the background colour. Switch scenes at t0 + d/2."""
    p = prog(t, t0, d)
    if p <= 0 or p >= 1: return
    col = NAVY if stops is G_DARK else (255, 255, 255)
    place(fr, Image.new('RGBA', (W, H), col + (255,)), 0, 0, math.sin(math.pi * p), anchor='lt')

def burst(*a, **k):
    """OFF: no confetti (Nov 8: too much bubbling)."""
    return

def punch(*a, **k):
    """OFF: no zoom punches or shake (Nov 8)."""
    return 0

def pop(t, t0, d=0.4):
    """Soft fade-up entrance: returns (alpha, scale, raw progress). Scale only goes 0.94 to 1, no bounce."""
    p = prog(t, t0, d); return eo3(p), 0.94 + 0.06 * eo3(p), p

def stamp(txt, font, fg, bg, pad=(34, 16), r=20, rot=-6):
    tx = text_img(txt, font, fg)
    c = rrect(tx.width + pad[0] * 2, tx.height + pad[1] * 2, r, bg + (255,)); c.alpha_composite(tx, (pad[0], pad[1]))
    return c
