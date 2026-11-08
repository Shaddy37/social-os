import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *

DUR = 50.6
L = [
 (0.28, 2.01, "Three AI drops from this week."), (2.34, 3.20, "Here's what they mean for you."),
 (4.33, 4.68, "One."), (5.11, 7.27, "OpenAI shipped GPT-6 Cyber."), (7.58, 8.66, "It hunts security bugs."),
 (9.54, 12.00, "It scored 48.5% on ExploitGym."), (12.53, 14.02, "The last version scored 32."),
 (14.90, 18.54, "OpenAI says it flagged 948 possible issues in the Linux kernel."), (19.38, 21.31, "And 81 new bugs in Firefox."),
 (21.86, 23.81, "Right now, only approved security teams get it."),
 (24.84, 25.02, "Two."), (25.53, 27.68, "Thinking Machines launched Inkling_2_Small."), (28.32, 30.38, "594 billion parameters."),
 (30.70, 32.79, "But only 17 billion switch on at a time."), (33.62, 36.07, "It costs 30 cents per million input tokens."),
 (36.48, 37.82, "And open weights are promised."),
 (38.65, 38.92, "Three."), (39.47, 42.03, "NVIDIA released four open Cosmos_3 models."),
 (42.56, 44.85, "They simulate cameras, LiDAR and robot arms,"), (44.90, 47.31, "so machines can practice before the real world."),
 (48.08, 49.60, "So which one are you trying first?"),
]
CAP = Captions(L, size=68, base=TPRI, hi=(0xFB, 0x92, 0x3C))
bg = BG(NAVY, True, ('openai',), 0.035)
WIPES = [3.95, 24.35, 38.2, 47.7]
def scene(t):
    s = 0
    for i, w_ in enumerate(WIPES):
        if t >= w_ + 0.25: s = i + 1
    return s
def T(s, size, c=TPRI, w=800): return text_img(s, F('tight', size, w), c)
def lab(s, size=32, c=TSEC, w=600): return text_img(s, F('inter', size, w), c)
def panel(w, h, fill=SURF1): return rrect(w, h, 30, fill + (255,), outline=BORDER + (255,), ow=2)
def chip(txt, fg=TSEC, bg=SURF2, size=30, icon=None):
    tx = lab(txt, size, fg)
    extra = 0 if icon is None else icon.width + 12
    c = rrect(tx.width + 40 + extra, tx.height + 20, (tx.height + 20) // 2, bg + (255,), outline=BORDER + (255,), ow=2)
    if icon is not None: c.alpha_composite(icon, (20, (c.height - icon.height) // 2))
    c.alpha_composite(tx, (20 + extra, 10)); return c
def num_circle(n, d=64):
    c = circle(d, ORANGE + (255,)); tx = T(str(n), int(d * 0.6), NAVY); c.alpha_composite(tx, ((d - tx.width) // 2, (d - tx.height) // 2)); return c
def header(num, name, lg=None):
    parts = [num_circle(num)] + ([logo(lg, 52, TPRI)] if lg else []) + [lab(name, 40)]
    w = sum(p.width for p in parts) + 18 * (len(parts) - 1); h = max(p.height for p in parts)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); x = 0
    for p in parts: out.alpha_composite(p, (x, (h - p.height) // 2)); x += p.width + 18
    return out
def lock_icon(s=34, col=ORANGE, open_=False):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    d.rounded_rectangle((4 * k, 15 * k, (s - 4) * k, (s - 1) * k), 4 * k, fill=col)
    if open_: d.arc((8 * k, 2 * k, (s - 8) * k, 26 * k), 180, 330, fill=col, width=4 * k)
    else: d.arc((8 * k, 2 * k, (s - 8) * k, 26 * k), 180, 360, fill=col, width=4 * k)
    return im.resize((s, s), Image.LANCZOS)
def src(s): return lab(s, 26, TMUTE, 500)
EYE = lab('AI this week · Nov 2 to 8', 34)
PON = rrect(70, 10, 5, ORANGE + (255,)); POFF = rrect(70, 10, 5, RAIL + (255,))

# S0 hook
HK1 = text_img('3 AI drops', F('tight', 128, 900), G_DARK); HK2 = T('from this week', 92); HK3 = lab('and what they mean for you', 40, TBODY, 500)
def prevchip(n, name):
    c = panel(300, 120); nc = num_circle(n, 56); c.alpha_composite(nc, (22, 32)); tx = lab(name, 30, TPRI); c.alpha_composite(tx, (92, (120 - tx.height) // 2)); return c
PCH = [prevchip(1, 'OpenAI'), prevchip(2, 'Thinking M.'), prevchip(3, 'NVIDIA')]
def s0(fr, t, a):
    al, sc, _ = pop(t, 0.0, 0.3); place(fr, HK1, W / 2, 640, al * a, 1.06 - 0.06 * eo5(prog(t, 0, 0.3)))
    al, sc, _ = pop(t, 0.3, 0.35); place(fr, HK2, W / 2, 770, al * a, sc)
    al, sc, _ = pop(t, 2.34, 0.35); place(fr, HK3, W / 2, 860, al * a)
    for i, c in enumerate(PCH):
        al, sc, p = pop(t, 2.5 + i * 0.22, 0.4)
        if p > 0: place(fr, c, 205 + i * 335, 1060, al * a, sc)

# S1 GPT-6 Cyber
H1 = header(1, 'OpenAI', 'openai'); TI1 = T('GPT-6 Cyber', 112); SU1 = lab('Hunts security bugs', 42, TBODY, 500)
SRC1 = src('Sources: OpenAI, TechCrunch · Nov 5, 2026')
P1 = panel(940, 340); P1T = lab('ExploitGym score', 32)
B1N = T('GPT-6 Cyber', 40, TPRI, 700); B2N = T('GPT-5.6 Cyber', 40, TSEC, 700)
BW = 820; BG1 = grad_img(BW, 30, G_DARK); TRK = rrect(BW, 30, 15, INSET + (255,))
def bar(w, grad):
    w = max(10, int(w)); m = rrect(w, 30, 15, (255, 255, 255, 255))
    im = BG1.crop((0, 0, w, 30)).copy() if grad else Image.new('RGBA', (w, 30), RAIL + (255,)); im.putalpha(m.getchannel('A')); return im
_v = {}
def val(s, c, size=52):
    k = (s, c, size)
    if k not in _v: _v[k] = T(s, size, c)
    return _v[k]
TILE = panel(455, 300)
L948a = lab('possible issues', 32, TSEC); L948b = lab('Linux kernel', 34, TPRI, 700)
L81a = lab('new bugs', 32, TSEC); L81b = lab('Firefox', 34, TPRI, 700)
LOCKC = chip('Approved security teams only', ORANGE, (0x3A, 0x21, 0x10), 32, lock_icon(30))
def s1(fr, t, a):
    al, sc, _ = pop(t, 4.33, 0.4); place(fr, H1, 70, 460, al * a, anchor='lc')
    al, sc, _ = pop(t, 5.11, 0.45); place(fr, TI1, 64, 580, al * a, sc, anchor='lc')
    al, sc, _ = pop(t, 7.58, 0.4); place(fr, SU1, 68, 685, al * a, anchor='lc')
    place(fr, SRC1, 70, 1250, a * eo3(prog(t, 5.5, 0.4)), anchor='lc')
    sw = eo3(prog(t, 14.6, 0.4))
    pp = prog(t, 9.54, 0.4)
    if pp > 0 and sw < 1:
        pa = a * eo3(pp) * (1 - sw); pnl = P1.copy(); pnl.alpha_composite(P1T, (30, 26))
        pnl.alpha_composite(B1N, (30, 92)); pnl.alpha_composite(TRK, (30, 150))
        b1 = eo3(prog(t, 10.0, 1.5))
        if b1 > 0: pnl.alpha_composite(bar(BW * 0.485 / 0.6 * b1, True), (30, 150))
        v = val(f'{48.5 * b1:.1f}%', TPRI); pnl.alpha_composite(v, (940 - 30 - v.width + 6, 80))
        p2 = prog(t, 12.53, 0.35)
        if p2 > 0:
            pnl.alpha_composite(fade(B2N, eo3(p2)), (30, 212)); pnl.alpha_composite(fade(TRK, eo3(p2)), (30, 270))
            b2 = eo3(prog(t, 12.7, 1.1))
            if b2 > 0: pnl.alpha_composite(bar(BW * 0.321 / 0.6 * b2, False), (30, 270))
            v2 = val(f'{32.1 * b2:.1f}%', TSEC); pnl.alpha_composite(fade(v2, eo3(p2)), (940 - 30 - v2.width + 6, 200))
        place(fr, pnl, W / 2 - sw * 200, 960 + (1 - eo5(pp)) * 60, pa)
    if sw > 0:
        for k, (tt, n, la, lb_, tc) in enumerate([(14.9, 948, L948a, L948b, 17.0), (19.38, 81, L81a, L81b, 20.2)]):
            p = prog(t, tt, 0.45)
            if p <= 0: continue
            tl = TILE.copy(); nn = int(round(n * eo5(prog(t, tt + 0.1, 1.4))))
            s = val(f'{nn}', TPRI if k == 0 else ORANGE, 130); tl.alpha_composite(s, (24, 26))
            tl.alpha_composite(la, (30, 186)); tl.alpha_composite(lb_, (30, 232))
            place(fr, tl, 70 + k * 485, 960 + (1 - eo5(p)) * 60, a * eo3(p) * sw, 0.85 + 0.15 * eback(p), anchor='lc')
        burst(fr, t, 17.5, 300, 960, 26, seed=2, colors=((0xA7, 0x8B, 0xFA), (0xE8, 0x79, 0xF9), (0xFB, 0x92, 0x3C)))
    al, sc, p = pop(t, 21.86, 0.4)
    if p > 0:
        sh = 0
        place(fr, LOCKC, 70 + sh, 780, al * a, sc, anchor='lc')

# S2 Inkling
H2 = header(2, 'Thinking Machines'); TI2 = T('Inkling 2 Small', 112); SRC2 = src('Sources: Thinking Machines, VentureBeat · Nov 5, 2026')
BIGT = panel(940, 300)
L594 = lab('parameters', 34, TSEC)
BLK0 = rrect(52, 52, 12, RAIL + (255,)); BLK1 = grad_img(52, 52, G_DARK); BLK1.putalpha(rrect(52, 52, 12, (255, 255, 255, 255)).getchannel('A'))
L17 = rich([('17B', F('tight', 64, 900), ORANGE), (' switch on at a time', F('inter', 36, 600), TPRI)])
L17b = lab('about 1 in 35', 30, TSEC, 500)
PRICE = panel(940, 230)
PR1 = text_img('$0.30', F('tight', 130, 900), G_DARK); PR2 = lab('per 1M input tokens', 34, TSEC)
OPENC = chip('Open weights promised · Apache 2.0', GREEN, (0x0E, 0x2A, 0x1C), 32, lock_icon(30, GREEN, True))
def s2(fr, t, a):
    al, sc, _ = pop(t, 24.84, 0.4); place(fr, H2, 70, 460, al * a, anchor='lc')
    al, sc, _ = pop(t, 25.53, 0.45); place(fr, TI2, 64, 580, al * a, sc, anchor='lc')
    place(fr, SRC2, 70, 1250, a * eo3(prog(t, 26.0, 0.4)), anchor='lc')
    sw = eo3(prog(t, 33.4, 0.4))
    p = prog(t, 28.32, 0.45)
    if p > 0 and sw < 1:
        tl = BIGT.copy(); nn = int(round(594 * eo5(prog(t, 28.4, 1.5))))
        tl.alpha_composite(val(f'{nn}B', TPRI, 120), (30, 20)); tl.alpha_composite(L594, (36, 160))
        # 35 blocks grid on right
        on = t > 30.9
        for i in range(35):
            r_, c_ = divmod(i, 7)
            blk = BLK1 if (on and i == 17) else BLK0
            tl.alpha_composite(blk if not (on and i != 17) else fade(BLK0, 0.55), (430 + c_ * 66, 22 + r_ * 52))
        place(fr, tl, W / 2 - sw * 200, 900 + (1 - eo5(p)) * 60, a * eo3(p) * (1 - sw))
        al, sc, p2 = pop(t, 30.9, 0.4)
        if p2 > 0:
            place(fr, L17, 70 - sw * 200, 1110, al * a * (1 - sw), anchor='lc'); place(fr, L17b, 74 - sw * 200, 1175, al * a * (1 - sw), anchor='lc')
    if sw > 0:
        pr = PRICE.copy(); pr.alpha_composite(PR1, (30, 20)); pr.alpha_composite(PR2, (40, 165))
        place(fr, pr, W / 2, 920, a * sw, 0.85 + 0.15 * eback(prog(t, 33.4, 0.45)))
        al, sc, p3 = pop(t, 36.48, 0.4)
        if p3 > 0: place(fr, OPENC, 70, 1110, al * a, sc, anchor='lc')
        burst(fr, t, 36.6, 400, 1110, 26, seed=4, colors=((0x4A, 0xDE, 0x80), (0xA7, 0x8B, 0xFA), (0xFB, 0x92, 0x3C)))

# S3 NVIDIA
H3 = header(3, 'NVIDIA'); TI3 = T('Cosmos 3', 112); SU3 = lab('4 new open models', 42, TBODY, 500)
SRC3 = src('Source: NVIDIA on Hugging Face · Nov 5, 2026')
def mtile(name, desc):
    c = panel(455, 170); n = T(name, 42); d = lab(desc, 28, TSEC, 500); b = text_img('16B', F('mono', 28, 700), GREEN)
    c.alpha_composite(n, (26, 26)); c.alpha_composite(d, (26, 92)); c.alpha_composite(b, (455 - 26 - b.width, 32)); return c
M3 = [mtile('Transfer-Auto', 'driving data'), mtile('Sim-Auto', 'camera + LiDAR'), mtile('Sim-Transfer', 'sim to real video'), mtile('Sim-Bimanual', 'two-arm robots')]
def glyph(kind, s=110, col=TPRI):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    if kind == 'cam':
        d.rounded_rectangle((10 * k, 30 * k, (s - 10) * k, (s - 18) * k), 14 * k, outline=col, width=7 * k)
        d.rectangle((38 * k, 18 * k, 70 * k, 32 * k), fill=col); d.ellipse((36 * k, 44 * k, 74 * k, 82 * k), outline=col, width=7 * k)
    elif kind == 'lidar':
        cx, cy = s // 2, s - 22
        for r in (20, 40, 60): d.arc(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), 210, 330, fill=col, width=7 * k)
        d.ellipse(((cx - 8) * k, (cy - 8) * k, (cx + 8) * k, (cy + 8) * k), fill=col)
    else:
        pts = [(20, s - 14), (40, 60), (78, 34)]
        d.line([(x * k, y * k) for x, y in pts], fill=col, width=10 * k, joint='curve')
        for x, y in pts: d.ellipse(((x - 9) * k, (y - 9) * k, (x + 9) * k, (y + 9) * k), fill=col)
        d.line([(78 * k, 34 * k), (94 * k, 24 * k)], fill=col, width=6 * k); d.line([(78 * k, 34 * k), (96 * k, 44 * k)], fill=col, width=6 * k)
        d.rectangle((6 * k, (s - 14) * k, 36 * k, (s - 6) * k), fill=col)
    return im.resize((s, s), Image.LANCZOS)
GLY = [(glyph('cam'), 'cameras', 42.6), (glyph('lidar'), 'LiDAR', 43.4), (glyph('arm'), 'robot arms', 44.0)]
GLAB = [lab(n, 32, TPRI) for _, n, _ in GLY]
SIMC = rich([('Practice in sim. ', F('tight', 52, 800), TPRI), ('Then go real.', F('tight', 52, 800), G_DARK)])
def s3(fr, t, a):
    al, sc, _ = pop(t, 38.65, 0.4); place(fr, H3, 70, 460, al * a, anchor='lc')
    al, sc, _ = pop(t, 39.47, 0.45); place(fr, TI3, 64, 580, al * a, sc, anchor='lc')
    al, sc, _ = pop(t, 40.2, 0.4); place(fr, SU3, 68, 685, al * a, anchor='lc')
    place(fr, SRC3, 70, 1250, a * eo3(prog(t, 39.8, 0.4)), anchor='lc')
    sw = eo3(prog(t, 42.4, 0.4))
    for k, sp in enumerate(M3):
        p = prog(t, 40.5 + k * 0.28, 0.4)
        if p <= 0 or sw >= 1: continue
        place(fr, sp, 70 + (k % 2) * 485 - sw * 200, 850 + (k // 2) * 195 + (1 - eo5(p)) * 50, a * eo3(p) * (1 - sw), 0.85 + 0.15 * eback(p), anchor='lc')
    if sw > 0:
        for i, (g, n, tk) in enumerate(GLY):
            al, sc, p = pop(t, tk, 0.4)
            if p <= 0: continue
            x = 220 + i * 320; place(fr, panel(240, 240), x, 900, al * a, sc)
            place(fr, g, x, 885, al * a, sc); place(fr, GLAB[i], x, 1065, al * a)
        al, sc, p = pop(t, 44.9, 0.45)
        if p > 0: place(fr, SIMC, W / 2, 1170, al * a, sc)

# S4 end
E1 = T('Which one are you', 92); E2 = text_img('trying first?', F('tight', 92, 800), G_DARK)
VOTE = [chip(s, TPRI, SURF2, 34, num_circle(i + 1, 40)) for i, s in enumerate(['GPT-6 Cyber', 'Inkling 2', 'Cosmos 3'])]
CMT = lab('Comment 1, 2 or 3', 38, TSEC, 600)
def s4(fr, t, a):
    al, sc, _ = pop(t, 48.0, 0.45); place(fr, E1, W / 2, 620, al * a, sc)
    al, sc, _ = pop(t, 48.25, 0.45); place(fr, E2, W / 2, 730, al * a, sc)
    for i, v in enumerate(VOTE):
        al, sc, p = pop(t, 48.6 + i * 0.18, 0.4)
        if p > 0: place(fr, v, W / 2, 880 + i * 95, al * a, sc)
    al, sc, p = pop(t, 49.3, 0.4)
    if p > 0: place(fr, CMT, W / 2, 1180, al * a)

FOOT = text_img('@shadabdoai', F('inter', 30, 500), TMUTE)
T_I = [4.33, 24.84, 38.65]
def draw(t):
    fr = bg.draw(t)
    sc = scene(t)
    [s0, s1, s2, s3, s4][sc](fr, t, 1)
    ea = 1.0
    place(fr, EYE, W / 2, 262, ea)
    for i in range(3): place(fr, PON if t >= T_I[i] else POFF, W / 2 - 90 + i * 90, 318, ea)
    if t < 47.9: CAP.draw(fr, t, W / 2, 1350)
    place(fr, FOOT, W / 2, 1565, 0.9)
    progress(fr, t, DUR, G_DARK, track=SURF2)
    for w_ in WIPES: wipe(fr, t, w_, G_DARK, 0.5)
    z = 1 + 0.012 * math.sin(t * 0.25) ** 2 + punch(t, [0.05, 5.11, 9.54, 14.9, 19.38, 25.53, 28.32, 30.9, 33.62, 39.47, 44.9, 48.25])
    sh = 0
    return cam(fr, z, W / 2, 860, dx=sh)

def audio():
    m = Mix(DUR)
    m.add_file(os.path.join(A, 'bed_news_long.wav'), 0.0, 0.13, fade_out=1.2)
    m.add_file(os.path.join(A, 'vo2_news.wav'), 0.0, 1.0)
    m.add(0.12, sfx_boom(0.6), 0.4)
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.22)
    for tk in [9.54, 14.9, 19.38, 28.32, 30.9, 33.62, 36.48, 42.6, 43.4, 44.0]: m.add(tk, sfx_pop(600, 280, 0.1), 0.15)
    for k in range(4): m.add(40.5 + k * 0.28, sfx_tick(1500), 0.22)
    m.add(22.3, sfx_tick(900, 0.06), 0.3)
    return m.save(os.path.join(A, 'r5b_mix.wav'))

if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs(PREV, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]: still('r5b', tt, draw)
    else:
        render('reel5_ai_news_v2', DUR, draw, audio())
