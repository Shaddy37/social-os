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

# ---------- shared building blocks (Nov 8) ----------
def T(s, size, c=INK, w=800):
    """Headline text in Inter Tight. c may be a gradient stop list (G_LIGHT / G_DARK)."""
    return text_img(s, F('tight', size, w), c)

def lab(s, size=32, c=GREY, w=600):
    """Label text in Inter."""
    return text_img(s, F('inter', size, w), c)

def mono(s, size=30, c=TPRI, w=600):
    return text_img(s, F('mono', size, w), c)

def card(w, h, r=40, fill=(255, 255, 255), dark=False):
    """A plain card, exactly w x h, so x/y inside it are real card coordinates.
    Put everything on it FIRST (with put), then call lift(card) for the soft shadow. Nov 8 fix: shadowing first
    shifted every label 64px up-left, which is why text hung off the cards."""
    if dark: return rrect(w, h, r, fill + (255,) if fill != (255, 255, 255) else SURF1 + (255,), outline=BORDER + (255,), ow=2)
    return rrect(w, h, r, fill + (255,), outline=(234, 234, 240, 255), ow=2)

def lift(c, blur=26, alpha=0.12, dy=12):
    """Soft shadow, added LAST, after the card has all its content."""
    return shadowed(c, blur, alpha, dy)

def put(c, sp, x, y, anchor='lt', pad=24):
    """Paste sp onto card c and refuse anything that would touch or cross the card edge (pad px)."""
    if anchor == 'c': x, y = x - sp.width / 2, y - sp.height / 2
    elif anchor == 'lc': y = y - sp.height / 2
    elif anchor == 'rc': x, y = x - sp.width, y - sp.height / 2
    elif anchor == 'ct': x = x - sp.width / 2
    bb = sp.getchannel('A').getbbox() or (0, 0, sp.width, sp.height)
    x0, y0, x1, y1 = x + bb[0], y + bb[1], x + bb[2], y + bb[3]
    if x0 < pad or y0 < pad or x1 > c.width - pad or y1 > c.height - pad:
        raise SystemExit(f'LAYOUT: {sp.width}x{sp.height} at ({int(x)},{int(y)}) does not fit inside the {c.width}x{c.height} card with {pad}px padding. Make the card bigger or the text smaller.')
    c.alpha_composite(sp, (int(x), int(y))); return c

def fit(sp, maxw):
    """Shrink a sprite so it is never wider than maxw."""
    if sp.width <= maxw: return sp
    s = maxw / sp.width; return sp.resize((int(sp.width * s), max(1, int(sp.height * s))), Image.LANCZOS)

def pill(txt, fg, bg, size=30, icon=None, kind='inter', w=700, outline=None, padx=22, pady=10):
    tx = text_img(txt, F(kind, size, w), fg); ex = 0 if icon is None else icon.width + 12
    h = tx.height + pady * 2
    c = rrect(tx.width + padx * 2 + ex - 12, h, h // 2, bg + (255,), outline=(outline + (255,)) if outline else None, ow=2 if outline else 0)
    if icon is not None: c.alpha_composite(icon, (padx - 4, (h - icon.height) // 2))
    c.alpha_composite(tx, (padx - 6 + ex, pady)); return c

def check_badge(d=44, col=(0x16, 0xA3, 0x4A)):
    im = circle(d, col + (255,)); k = d / 40; dr = ImageDraw.Draw(im)
    dr.line((11 * k, 21 * k, 17 * k, 27 * k), fill='white', width=max(2, int(5 * k))); dr.line((17 * k, 27 * k, 29 * k, 13 * k), fill='white', width=max(2, int(5 * k)))
    return im

def x_badge(d=44, col=(0xEF, 0x44, 0x44)):
    im = circle(d, col + (255,)); dr = ImageDraw.Draw(im); m = int(d * 0.32); w = max(2, int(d * 0.11))
    dr.line((m, m, d - m, d - m), fill='white', width=w); dr.line((d - m, m, m, d - m), fill='white', width=w); return im

def lock_icon(s=34, col=ORANGE, open_=False):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3 * s / 34
    d.rounded_rectangle((4 * k, 15 * k, (s * 3 - 4 * k), (s * 3 - 1 * k)), 4 * k, fill=col)
    d.arc((8 * k, 2 * k, s * 3 - 8 * k, 26 * k), 180, 330 if open_ else 360, fill=col, width=int(4 * k))
    return im.resize((s, s), Image.LANCZOS)

def warn_icon(s=34, col=(0xEA, 0x58, 0x0C)):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    d.polygon([(s // 2 * k, 2 * k), ((s - 2) * k, (s - 3) * k), (2 * k, (s - 3) * k)], fill=col)
    d.rectangle(((s // 2 - 2) * k, int(s * 0.33) * k, (s // 2 + 2) * k, int(s * 0.64) * k), fill='white')
    d.ellipse(((s // 2 - 2) * k, int(s * 0.73) * k, (s // 2 + 2) * k, int(s * 0.85) * k), fill='white')
    return im.resize((s, s), Image.LANCZOS)

def scene_at(t, wipes, d=0.5):
    """Scene index for a list of wipe start times (the switch happens mid-wipe)."""
    s = 0
    for i, w_ in enumerate(wipes):
        if t >= w_ + d / 2: s = i + 1
    return s

def show(t, t_in, t_out=None, din=0.4, dout=0.3):
    """Alpha for something that fades up at t_in and (optionally) fades out at t_out."""
    a = eo3(prog(t, t_in, din))
    if t_out is not None: a *= 1 - eo3(prog(t, t_out, dout))
    return a

def bed_and_voice(m, bed, vo, bed_gain=0.12):
    """Standard VO mix: quiet instrumental bed under the Puck voice."""
    m.add_file(os.path.join(A, bed), 0.0, bed_gain, fade_out=1.4)
    m.add_file(os.path.join(A, vo), 0.0, 1.0)

def run_cli(name, out, dur, draw, audio):
    """Every reel script ends with run_cli(...). Commands:
    prev 1.5 4.2 ...   stills into work/prev
    audit              the alignment judge (run with REELS_AUDIT=1, must print LAYOUT PASS before render)
    render             the MP4 into work/out"""
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'render'
    if cmd == 'prev':
        for tt in [float(x) for x in sys.argv[2:]]: still(name, tt, draw)
    elif cmd == 'audit':
        sys.exit(0 if audit(draw, dur) else 1)
    else:
        render(out, dur, draw, audio())

# ---------- props drawn in code (Nov 8: memes use real-looking objects, not just text) ----------
def laptop(screen, w=760, open_frac=1.0, back_note=None):
    """A generic silver laptop (no brand logo). screen = an RGBA image, scaled to fit the display.
    open_frac 1 = open, 0.5 = lid shut (the screen folds down to the hinge)."""
    sh = int(w * 0.62); bz = 22
    lid = rrect(w, sh, 30, (0x14, 0x15, 0x1A, 255), outline=(0x3A, 0x3C, 0x44, 255), ow=3)
    sc = screen.resize((w - bz * 2, sh - bz * 2), Image.LANCZOS) if screen.size != (w - bz * 2, sh - bz * 2) else screen
    m = rrect(w - bz * 2, sh - bz * 2, 12, (255, 255, 255, 255)); sc = sc.copy(); sc.putalpha(ImageChops_mul(sc.getchannel('A'), m.getchannel('A')))
    lid.alpha_composite(sc, (bz, bz))
    back = grad_img(w, sh, [(0, (0xD8, 0xDB, 0xE2)), (1, (0xB9, 0xBD, 0xC6))], angle=80); back.putalpha(rrect(w, sh, 30, (255, 255, 255, 255)).getchannel('A'))
    if back_note is not None: back.alpha_composite(back_note, ((w - back_note.width) // 2, (sh - back_note.height) // 2))
    bw = int(w * 1.14); bh = 40
    base = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.polygon([(0, 8), (bw, 8), (bw - 30, bh), (30, bh)], fill=(0xB4, 0xB8, 0xC1)); d.rounded_rectangle((0, 0, bw, 14), 7, fill=(0xD9, 0xDC, 0xE3))
    d.rounded_rectangle((bw // 2 - 70, 0, bw // 2 + 70, 9), 4, fill=(0xA9, 0xAD, 0xB6))
    f = clamp(open_frac); lh = max(2, int(sh * abs(2 * f - 1)))
    face = lid if f >= 0.5 else back
    face = face.resize((w, lh), Image.BILINEAR)
    out = Image.new('RGBA', (bw, sh + bh), (0, 0, 0, 0))
    out.alpha_composite(face, ((bw - w) // 2, sh - lh)); out.alpha_composite(base, (0, sh))
    return out

def ImageChops_mul(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)

def keycap(label, pressed=0.0, size=220, kind='tight'):
    """A big mechanical keycap. pressed 0..1 pushes it down."""
    s = size; out = Image.new('RGBA', (s, int(s * 1.1)), (0, 0, 0, 0)); dp = int(s * 0.1 * clamp(pressed))
    out.alpha_composite(rrect(s, s, int(s * 0.16), (0xB8, 0xBC, 0xC6, 255)), (0, int(s * 0.1)))
    top = rrect(int(s * 0.86), int(s * 0.8), int(s * 0.14), (0xF7, 0xF8, 0xFA, 255), outline=(0xD5, 0xD8, 0xDF, 255), ow=3)
    tx = T(label, int(s * 0.42), INK, 800); top.alpha_composite(tx, ((top.width - tx.width) // 2, (top.height - tx.height) // 2))
    out.alpha_composite(top, (int(s * 0.07), int(s * 0.04) + dp)); return out

def sticky(lines, w=420, size=40):
    """A yellow sticky note with short dark text."""
    ims = [T(l, size, (0x1F, 0x1F, 0x24), 800) for l in lines]; h = sum(i.height for i in ims) + 70
    c = rrect(w, h, 8, (0xFF, 0xE0, 0x66, 255)); y = 35
    for im in ims: c.alpha_composite(fit(im, w - 50), ((w - min(im.width, w - 50)) // 2, y)); y += im.height
    return shadowed(c, 14, 0.18, 6)
