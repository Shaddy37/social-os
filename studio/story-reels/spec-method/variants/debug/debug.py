# Reel 183 DEBUG (spec-method world, new backdrops): "script-method" style story reel (dreamy glass worlds + dark UI canvases).
# Structure: hook (river) > prompt (hills) > pain (dark wireframe + roast card) > reveal (lavender, orbit 01-06)
# > Claude list (dark) > bad list (grid canvas) > good list (node canvas pan) > CTA (braces + input bar).
import sys, os, math, json, random
sys.path.insert(0, '/home/user/pkg/list-reels/engine')
import gfx
from gfx import *
from common import shadow, draw_shadow, surf_from_pil, render, still
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import numpy as np

A = '/home/user/s8/'
NOTO = '/usr/share/fonts/truetype/noto/'
FD = '/home/user/pkg/list-reels/fonts/'
_FF = {}
def myfont(w, s):
    k = (w, s)
    if k not in _FF:
        m = {'SerifI': NOTO + 'NotoSerifDisplay-Italic.ttf', 'SerifR': NOTO + 'NotoSerifDisplay-Regular.ttf',
             'SerifB': NOTO + 'NotoSerifDisplay-Bold.ttf', 'Mono': FD + 'DejaVuSansMono.ttf', 'MonoB': FD + 'DejaVuSansMono-Bold.ttf'}
        _FF[k] = ImageFont.truetype(m.get(w, FD + f'Inter-{w}.ttf'), s)
    return _FF[k]
gfx.font = myfont
font = myfont

INK = '#2A1240'; MAG = '#DB2777'; VIO = '#7C3AED'; ORA = '#F97316'; CLA = '#D97757'
DARK = '#1B1A1F'; WHITE = '#FFFFFF'; GREEN = '#22C55E'; PINK = '#FBCFE8'; LILAC = '#DDD6FE'

# ---------------- timing ----------------
SEGS = json.load(open(A + 'segs.json')) if os.path.exists(A + 'segs.json') else [
 [0.05, 1.45, "If Claude Code fixes your bugs,"], [1.6, 2.8, "I bet you're doing it wrong."], [3.15, 3.75, "Let me guess,"],
 [3.8, 5.0, "you paste the error, type fix it."], [5.3, 6.6, "It patches the symptom,"], [6.7, 7.8, "breaks two other things,"],
 [8.1, 9.2, "and the bug comes back."], [9.6, 10.9, "Then your team roasts you."], [11.3, 12.6, "So I built the Debug method."],
 [12.8, 14.5, "Six steps, copy paste prompts."], [14.9, 16.3, "Claude lists ten suspects,"], [16.5, 17.7, "writes a failing test,"],
 [17.9, 19.0, "then proves the fix."], [19.4, 22.6, "Vague error, random patches, new bugs, hours of guessing."], [23.0, 23.8, "Debug method."],
 [24.1, 25.3, "The real root cause,"], [25.6, 26.8, "a test that proves it,"], [27.1, 28.5, "and a fix that stays fixed."],
 [28.9, 30.4, "First fix, not fifth."], [30.8, 32.0, "It works for any codebase."], [32.3, 35.3, "Comment Debug, and I'll send you all six prompts for free."],
 [35.6, 36.4, "Or grab them here."]]
WORDS = []
for a, b, tx in SEGS:
    ws = tx.split(); wt_ = [len(w.strip('.,:!?')) + 2.5 for w in ws]; tot = sum(wt_); t = a
    for w, x in zip(ws, wt_):
        d = (b - a) * x / tot; WORDS.append((t, t + d, w.lower().strip('.,:!?'))); t += d
def wt(w, n=1, end=False):
    c = 0
    for a, b, x in WORDS:
        if x == w:
            c += 1
            if c == n: return b if end else a
    raise KeyError((w, n))
VO_END = SEGS[-1][1]
DUR = round(VO_END + 0.9, 2)

T2 = wt('paste') - 0.1                  # cloud wipe midpoint, S2 starts
T3 = wt('things', end=True) + 0.05      # dark pain scene
T4 = wt('so') - 0.06                    # reveal
T5 = wt('claude', 2) - 0.08             # Claude list
T6 = wt('vague') - 0.10                 # bad list grid
T7 = wt('debug', 2) - 0.12              # node canvas
T8 = wt('it', 5) - 0.12                 # CTA
SNAP = json.load(open(A + 'snap.json')) if os.path.exists(A + 'snap.json') else None
if SNAP: T3, T4, T5, T6, T7, T8 = SNAP
# ---------------- assets ----------------
_C = {}
def img(name):
    if name not in _C:
        _C[name] = surf_from_pil(Image.open(A + name).convert('RGBA'))
    return _C[name]
CAM = {'bg': None, 'z': 1.0, 'dx': 0.0, 'dy': 0.0}
def paint_bg(ctx, name, z=1.0, dx=0, dy=0, kind='', a=1.0):
    s = img(f'p_{name}{kind}.png')
    ctx.save(); ctx.translate(W / 2 + dx, H / 2 + dy); ctx.scale(z, z); ctx.translate(-594, -1056)
    ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(a); ctx.restore()
def set_cam(bg, z, dx=0, dy=0): CAM.update(bg=bg, z=z, dx=dx, dy=dy)

def sprite(ctx, name, cx, cy, size, rot=0.0, a=1.0, flip=False):
    if a <= 0.003: return
    s = img(name); sw, sh = s.get_width(), s.get_height(); k = size / max(sw, sh)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.scale(-k if flip else k, k); ctx.translate(-sw / 2, -sh / 2)
    ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(min(1, a)); ctx.restore()

def svgsurf(path, size, color=None, stroke=None):
    k = ('svg', path, size, color, stroke)
    if k in _C: return _C[k]
    import cairosvg, io
    if not os.path.exists(path):
        im = Image.new('RGBA', (size, size)); d = ImageDraw.Draw(im); d.ellipse((size*0.2, size*0.2, size*0.8, size*0.8), outline=color or '#000', width=max(2, size // 12))
    else:
        svg = open(path).read()
        if 'currentColor' in svg:
            svg = svg.replace('currentColor', color or '#000')
            if stroke: svg = svg.replace('stroke-width="2"', f'stroke-width="{stroke}"')
        elif color:
            svg = svg.replace('<svg ', f'<svg fill="{color}" ', 1)
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=size * 2, output_height=size * 2)
        im = Image.open(io.BytesIO(png)).convert('RGBA').resize((size, size), Image.LANCZOS)
    s = surf_from_pil(im); _C[k] = s; return s
ICON = A + 'kit/sh7/icon/'; LOGO = A + 'kit/sh7/logo/'; GH = A + 'kit/sh7/gh/'
def icon(ctx, name, cx, cy, size, color, a=1.0, sc=1.0, stroke=2.2):
    s = svgsurf(ICON + name + '.svg', int(size), color, stroke); blit(ctx, s, cx, cy, a, sc, 'cm')
def logo(ctx, name, cx, cy, size, color=None, a=1.0, sc=1.0):
    s = svgsurf(LOGO + name + '.svg', int(size), color); blit(ctx, s, cx, cy, a, sc, 'cm')
def pngsurf(path, size, round_=False):
    k = ('png', path, size, round_)
    if k in _C: return _C[k]
    if os.path.exists(path):
        im = Image.open(path).convert('RGBA').resize((size, size), Image.LANCZOS)
    else:
        im = Image.new('RGBA', (size, size), (200, 200, 200, 255))
    if round_:
        m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), int(size * 0.24), fill=255)
        im.putalpha(Image.fromarray(np.minimum(np.array(im)[..., 3], np.array(m))))
    s = surf_from_pil(im); _C[k] = s; return s

def hand_surf(size):
    k = ('hand', size)
    if k in _C: return _C[k]
    import cairosvg, io
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    for nm, col in [('hand-solid', '#FFFFFF'), ('hand-regular', '#111111')]:
        p = ICON + nm + '.svg'
        if os.path.exists(p):
            svg = open(p).read().replace('<svg ', f'<svg fill="{col}" ', 1)
            png = cairosvg.svg2png(bytestring=svg.encode(), output_width=size * 2, output_height=size * 2)
            out.alpha_composite(Image.open(io.BytesIO(png)).convert('RGBA').resize((size, size), Image.LANCZOS))
    if out.getbbox() is None:
        d = ImageDraw.Draw(out); d.ellipse((size*0.3, size*0.1, size*0.6, size*0.6), fill='#FFFFFF', outline='#111111', width=3)
    sh = out.copy(); sh = Image.fromarray(np.dstack([np.zeros((size, size, 3), np.uint8), (np.array(out)[..., 3] * 0.35).astype(np.uint8)]))
    sh = sh.filter(ImageFilter.GaussianBlur(4)); can = Image.new('RGBA', (size + 12, size + 12), (0, 0, 0, 0))
    can.alpha_composite(sh, (8, 10)); can.alpha_composite(out, (2, 2))
    s = surf_from_pil(can); _C[k] = s; return s

def glow_surf(s, f, col, blur=16, alpha=0.9):
    k = ('glow', s, f, col, blur, alpha)
    if k in _C: return _C[k]
    fo = font(*f); bb = fo.getbbox(s); asc, desc = fo.getmetrics(); pad = blur * 2
    im = Image.new('RGBA', (bb[2] + 8 + 2 * pad, asc + desc + 8 + 2 * pad), (0, 0, 0, 0))
    r, g, b, _ = hexc(col); ImageDraw.Draw(im).text((4 + pad, 4 + pad), s, font=fo, fill=(int(r * 255), int(g * 255), int(b * 255), 255))
    im = im.filter(ImageFilter.GaussianBlur(blur)); arr = np.array(im); arr[..., 3] = np.clip(arr[..., 3] * alpha * 1.6, 0, 255)
    sf = surf_from_pil(Image.fromarray(arr)); _C[k] = sf; return sf

# ---------------- primitives ----------------
def ease2(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 4
def back(x, s=1.70158):
    x = clamp(x); x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
def P(t, t0, d=0.35): return clamp((t - t0) / d)
def lerp(a, b, k): return a + (b - a) * k

def glass(ctx, x, y, w, h, r, a=1.0, tint=0.30, border=0.75, dark=False, shadow_a=0.16):
    if a <= 0.003: return
    draw_shadow(ctx, x, y, w, h, r, 30, shadow_a, a)
    ctx.save(); rr(ctx, x, y, w, h, r); ctx.clip()
    if not dark and CAM['bg']:
        m = ctx.get_matrix(); ctx.identity_matrix()
        paint_bg(ctx, CAM['bg'], CAM['z'], CAM['dx'], CAM['dy'], '_b', a); ctx.set_matrix(m)
        ctx.set_source_rgba(1, 1, 1, tint * a); ctx.paint()
        g = lin(x, y, x, y + h, [(0, WHITE), (1, WHITE)]); g = cairo.LinearGradient(x, y, x, y + h)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.38 * a); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.05 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0.12 * a)
        ctx.set_source(g); ctx.paint()
    else:
        ctx.set_source_rgba(1, 1, 1, 0.06 * a); ctx.paint()
        g = cairo.LinearGradient(x, y, x, y + h); g.add_color_stop_rgba(0, 1, 1, 1, 0.10 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        ctx.set_source(g); ctx.paint()
    ctx.restore()
    rr(ctx, x + 1, y + 1, w - 2, h - 2, r); ctx.set_source_rgba(1, 1, 1, (border if not dark else 0.22) * a); ctx.set_line_width(2.2); ctx.stroke()

def handles(ctx, x, y, w, h, a=1.0, col=WHITE, s=13, off=9):
    for cx, cy in [(x - off, y - off), (x + w + off, y - off), (x - off, y + h + off), (x + w + off, y + h + off)]:
        ctx.rectangle(cx - s / 2, cy - s / 2, s, s); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def label(ctx, s, cx, cy, a=1.0, p=1.0, col=INK, f=('Regular', 40), minw=0, hand=True, box=WHITE):
    """Figma-style selected text box. p = grow-in progress."""
    if a <= 0.003: return
    wd = tw(s, f) if s else 0; padx = 28; h = 68
    w = max(wd + 2 * padx, minw, 60); k = back(p)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
    rr(ctx, -w / 2, -h / 2, w, h, 4); ctx.set_source_rgba(*hexc(box, a)); ctx.fill()
    if s: text(ctx, s, f, 0, 2, col, a, 'cm')
    if hand: handles(ctx, -w / 2, -h / 2, w, h, a * ease(p * 1.5))
    ctx.restore()

def typed(s, t, t0, cps=26.0):
    if t < t0: return ''
    n = int((t - t0) * cps) + 1; return s[:n]

def kword(ctx, s, f, cx, cy, col, t, t0, a=1.0, dur=0.38, rise=34, glow=None):
    p = P(t, t0, dur)
    if p <= 0 or a <= 0.003: return
    k = back(p, 2.2); sc = 0.55 + 0.45 * k; al = ease(p * 2.2) * a
    ctx.save(); ctx.translate(cx, cy + (1 - eout(p)) * rise); ctx.scale(sc, sc)
    if glow: blit(ctx, glow_surf(s, f, glow[0], glow[1], glow[2]), 0, 0, al, 1.0, 'cm')
    text(ctx, s, f, 0, 0, col, al, 'cm'); ctx.restore()

def spark4(ctx, cx, cy, r, col=WHITE, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.new_path()
    for i in range(4):
        ang = i * math.pi / 2; ctx.line_to(r * math.cos(ang), r * math.sin(ang))
        ang2 = ang + math.pi / 4; ctx.line_to(r * 0.22 * math.cos(ang2), r * 0.22 * math.sin(ang2))
    ctx.close_path(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def claude_spark(ctx, cx, cy, r, col=CLA, a=1.0, rot=0.0):
    p = LOGO + 'claude.svg'
    if os.path.exists(p): logo(ctx, 'claude', cx, cy, int(2 * r), col, a)
    else:
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(12):
            ang = i * math.pi / 6; L = r * (0.95 if i % 2 == 0 else 0.75)
            ctx.move_to(0, 0); ctx.line_to(L * math.cos(ang), L * math.sin(ang))
        ctx.set_line_width(r * 0.2); ctx.set_source_rgba(*hexc(col, a)); ctx.stroke(); ctx.restore()

def orb(ctx, cx, cy, r, a=1.0, hot=0.0, t=0.0):
    if a <= 0.003: return
    g = rad(cx, cy, r * 0.6, r * 2.4, [(0, ORA, 0.45 * hot + 0.18), (1, MAG, 0.0)], a); ctx.set_source(g); circle(ctx, cx, cy, r * 2.4); ctx.fill()
    # glass body -> hot orange body
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.4, r * 0.1, cx, cy, r)
    c0 = [lerp(1, 1, hot), lerp(0.93, 0.62, hot), lerp(0.96, 0.25, hot)]
    c1 = [lerp(0.98, 0.98, hot), lerp(0.66, 0.36, hot), lerp(0.80, 0.10, hot)]
    g.add_color_stop_rgba(0, c0[0], c0[1], c0[2], (0.55 + 0.45 * hot) * a); g.add_color_stop_rgba(1, c1[0], c1[1], c1[2], (0.35 + 0.65 * hot) * a)
    circle(ctx, cx, cy, r); ctx.set_source(g); ctx.fill()
    circle(ctx, cx, cy, r - 1.5); ctx.set_source_rgba(1, 1, 1, 0.75 * a * (1 - 0.5 * hot)); ctx.set_line_width(3); ctx.stroke()
    g = cairo.RadialGradient(cx - r * 0.35, cy - r * 0.45, 0, cx - r * 0.35, cy - r * 0.45, r * 0.55)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.55 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0); circle(ctx, cx, cy, r); ctx.set_source(g); ctx.fill()
    spark4(ctx, cx, cy, r * 0.42 * (1 + 0.06 * math.sin(t * 6)), WHITE, a, t * 0.4)

def bubble(ctx, cx, cy, r, a=1.0):
    g = cairo.RadialGradient(cx, cy, r * 0.55, cx, cy, r)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.0); g.add_color_stop_rgba(0.82, 0.93, 0.75, 1.0, 0.25 * a); g.add_color_stop_rgba(1, 1, 0.85, 0.95, 0.75 * a)
    circle(ctx, cx, cy, r); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.set_line_width(r * 0.10); ctx.new_path(); ctx.arc(cx, cy, r * 0.78, math.pi * 1.05, math.pi * 1.45)
    ctx.set_source_rgba(1, 1, 1, 0.85 * a); ctx.stroke(); ctx.new_path(); ctx.arc(cx, cy, r * 0.8, math.pi * 0.1, math.pi * 0.35)
    ctx.set_source_rgba(0.75, 0.5, 1, 0.6 * a); ctx.stroke(); ctx.restore()

def pill_loader(ctx, cx, cy, word, t, a=1.0, w=None, dark=False, col=MAG):
    """Claude Code style status pill: spark + 'Clauding...' with a shimmer band."""
    if a <= 0.003: return
    f = ('Mono', 30); tx = word + '\u2026'; wd = tw(tx, f); w = w or wd + 130; h = 70
    x = cx - w / 2; y = cy - h / 2
    if dark: glass(ctx, x, y, w, h, h / 2, a, dark=True)
    else: glass(ctx, x, y, w, h, h / 2, a, tint=0.42)
    sx = x + 52; claude_spark(ctx, sx, cy, 16, ORA if not dark else CLA, a, t * 2)
    tx0 = sx + 30
    text(ctx, tx, f, tx0, cy + 1, col, a * 0.55, 'lm')
    band = (t * 1.3) % 1.6 - 0.3
    bx = tx0 + band * wd
    ctx.save(); ctx.rectangle(bx - 70, y, 140, h); ctx.clip(); text(ctx, tx, f, tx0, cy + 1, col, a, 'lm'); ctx.restore()

def chip(ctx, s, x, y, anchor, a=1.0, col=INK, f=('Medium', 36), dark=False):
    wd = tw(s, f); w = wd + 52; h = 66
    x0 = x - w if anchor == 'r' else (x - w / 2 if anchor == 'c' else x)
    glass(ctx, x0, y - h / 2, w, h, h / 2, a, tint=0.55)
    rr(ctx, x0 + 1, y - h / 2 + 1, w - 2, h - 2, h / 2); ctx.set_source_rgba(*hexc(MAG, 0.55 * a)); ctx.set_line_width(2.5); ctx.stroke()
    text(ctx, s, f, x0 + w / 2, y + 1, col, a, 'cm')

def tile(ctx, cx, cy, s, fill_col, a=1.0, r=None, glassy=False, sh=0.2):
    r = r if r is not None else s * 0.22
    if glassy: glass(ctx, cx - s / 2, cy - s / 2, s, s, r, a, tint=0.55)
    else:
        draw_shadow(ctx, cx - s / 2, cy - s / 2, s, s, r, 22, sh, a)
        rr(ctx, cx - s / 2, cy - s / 2, s, s, r); ctx.set_source_rgba(*hexc(fill_col, a)); ctx.fill()

def check_badge(ctx, cx, cy, r, a=1.0, p=1.0):
    if p <= 0: return
    k = back(p); circle(ctx, cx, cy, r * k); ctx.set_source_rgba(*hexc(GREEN, a)); ctx.fill()
    ctx.set_line_width(r * 0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(cx - r * 0.45 * k, cy); ctx.line_to(cx - r * 0.1 * k, cy + r * 0.35 * k); ctx.line_to(cx + r * 0.5 * k, cy - r * 0.35 * k)
    ctx.set_source_rgba(1, 1, 1, a); ctx.stroke()

def cloud(ctx, cx, cy, size, a=1.0, flip=False, rot=0.0):
    sprite(ctx, 'c_cloud.png', cx, cy, size, rot, a, flip)

# ============ S1 HOOK (river) ============
def s1(ctx, t):
    z = 0.93 + 0.05 * eio(t / max(T2, 1)); set_cam('dunes', z, 0, -20 * t)
    paint_bg(ctx, 'dunes', z, 0, -20 * t)
    # soft top wash so text reads
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.95, 0.98, 0.35); g.add_color_stop_rgba(0.45, 1, 0.95, 0.98, 0.0); ctx.set_source(g); ctx.paint()
    tb = wt('i'); tg = wt('let')
    # dome
    ad = ease(t / 0.6)
    ctx.save(); ctx.translate(540, 1240); ctx.scale(1.0, 1.28)
    for lw, al in [(40, 0.07), (16, 0.16), (5, 0.55), (2, 0.9)]:
        ctx.new_path(); ctx.arc(0, 0, 600, math.pi * 1.0, math.pi * 2.0); ctx.set_line_width(lw / 1.1); ctx.set_source_rgba(1, 0.97, 1, al * ad); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 585, math.pi * 1.05, math.pi * 1.4); ctx.set_line_width(8); ctx.set_source_rgba(0.85, 0.55, 1.0, 0.35 * ad); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 585, math.pi * 1.6, math.pi * 1.95); ctx.set_line_width(8); ctx.set_source_rgba(1.0, 0.55, 0.75, 0.35 * ad); ctx.stroke()
    ctx.restore()
    # bubbles
    for i, (bx, by, br, ph) in enumerate([(250, 1270, 58, 0.0), (850, 1180, 40, 1.3), (690, 1420, 30, 2.1)]):
        bubble(ctx, bx + 18 * math.sin(t * 1.1 + ph), by - 40 * t + 10 * math.cos(t * 1.4 + ph), br, ease((t - 0.3 - i * 0.2) / 0.5))
    # orb: top -> bottom & hot at bet
    po = eio(P(t, tb - 0.15, 0.55)); oy = lerp(410, 1265, po); orb(ctx, 540, oy, 82 + 8 * po, ease(t / 0.4), po, t)
    # block 1: If [Claude Code] builds your apps
    out1 = eio(P(t, tb - 0.16, 0.16))
    if out1 < 1:
        a1 = 1 - out1; ctx.save(); ctx.translate(0, -90 * out1)
        fI = ('Bold', 74); fC = ('SerifI', 104); wI = tw('If', fI); wC = tw('Claude Code', fC); gap = 26
        x0 = 540 - (wI + gap + wC) / 2; y1 = 640
        kword(ctx, 'If', fI, x0 + wI / 2, y1 + 6, INK, t, wt('if') - 0.05, a1)
        pc = P(t, wt('claude') - 0.05, 0.38)
        if pc > 0:
            bx = x0 + wI + gap; k = back(pc, 2.0)
            ctx.save(); ctx.translate(bx + wC / 2, y1); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
            rr(ctx, -wC / 2 - 18, -64, wC + 36, 132, 6); ctx.set_source_rgba(1, 1, 1, 0.22 * a1 * ease(pc * 2)); ctx.fill()
            rr(ctx, -wC / 2 - 18, -64, wC + 36, 132, 6); ctx.set_source_rgba(*hexc(MAG, a1 * ease(pc * 2))); ctx.set_line_width(3); ctx.stroke()
            handles(ctx, -wC / 2 - 18, -64, wC + 36, 132, a1 * ease(pc * 2), MAG, 14, 0)
            text(ctx, 'Claude Code', fC, 0, 2, MAG, a1 * ease(pc * 2), 'cm'); ctx.restore()
        fB = ('Bold', 96); fY = ('SemiBold', 96); wB = tw('fixes', fB); wY = tw('your', fY)
        x2 = 500 - (wB + 24 + wY) / 2; y2 = 790
        kword(ctx, 'fixes', fB, x2 + wB / 2, y2, INK, t, wt('fixes') - 0.04, a1)
        kword(ctx, 'your', fY, x2 + wB + 24 + wY / 2, y2, VIO, t, wt('your') - 0.04, a1)
        kword(ctx, 'bugs', ('SerifI', 170), 610, 935, MAG, t, wt('bugs') - 0.05, a1, glow=(PINK, 14, 0.5))
        pill_loader(ctx, 540, 1105, 'Percolating', t, a1 * ease(P(t, 0.25, 0.4)))
        ctx.restore()
    # block 2: I bet you  +  doing it (x) wrong + logos + pill
    if t >= tb - 0.05:
        out2 = eio(P(t, tg - 0.14, 0.15)); a2 = 1 - out2
        ctx.save(); ctx.translate(0, -110 * out2)
        kword(ctx, 'I bet', ('SerifR', 196), 540, 560, MAG, t, tb + 0.02, a2, glow=(PINK, 16, 0.35))
        kword(ctx, 'you', ('SerifR', 196), 540, 735, MAG, t, wt('bet') + 0.08, a2, glow=(PINK, 16, 0.35))
        pd = P(t, wt('doing') - 0.05, 0.35); pw = P(t, wt('wrong') - 0.08, 0.35)
        if pd > 0:
            k = back(pd); chip(ctx, 'doing it', 540 - 56 - 60 * (1 - k), 655, 'r', a2 * ease(pd * 2))
        if pw > 0:
            k = back(pw); chip(ctx, 'wrong', 540 + 56 + 60 * (1 - k), 655, 'l', a2 * ease(pw * 2), MAG)
        px = P(t, wt('doing') - 0.12, 0.3)
        if px > 0:
            k = back(px, 2.5); circle(ctx, 540, 655, 44 * k); ctx.set_source_rgba(*hexc(MAG, a2)); ctx.fill()
            circle(ctx, 540, 655, 25 * k); ctx.set_source_rgba(1, 1, 1, a2); ctx.set_line_width(4); ctx.stroke()
            ctx.set_line_width(4.5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(530, 645); ctx.line_to(550, 665); ctx.move_to(550, 645); ctx.line_to(530, 665); ctx.stroke()
        ctx.restore()
    if t >= tb:
        for i, nm in enumerate(['openai', 'claude', 'gemini']):
            p = P(t, tb + 0.22 + i * 0.09, 0.35)
            if p <= 0: continue
            k = back(p); cx = 540 + (i - 1) * 140; cy = 900
            ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); glass(ctx, -56, -56, 112, 112, 30, ease(p * 2), tint=0.6)
            if nm == 'openai': logo(ctx, 'openai', 0, 0, 58, '#111111', ease(p * 2))
            elif nm == 'claude': claude_spark(ctx, 0, 0, 30, CLA, ease(p * 2))
            else: logo(ctx, 'googlegemini', 0, 0, 58, '#7C6CF2', ease(p * 2))
            ctx.restore()
        pill_loader(ctx, 540, 1045, 'Discombobulating', t, ease(P(t, tb + 0.45, 0.35)))
    # block 3: Let me guess
    if t >= tg - 0.05:
        kword(ctx, 'Let me', ('Bold', 150), 540, 560, MAG, t, tg + 0.02)
        kword(ctx, 'guess', ('SerifI', 210), 560, 740, MAG, t, wt('guess') - 0.06, glow=(PINK, 18, 0.45))
    # drifting cloud top-left after bet
    pc = ease(P(t, tb + 0.1, 0.7)); cloud(ctx, -60 + 200 * pc + 20 * t, 300 + 10 * math.sin(t), 560, pc * 0.95)
    pc2 = ease(P(t, tb + 0.6, 0.7)); cloud(ctx, 1180 - 230 * pc2, 1000, 480, pc2 * 0.9, True)

def cloud_wipe(ctx, t):
    k = (t - (T2 - 0.5)) / 0.95
    if k <= 0 or k >= 1: return
    e = eio(k)
    for i, (y, sz, d) in enumerate([(380, 1500, 0.0), (980, 1800, 0.06), (1600, 1550, 0.12)]):
        kk = clamp((k - d) / 0.85); x = lerp(1900, -850, eio(kk))
        cloud(ctx, x, y, sz, 1.0, i % 2 == 1)
    m = 1 - abs(k - 0.5) * 2
    ctx.set_source_rgba(0.96, 0.95, 1.0, clamp(m * 1.6 - 0.35)); ctx.paint()

# ============ S2 PROMPT (hills) ============
KEYS = [('f', 400, 0), ('i', 540, 0), ('x', 680, 0), ('ctrl', 470, 1), ('v', 610, 1)]
def s2(ctx, t):
    lt = t - T2; z = 0.94 + 0.04 * eio(lt / 5); set_cam('sea', z, 0, 0)
    paint_bg(ctx, 'sea', z, 0, 0)
    prompt = 'Fix it'; t_paste = max(T2 + 0.22, wt('error') - 0.12); t_type0 = max(t_paste + 0.3, wt('fix') - 0.1)
    ct = [t_type0 + i * 0.09 for i in range(3)] + [t_type0 + 0.27 + i * 0.05 for i in range(len(prompt) - 3)]
    t_type1 = ct[-1] + 0.04; t_send = t_type1 + 0.06; t_get = wt('patches') - 0.12
    # stars
    for i, (sx, sy, ss, rot, ph) in enumerate([(150, 700, 150, -0.25, 0), (935, 610, 110, 0.3, 1.1), (210, 1560, 100, 0.15, 2.0), (930, 1250, 130, -0.1, 0.6)]):
        p = ease(P(lt, 0.05 + i * 0.08, 0.5)); sprite(ctx, 'c_star.png', sx, sy + 14 * math.sin(t * 1.6 + ph), ss * (0.6 + 0.4 * p), rot + 0.15 * math.sin(t + ph), p)
    up = eio(P(t, t_send + 0.02, 0.32))
    # prompt card
    cy0 = lerp(880, 610, up); cw = 800; ch = 200; cx0 = 540 - cw / 2
    pa = ease(P(lt, 0.08, 0.3)); k = back(P(lt, 0.08, 0.45))
    ctx.save(); ctx.translate(540, cy0); ctx.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k); ctx.translate(-540, -cy0)
    glass(ctx, cx0, cy0 - ch / 2, cw, ch, 36, pa, tint=0.55)
    if t >= t_paste:
        pp = ease(P(t, t_paste, 0.18)); rr(ctx, cx0 + 36, cy0 - 84, cw - 72, 50, 12); ctx.set_source_rgba(0.86, 0.15, 0.47, 0.12 * pa * pp); ctx.fill()
        text(ctx, "TypeError: can't read 'id' of undefined", ('Mono', 27), cx0 + 52, cy0 - 59, '#BE185D', pa * pp, 'lm')
    s = ''.join(c for c, tt in zip(prompt, ct) if t >= tt)
    f = ('Regular', 46); text(ctx, s, f, cx0 + 44, cy0 + 2, INK, pa, 'lm')
    if (int(t * 2.4) % 2 == 0) or (t_type0 <= t <= t_type1):
        cx_ = cx0 + 48 + tw(s, f) if s else cx0 + 46; ctx.rectangle(cx_, cy0 - 24, 3.5, 52); ctx.set_source_rgba(*hexc(INK, pa * 0.9)); ctx.fill()
    text(ctx, '+', ('Regular', 44), cx0 + 50, cy0 + 52, '#9A86B5', pa, 'cm')
    icon(ctx, 'mic', cx0 + cw - 150, cy0 + 52, 34, '#9A86B5', pa)
    sp = P(t, t_send, 0.3); bs = 1 - 0.12 * math.sin(math.pi * sp) if 0 < sp < 1 else 1
    ctx.save(); ctx.translate(cx0 + cw - 70, cy0 + 50); ctx.scale(bs, bs)
    rr(ctx, -30, -30, 60, 60, 16); ctx.set_source(lin(-30, -30, 30, 30, [(0, MAG), (1, ORA)], pa)); ctx.fill()
    icon(ctx, 'arrow-up', 0, 0, 36, WHITE, pa, stroke=2.8); ctx.restore()
    if 0 < sp < 1:
        circle(ctx, cx0 + cw - 70, cy0 + 50, 30 + 70 * sp); ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - sp)); ctx.set_line_width(4); ctx.stroke()
    text(ctx, 'Claude Code', ('Medium', 24), cx0 + cw - 10, cy0 + ch / 2 + 30, '#8E6FA8', pa * 0.8, 'rm')
    ctx.restore()
    # response card
    pr = P(t, max(t_get, t_send + 0.2), 0.42)
    if pr > 0:
        rw, rh = 800, 270; ry = 790; k = back(pr)
        ctx.save(); ctx.translate(540, ry + rh / 2); ctx.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k); ctx.translate(-540, -(ry + rh / 2))
        glass(ctx, 540 - rw / 2, ry, rw, rh, 36, ease(pr * 2), tint=0.5)
        ctx.restore()
        circle(ctx, 540 - rw / 2 - 64, ry + 40, 26 * ease(pr * 2)); ctx.set_source_rgba(1, 1, 1, 0.8 * ease(pr * 2)); ctx.fill()
        icon(ctx, 'plus', 540 - rw / 2 - 64, ry + 40, 26, MAG, ease(pr * 2))
        fm = ('Mono', 42); ws = ['It', 'patches', 'the']; tot = sum(tw(w, fm) for w in ws) + 26 * 3; x = 540 - tot / 2
        for i, w in enumerate(ws):
            wd = tw(w, fm); kword(ctx, w, fm, x + wd / 2, ry + 82, INK, t, (t_get + 0.05) if i < 1 else wt(w, 2 if w == 'the' else 1) - 0.05, 1, 0.3, 18); x += wd + 26
        fs = ('SerifI', 96); ws = ['symptom']; tot = sum(tw(w, fs) for w in ws) + 22 * 2; x = 540 - tot / 2
        for w in ws:
            wd = tw(w, fs); kword(ctx, w, fs, x + wd / 2, ry + 180, MAG, t, wt(w) - 0.06, 1, 0.34, 22, glow=(PINK, 10, 0.35)); x += wd + 22
    # keys
    ky = lerp(1240, 1380, up)
    for (ch_, kx, row) in KEYS:
        p = P(lt, 0.0 + 0.04 * KEYS.index((ch_, kx, row)), 0.3)
        if p <= 0: continue
        idx = prompt.lower().find(ch_) if len(ch_) == 1 and ch_ != 'v' else -1; pt = ct[idx] if idx >= 0 else (t_paste - 0.1 if ch_ == 'ctrl' else (t_paste - 0.02 if ch_ == 'v' else 99))
        press = 1 - 0.1 * math.sin(math.pi * clamp((t - pt + 0.02) / 0.16)) if pt - 0.02 <= t <= pt + 0.14 else 1
        y = ky + row * 142; k = back(p) * press
        ctx.save(); ctx.translate(kx, y); ctx.scale(k, k)
        glass(ctx, -56, -56, 112, 112, 28, ease(p * 2), tint=0.5 if press == 1 else 0.25)
        text(ctx, ch_, ('Regular', 46 if len(ch_) == 1 else 30), 0, -2, INK, ease(p * 2), 'cm'); ctx.restore()
    # hand
    if lt > 0.0 and t < t_get + 0.4:
        pts = []
        pts.append((t_paste - 0.16, 470 + 20, ky + 142 + 18)); pts.append((t_paste - 0.06, 610 + 20, ky + 142 + 18))
        for i, c in enumerate(prompt[:3]):
            kx, row = [(k_[1], k_[2]) for k_ in KEYS if k_[0] == c.lower()][0]
            pts.append((ct[i] - 0.06, kx + 20, ky + row * 142 + 18))
        pts.append((t_send - 0.05, 540 - 400 + 800 - 70 + 16, 880 + 50 + 20))
        hx, hy = 760, 1600
        prev = (lt, hx, hy)
        if t < pts[0][0]:
            k = eio(P(t, T2 - 0.05, max(0.05, pts[0][0] - T2 + 0.05))); hx, hy = lerp(860, pts[0][1], k), lerp(1650, pts[0][2], k)
        else:
            for j in range(len(pts)):
                if j == len(pts) - 1 or t < pts[j + 1][0]:
                    if j == len(pts) - 1: hx, hy = pts[j][1], pts[j][2]
                    else:
                        k = eio(P(t, pts[j][0] + 0.03, max(0.05, pts[j + 1][0] - pts[j][0] - 0.05))); hx, hy = lerp(pts[j][1], pts[j + 1][1], k), lerp(pts[j][2], pts[j + 1][2], k)
                    break
        ha = ease(P(lt, 0.0, 0.2)) * (1 - ease(P(t, t_get + 0.1, 0.3)))
        press = any(pt_ - 0.02 <= t <= pt_ + 0.1 for pt_, _, _ in pts[:5]) or (t_send - 0.02 <= t <= t_send + 0.1)
        blit(ctx, hand_surf(92), hx - 30, hy - 8, ha, 0.92 if press else 1.0)
    # label everyone else
    pe = P(t, wt('breaks') - 0.05, 0.3)
    if pe > 0: label(ctx, typed('breaks 2 other things', t, wt('breaks') - 0.05, 30), 540, 1140, 1, pe)

# ============ S3 PAIN (dark wireframe + roast) ============
def dark_bg(ctx, glow=1.0, style='bottom'):
    ctx.set_source_rgba(*hexc(DARK)); ctx.paint()
    if style == 'bottom':
        g = cairo.LinearGradient(0, 1050, 0, H); g.add_color_stop_rgba(0, 0.86, 0.15, 0.47, 0.0); g.add_color_stop_rgba(0.55, 0.86, 0.15, 0.47, 0.55 * glow)
        g.add_color_stop_rgba(1, 0.98, 0.55, 0.45, 0.95 * glow); ctx.set_source(g); ctx.paint()
    elif style == 'claude':
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.86, 0.15, 0.47, 0.95 * glow); g.add_color_stop_rgba(0.33, 0.10, 0.08, 0.10, 0.0)
        g.add_color_stop_rgba(0.7, 0.10, 0.08, 0.10, 0.0); g.add_color_stop_rgba(1, 0.98, 0.45, 0.35, 0.85 * glow); ctx.set_source(g); ctx.paint()
    elif style == 'diag':
        g = cairo.LinearGradient(0, 0, W * 0.6, H); g.add_color_stop_rgba(0, 0.97, 0.42, 0.30, 0.95 * glow); g.add_color_stop_rgba(0.28, 0.86, 0.15, 0.47, 0.25 * glow)
        g.add_color_stop_rgba(0.5, 0.1, 0.1, 0.12, 0.0); g.add_color_stop_rgba(0.82, 0.86, 0.15, 0.47, 0.25 * glow); g.add_color_stop_rgba(1, 0.99, 0.75, 0.75, 0.95 * glow)
        ctx.set_source(g); ctx.paint()

random.seed(4)
WIRE = []
for r in range(9):
    x = 130; row = []
    while x < 950:
        kind = random.random(); L = random.randint(70, 260)
        if kind < 0.18: row.append(('btn', x, 96, random.random() < 0.6)); x += 96 + 26
        else: row.append(('ln', x, min(L, 950 - x), random.random() < 0.28)); x += L + 24
    WIRE.append(row)
def s3(ctx, t):
    lt = t - T3; dark_bg(ctx, 0.9 + 0.1 * math.sin(t * 1.3))
    t_then = wt('then') - 0.05; t_half = wt('and') - 0.06; t_dont = wt('comes') - 0.05; t_work = wt('back') - 0.08
    wa = 1 - ease(P(t, t_then, 0.3))
    if wa > 0:
        for r, row in enumerate(WIRE):
            y = 150 + r * 44
            for kind, x, L, red in row:
                p = clamp((lt - 0.05 - r * 0.04 - (x - 130) / 2400) / 0.25)
                if p <= 0: continue
                col = (0.93, 0.28, 0.52) if red else (0.95, 0.95, 0.97)
                if kind == 'ln':
                    ctx.rectangle(x, y - 3, L * eout(p), 6); ctx.set_source_rgba(*col, 0.9 * wa); ctx.fill()
                else:
                    rr(ctx, x, y - 15, L, 30, 15); ctx.set_source_rgba(*col, 0.9 * wa * ease(p * 2)); ctx.set_line_width(3); ctx.stroke()
        mx = 520 + 260 * math.sin(lt * 1.25); my = 290 + 120 * math.sin(lt * 0.9 + 1.0)
        sprite(ctx, 'c_mag.png', mx, my, 190, -0.2, wa * ease(P(lt, 0.2, 0.3)))
    # label carried over: 'everyone else' -> 'and'
    la = 1 - ease(P(t, t_half, 0.2))
    if la > 0:
        label(ctx, 'breaks 2 other things', 540, 1140, la, 1.0)
    ha = (1 - ease(P(t, t_dont - 0.05, 0.2))) * wa
    if t >= t_half and ha > 0:
        kword(ctx, 'and the', ('Regular', 48), 540, 1010, WHITE, t, t_half, ha, 0.3, 16)
        kword(ctx, 'bug', ('SerifI', 170), 540, 1130, '#FFE4EF', t, wt('bug') - 0.06, ha, 0.36, 26, glow=('#FF8FB8', 18, 0.7))
    if t >= t_dont - 0.05 and wa > 0:
        pb = P(t, t_dont, 0.3); k = back(pb)
        bx, by = 540, 1110
        kword(ctx, 'Comes', ('Medium', 80), 330, by, '#FFB4A8' if t < t_work else WHITE, t, t_dont, wa, 0.3, 18)
        kword(ctx, 'back', ('Medium', 80), 725, by, WHITE, t, t_work + 0.04, wa, 0.3, 18)
        if pb > 0:
            ctx.save(); ctx.translate(bx, by); ctx.scale(k, k)
            ctx.rectangle(-55, -55, 110, 110); ctx.set_source_rgba(1, 1, 1, wa); ctx.fill(); handles(ctx, -55, -55, 110, 110, wa, WHITE, 13, 9)
            pw = P(t, t_work, 0.3)
            if pw > 0:
                kk = back(pw, 2.6); ctx.scale(kk, kk); ctx.new_path(); ctx.move_to(0, -30); ctx.line_to(32, 26); ctx.line_to(-32, 26); ctx.close_path()
                ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(8); ctx.set_source_rgba(*hexc(MAG, wa)); ctx.fill_preserve(); ctx.stroke()
                ctx.rectangle(-3.5, -10, 7, 20); ctx.set_source_rgba(1, 1, 1, wa); ctx.fill(); circle(ctx, 0, 18, 4); ctx.fill()
            ctx.restore()
    # roast card
    if t >= t_then:
        lab = typed('Then your team', t, t_then, 30) if t < wt('roasts') - 0.05 else typed('roasts you', t, wt('roasts') - 0.05, 30)
        col = INK if t < wt('roasts') - 0.05 else MAG
        label(ctx, lab, 540, 250, 1, P(t, t_then, 0.3), col, ('Regular', 42))
        pc = P(t, t_then + 0.05, 0.55); k = back(pc, 1.4); yoff = (1 - k) * 500
        pr_ = P(t, wt('roasts') - 0.04, 0.35); punch = 1 + 0.045 * math.sin(math.pi * pr_) + 0.025 * eio(P(t, wt('roasts'), 1.4))
        ctx.save(); ctx.translate(540, 800 + yoff); ctx.scale(punch, punch); ctx.translate(-540, -800)
        glass(ctx, 190, 400, 700, 820, 52, ease(pc * 2), dark=True)
        x, y, w, h = 225, 432, 630, 640
        draw_shadow(ctx, x, y, w, h, 40, 30, 0.35, ease(pc * 2))
        rr(ctx, x, y, w, h, 40); ctx.set_source(lin(0, y, 0, y + h, [(0, '#FFE1EC'), (0.5, '#FB8BB0'), (1, '#F4577F')], ease(pc * 2))); ctx.fill()
        rr(ctx, x + 1, y + 1, w - 2, h - 2, 40); ctx.set_source_rgba(1, 1, 1, 0.8 * ease(pc * 2)); ctx.set_line_width(3); ctx.stroke()
        coms = [('@lead_lena', 'prod is down again'), ('@qa_omar', 'the login bug is back'), ('@cto_kim', 'who merged this??'), ('@dev_raj', 'it worked on my machine')]
        for i, (u, c) in enumerate(coms):
            p = P(t, t_then + 0.25 + i * 0.32, 0.4)
            if p <= 0: continue
            kk = back(p, 2.2); ry = y + 90 + i * 145
            ctx.save(); ctx.translate(x + 70, ry); ctx.scale(kk, kk)
            circle(ctx, 0, 0, 36); ctx.set_source_rgba(1, 1, 1, ease(p * 2)); ctx.fill(); icon(ctx, 'user', 0, 0, 38, MAG, ease(p * 2))
            text(ctx, u, ('Medium', 22), 58, -36, '#7A1E44', ease(p * 2) * 0.85, 'lm')
            fw = tw(c, ('Medium', 31)); rr(ctx, 52, -14, fw + 44, 58, 29); ctx.set_source_rgba(1, 1, 1, ease(p * 2)); ctx.fill()
            text(ctx, c, ('Medium', 31), 74, 15, INK, ease(p * 2), 'lm')
            ctx.restore()
        for j, nm in enumerate(['Uptime', 'Sleep']):
            p = P(t, wt('roasts') - 0.1 + j * 0.15, 0.9)
            cx = 215 + j * 330; cy = 1095; cw_, ch_ = 310, 105
            rr(ctx, cx, cy, cw_, ch_, 22); ctx.set_source_rgba(1, 1, 1, 0.08 * ease(pc * 2)); ctx.fill()
            text(ctx, nm, ('Medium', 22), cx + 20, cy + 22, WHITE, 0.7 * ease(pc * 2), 'lm')
            if p > 0:
                pts = [(0, 0.15), (0.2, 0.3), (0.35, 0.22), (0.55, 0.55), (0.7, 0.5), (1.0, 0.92)] if j == 0 else [(0, 0.2), (0.25, 0.25), (0.4, 0.5), (0.6, 0.42), (0.8, 0.8), (1.0, 0.85)]
                ctx.new_path(); n = int(2 + p * 60)
                for q in range(n):
                    u_ = q / 60 * 1.0
                    if u_ > p: break
                    for a_ in range(len(pts) - 1):
                        if pts[a_][0] <= u_ <= pts[a_ + 1][0]:
                            kk = (u_ - pts[a_][0]) / (pts[a_ + 1][0] - pts[a_][0]); vy = lerp(pts[a_][1], pts[a_ + 1][1], kk); break
                    ctx.line_to(cx + 20 + u_ * (cw_ - 40), cy + 42 + vy * 50)
                ctx.set_source_rgba(1, 0.42, 0.55, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()

# ============ S4 REVEAL (lavender) ============
def s4(ctx, t):
    lt = t - T4; z = 0.93 + 0.05 * eio(lt / 4.5); set_cam('wist', z, 0, 0)
    paint_bg(ctx, 'wist', z, 0, 0)
    fl = 1 - ease(lt / 0.55)
    if fl > 0:
        paint_bg(ctx, 'wist', z, 0, 0, '_h', fl); ctx.set_source_rgba(1, 0.93, 0.97, 0.55 * fl); ctx.paint()
    t_six = wt('six') - 0.08
    s = 'So' if t < wt('i', 2) - 0.03 else typed('I built the', t, wt('i', 2) - 0.03, 30)
    if t >= wt('six') - 0.08: s = '6 steps'
    if t >= wt('copy') - 0.06: s = typed('copy paste', t, wt('copy') - 0.06, 32)
    if t >= wt('prompts') - 0.06: s = typed('prompts', t, wt('prompts') - 0.06, 32)
    label(ctx, s, 540, 240, 1, P(lt, 0.05, 0.3))
    # floating folders
    for i, (fx, fy, fs, rot, ph) in enumerate([(915, 520, 150, 0.32, 0), (170, 1390, 130, -0.25, 1.4)]):
        p = ease(P(t, wt('built') + i * 0.12, 0.5)); sprite(ctx, 'c_folder.png', fx, fy + 16 * math.sin(t * 1.5 + ph), fs * (0.5 + 0.5 * p), rot + 0.08 * math.sin(t + ph), p)
    pc = P(t, wt('built') - 0.02, 0.5); shrink = eio(P(t, t_six, 0.45))
    cx, cy = 540, 945
    orbit_on = t >= t_six
    if orbit_on:
        po = back(P(t, t_six, 0.6), 1.2); base = (t - t_six) * 1.6 + 0.6
        tiles = []
        for i in range(6):
            ang = base + i * math.pi / 3; dep = math.sin(ang)
            tx = cx + 345 * po * math.cos(ang); ty = cy + 170 * po * dep - 40 * po * math.cos(ang)
            tiles.append((dep, i, tx, ty))
        tiles.sort()
        def draw_tile(dep, i, tx, ty):
            sc = 0.78 + 0.3 * (dep + 1) / 2; a = ease(P(t, t_six + i * 0.03, 0.3))
            ctx.save(); ctx.translate(tx, ty); ctx.scale(sc, sc); glass(ctx, -66, -66, 132, 132, 30, a, tint=0.62)
            text(ctx, f'0{i + 1}', ('SerifI', 76), 0, -2, VIO, a, 'cm'); ctx.restore()
        for d in tiles:
            if d[0] < 0: draw_tile(*d)
    if pc > 0:
        k = back(pc, 1.4); sc = (0.82 + 0.18 * k) * lerp(1, 0.36, shrink)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
        glass(ctx, -390, -430, 780, 860, 64, ease(pc * 2), tint=0.4)
        sprite(ctx, 'c_folder.png', 0, -200, 330, 0, ease(P(t, wt('built') + 0.08, 0.4)))
        fs = ('SerifR', 176)
        for wd, yy, tt in [('Debug', 70, wt('debug') - 0.06), ('method', 230, wt('method') - 0.06)]:
            p = P(t, tt, 0.35)
            if p > 0:
                ctx.save(); ctx.translate(0, yy + (1 - eout(p)) * 30); ctx.scale(0.84, 1.0); text(ctx, wd, fs, 0, 0, VIO, ease(p * 2), 'cm'); ctx.restore()
        ctx.restore()
    if orbit_on:
        for d in tiles:
            if d[0] >= 0: draw_tile(*d)

# ============ S5 CLAUDE LIST (dark) ============
def s5(ctx, t):
    lt = t - T5; dark_bg(ctx, 1.0, 'claude')
    t_ten = wt('ten') - 0.1
    s = typed('Claude lists', t, T5 + 0.05, 30)
    if t >= t_ten: s = typed('10 suspects', t, t_ten, 34)
    if t >= wt('writes') - 0.06: s = typed('writes a failing test', t, wt('writes') - 0.06, 34)
    if t >= wt('then', 2) - 0.06: s = typed('then proves', t, wt('then', 2) - 0.06, 34)
    if t >= wt('fix', 2) - 0.1: s = typed('the fix', t, wt('fix', 2) - 0.1, 34)
    ly = lerp(240, 200, eio(P(t, t_ten, 0.4)))
    label(ctx, s, 540, ly, 1, P(lt, 0.0, 0.3))
    # Claude intro tile + wordmark
    ia = 1 - ease(P(t, t_ten - 0.05, 0.25))
    if ia > 0:
        p = P(lt, 0.08, 0.45); k = back(p, 2.0)
        ctx.save(); ctx.translate(540, 840); ctx.scale(k, k); tile(ctx, 0, 0, 170, WHITE, ia * ease(p * 2), 40)
        claude_spark(ctx, 0, 0, 52, CLA, ia * ease(p * 2), t); ctx.restore()
        pw = P(lt, 0.12, 0.35)
        if pw > 0:
            ctx.save(); ctx.translate(540, 1080 + (1 - eout(pw)) * 30); ctx.scale(0.88, 1.0)
            text(ctx, 'Claude', ('SerifR', 150), 0, 0, CLA, ia * ease(pw * 2), 'cm'); ctx.restore()
    if t >= t_ten - 0.05:
        pa = ease(P(t, t_ten, 0.35))
        pill_loader(ctx, 540, 320, 'Sleuthing', t, pa, dark=False)
        px, py, pw_, ph = 200, 430, 700, 990
        ctx.save(); ctx.translate(540, py + ph / 2); kk = back(P(t, t_ten, 0.45), 1.3); ctx.scale(0.9 + 0.1 * kk, 0.9 + 0.1 * kk); ctx.translate(-540, -(py + ph / 2))
        glass(ctx, px, py, pw_, ph, 44, pa, dark=True); ctx.restore()
        wave = ((t - t_ten) * 1.1) % 1.6 * 9 - 2
        for i in range(10):
            p = P(t, t_ten + 0.1 + i * 0.06, 0.3)
            if p <= 0: continue
            ry = py + 70 + i * 92; bulge = 1 + 0.14 * math.exp(-((i - wave) ** 2) / 1.6)
            ctx.save(); ctx.translate(640, ry); ctx.scale(bulge * (0.8 + 0.2 * back(p)), bulge); ctx.translate(120 * (1 - eout(p)), 0)
            a = ease(p * 2)
            rr(ctx, -260, -33, 78, 66, 10); ctx.set_source_rgba(*hexc(MAG, a)); ctx.fill()
            text(ctx, f'{i + 1:02d}', ('SerifI', 38), -221, 0, WHITE, a, 'cm')
            rr(ctx, -176, -33, 400, 66, 12); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
            ctx.new_path()
            for q in range(0, 61):
                u = q / 60; ctx.line_to(-150 + u * 290, 2 + 9 * math.sin(u * 22 + i * 1.7) * math.sin(u * 3.1))
            ctx.set_source_rgba(*hexc('#F472B6', a)); ctx.set_line_width(3.2); ctx.stroke()
            icon(ctx, 'search', 190, 0, 34, MAG, a, stroke=2.6)
            ctx.restore()
        for j, (nm, tt) in enumerate([('list-ordered', wt('suspects') - 0.1), ('flask-conical', wt('test') - 0.1), ('shield-check', wt('fix', 2) - 0.15)]):
            p = P(t, tt, 0.38)
            if p <= 0: continue
            k = back(p, 2.0); cx, cy = 150, 620 + j * 260
            ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); tile(ctx, 0, 0, 140, WHITE, ease(p * 2), 32, sh=0.4)
            icon(ctx, nm, 0, 0, 70, MAG, ease(p * 2), stroke=2.2); ctx.restore()
            check_badge(ctx, cx + 56, cy + 56, 22, 1, P(t, tt + 0.2, 0.3))

# ============ S6a BAD LIST (grid canvas) ============
BAD = [('Vague error', 'vague', 'triangle-alert', 805, 560), ('Random patches', 'random', 'bandage', 250, 430),
       ('New bugs', 'new', 'bug', 830, 1390), ('Hours of guessing', 'hours', 'hourglass', 265, 1300)]
def s6a(ctx, t):
    lt = t - T6; dark_bg(ctx, 1.0, 'diag')
    ctx.set_line_width(2)
    for x in (150, 930): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in (926, 994): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.set_source_rgba(1, 1, 1, 0.22); ctx.stroke()
    cur = ''
    for s, w, ic, ix, iy in BAD:
        if t >= wt(w) - 0.06: cur = typed(s, t, wt(w) - 0.06, 30)
    label(ctx, cur, 540, 960, 1, P(lt, 0.0, 0.3), MAG, ('Regular', 50), minw=420)
    for i in range(3):
        ph = (t * 3 - i * 0.35) % 1.0; a = 0.4 + 0.6 * math.sin(math.pi * ph)
        rr(ctx, 512 + i * 26 - 6, 878 - 6, 12, 12, 2); ctx.set_source_rgba(*hexc(MAG, a)); ctx.fill()
    for s, w, ic, ix, iy in BAD:
        p = P(t, wt(w) - 0.02, 0.4)
        if p <= 0: continue
        k = back(p, 2.4); fy = 10 * math.sin(t * 1.7 + ix)
        ctx.save(); ctx.translate(ix, iy + fy); ctx.rotate(0.12 * (1 - k)); ctx.scale(k, k)
        tile(ctx, 0, 0, 112, MAG, ease(p * 2), 16, sh=0.45); icon(ctx, ic, 0, 0, 58, WHITE, ease(p * 2), stroke=2.2); ctx.restore()

# ============ S6b GOOD LIST (node canvas pan) ============
GOOD = [('crosshair', 'The real', 'root cause', ('real', 1), 780), ('flask-conical', 'A test that', 'proves it', ('test', 2), 1000),
        ('shield-check', 'A fix that', 'stays fixed', ('fix', 3), 1220)]
def s6b(ctx, t):
    lt = t - T7
    k1 = eio(P(t, wt('real') - 0.25, 0.6)); k2 = eio(P(t, wt('one') - 0.3, 0.6))
    cam = 720 * k1 + 1010 * k2
    set_cam('wist', 1.25, 180 - cam * 0.2, 0)
    paint_bg(ctx, 'wist', 1.25, 180 - cam * 0.2, 0, '_h')
    ctx.set_source_rgba(0.30, 0.12, 0.62, 0.30); ctx.paint()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.25, 0.08, 0.5, 0.05); g.add_color_stop_rgba(1, 0.2, 0.05, 0.45, 0.35); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(-cam, 0)
    ctx.set_line_width(2)
    for x in (160, 920, 1300, 1880, 2560): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in (520, 1330): ctx.move_to(-200, y); ctx.line_to(3200, y)
    ctx.set_source_rgba(1, 1, 1, 0.38); ctx.stroke()
    # card
    pc = P(lt, 0.0, 0.45); k = back(pc, 1.3)
    ctx.save(); ctx.translate(540, 935); ctx.scale(0.9 + 0.1 * k, 0.9 + 0.1 * k)
    draw_shadow(ctx, -325, -375, 650, 750, 12, 30, 0.22, ease(pc * 2))
    rr(ctx, -325, -375, 650, 750, 12); ctx.set_source_rgba(1, 1, 1, ease(pc * 2)); ctx.fill()
    sprite(ctx, 'c_folder.png', 0, -170, 270, 0, ease(pc * 2))
    for wd, yy in [('Debug', 60), ('method', 210)]:
        ctx.save(); ctx.translate(0, yy); ctx.scale(0.84, 1.0); text(ctx, wd, ('SerifR', 160), 0, 0, VIO, ease(pc * 2), 'cm'); ctx.restore()
    ctx.restore()
    for ix, iy, d in [(150, 410, 0.15), (835, 1400, 0.3)]:
        p = P(lt, d, 0.35)
        if p > 0:
            kk = back(p, 2.2); ctx.save(); ctx.translate(ix, iy); ctx.scale(kk, kk); tile(ctx, 0, 0, 84, VIO, ease(p * 2), 8, sh=0.25)
            text(ctx, '?', ('SemiBold', 54), 0, -2, WHITE, ease(p * 2), 'cm'); ctx.restore()
    # nodes
    for j, (ic, l1, l2, (w, n), ny) in enumerate(GOOD):
        tt = wt(w, n) - 0.15; p = P(t, tt, 0.45)
        if p <= 0: continue
        py_ = 760 + j * 46; px_ = 865
        rr(ctx, px_ - 2, py_ - 11, 22, 22, 3); ctx.set_source_rgba(*hexc(VIO, 1)); ctx.fill()
        nx = 1440; ex = nx - 74
        ctx.new_path(); n_ = 60; e = eout(p)
        for q in range(n_ + 1):
            u = q / n_ * e; bx = (1 - u) ** 3 * (px_ + 20) + 3 * (1 - u) ** 2 * u * (1150) + 3 * (1 - u) * u ** 2 * (1180) + u ** 3 * ex
            by = (1 - u) ** 3 * py_ + 3 * (1 - u) ** 2 * u * py_ + 3 * (1 - u) * u ** 2 * ny + u ** 3 * ny
            ctx.line_to(bx, by)
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(3.5); ctx.stroke()
        pn = P(t, tt + 0.3, 0.4)
        if pn > 0:
            kk = back(pn, 2.2)
            ctx.rectangle(ex - 9, ny - 9, 18, 18); ctx.set_source_rgba(1, 1, 1, ease(pn * 2)); ctx.fill()
            ctx.save(); ctx.translate(nx, ny); ctx.scale(kk, kk); tile(ctx, 0, 0, 120, VIO, ease(pn * 2), 12, sh=0.3)
            icon(ctx, ic, 0, 0, 62, WHITE, ease(pn * 2), stroke=2.2); ctx.restore()
            nxt = GOOD[j + 1][3] if j + 1 < len(GOOD) else ('one', 1)
            la = ease(P(t, tt + 0.35, 0.3)) * (1 - ease(P(t, wt(*nxt) - 0.2, 0.2)))
            if la > 0:
                for ln, yy, cc in [(l1, ny + 112, WHITE), (l2, ny + 166, '#F0E6FF')]:
                    blit(ctx, glow_surf(ln, ('SemiBold', 46), '#2A0B5C', 10, 0.55), nx, yy, la, 1.0, 'cm')
                    text(ctx, ln, ('SemiBold', 46), nx, yy, cc, la, 'cm')
    # big closer
    bx0 = 1960
    if t >= wt('one') - 0.1:
        kword(ctx, 'ONE', ('Black', 190), bx0 + 380, 820, WHITE, t, wt('one') - 0.05, 1, 0.35, 30)
        kword(ctx, 'FIX,', ('ExtraBold', 132), bx0 + 380, 975, '#FDBA74', t, wt('fix', 4) - 0.05, 1, 0.35, 30, glow=('#7C2D12', 12, 0.35))
        kword(ctx, 'NOT', ('Black', 190), bx0 + 210, 1150, WHITE, t, wt('not') - 0.05, 1, 0.35, 30)
        kword(ctx, 'FIVE', ('Black', 132), bx0 + 230, 1310, WHITE, t, wt('five') - 0.05, 1, 0.35, 30)
        for (qx, qy, tt, kind) in [(bx0 + 590, 700, wt('one'), 'v'), (bx0 + 10, 1060, wt('not'), 'x')]:
            p = P(t, tt + 0.1, 0.3)
            if p <= 0: continue
            kk = back(p, 2.4); ctx.save(); ctx.translate(qx, qy); ctx.scale(kk, kk)
            rr(ctx, -20, -20, 40, 40, 6); ctx.set_source_rgba(*hexc(VIO if kind == 'v' else WHITE, ease(p * 2))); ctx.fill()
            ctx.set_line_width(4.5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(WHITE if kind == 'v' else VIO, ease(p * 2)))
            if kind == 'v': ctx.move_to(-9, 0); ctx.line_to(-2, 8); ctx.line_to(10, -8)
            else: ctx.move_to(-8, -8); ctx.line_to(8, 8); ctx.move_to(8, -8); ctx.line_to(-8, 8)
            ctx.stroke(); ctx.restore()
        p = P(t, wt('one') + 0.2, 0.35)
        if p > 0:
            kk = back(p, 2.2); ctx.save(); ctx.translate(bx0 + 660, 520); ctx.scale(kk, kk); tile(ctx, 0, 0, 96, VIO, ease(p * 2), 16, sh=0.3)
            icon(ctx, 'list-checks', 0, 0, 52, WHITE, ease(p * 2)); ctx.restore()
    ctx.restore()

# ============ S7 CTA (braces + input bar) ============
URL1 = 'gopickstack.com'; URL2 = '/reels/debug'
def s7(ctx, t):
    lt = t - T8; ctx.set_source_rgba(*hexc('#1C1C20')); ctx.paint()
    g = rad(540, 960, 50, 900, [(0, '#2A1F33', 1.0), (1, '#1C1C20', 0.0)]); ctx.set_source(g); ctx.paint()
    tc = wt('comment') - 0.08; tg = wt('or') - 0.08
    ba = ease(P(lt, 0.15, 0.3))
    bw = 360 if t < tc else 380
    text(ctx, '{', ('Regular', 96), 540 - 430, 958, WHITE, ba, 'cm'); text(ctx, '}', ('Regular', 96), 540 + 430, 958, WHITE, ba, 'cm')
    # phase A
    aa = 1 - ease(P(t, tc - 0.05, 0.18))
    if aa > 0:
        kword(ctx, 'It works for', ('Regular', 50), 540, 925, WHITE, t, wt('works') - 0.1, aa, 0.3, 14)
        kword(ctx, 'any codebase', ('SemiBold', 58), 540, 997, MAG, t, wt('any') - 0.06, aa, 0.3, 14)
    if t >= tc - 0.05:
        ca = 1 - ease(P(t, tg - 0.05, 0.25))
        kword(ctx, 'COMMENT', ('Regular', 84), 540, 850, MAG, t, tc, ca, 0.3, 14)
        pb = P(t, tc + 0.08, 0.3); k = eout(pb)
        bwid = lerp(680, 820, eio(P(t, tg, 0.3))); x = 540 - bwid / 2 * k
        if pb > 0:
            ctx.rectangle(x, 922, bwid * k, 76); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            if pb < 1:
                gx = x + bwid * k - 30; ctx.rectangle(gx, 930, 30, 60); ctx.set_source_rgba(*hexc(ORA, 0.9)); ctx.fill()
                ctx.rectangle(gx + 12, 912, 22, 22); ctx.set_source_rgba(*hexc(MAG, 0.8)); ctx.fill()
        if t < tg:
            if pb >= 1: text(ctx, 'DEBUG', ('Medium', 54), 540, 962, MAG, 1, 'cm')
        else:
            s = typed(URL1 + URL2, t, tg + 0.1, 30); s1_ = s[:len(URL1)]; s2_ = s[len(URL1):]
            f = ('Regular', 46); wfull = tw(URL1 + URL2, f); x0 = 540 - wfull / 2
            text(ctx, s1_, f, x0, 962, '#16101F', 1, 'lm')
            if s2_: text(ctx, s2_, f, x0 + tw(URL1, f), 962, MAG, 1, 'lm')
            if int(t * 3) % 2 == 0 or len(s) < len(URL1 + URL2):
                cx_ = x0 + tw(s, f) + 4 if s else x0; ctx.rectangle(cx_, 938, 3, 48); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
        if ca > 0:
            kword(ctx, "and I'll send you", ('Regular', 46), 540, 1065, WHITE, t, wt('send') - 0.25, ca, 0.3, 12)
            f1 = ('Regular', 46); f2 = ('SemiBold', 46); w1 = tw('all 6 prompts', f1); w2 = tw('FOR FREE', f2); x0 = 540 - (w1 + 16 + w2) / 2
            kword(ctx, 'all 6 prompts', f1, x0 + w1 / 2, 1125, WHITE, t, wt('prompts', 2) - 0.2, ca, 0.3, 12)
            kword(ctx, 'FOR FREE', f2, x0 + w1 + 16 + w2 / 2, 1125, MAG, t, wt('free') - 0.12, ca, 0.3, 12)
    text(ctx, '@shadabdo.ai', ('Medium', 34), 540, 1770, WHITE, 0.55 * ease(P(lt, 0.6, 0.5)), 'cm')
    # glitch intro
    if lt < 0.4:
        rnd = random.Random(int(t * 30))
        for i in range(7):
            s_ = rnd.choice([40, 70, 110, 160]); gx = rnd.randint(80, 900); gy = rnd.randint(500, 1400)
            ctx.rectangle(gx, gy, s_, s_); ctx.set_source_rgba(1, 1, 1, 0.95 * (1 - lt / 0.4)); ctx.fill()

# ============ master ============
def draw(ctx, t):
    if t < T2: s1(ctx, t)
    elif t < T3: s2(ctx, t)
    elif t < T4: s3(ctx, t)
    elif t < T5: s4(ctx, t)
    elif t < T6: s5(ctx, t)
    elif t < T7 - 0.3: s6a(ctx, t)
    elif t < T7 + 0.05:
        k = eio((t - (T7 - 0.3)) / 0.35)
        ctx.save(); ctx.translate(-W * k, 0); s6a(ctx, t); ctx.restore()
        ctx.save(); ctx.translate(W * (1 - k), 0); s6b(ctx, t); ctx.restore()
    elif t < T8: s6b(ctx, t)
    else: s7(ctx, t)
    cloud_wipe(ctx, t)
    # scene-cut punch: quick white flash on hard cuts
    for tc in (T3, T5, T6):
        d = t - tc
        if 0 <= d < 0.12: ctx.set_source_rgba(1, 1, 1, 0.22 * (1 - d / 0.12)); ctx.paint()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'info':
        print('DUR', DUR, 'T', [round(x, 2) for x in (T2, T3, T4, T5, T6, T7, T8)])
    elif cmd == 'still':
        ts = [float(x) for x in sys.argv[2].split(',')]; out = sys.argv[3]
        ims = [still(draw, tt, '/tmp/_s.jpg', 0.3) for tt in ts]
        cols = 6; rows = (len(ims) + cols - 1) // cols; w, h = ims[0].size
        sheet = Image.new('RGB', (cols * w, rows * h), (0, 0, 0))
        for i, im in enumerate(ims):
            d = ImageDraw.Draw(im); d.rectangle((0, 0, 70, 24), fill=(0, 0, 0)); d.text((4, 4), f'{ts[i]:.1f}', fill=(255, 255, 0))
            sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet.save(out, quality=85)
    elif cmd == 'chunk':
        a, b = int(sys.argv[2]), int(sys.argv[3]); render(draw, DUR, f'/home/user/s8/work/v_{a:05d}.mp4', a, b)
