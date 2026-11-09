import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *
# Meme (dark): explain the whole project to Claude Code, the context runs out, auto-compact, "Hi! What are we working on today?"
DUR = 16.0
bg = BG(NAVY)
WIPES = [8.4, 13.4]
LW = 860; SW, SH = LW - 44, int(LW * 0.62) - 44
ORG = (0xD9, 0x77, 0x57); AMB = (0xFB, 0xBF, 0x24)
MS = [(0.8, 'the app has 3 services: web, api, worker'), (2.3, 'auth is JWT, except the old admin panel'), (3.8, 'never touch billing.ts. ever.'),
      (5.2, 'deploys go through staging first'), (6.5, 'and the tests live in /e2e, not /tests')]
CTX = [(0.0, 41), (2.3, 23), (3.8, 12), (5.2, 5), (6.5, 2), (7.6, 0)]
def ctx_now(t): return [v for tk, v in CTX if t >= tk][-1]
def term(t, mode=0):
    c = Image.new('RGBA', (SW, SH), (0x08, 0x0E, 0x1A, 255))
    c.alpha_composite(logo('claudecode', 28), (24, 18)); c.alpha_composite(mono('Claude Code', 22, TSEC, 600), (64, 16))
    if mode == 0:
        live = [r for r in MS if t >= r[0]][-4:]; y = 80
        for tk, q in live:
            n = int(len(q) * clamp((t - tk) / 0.5))
            c.alpha_composite(mono('>', 28, ORG, 800), (30, y)); c.alpha_composite(mono(q[:n], 26, TPRI, 600), (62, y)); y += 82
        v = ctx_now(t); col = TSEC if v > 10 else (AMB if v > 0 else RED)
        s = mono(f'Context left until auto-compact: {v}%', 22, col, 700); c.alpha_composite(s, (SW - 30 - s.width, SH - 50))
    elif mode == 1:
        sp = '|/-\\'[int(t * 10) % 4]
        c.alpha_composite(mono(f'{sp} Compacting conversation\u2026', 30, AMB, 700), (30, 200))
    else:
        c.alpha_composite(logo('claude', 34), (30, 120)); c.alpha_composite(mono('Hi! What are we working', 32, TPRI, 700), (80, 118))
        c.alpha_composite(mono('on today?', 32, TPRI, 700), (80, 168))
    return c
H1 = T('Me explaining my whole project', 64, TPRI); H2 = T('to Claude Code', 76, G_DARK)
def meter(v):
    w = 700; c = rrect(w, 34, 17, SURF2 + (255,)); fw = int((w - 8) * v / 41)
    if fw > 4: ImageDraw.Draw(c).rounded_rectangle((4, 4, 4 + fw, 30), 13, fill=(AMB if v <= 10 else BLUE) + (255,))
    return c
def s0(fr, t, a):
    al, sc, _ = pop(t, 0.0, 0.35); place(fr, H1, W / 2, 320, al * a, sc)
    al, sc, _ = pop(t, 0.2, 0.35); place(fr, H2, W / 2, 410, al * a, sc)
    place(fr, laptop(term(t), LW), W / 2, 820, show(t, 0.1) * a)
    place(fr, meter(ctx_now(t)), W / 2, 1230, show(t, 0.3) * a)
H3 = T('Auto-compact:', 84, TPRI)
BIG1 = T('"Hi! What are we', 84, G_DARK); BIG2 = T('working on today?"', 84, G_DARK)
def s1(fr, t, a):
    al, sc, _ = pop(t, 8.6, 0.35); place(fr, H3, W / 2, 340, al * a, sc)
    place(fr, laptop(term(t, 1 if t < 10.5 else 2), LW), W / 2, 760, a)
    al, sc, _ = pop(t, 11.0, 0.3); place(fr, BIG1, W / 2, 1130, al * a, sc)
    al, sc, _ = pop(t, 11.25, 0.3); place(fr, BIG2, W / 2, 1240, al * a, sc)
E1 = T('Send this to the teammate', 74, TPRI); E2 = T('with no CLAUDE.md.', 74, G_DARK)
def s2(fr, t, a):
    al, sc, _ = pop(t, 13.7, 0.4); place(fr, E1, W / 2, 760, al * a, sc)
    al, sc, _ = pop(t, 14.0, 0.4); place(fr, E2, W / 2, 870, al * a, sc)
FOOT = text_img('@shadabdoai', F('inter', 30, 500), TMUTE)
SC = [s0, s1, s2]
def draw(t):
    fr = bg.draw(t); SC[scene_at(t, WIPES)](fr, t, 1)
    place(fr, FOOT, W / 2, 1565, 0.9)
    for w_ in WIPES: wipe(fr, t, w_, G_DARK, 0.5)
    return fr
def audio():
    m = Mix(DUR)
    for tk, q in MS:
        for k in range(6): m.add(tk + k * 0.08, sfx_click(int(tk * 10) + k), 0.5)
    for tk, v in CTX[1:]: m.add(tk + 0.3, sfx_tick(900 + v * 20, 0.05), 0.45)
    for i in range(10): m.add(8.8 + i * 0.17, sfx_tick(2000, 0.02), 0.2)
    m.add(10.55, sfx_chime(), 0.35); m.add(11.0, sfx_boom(0.45), 0.55)
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.35)
    return m.save(os.path.join(A, 'compact_sfx.wav'))
run_cli('compact', 'd10_meme_compact_text', DUR, draw, audio)
