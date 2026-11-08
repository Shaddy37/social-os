import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *
# GOLD meme (approved Nov 8, 12:44): escalation in big words, a consequence on screen, a reaction payoff.
DUR = 16.0
bg = BG((255, 255, 255))
WIPES = [10.2, 13.0]
VIO = (0x6D, 0x28, 0xD9); RD = (0xDC, 0x26, 0x26)
LW = 760; SW, SH = LW - 44, int(LW * 0.62) - 44
PR = [(0.8, 'Edit src/App.tsx?', 0.75), (2.4, 'Run npm install?', 0.6), (3.6, 'Edit 14 files?', 0.5), (4.6, 'Run git push --force?', 0.42),
      (5.45, 'Delete the .env file?', 0.38), (6.2, 'Drop the production database?', 0.55)]
PRESS = [tk + d for tk, _, d in PR]
def prompt_ui(t):
    c = Image.new('RGBA', (SW, SH), (0x0B, 0x12, 0x20, 255))
    c.alpha_composite(logo('claudecode', 28), (24, 18)); c.alpha_composite(mono('Claude Code', 22, TSEC, 600), (64, 16))
    if t >= PRESS[-1] + 0.15:
        c.alpha_composite(check_badge(30), (30, 120)); c.alpha_composite(mono('Done.', 30, GREEN, 800), (74, 114))
        c.alpha_composite(mono('Production database dropped.', 26, RED, 700), (30, 180))
        c.alpha_composite(mono('0 tables left', 26, TSEC, 500), (30, 230)); return c
    cur = None
    for tk, q, _ in PR:
        if t >= tk: cur = (tk, q)
    if cur is None: return c
    tk, q = cur; danger = q.startswith(('Drop', 'Delete', 'Run git push'))
    c.alpha_composite(mono('Do you want to proceed?', 24, TSEC, 600), (30, 76))
    c.alpha_composite(mono(q, 30, RED if danger else TPRI, 800), (30, 116))
    opts = ['1. Yes', "2. Yes, and don't ask again", '3. No']
    for i, o in enumerate(opts):
        y = 186 + i * 52
        if i == 0:
            d = ImageDraw.Draw(c); d.rounded_rectangle((22, y - 6, 22 + 200, y + 38), 10, fill=VIO); c.alpha_composite(mono(o, 26, (255, 255, 255), 800), (34, y))
        else: c.alpha_composite(mono(o, 26, TBODY, 500), (34, y))
    return c
H1 = T('Me approving Claude Code', 70); H2 = T('without reading', 76, G_LIGHT)
HL1 = T('Me, 1 second later:', 80)
def counter(n):
    return pill(f'approved: {n}', INK, (240, 240, 245), 36, kind='tight', w=800)
CNT = [counter(n) for n in range(7)]
def s0(fr, t, a):
    later = eo3(prog(t, 8.6, 0.3))
    al, sc, _ = pop(t, 0.0, 0.35); place(fr, H1, W / 2, 320, al * a * (1 - later), sc)
    al, sc, _ = pop(t, 0.2, 0.35); place(fr, H2, W / 2, 410, al * a * (1 - later), sc)
    al, sc, p = pop(t, 8.7, 0.35)
    if p > 0: place(fr, HL1, W / 2, 360, al * a, sc)
    close = eio(prog(t, 9.1, 0.7))
    place(fr, laptop(prompt_ui(t), LW, open_frac=1 - 0.5 * close), W / 2, 780, show(t, 0.1) * a)
    n = sum(1 for p_ in PRESS if t >= p_)
    pr = max([math.sin(math.pi * prog(t, p_ - 0.05, 0.22)) for p_ in PRESS] + [0])
    ka = show(t, 0.3) * (1 - eo3(prog(t, 8.7, 0.3)))
    place(fr, keycap('1', pr, 210), 400, 1230, ka * a)
    place(fr, CNT[n], 720, 1230, ka * a)
def lid_top():
    w, h = 780, 480
    back = grad_img(w, h, [(0, (0xD8, 0xDB, 0xE2)), (1, (0xB9, 0xBD, 0xC6))], angle=80); back.putalpha(rrect(w, h, 34, (255, 255, 255, 255)).getchannel('A')); return back
LID = lid_top(); NOTE = sticky(['it was like this', 'when I got here'], 460, 44)
def s1(fr, t, a):
    place(fr, HL1, W / 2, 360, a)
    place(fr, lift(LID, 30, 0.16, 14), W / 2, 860, a)
    al, sc, p = pop(t, 10.8, 0.3)
    if p > 0: place(fr, NOTE, W / 2, 860, al * a, 1.15 - 0.15 * eo3(p))
E1 = T('Read the prompt.', 100); E2 = T('Every. Single. Time.', 88, G_LIGHT)
def s2(fr, t, a):
    al, sc, _ = pop(t, 13.2, 0.4); place(fr, E1, W / 2, 760, al * a, sc)
    al, sc, _ = pop(t, 13.55, 0.4); place(fr, E2, W / 2, 880, al * a, sc)
FOOT = text_img('@shadabdoai', F('inter', 30, 500), GREY)
SC = [s0, s1, s2]
def draw(t):
    fr = bg.draw(t); SC[scene_at(t, WIPES)](fr, t, 1)
    place(fr, FOOT, W / 2, 1565, 0.9)
    for w_ in WIPES: wipe(fr, t, w_, G_LIGHT, 0.5)
    return fr
def audio():
    m = Mix(DUR)
    for tk, _, _ in PR: m.add(tk, sfx_tick(1200, 0.05), 0.35)
    for i, p_ in enumerate(PRESS): m.add(p_, sfx_click(i), 1.6)
    m.add(PRESS[-1] + 0.15, sfx_tick(400, 0.25), 0.6)
    m.add(9.75, sfx_boom(0.4), 0.5); m.add(10.8, sfx_pop(500, 260), 0.45)
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.35)
    return m.save(os.path.join(A, 'press_sfx.wav'))
run_cli('press', 'd9_meme_press_one_text', DUR, draw, audio)
