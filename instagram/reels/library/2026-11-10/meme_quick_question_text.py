import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *
# Meme (light): one "quick question" to Claude Code turns into a 3-hour rewrite. Escalation + timer, then the twist.
DUR = 16.0
bg = BG((255, 255, 255))
WIPES = [8.4, 13.2]
LW = 860; SW, SH = LW - 44, int(LW * 0.62) - 44
ORG = (0xD9, 0x77, 0x57)
QS = [(0.8, 'quick question: what does this regex do?'), (2.5, 'ok but why is it in 14 files?'), (4.0, 'should we just rewrite the parser?'),
      (5.4, "wait, what's a lexer?"), (6.7, "let's do it in Rust.")]
TIMES = [(0.0, '0h 02m'), (2.5, '0h 19m'), (4.0, '0h 58m'), (5.4, '1h 47m'), (6.7, '2h 41m'), (7.6, '3h 12m')]
def term(t, rows, done=False):
    c = Image.new('RGBA', (SW, SH), NAVY + (255,))
    c.alpha_composite(logo('claudecode', 28), (24, 18)); c.alpha_composite(mono('Claude Code', 22, TSEC, 600), (64, 16))
    if done:
        c.alpha_composite(check_badge(30), (30, 110)); c.alpha_composite(mono('Parser rewritten in Rust.', 30, GREEN, 800), (74, 104))
        c.alpha_composite(mono('38 files changed', 26, TSEC, 500), (30, 170)); c.alpha_composite(mono('All tests pass.', 26, TSEC, 500), (30, 216))
        return c
    live = [r for r in rows if t >= r[0]][-4:]; y = 84
    for tk, q in live:
        n = int(len(q) * clamp((t - tk) / 0.45))
        c.alpha_composite(mono('>', 28, ORG, 800), (30, y)); c.alpha_composite(mono(q[:n], 27, TPRI, 600), (62, y)); y += 92
    return c
def timer(s):
    return pill(f'Session: {s}', INK, (244, 244, 248), 40, kind='mono', w=800)
TM = {s: timer(s) for _, s in TIMES}
H1 = T('Me asking Claude Code', 70); H2 = T('one "quick question"', 76, G_LIGHT)
def s0(fr, t, a):
    al, sc, _ = pop(t, 0.0, 0.35); place(fr, H1, W / 2, 320, al * a, sc)
    al, sc, _ = pop(t, 0.2, 0.35); place(fr, H2, W / 2, 410, al * a, sc)
    place(fr, laptop(term(t, QS), LW), W / 2, 820, show(t, 0.1) * a)
    cur = [s for tk, s in TIMES if t >= tk][-1]
    bump = math.sin(math.pi * max([prog(t, tk, 0.25) if 0 < prog(t, tk, 0.25) < 1 else 0 for tk, _ in TIMES[1:]] + [0]))
    place(fr, TM[cur], W / 2, 1230, show(t, 0.3) * a, 1 + 0.06 * bump)
HL = T('Me, 3 hours later:', 84)
P1 = T("Still don't know", 92); P2 = T('what the regex does.', 92, G_LIGHT)
def s1(fr, t, a):
    al, sc, _ = pop(t, 8.6, 0.35); place(fr, HL, W / 2, 330, al * a, sc)
    place(fr, laptop(term(t, QS, True), LW), W / 2, 760, show(t, 8.7) * a)
    al, sc, _ = pop(t, 10.4, 0.35); place(fr, P1, W / 2, 1130, al * a, sc)
    al, sc, _ = pop(t, 10.75, 0.35); place(fr, P2, W / 2, 1245, al * a, sc)
E1 = T('Tag the dev who asks', 82); E2 = T('"quick questions".', 86, G_LIGHT)
def s2(fr, t, a):
    al, sc, _ = pop(t, 13.5, 0.4); place(fr, E1, W / 2, 760, al * a, sc)
    al, sc, _ = pop(t, 13.8, 0.4); place(fr, E2, W / 2, 870, al * a, sc)
FOOT = text_img('@shadabdoai', F('inter', 30, 500), GREY)
SC = [s0, s1, s2]
def draw(t):
    fr = bg.draw(t); SC[scene_at(t, WIPES)](fr, t, 1)
    place(fr, FOOT, W / 2, 1565, 0.9)
    for w_ in WIPES: wipe(fr, t, w_, G_LIGHT, 0.5)
    return fr
def audio():
    m = Mix(DUR)
    for tk, q in QS:
        for k in range(6): m.add(tk + k * 0.07, sfx_click(int(tk * 10) + k), 0.5)
    for tk, _ in TIMES[1:]: m.add(tk, sfx_tick(1300, 0.05), 0.5)
    m.add(8.8, sfx_chime(), 0.35); m.add(10.4, sfx_boom(0.45), 0.55)
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.35)
    return m.save(os.path.join(A, 'quick_sfx.wav'))
run_cli('quick', 'd10_meme_quick_question_text', DUR, draw, audio)
