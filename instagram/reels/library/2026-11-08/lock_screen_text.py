import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *

DUR = 22.0
WALL_STOPS = [(0, (0x2E, 0x10, 0x65)), (0.55, (0x86, 0x19, 0x8F)), (1, (0xC2, 0x41, 0x0C))]
WALL = grad_img(W, H, WALL_STOPS, angle=65)
def orb(d, c, a):
    im = Image.new('RGBA', (d, d), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((d * .2, d * .2, d * .8, d * .8), fill=c + (a,))
    return im.filter(ImageFilter.GaussianBlur(d * 0.12))
ORBS = [(orb(900, (0xA7, 0x8B, 0xFA), 90), 250, 500, 0.6), (orb(1000, (0xFB, 0x92, 0x3C), 80), 850, 1500, 0.45),
        (orb(700, (0xE8, 0x79, 0xF9), 70), 900, 700, 0.8)]
WHITE = (255, 255, 255)
fHk = F('tight', 74, 800)
HK1 = text_img('My lock screen', fHk, WHITE); HK2 = text_img('as a solo dev', fHk, WHITE)
DATE = text_img('Sunday, November 8', F('inter', 40, 600), WHITE)
fC = F('tight', 210, 700)
_cc = {}
def clock_sp(s):
    if s not in _cc: _cc[s] = text_img(s, fC, WHITE)
    return _cc[s]

CW_, PADX = 940, 26
fA = F('inter', 33, 700); fT = F('inter', 28, 500); fB = F('inter', 35, 500)
def tile(kind):
    s = 84
    if kind == 'github':
        t = rrect(s, s, 20, (255, 255, 255, 255), outline=(225, 225, 230, 255), ow=2); l = logo('github', 54); t.alpha_composite(l, ((s - l.width) // 2, (s - l.height) // 2)); return t
    if kind == 'supabase':
        t = rrect(s, s, 20, (0x1C, 0x1C, 0x1C, 255)); l = logo('supabase', 50); t.alpha_composite(l, ((s - l.width) // 2, (s - l.height) // 2)); return t
    if kind == 'openai':
        t = rrect(s, s, 20, (255, 255, 255, 255), outline=(225, 225, 230, 255), ow=2); l = logo('openai', 58); t.alpha_composite(l, ((s - l.width) // 2, (s - l.height) // 2)); return t
    lab, bg = {'dom': ('WWW', (0x0F, 0x76, 0x6E)), 'vercel': ('V', (0, 0, 0)), 'sc': ('SC', (0x1A, 0x73, 0xE8)), 'cal': ('8', (0xEA, 0x58, 0x0C))}[kind]
    t = rrect(s, s, 20, bg + (255,)); l = text_img(lab, F('tight', 26 if len(lab) > 2 else 40, 800), WHITE); t.alpha_composite(l, ((s - l.width) // 2, (s - l.height) // 2)); return t

def notif(kind, app, when, body):
    lines = wrap(body, fB, CW_ - PADX * 2 - 84 - 24)
    h = 70 + len(lines) * 46 + 26
    card = rrect(CW_, h, 40, (250, 248, 252, 247))
    card.alpha_composite(tile(kind), (PADX, (h - 84) // 2))
    x = PADX + 84 + 24
    a = text_img(app, fA, INK); card.alpha_composite(a, (x - 6, 18))
    tm = text_img(when, fT, (110, 110, 118)); card.alpha_composite(tm, (CW_ - PADX - tm.width + 6, 21))
    for i, l in enumerate(lines):
        b = text_img(l, fB, (28, 28, 32)); card.alpha_composite(b, (x - 6, 64 + i * 46))
    return shadowed(card, 24, 0.18, 10)

TS = [1.2 + i * 1.75 for i in range(9)]
N = [
    (TS[0], '7:02', ('github', 'GitHub', '7:02 AM', 'Dependabot opened 14 pull requests.')),
    (TS[1], '9:41', ('github', 'GitHub', '9:41 AM', 'Someone starred your repo. Total stars: 3.')),
    (TS[2], '11:06', ('vercel', 'Vercel', '11:06 AM', 'Deployment ready. 1 visitor today.')),
    (TS[3], '1:37', ('github', 'GitHub', '1:37 PM', 'Build failed on main. Again.')),
    (TS[4], '3:15', ('openai', 'ChatGPT', '3:15 PM', 'Your research report is ready.')),
    (TS[5], '4:58', ('supabase', 'Supabase', '4:58 PM', 'Your project was paused due to inactivity.')),
    (TS[6], '7:12', ('sc', 'Search Console', '7:12 PM', 'New reason preventing your pages from being indexed')),
    (TS[7], '9:30', ('dom', 'Domains', '9:30 PM', 'Your domain expires in 3 days.')),
    (TS[8], '11:59', ('cal', 'Calendar', '11:59 PM', 'Touch grass · in 5 min')),
]
T_BAT = 17.0; T_BATX = 18.5
def alert():
    w = 700
    c = rrect(w, 330, 40, (246, 246, 248, 250))
    a = text_img('Low Battery', F('inter', 40, 700), INK); b = text_img('10% of battery remaining', F('inter', 32, 500), (60, 60, 66))
    c.alpha_composite(a, ((w - a.width) // 2, 40)); c.alpha_composite(b, ((w - b.width) // 2, 104))
    d = ImageDraw.Draw(c); d.line((0, 214, w, 214), fill=(205, 205, 212), width=2); d.line((w // 2, 214, w // 2, 330), fill=(205, 205, 212), width=2)
    x1 = text_img('Close', F('inter', 36, 500), (0x0A, 0x84, 0xFF)); x2 = text_img('Low Power Mode', F('inter', 36, 700), (0x0A, 0x84, 0xFF))
    c.alpha_composite(x1, ((w // 2 - x1.width) // 2, 248)); c.alpha_composite(x2, (w // 2 + (w // 2 - x2.width) // 2, 248))
    return shadowed(c, 30, 0.3, 14)
ALERT = alert()
DIMM = Image.new('RGBA', (W, H), (0, 0, 0, 255))
NS = [notif(*a) for _, _, a in N]
NY0, GAP, MAXFULL = 760, 18, 3
PADS = 116
T_END = 18.9
fE = F('tight', 76, 800)
E1 = text_img('Tag the dev whose', fE, WHITE); E2 = text_img('phone looks like this.', fE, WHITE)
FOOT = text_img('@shadabdoai', F('inter', 30, 600), (255, 255, 255, 200))

def draw(t):
    fr = WALL.copy()
    for sp, x, y, sp_ in ORBS:
        place(fr, sp, x + math.sin(t * sp_) * 60, y + math.cos(t * sp_ * 0.8) * 50, 1)
    endp = eo3(prog(t, T_END, 0.6))
    wake = eo3(prog(t, 0.45, 0.5))
    # hook
    for i, sp in enumerate([HK1, HK2]):
        p = prog(t, i * 0.15, 0.35)
        place(fr, sp, W / 2, 255 + i * 86 + (1 - eo5(p)) * 40, eo3(p), 0.85 + 0.15 * eback(p))
    pd = prog(t, 0.35, 0.4)
    place(fr, DATE, W / 2, 470, eo3(pd) * 0.92)
    # clock
    cur = '9:40'; prev = None; tc = -9
    for tn, c, _ in N:
        if t >= tn - 0.25: prev, cur, tc = cur, c, tn - 0.25
    pc = prog(t, tc, 0.32)
    if prev and pc < 1:
        place(fr, clock_sp(prev), W / 2, 615 - eo3(pc) * 70, 1 - eo3(pc))
        place(fr, clock_sp(cur), W / 2, 615 + (1 - eo3(pc)) * 70, eo3(pc))
    else:
        place(fr, clock_sp(cur), W / 2, 615, eo3(prog(t, 0.3, 0.4)))
    # notifications (newest on top)
    arrived = [i for i, (tn, _, _) in enumerate(N) if t >= tn]
    order = list(reversed(arrived))
    for rank in range(len(order) - 1, -1, -1):
        i = order[rank]
        sp = NS[i]
        p_in = prog(t, N[i][0], 0.7)
        y = NY0
        for r2 in range(rank):
            j = order[r2]
            y += (NS[j].height - PADS + GAP) * spring(prog(t, N[j][0], 0.7))
        if rank >= MAXFULL:
            # older cards collapse into a stack behind
            yb = NY0
            for r2 in range(MAXFULL - 1):
                yb += NS[order[r2]].height - PADS + GAP
            depth = rank - MAXFULL
            lastfull = NS[order[MAXFULL - 1]].height - PADS
            y = min(y, yb + lastfull - (sp.height - PADS) + 22 + depth * 14)
            s = 0.94 - 0.03 * depth; a = max(0, 0.6 - 0.3 * depth)
        else:
            s, a = 1.0, 1.0
        drop = (1 - spring(p_in)) * -110
        place(fr, sp, W / 2, y + drop + endp * 120, a * eo3(prog(t, N[i][0], 0.25)) * (1 - endp), s * (0.96 + 0.04 * spring(p_in)), anchor='ct')
    # battery alert
    pa = prog(t, T_BAT, 0.35); px = eo3(prog(t, T_BATX, 0.3))
    if pa > 0 and px < 1:
        place(fr, DIMM, W / 2, H / 2, 0.35 * eo3(pa) * (1 - px))
        place(fr, ALERT, W / 2, 900, eo3(pa) * (1 - px), (1.18 - 0.18 * eo3(pa)) * (1 - 0.1 * px))
    # end text
    for i, sp in enumerate([E1, E2]):
        p = prog(t, T_END + 0.35 + i * 0.15, 0.45)
        if p > 0: place(fr, sp, W / 2, 1060 + i * 92 + (1 - eo5(p)) * 40, eo3(p), 0.9 + 0.1 * eback(p))
    place(fr, FOOT, W / 2, 1565, 0.9)
    if wake < 1:
        bl = fade(DIMM, 1 - wake)
        fr2 = fr.copy(); fr2.alpha_composite(bl)
        for i, sp in enumerate([HK1, HK2]):
            p = prog(t, i * 0.12, 0.3); place(fr2, sp, W / 2, 255 + i * 86 + (1 - eo5(p)) * 40, eo3(p), 0.85 + 0.15 * eback(p))
        fr = fr2
    sh = 0  # no shake (Nov 8)
    z = 1 + 0.02 * eio(prog(t, 0, DUR)) + punch(t, [N[-1][0], T_BAT], 0.03)
    return cam(fr, z, W / 2, 900, dx=sh)

def audio():
    m = Mix(DUR)
    m.add(0.0, sfx_pop(700, 340), 0.3); m.add(0.15, sfx_pop(760, 360), 0.3)
    for tn, *_ in N:
        m.add(tn - 0.25, sfx_tick(1400, 0.04), 0.4)
        m.add(tn + 0.02, sfx_chime(), 0.55)
    m.add(T_BAT, sfx_chime(), 0.4); m.add(T_BATX, sfx_click(5), 1.2)
    m.add(T_END, sfx_whoosh(0.5, 4, 0.02, 0.3), 0.5)
    m.add(T_END + 0.35, sfx_boom(0.5), 0.5)
    return m.save(os.path.join(A, 'r3_sfx.wav'))

if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs(PREV, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]: still('r3b', tt, draw)
    else:
        render('reel3_lock_screen_v2', DUR, draw, audio())
