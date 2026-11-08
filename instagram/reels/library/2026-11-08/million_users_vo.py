import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *

DUR = 31.4
L = [
 (0.26, 2.75, "How long did it take to hit 1 million users?"), (3.14, 4.84, "Netflix took 3.5 years."),
 (5.15, 6.34, "Twitter, 2 years."), (6.75, 8.13, "Facebook, 10 months."), (8.37, 9.96, "Spotify, 5 months."),
 (10.22, 11.73, "Instagram, 2.5 months."), (12.25, 13.69, "Then ChatGPT showed up."), (14.25, 15.29, "5 days."),
 (15.50, 18.12, "That's 255x faster than Netflix."), (18.51, 20.42, "Fair warning, these count different things."),
 (20.71, 22.20, "Netflix needed paying subscribers."), (22.30, 23.97, "Instagram counted downloads."),
 (24.45, 25.81, "Only Threads moved faster."), (26.06, 28.22, "And Threads had Instagram's users ready to go."),
 (28.84, 30.47, "Send this to a friend who still hasn't tried it."),
]
CAP = Captions(L, size=68, base=INK, hi=(0x6D, 0x28, 0xD9))
bg = BG((255, 255, 255), False, ('openai',), 0.035)

def T(s, size, c=INK, w=800): return text_img(s, F('tight', size, w), c)
def lab(s, size=30, c=GREY, w=600): return text_img(s, F('inter', size, w), c)
def headline():
    f = F('tight', 84, 800); sp = f.getlength(' '); items = []
    sps = [text_img(w_, f, INK) for w_ in ['How', 'long', 'it', 'took']]
    tw = sum(s.width - 12 for s in sps) + sp * 3; x = -tw / 2
    for s in sps: items.append((s, x + (s.width - 12) / 2, -50)); x += s.width - 12 + sp
    sps2 = [text_img(w_, f, INK) for w_ in ['to', 'hit']]; gfull = text_img('1 million users', f, G_LIGHT)
    tw2 = sum(s.width - 12 for s in sps2) + sp * 2 + gfull.width - 12; x = -tw2 / 2
    for s in sps2: items.append((s, x + (s.width - 12) / 2, 50)); x += s.width - 12 + sp
    gx = 6
    for w_ in '1 million users'.split(' '):
        ww = f.getlength(w_); crop = gfull.crop((int(gx) - 6, 0, int(gx + ww) + 6, gfull.height))
        items.append((crop, x + (gx - 6) + crop.width / 2 - 6, 50)); gx += ww + sp
    return items
HL = headline()
ROWS = [('Netflix', '1999', 1278, lambda p: f'{3.5 * p:.1f} years'), ('Twitter', '2006', 730, lambda p: f'{2 * p:.1f} years' if p < 1 else '2 years'),
        ('Facebook', '2004', 304, lambda p: f'{int(round(10 * p))} months'), ('Spotify', '2008', 152, lambda p: f'{int(round(5 * p))} months'),
        ('Instagram', '2010', 76, lambda p: f'{2.5 * p:.1f} months'), ('ChatGPT', '2022', 5, lambda p: f'{int(round(5 * p))} days')]
T_ROW = [3.14, 5.15, 6.75, 8.37, 10.22, 12.25]; T_HI = 14.25; T_CALL = 15.5; T_CAV = 18.4; T_THR = 24.4; T_END = 28.7
Y0, RH, X0, X1 = 600, 120, 90, 990; BARW = X1 - X0
fN = F('tight', 50, 700); fY = F('inter', 28, 500); fT = F('tight', 50, 800)
NAME = [text_img(n, fN, INK) for n, *_ in ROWS]; YEAR = [text_img(y, fY, (150, 150, 158)) for _, y, *_ in ROWS]
TRACK = rrect(BARW, 20, 10, (238, 238, 243, 255)); OAI = logo('openai', 46)
_tc = {}
def tsp(s, grad=False):
    if (s, grad) not in _tc: _tc[(s, grad)] = text_img(s, fT, G_LIGHT if grad else INK)
    return _tc[(s, grad)]
BAR_G = grad_img(BARW, 20, G_LIGHT)
def bar(w, grad):
    w = max(8, int(w)); m = rrect(w, 20, 10, (255, 255, 255, 255))
    im = BAR_G.crop((0, 0, w, 20)).copy() if grad else Image.new('RGBA', (w, 20), INK + (255,)); im.putalpha(m.getchannel('A')); return im
def ring(w, h):
    m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((3, 3, w * 2 - 4, h * 2 - 4), 56, outline=255, width=10)
    g = grad_img(w, h, G_LIGHT); g.putalpha(m.resize((w, h), Image.LANCZOS)); return g
RING = ring(960, 118)
QM = T('?', 56, (0xC0, 0x26, 0xD3))
def callout():
    w, h = 880, 520; c = rrect(w, h, 48, (255, 255, 255, 255), outline=(232, 232, 238, 255), ow=2)
    big = text_img('255x', F('tight', 240, 900), G_LIGHT); l1 = T('faster than Netflix', 58); l2 = lab('5 days vs 3.5 years', 36, GREY, 500)
    c.alpha_composite(big, ((w - big.width) // 2, 40)); c.alpha_composite(l1, ((w - l1.width) // 2, 320)); c.alpha_composite(l2, ((w - l2.width) // 2, 410))
    return shadowed(c, 40, 0.16, 20)
CALL = callout()
def chip(txt, fg, bg, size=28, icon=None):
    tx = lab(txt, size, fg, 700); ex = 0 if icon is None else icon.width + 10
    c = rrect(tx.width + 36 + ex, tx.height + 14, (tx.height + 14) // 2, bg + (255,))
    if icon is not None: c.alpha_composite(icon, (16, (c.height - icon.height) // 2))
    c.alpha_composite(tx, (18 + ex, 7)); return c
def warn_icon(s=34):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    d.polygon([(s // 2 * k, 2 * k), ((s - 2) * k, (s - 3) * k), (2 * k, (s - 3) * k)], fill=(0xEA, 0x58, 0x0C))
    d.rectangle(((s // 2 - 2) * k, 11 * k, (s // 2 + 2) * k, 22 * k), fill='white'); d.ellipse(((s // 2 - 2) * k, 25 * k, (s // 2 + 2) * k, 29 * k), fill='white')
    return im.resize((s, s), Image.LANCZOS)
WARN = chip('Fair warning: different counts', (0x9A, 0x34, 0x12), (0xFF, 0xED, 0xD5), 32, warn_icon())
TAG_N = chip('paid subscribers', (0x6D, 0x28, 0xD9), (0xF1, 0xEA, 0xFE)); TAG_I = chip('app downloads', (0x6D, 0x28, 0xD9), (0xF1, 0xEA, 0xFE))
def thr_card():
    w, h = 880, 560; c = rrect(w, h, 48, (255, 255, 255, 255), outline=(232, 232, 238, 255), ow=2)
    a = T('Threads · 2023', 54); b = text_img('~1 hour', F('tight', 200, 900), INK); cc = lab("It had Instagram's users ready to go", 34, GREY, 500)
    c.alpha_composite(a, ((w - a.width) // 2, 40)); c.alpha_composite(b, ((w - b.width) // 2, 120)); c.alpha_composite(cc, ((w - cc.width) // 2, 370))
    i1 = chip('Instagram users', INK, (240, 240, 245), 30); i2 = chip('Threads', (255, 255, 255), INK, 30)
    c.alpha_composite(i1, (w // 2 - i1.width - 50, 450)); c.alpha_composite(i2, (w // 2 + 50, 450))
    d = ImageDraw.Draw(c); d.line((w // 2 - 36, 472, w // 2 + 30, 472), fill=(0xC0, 0x26, 0xD3), width=6); d.polygon([(w // 2 + 30, 462), (w // 2 + 44, 472), (w // 2 + 30, 482)], fill=(0xC0, 0x26, 0xD3))
    return shadowed(c, 40, 0.16, 20)
THR = thr_card()
def plane(s=200):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    pts = [(14, 96), (186, 18), (120, 186), (92, 118)]
    d.line([(x * k, y * k) for x, y in pts + [pts[0]]], fill=INK, width=12 * k, joint='curve'); d.line([(92 * k, 118 * k), (186 * k, 18 * k)], fill=INK, width=10 * k)
    return im.resize((s, s), Image.LANCZOS)
PLANE = plane()
E1 = T('Send this to a friend', 76); E2 = text_img("who still hasn't tried it.", F('tight', 76, 800), G_LIGHT)
SRC = lab('Source: Statista', 26, (140, 140, 148), 500); FOOT = text_img('@shadabdoai', F('inter', 30, 500), GREY)

def draw(t):
    fr = bg.draw(t)
    endp = eo3(prog(t, T_END, 0.4))
    dim_call = eo3(prog(t, T_CALL - 0.1, 0.4)) * (1 - eo3(prog(t, T_CAV - 0.1, 0.4)))
    dim_thr = eo3(prog(t, T_THR, 0.4))
    dim = (1 - 0.82 * max(dim_call, dim_thr)) * (1 - endp)
    for i, (sp, x, y) in enumerate(HL):
        p = prog(t, 0.02 + i * 0.065, 0.3)
        place(fr, sp, W / 2 + x, 390 + y + (1 - eo3(p)) * 40, eo3(p) * dim, 0.55 + 0.45 * eback(p))
    for i, (n, yr, days, fmt) in enumerate(ROWS):
        p = prog(t, T_ROW[i], 0.45)
        if p <= 0: continue
        y = Y0 + i * RH; dx = (1 - eo5(p)) * 120; a = eo3(p) * (dim if i < 5 else (1 - 0.82 * dim_thr) * (1 - endp))
        place(fr, NAME[i], X0 - 6 + dx, y, a, anchor='lc'); nx = X0 - 6 + NAME[i].width - 6 + dx
        if i == 5: place(fr, OAI, nx + 30, y + 2, a); nx += 56
        place(fr, YEAR[i], nx + 6, y + 6, a, anchor='lc')
        place(fr, TRACK, X0 + dx, y + 52, a * 0.9, anchor='lc')
        tb = T_ROW[i] + 0.15 if i < 5 else T_HI
        pb = eo3(prog(t, tb, 0.85 if i < 5 else 0.3))
        if pb > 0: place(fr, bar(BARW * days / 1278 * pb, i == 5), X0 + dx, y + 52, a, anchor='lc')
        if i == 5 and t < T_HI:
            place(fr, QM, X1 - 20 + dx, y - 2, a, 1 + 0.03 * math.sin(t * 5), anchor='rc')
        elif pb > 0:
            sc = 1 + 0.25 * math.sin(math.pi * prog(t, T_HI, 0.5)) if i == 5 else 1
            place(fr, tsp(fmt(min(1, pb)), i == 5), X1 + 6 + dx, y - 2, a, sc, anchor='rc')
        if i == 0:
            al, sc, pp = pop(t, 20.71, 0.4)
            if pp > 0: place(fr, TAG_N, 500, y, al * a, sc, anchor='lc')
        if i == 4:
            al, sc, pp = pop(t, 22.3, 0.4)
            if pp > 0: place(fr, TAG_I, 440, y, al * a, sc, anchor='lc')
    ph = prog(t, T_HI, 0.35)
    if ph > 0: place(fr, RING, W / 2, Y0 + 5 * RH + 20, eo3(ph) * (1 - 0.8 * dim_call) * (1 - endp) * (1 - 0.8 * dim_thr), 1.06 - 0.06 * eback(ph))
    burst(fr, t, T_HI + 0.05, X1 - 80, Y0 + 5 * RH, 34, seed=4)
    place(fr, SRC, X0, 1300, eo3(prog(t, 3.4, 0.5)) * (1 - endp), anchor='lc')
    pc = prog(t, T_CALL, 0.55); pco = eo3(prog(t, T_CAV - 0.1, 0.35))
    if pc > 0 and pco < 1: place(fr, CALL, W / 2, 880 + (1 - eo5(pc)) * 260 + pco * 200, eo3(pc) * (1 - pco), 0.85 + 0.15 * eback(pc, 1.4))
    burst(fr, t, T_CALL + 0.3, W / 2, 760, 44, seed=6)
    al, sc, pw = pop(t, 18.51, 0.4)
    if pw > 0: place(fr, WARN, W / 2, 520, al * (1 - eo3(prog(t, T_THR, 0.3))), sc)
    pt = prog(t, T_THR + 0.05, 0.5); pto = eo3(prog(t, T_END - 0.1, 0.35))
    if pt > 0 and pto < 1: place(fr, THR, W / 2, 860 + (1 - eo5(pt)) * 260, eo3(pt) * (1 - pto), 0.85 + 0.15 * eback(pt, 1.4))
    if endp > 0:
        q = prog(t, T_END + 0.1, 1.2)
        place(fr, PLANE, lerp(300, 620, eo3(q)), lerp(820, 720, eo3(q)) + math.sin(q * 6) * 12, eo3(prog(t, T_END + 0.1, 0.3)), 0.7 + 0.3 * eback(prog(t, T_END + 0.1, 0.45)), rot=lerp(-10, 6, q))
        al, sc, _ = pop(t, T_END + 0.25, 0.45); place(fr, E1, W / 2, 1000, al, sc)
        al, sc, _ = pop(t, T_END + 0.45, 0.45); place(fr, E2, W / 2, 1090, al, sc)
    if t < T_END: CAP.draw(fr, t, W / 2, 1385)
    place(fr, FOOT, W / 2, 1565, 0.9)
    progress(fr, t, DUR, G_LIGHT, track=(238, 238, 244))
    z = 1 + 0.02 * eio(prog(t, 0, T_CALL)) + punch(t, [3.14, T_HI, T_CALL, 20.71, 22.3, T_THR + 0.1, T_END + 0.25], 0.035)
    return cam(fr, z, W / 2, 900)

def audio():
    m = Mix(DUR)
    m.add_file(os.path.join(A, 'bed_mcp_long.wav'), 0.0, 0.11, fade_out=1.2)
    m.add_file(os.path.join(A, 'vo2_users.wav'), 0.0, 1.0)
    for i in range(len(HL)): m.add(0.02 + i * 0.065, sfx_pop(760 + i * 25, 380), 0.12)
    for i, tr in enumerate(T_ROW[:5]):
        m.add(tr - 0.05, sfx_whoosh(0.3, i), 0.18)
        for k in range(7): m.add(tr + 0.15 + k * 0.11, sfx_tick(1700 + k * 40), 0.14)
    m.add(T_HI, sfx_chime(), 0.35); m.add(T_CALL, sfx_boom(), 0.5)
    for tk in [20.71, 22.3, 18.51]: m.add(tk, sfx_pop(620, 300), 0.15)
    m.add(T_THR, sfx_whoosh(0.4, 9), 0.2); m.add(T_END, sfx_whoosh(0.5, 11, 0.02, 0.35), 0.25)
    return m.save(os.path.join(A, 'r1b_mix.wav'))

if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs(PREV, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]: still('r1b', tt, draw)
    else:
        render('reel1_million_users_vo', DUR, draw, audio())
