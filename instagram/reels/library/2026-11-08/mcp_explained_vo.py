import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *

DUR = 54.9
L = [
 (0.05, 1.24, "Your AI is smart."), (1.86, 3.72, "But it can't open your GitHub."), (4.15, 5.04, "Or your database."),
 (5.76, 7.65, "That's the problem MCP fixes."), (8.21, 10.63, "MCP stands for Model Context Protocol."),
 (11.06, 13.31, "Think of it like USB-C, but for AI."), (13.92, 16.20, "One plug. Any AI. Any tool."),
 (16.87, 17.57, "Here's how it works."), (18.05, 19.45, "You ask Claude to fix a bug."),
 (19.98, 22.32, "Claude asks the GitHub MCP server for the code."), (22.87, 24.57, "The server grabs it and hands it back."),
 (25.27, 26.57, "Claude fixes the bug."), (27.19, 28.88, "You never copy and paste a thing."),
 (29.63, 32.56, "Anthropic open-sourced MCP in November 2024."), (33.01, 35.63, "Now there are more than 10,000 public MCP servers."),
 (36.04, 39.74, "ChatGPT, Cursor, Gemini and VS_Code all speak it."),
 (40.43, 45.61, "And in December 2025, Anthropic handed MCP to a new foundation, under the Linux Foundation."),
 (45.89, 47.35, "So no single company owns it."), (48.04, 48.54, "Try it today."),
 (49.08, 51.67, "Open Claude_Code and type /mcp."), (52.39, 53.54, "Save this so you don't forget it."),
]
CAP = Captions(L, size=70, base=INK, hi=(0x6D, 0x28, 0xD9))
bg = BG((255, 255, 255), False, ('claude', 'github', 'supabase'), 0.045)
WIPES = [10.82, 16.5, 29.25, 40.05, 47.7]
def scene(t):
    s = 0
    for i, w_ in enumerate(WIPES):
        if t >= w_ + 0.25: s = i + 1
    return s

def card(w, h, r=44, fill=(255, 255, 255)):
    return shadowed(rrect(w, h, r, fill + (255,), outline=(234, 234, 240, 255), ow=2), 26, 0.12, 12)
def lab(s, size=32, c=GREY, w=600): return text_img(s, F('inter', size, w), c)
def T(s, size, c=INK, w=800): return text_img(s, F('tight', size, w), c)

# ---- S1 diagram ----
HUB = (540, 840)
def icon_files(s):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    d.rounded_rectangle((8 * k, 22 * k, (s - 8) * k, (s - 12) * k), 8 * k, outline=INK, width=6 * k)
    d.rounded_rectangle((8 * k, 14 * k, 30 * k, 28 * k), 5 * k, fill=INK); return im.resize((s, s), Image.LANCZOS)
def icon_cal(s):
    im = Image.new('RGBA', (s * 3, s * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = 3
    d.rounded_rectangle((8 * k, 14 * k, (s - 8) * k, (s - 8) * k), 8 * k, outline=INK, width=6 * k)
    d.rectangle((8 * k, 14 * k, (s - 8) * k, 28 * k), fill=INK)
    for x in (22, s - 22): d.rectangle(((x - 3) * k, 6 * k, (x + 3) * k, 20 * k), fill=INK)
    for i in range(3):
        for j in range(2): d.rounded_rectangle(((20 + i * 16) * k, (38 + j * 14) * k, (28 + i * 16) * k, (46 + j * 14) * k), 2 * k, fill=INK)
    return im.resize((s, s), Image.LANCZOS)
def node(kind, label):
    c = card(150, 150, 40)
    ic = logo(kind, 84) if kind in ('github', 'supabase') else (icon_files(84) if kind == 'files' else icon_cal(84))
    c.alpha_composite(ic, ((c.width - ic.width) // 2, (c.height - ic.height) // 2 - 4))
    lb = lab(label)
    out = Image.new('RGBA', (max(c.width, lb.width), c.height + 30), (0, 0, 0, 0))
    out.alpha_composite(c, ((out.width - c.width) // 2, 0)); out.alpha_composite(lb, ((out.width - lb.width) // 2, c.height - 42)); return out
NODES = [('github', 'GitHub', (215, 630), 3.0), ('supabase', 'Supabase', (865, 630), 4.25), ('files', 'Files', (215, 1050), 4.6), ('cal', 'Calendar', (865, 1050), 4.75)]
NSP = [node(k, l) for k, l, _, _ in NODES]
def hubcard(sz=230, lg=130):
    c = card(sz, sz, int(sz * 0.26)); l = logo('claude', lg); c.alpha_composite(l, ((c.width - l.width) // 2, (c.height - l.height) // 2)); return c
HUBC = hubcard()
def xbadge():
    d = 54; im = circle(d, (0xEF, 0x44, 0x44, 255)); dr = ImageDraw.Draw(im)
    dr.line((17, 17, d - 17, d - 17), fill='white', width=6); dr.line((d - 17, 17, 17, d - 17), fill='white', width=6); return im
XB = xbadge()
DOT = circle(22, (0xC0, 0x26, 0xD3, 255))
TITLE = text_img('MCP', F('tight', 190, 900), G_LIGHT)
SUBF = F('inter', 44, 600)
T_CONN = 5.9

def lerp2(a, b, p): return (lerp(a[0], b[0], p), lerp(a[1], b[1], p))
def dline(d, a, b, col, w, dash=False, p=1.0):
    bx, by = lerp2(a, b, p)
    if not dash: d.line((a[0], a[1], bx, by), fill=col, width=w); return
    Ln = math.hypot(bx - a[0], by - a[1]); n = int(Ln // 26)
    for i in range(n):
        p0 = lerp2(a, (bx, by), i * 26 / Ln); p1 = lerp2(a, (bx, by), min(1, (i * 26 + 14) / Ln)); d.line((*p0, *p1), fill=col, width=w)

def s1(fr, t, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (k, l, pos, tn) in enumerate(NODES):
        pa = prog(t, tn - 0.2, 0.4)
        if pa <= 0: continue
        pc = eo3(prog(t, T_CONN + 0.9 + i * 0.15, 0.5))
        if pc < 1: dline(d, HUB, pos, (205, 205, 214, int(255 * eo3(pa))), 6, True, eo3(pa))
        if pc > 0: dline(d, HUB, pos, (0x6D + int(0x53 * i / 3), 0x28, 0xD9 - int(0x60 * i / 3), 255), 8, p=pc)
    place(fr, lay, W / 2, H / 2, a)
    if t > T_CONN + 1.5:
        for i, (k, l, pos, tn) in enumerate(NODES):
            for j in range(2):
                q = ((t - T_CONN - 1.5) * 0.9 + j * 0.5 + i * 0.13) % 1.0
                pp = lerp2(HUB, pos, q if (i + j) % 2 == 0 else 1 - q); place(fr, DOT, pp[0], pp[1], a * 0.9)
    al, sc, _ = pop(t, 0.05, 0.45); place(fr, HUBC, HUB[0], HUB[1], al * a, sc)
    for i, (k, l, pos, tn) in enumerate(NODES):
        al, sc, p = pop(t, tn - 0.2, 0.45)
        if p <= 0: continue
        place(fr, NSP[i], pos[0], pos[1] + 15, al * a, sc)
        pc = prog(t, T_CONN + 0.9 + i * 0.15, 0.3); mid = lerp2(HUB, pos, 0.5)
        place(fr, XB, mid[0], mid[1], eo3(prog(t, tn, 0.3)) * (1 - eo3(pc)) * a, 0.5 + 0.5 * eback(prog(t, tn, 0.3)) + 0.5 * eo3(pc))
    al, sc, _ = pop(t, 5.76, 0.45)
    place(fr, TITLE, W / 2, 335, al * a, sc)
    n = int(clamp((t - 8.3) / 1.6) * len('Model Context Protocol'))
    if n > 0:
        s = 'Model Context Protocol'[:n]
        place(fr, text_img(s, SUBF, GREY), W / 2, 455, a)
    burst(fr, t, T_CONN + 1.0, HUB[0], HUB[1], 30, seed=3)

# ---- S4 USB-C ----
PORT_DEV = hubcard(250, 140)
def plug():
    body = rrect(230, 120, 30, (0x1F, 0x1F, 0x26, 255))
    tip = rrect(110, 62, 18, (0xC9, 0xCB, 0xD3, 255)); d = ImageDraw.Draw(tip); d.rounded_rectangle((18, 22, 92, 40), 8, fill=(0x8D, 0x90, 0x9A))
    out = Image.new('RGBA', (340, 120), (0, 0, 0, 0)); out.alpha_composite(body, (0, 0)); out.alpha_composite(tip, (226, 29)); return out
PLUG = plug()
USB_T = rich([('USB-C ', F('tight', 104, 800), INK), ('for AI', F('tight', 104, 800), G_LIGHT)])
KW = [(T('One plug.', 130), 13.92), (T('Any AI.', 130), 14.79), (text_img('Any tool.', F('tight', 130, 800), G_LIGHT), 15.72)]
def s4(fr, t, a):
    out = eo3(prog(t, 13.75, 0.35))
    al, sc, _ = pop(t, 11.1, 0.45)
    place(fr, USB_T, W / 2, 400 - out * 200, al * a * (1 - out), sc)
    # device on right, plug slides from left
    place(fr, PORT_DEV, 760, 860 - out * 200, a * (1 - out) * eo3(prog(t, 11.15, 0.4)))
    pin = eo5(prog(t, 11.4, 1.0)); snap = eback(prog(t, 12.45, 0.25), 3)
    px = lerp(-200, 330, pin) + 70 * snap
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line((-50, 860 - out * 200, px - 160, 860 - out * 200), fill=(0x1F, 0x1F, 0x26), width=36)
    place(fr, lay, W / 2, H / 2, a * (1 - out)); place(fr, PLUG, px, 860 - out * 200, a * (1 - out))
    if t > 12.6: burst(fr, t, 12.6, 610, 860, 26, spd=700, seed=5)
    for i, (sp, tk) in enumerate(KW):
        al, sc, p = pop(t, tk, 0.4)
        if p > 0: place(fr, sp, W / 2, 620 + i * 170, al * a, sc)

# ---- S6 how it works ----
HW = T('How it works', 70)
def bubble(txt):
    tx = text_img(txt, F('inter', 40, 600), (255, 255, 255))
    c = rrect(tx.width + 70, tx.height + 36, 40, (0x6D, 0x28, 0xD9, 255)); c.alpha_composite(tx, (35, 18)); return shadowed(c, 20, 0.15, 10)
BUB = bubble('Fix the login bug'); YOU = lab('You', 30, GREY)
SMALL_HUB = hubcard(150, 90)
def server():
    tx = text_img('GitHub MCP server', F('mono', 34, 700), TPRI)
    c = rrect(tx.width + 70, 110, 30, NAVY + (255,)); c.alpha_composite(tx, (35, (110 - tx.height) // 2)); return shadowed(c, 20, 0.18, 10)
SRV = server()
GHN = card(140, 140, 36); _g = logo('github', 80); GHN.alpha_composite(_g, ((GHN.width - _g.width) // 2, (GHN.height - _g.height) // 2))
YS = [480, 690, 900, 1120]
def chip(txt, fg, bg, size=30, mono=True):
    tx = text_img(txt, F('mono' if mono else 'inter', size, 700), fg)
    c = rrect(tx.width + 36, tx.height + 16, (tx.height + 16) // 2, bg + (255,)); c.alpha_composite(tx, (18, 8)); return c
PK1 = chip('get code', (255, 255, 255), (0xC0, 0x26, 0xD3)); PK2 = chip('src/auth.ts', (0x05, 0x2E, 0x16), (0x4A, 0xDE, 0x80))
FIXED = stamp('Bug fixed ✓', F('tight', 46, 800), (255, 255, 255), (0x16, 0xA3, 0x4A))
def keycap(s):
    tx = text_img(s, F('tight', 54, 800), INK); c = rrect(max(150, tx.width + 50), 130, 26, (255, 255, 255, 255), outline=(210, 210, 220, 255), ow=3)
    c.alpha_composite(tx, ((c.width - tx.width) // 2, (130 - tx.height) // 2)); return shadowed(c, 16, 0.14, 8)
KC = keycap('Ctrl + C'); KV = keycap('Ctrl + V')
NOCP = T('Zero copy-paste.', 80)
def s6(fr, t, a):
    al, sc, _ = pop(t, 16.75, 0.4); place(fr, HW, W / 2, 330, al * a, sc)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(3):
        y0, y1 = YS[i] + 62, YS[i + 1] - 62
        if t > 16.9 + i * 0.1: d.line((540, y0, 540, y1), fill=(222, 222, 230), width=8)
        lit = (i == 0 and t > 18.6) or (i >= 1 and t > 19.98 + (i - 1) * 0.8)
        if lit:
            pp = eo3(prog(t, 18.6 if i == 0 else 19.98 + (i - 1) * 0.8, 0.4))
            d.line((540, y0, 540, lerp(y0, y1, pp)), fill=(0xC0, 0x26, 0xD3), width=8)
    dim = 1 - 0.94 * eo3(prog(t, 27.1, 0.3))
    place(fr, lay, W / 2, H / 2, a * dim)
    al, sc, p = pop(t, 18.05, 0.4)
    if p > 0: place(fr, BUB, W / 2 + 40, YS[0], al * a * dim, sc); place(fr, YOU, 190, YS[0], al * a * dim)
    al, sc, _ = pop(t, 16.95, 0.4); place(fr, SMALL_HUB, W / 2, YS[1], al * a * dim, sc)
    al, sc, p = pop(t, 19.98, 0.4)
    if p > 0: place(fr, SRV, W / 2, YS[2], al * a * dim, sc)
    al, sc, p = pop(t, 21.0, 0.4)
    if p > 0: place(fr, GHN, W / 2, YS[3], al * a * dim, sc)
    # packets
    q = prog(t, 20.4, 1.6)
    if 0 < q < 1: place(fr, PK1, W / 2 + 150, lerp(YS[1], YS[3], eio(q)), a * dim)
    q = prog(t, 22.9, 1.6)
    if 0 < q < 1: place(fr, PK2, W / 2 - 160, lerp(YS[3], YS[1], eio(q)), a * dim)
    al, sc, p = pop(t, 25.27, 0.4)
    if p > 0: place(fr, FIXED, W / 2 + 300, YS[1] - 20, al * a * dim, sc, rot=-6)
    burst(fr, t, 25.3, W / 2 + 300, YS[1], 30, seed=8)
    # zero copy paste
    pz = prog(t, 27.19, 0.4)
    if pz > 0:
        al, sc, _ = pop(t, 27.19, 0.4)
        place(fr, KC, 330, 760, al * a, sc); place(fr, KV, 750, 760, al * a, sc)
        ps = eo3(prog(t, 27.7, 0.3))
        if ps > 0:
            lay2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2)
            d2.line((150, 870, lerp(150, 930, ps), lerp(870, 650, ps)), fill=(0xEF, 0x44, 0x44), width=18)
            place(fr, lay2, W / 2, H / 2, a)
        al, sc, p = pop(t, 27.9, 0.4)
        if p > 0: place(fr, NOCP, W / 2, 1000, al * a, sc)

# ---- S7 date ----
OS_T = T('Open-sourced by Anthropic', 66)
def calcard():
    w, h = 420, 470
    c = rrect(w, h, 46, (255, 255, 255, 255), outline=(230, 230, 236, 255), ow=2)
    top = rrect(w, 150, 46, (0xEA, 0x58, 0x0C, 255)).crop((0, 0, w, 110)); c.alpha_composite(top, (0, 0))
    m = T('NOV', 64, (255, 255, 255)); c.alpha_composite(m, ((w - m.width) // 2, 14))
    dd = T('25', 230, INK, 900); c.alpha_composite(dd, ((w - dd.width) // 2, 108))
    y = text_img('2024', F('inter', 52, 600), GREY); c.alpha_composite(y, ((w - y.width) // 2, 372))
    return shadowed(c, 30, 0.16, 16)
CAL = calcard()
def s7(fr, t, a):
    al, sc, _ = pop(t, 29.6, 0.4); place(fr, OS_T, W / 2, 400, al * a, sc)
    p = prog(t, 30.9, 0.55)
    if p > 0:
        sy = max(0.02, eback(p, 1.6))
        sp = CAL.resize((CAL.width, max(1, int(CAL.height * sy))), Image.BILINEAR)
        place(fr, sp, W / 2, 820, a * eo3(p))
    burst(fr, t, 31.3, W / 2, 820, 34, seed=11)

# ---- S8/S9 counter + apps ----
COUNT_F = F('tight', 220, 900)
_cn = {}
def count_sp(n):
    s = f'{n:,}' + ('+' if n >= 10000 else '')
    if s not in _cn: _cn[s] = text_img(s, COUNT_F, INK)
    return _cn[s]
CLAB = T('public MCP servers', 60); CSRC = lab('Source: Anthropic, Dec 2025', 28, (140, 140, 148), 500)
GRID = [(126 + c * 46, 1030 + r * 42) for r in range(5) for c in range(19)]
rng = random.Random(3); GORDER = list(range(len(GRID))); rng.shuffle(GORDER)
GD0 = circle(14, (226, 226, 234, 255)); GD1 = circle(14, (0x6D, 0x28, 0xD9, 255))
def app_chip(name, lg=None):
    c = card(400, 120, 34); x = 58 + 30
    if lg: l = logo(lg, 52); c.alpha_composite(l, (64, (c.height - l.height) // 2)); x = 138
    tx = T(name, 46); c.alpha_composite(tx, (x, (c.height - tx.height) // 2))
    ck = circle(40, (0x16, 0xA3, 0x4A, 255)); dd = ImageDraw.Draw(ck); dd.line((11, 21, 17, 27), fill='white', width=5); dd.line((17, 27, 29, 13), fill='white', width=5)
    c.alpha_composite(ck, (c.width - 120, (c.height - 40) // 2)); return c
APPS = [(app_chip('ChatGPT', 'openai'), 36.1, (310, 760)), (app_chip('Cursor'), 36.9, (770, 760)), (app_chip('Gemini'), 37.6, (310, 910)), (app_chip('VS Code'), 38.3, (770, 910))]
def s8(fr, t, a):
    t0 = 33.0
    pn = eo5(prog(t, t0, 2.4)); n = int(round(10000 * pn / 50) * 50); up = eo3(prog(t, 35.95, 0.5))
    if up < 1:
        lit = int(len(GRID) * pn)
        for idx, gi in enumerate(GORDER):
            x, y = GRID[gi]; place(fr, GD1 if idx < lit else GD0, x, y, a * (1 - up))
    place(fr, count_sp(n), W / 2, lerp(690, 410, up), a * eo3(prog(t, t0 - 0.1, 0.3)), lerp(1.0, 0.62, up) * (0.9 + 0.1 * eback(prog(t, t0, 0.5))))
    place(fr, CLAB, W / 2, lerp(865, 525, up), a * eo3(prog(t, t0 + 0.4, 0.4)), lerp(1, 0.8, up))
    place(fr, CSRC, W / 2, lerp(945, 590, up), a * eo3(prog(t, t0 + 0.7, 0.4)))
    burst(fr, t, 35.4, W / 2, 690, 40, seed=13)
    for sp, tk, (x, y) in APPS:
        al, sc, p = pop(t, tk, 0.45)
        if p > 0: place(fr, sp, x, y + (1 - eo5(p)) * 60, al * a, sc)

# ---- S10 foundation ----
DEC = chip('Dec 2025', (255, 255, 255), INK, 34)
def box(lines, sub=None, w=420, h=230):
    c = card(w, h, 40)
    ims = [T(s, 46) for s in lines] + ([lab(sub, 28, GREY, 500)] if sub else [])
    tot = sum(i.height for i in ims) - 10 * (len(ims) - 1); y = (c.height - tot) // 2
    for im in ims: c.alpha_composite(im, ((c.width - im.width) // 2, y)); y += im.height - 10
    return c
BA = box(['Anthropic'], w=380, h=190); BB = box(['Agentic AI', 'Foundation'], 'under the Linux Foundation', w=440, h=280)
def token():
    g = grad_img(150, 150, G_LIGHT); m = circle(150, (255, 255, 255, 255)); g.putalpha(m.getchannel('A'))
    tx = T('MCP', 50, (255, 255, 255)); g.alpha_composite(tx, ((150 - tx.width) // 2, (150 - tx.height) // 2)); return shadowed(g, 18, 0.2, 8)
TOK = token()
NOOWN = stamp('No single company owns it', F('tight', 50, 800), (255, 255, 255), (0x16, 0xA3, 0x4A))
def s10(fr, t, a):
    al, sc, _ = pop(t, 40.4, 0.4); place(fr, DEC, W / 2, 420, al * a, sc)
    al, sc, _ = pop(t, 41.2, 0.4); place(fr, BA, 270, 760, al * a, sc)
    al, sc, p = pop(t, 42.6, 0.4)
    if p > 0: place(fr, BB, 790, 760, al * a, sc)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pa = eo3(prog(t, 42.4, 0.5))
    if pa > 0:
        x1 = lerp(470, 560, pa); d.line((470, 760, x1, 760), fill=(0xC0, 0x26, 0xD3), width=10)
        if pa > 0.95: d.polygon([(560, 740), (590, 760), (560, 780)], fill=(0xC0, 0x26, 0xD3))
    place(fr, lay, W / 2, H / 2, a)
    q = prog(t, 41.6, 0.3); mv = eio(prog(t, 43.3, 1.2))
    if q > 0:
        x = lerp(270, 790, mv); y = lerp(590, 590, mv) - math.sin(math.pi * mv) * 120
        place(fr, TOK, x, y, eo3(q) * a, 0.6 + 0.4 * eback(q))
    al, sc, p = pop(t, 45.89, 0.4)
    if p > 0: place(fr, NOOWN, W / 2, 1080, al * a, sc, rot=-3)
    burst(fr, t, 45.95, W / 2, 1080, 36, seed=17)

# ---- S11 terminal ----
TT = rich([('Try it ', F('tight', 104, 800), INK), ('today', F('tight', 104, 800), G_LIGHT)])
fm = F('mono', 36, 600)
def term_base():
    w, h = 940, 470; c = rrect(w, h, 32, NAVY + (255,))
    for i, col in enumerate([(0xFF, 0x5F, 0x57), (0xFE, 0xBC, 0x2E), (0x28, 0xC8, 0x40)]): c.alpha_composite(circle(20, col + (255,)), (28 + i * 32, 26))
    tt = text_img('claude code', F('mono', 24, 500), TMUTE); c.alpha_composite(tt, ((w - tt.width) // 2, 20)); return shadowed(c, 30, 0.2, 14)
TB = term_base(); PS = text_img('>', fm, ORANGE)
_ty = {}
def tl(s, c=TPRI):
    if (s, c) not in _ty: _ty[(s, c)] = text_img(s, fm, c)
    return _ty[(s, c)]
def s11(fr, t, a):
    al, sc, _ = pop(t, 48.0, 0.4); place(fr, TT, W / 2, 400, al * a, sc)
    p = prog(t, 48.3, 0.5); tb = TB.copy(); ox, oy = 50 + 74, 110 + 74
    tb.alpha_composite(PS, (ox, oy))
    typed = '/mcp'[:int(clamp((t - 50.75) / 0.16, 0, 4))]
    if typed: tb.alpha_composite(tl(typed), (ox + 48, oy))
    if int(t * 2.4) % 2 == 0 or 50.7 < t < 51.5:
        cx = ox + 48 + (tl(typed).width - 12 if typed else 0) + 6; tb.alpha_composite(Image.new('RGBA', (21, 42), TPRI + (230,)), (int(cx), oy + 12))
    rows = [(51.7, 'Manage MCP servers', TSEC), (51.85, 'github      ● connected', GREEN), (52.0, 'supabase    ● connected', GREEN)]
    for i, (tr, s, c) in enumerate(rows):
        if t >= tr: tb.alpha_composite(fade(tl(s, c), eo3(prog(t, tr, 0.15))), (ox, oy + 84 + i * 64))
    place(fr, tb, W / 2, 860 + (1 - eo5(p)) * 120, eo3(p) * a, 0.92 + 0.08 * eo5(p))

# ---- S12 save ----
def bookmark(fill_p):
    w, h = 220, 280; ss = 3
    m = Image.new('L', (w * ss, h * ss), 0); d = ImageDraw.Draw(m)
    pts = [(20, 20), (w - 20, 20), (w - 20, h - 20), (w // 2, h - 90), (20, h - 20)]
    d.polygon([(x * ss, y * ss) for x, y in pts], fill=255); m = m.resize((w, h), Image.LANCZOS)
    o = Image.new('L', (w * ss, h * ss), 0); d = ImageDraw.Draw(o); d.line([(x * ss, y * ss) for x, y in pts + [pts[0]]], fill=255, width=16 * ss, joint='curve')
    o = o.resize((w, h), Image.LANCZOS)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if fill_p > 0:
        g = grad_img(w, h, G_LIGHT); mm = m.point(lambda v: int(v * fill_p)); g.putalpha(mm); out.alpha_composite(g)
    ol = Image.new('RGBA', (w, h), INK + (255,)); ol.putalpha(o); out.alpha_composite(ol)
    return out
BMS = [bookmark(i / 10) for i in range(11)]
SAVE = T('Save this.', 110); SAVE2 = lab("so you don't forget it", 44, GREY, 500)
def s12(fr, t, a):
    al, sc, _ = pop(t, 52.3, 0.45)
    fp = eo3(prog(t, 52.9, 0.4))
    place(fr, BMS[int(round(fp * 10))], W / 2, 700, al * a, sc * (1 + 0.12 * math.sin(math.pi * prog(t, 52.9, 0.4))))
    al, sc, _ = pop(t, 52.5, 0.4); place(fr, SAVE, W / 2, 960, al * a, sc)
    al, sc, _ = pop(t, 52.8, 0.4); place(fr, SAVE2, W / 2, 1060, al * a)
    burst(fr, t, 53.0, W / 2, 700, 40, seed=21)

FOOT = text_img('@shadabdoai', F('inter', 30, 500), GREY)
SCN = [s1, s4, s6, s7, s8, s10, s11, s12]
# s7 and s8 share the scene slot between wipe 3 and 4
def draw(t):
    fr = bg.draw(t)
    sc = scene(t)
    if sc == 0: s1(fr, t, 1)
    elif sc == 1: s4(fr, t, 1)
    elif sc == 2: s6(fr, t, 1)
    elif sc == 3:
        f7 = 1 - eo3(prog(t, 32.75, 0.3))
        if f7 > 0: s7(fr, t, f7)
        if t > 32.8: s8(fr, t, eo3(prog(t, 32.8, 0.3)))
    elif sc == 4: s10(fr, t, 1)
    elif sc == 5:
        f11 = 1 - eo3(prog(t, 52.15, 0.3))
        if f11 > 0: s11(fr, t, f11)
        if t > 52.2: s12(fr, t, 1)
    CAP.draw(fr, t, W / 2, 1350)
    place(fr, FOOT, W / 2, 1565, 0.9)
    progress(fr, t, DUR, G_LIGHT, track=(238, 238, 244))
    for w_ in WIPES: wipe(fr, t, w_, G_LIGHT, 0.5)
    z = 1 + 0.015 * math.sin(t * 0.25) ** 2 + punch(t, [0.05, 5.76, 12.55, 15.72, 25.27, 31.0, 35.4, 45.89, 52.9])
    return cam(fr, z, W / 2, 860)

def audio():
    m = Mix(DUR)
    m.add_file(os.path.join(A, 'bed_mcp_long.wav'), 0.0, 0.12, fade_out=1.5)
    m.add_file(os.path.join(A, 'vo2_mcp.wav'), 0.0, 1.0)
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.22)
    for k, l, pos, tn in NODES: m.add(tn - 0.2, sfx_pop(700, 340), 0.14)
    for tk in [5.76, 12.55, 25.27, 31.0, 35.4, 45.89, 52.9]: m.add(tk, sfx_pop(560, 260, 0.12), 0.18)
    for i in range(4): m.add(50.75 + i * 0.16, sfx_click(i), 0.5)
    for sp, tk, _ in APPS: m.add(tk, sfx_tick(1500), 0.25)
    return m.save(os.path.join(A, 'r4b_mix.wav'))

if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs(PREV, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]: still('r4b', tt, draw)
    else:
        render('reel4_mcp_explained_v2', DUR, draw, audio())
