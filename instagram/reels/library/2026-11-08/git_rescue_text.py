import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from eng import *

DUR = 16.5
fM = F('mono', 27, 500); fMb = F('mono', 27, 700)
LH = 44
TX0, TY0, TW, TH = 60, 620, 960, 710
BAR = 64
VIS = int((TH - BAR - 40) // LH)
CW = fM.getlength('a')

def seg(s, c, bold=False): return (s, fMb if bold else fM, c)
PROMPT = [seg('~/my-app', BLUE, True), seg(' $ ', TMUTE)]

# script: (kind, start, payload)
EV = []
def cmd(t, s): EV.append(('cmd', t, s)); return t + len(s) * 0.055
def out(t, segs): EV.append(('out', t, segs))
t = cmd(2.4, 'git status'); t += 0.3
for i, l in enumerate([[seg('On branch main', TBODY)], [seg('Changes not staged for commit:', TBODY)],
                       [seg('    modified:   src/App.tsx', RED)], [seg('    modified:   src/lib/auth.ts', RED)],
                       [seg('    modified:   package.json', RED)], []]):
    out(t + i * 0.07, l)
t = cmd(5.9, 'git diff --stat'); t += 0.3
for i, l in enumerate([[seg(' src/App.tsx     |  38 ', TBODY), seg('++++', GREEN), seg('--', RED)],
                       [seg(' src/lib/auth.ts | 121 ', TBODY), seg('++++++++++++++', GREEN), seg('------', RED)],
                       [seg(' package.json    |   4 ', TBODY), seg('+', GREEN), seg('-', RED)],
                       [seg(' 3 files changed, ', TBODY), seg('112 insertions(+)', GREEN), seg(', ', TBODY), seg('51 deletions(-)', RED)], []]):
    out(t + i * 0.07, l)
t = cmd(9.3, 'git restore .'); out(t + 0.3, [])
t = cmd(10.6, 'git status'); t += 0.3
T_CLEAN = t
out(t, [seg('On branch main', TBODY)]); out(t + 0.07, [seg('nothing to commit, working tree clean', TBODY)])

# assign line indices
LINES = []  # (t_appear, kind, payload)
for k, t0, p in EV: LINES.append((t0, k, p))

_lc = {}
def line_sprite(segs):
    key = tuple((s, c) for s, f, c in segs)
    if key not in _lc: _lc[key] = rich(segs) if segs else None
    return _lc[key]

def term_frame():
    card = rrect(TW, TH, 28, SURF1 + (255,), outline=BORDER + (255,), ow=2)
    bar = Image.new('RGBA', (TW, BAR), INSET + (255,))
    m = rrect(TW, BAR + 28, 28, (255, 255, 255, 255)).crop((0, 0, TW, BAR))
    bar.putalpha(m.getchannel('A'))
    card.alpha_composite(bar, (0, 0))
    d = ImageDraw.Draw(card)
    for i, c in enumerate([(0xFF, 0x5F, 0x57), (0xFE, 0xBC, 0x2E), (0x28, 0xC8, 0x40)]):
        card.alpha_composite(circle(22, c + (255,)), (30 + i * 36, BAR // 2 - 11))
    tt = text_img('~/my-app · zsh', F('mono', 24, 500), TMUTE)
    card.alpha_composite(tt, ((TW - tt.width) // 2, (BAR - tt.height) // 2))
    d.line((0, BAR, TW, BAR), fill=BORDER, width=2)
    return card
TERM = term_frame()

fH = F('tight', 98, 800)
H1 = text_img('Your AI agent', fH, TPRI)
H2 = text_img('broke the app?', fH, G_DARK)
SUB = text_img('Type these 3 lines.', F('inter', 42, 500), TSEC)
fL = F('tight', 54, 800)
LABELS = [(2.4, '1. See what it touched', TPRI), (5.9, '2. See how much it changed', TPRI), (9.3, '3. Undo every edit', TPRI),
          (T_CLEAN + 0.15, 'Clean. Like it never happened.', GREEN)]
LAB_SP = [text_img(s, fL, c) for _, s, c in LABELS]
T_END = 13.2
E1 = text_img('Commit before', F('tight', 92, 800), TPRI)
E2 = text_img('every prompt.', F('tight', 92, 800), TPRI)
E3 = rich([('Undo is ', F('tight', 92, 800), TPRI), ('one line.', F('tight', 92, 800), G_DARK)])
FOOT = text_img('@shadabdoai', F('inter', 30, 500), TMUTE)
CUR = Image.new('RGBA', (int(CW), 34), TPRI + (230,))

def content(t):
    layer = Image.new('RGBA', (TW - 60, TH - BAR - 30), (0, 0, 0, 0))
    shown = []
    for t0, k, p in LINES:
        if t < t0: break
        if k == 'cmd':
            n = int(clamp((t - t0) / 0.055, 0, len(p)))
            shown.append(('cmd', p[:n], n < len(p), t0))
        else:
            shown.append(('out', p, False, t0))
    # scroll
    off = 0.0
    for i, (k, p, typing, t0) in enumerate(shown):
        if i >= VIS: off += LH * eo3(prog(t, t0, 0.18))
    last = len(shown) - 1
    for i, (k, p, typing, t0) in enumerate(shown):
        y = 6 + i * LH - off
        if y < -LH or y > layer.height: continue
        if k == 'cmd':
            sp = line_sprite(PROMPT + ([seg(p, TPRI, True)] if p else []))
            place(layer, sp, -6, y, 1, anchor='lt')
            if i == last or (i == last - 0 and typing):
                blink = typing or (int(t * 2.2) % 2 == 0)
                if blink: place(layer, CUR, sp.width - 12, y + 9, 1, anchor='lt')
        else:
            sp = line_sprite(p)
            if sp: place(layer, sp, -6, y, eo3(prog(t, t0, 0.12)), anchor='lt')
    # idle cursor on an empty prompt after outputs
    if shown and shown[-1][0] == 'out':
        nxt = [l for l in LINES if l[0] > t]
        if nxt and nxt[0][1] == 'cmd' or not nxt:
            y = 6 + len(shown) * LH - off
            sp = line_sprite(PROMPT)
            if int(t * 2.2) % 2 == 0 and y < layer.height - LH:
                place(layer, sp, -6, y, 1, anchor='lt'); place(layer, CUR, sp.width - 12, y + 9, 1, anchor='lt')
            else:
                place(layer, sp, -6, y, 1, anchor='lt')
    return layer

def draw(t):
    fr = Image.new('RGBA', (W, H), NAVY + (255,))
    endp = eo3(prog(t, T_END, 0.5))
    # hook
    for i, sp in enumerate([H1, H2]):
        p = prog(t, 0.0 + i * 0.22, 0.28)
        place(fr, sp, W / 2, 330 + i * 112 - endp * 40, eo3(p) * (1 - endp), 1.08 - 0.08 * eo5(p))
    ps = prog(t, 0.75, 0.4)
    place(fr, SUB, W / 2, 530 - endp * 40, eo3(ps) * (1 - endp))
    # terminal
    pt = prog(t, 1.7, 0.5)
    if pt > 0 and endp < 1:
        a = eo3(pt) * (1 - endp)
        tf = TERM.copy()
        tf.alpha_composite(content(t), (30, BAR + 20))
        place(fr, tf, W / 2, TY0 + TH / 2 + (1 - eo5(pt)) * 120 - endp * 60, a, (0.94 + 0.06 * eo5(pt)) * (1 - 0.06 * endp))
    # labels
    for i, (t0, s, c) in enumerate(LABELS):
        nt = LABELS[i + 1][0] if i + 1 < len(LABELS) else T_END
        pin = prog(t, t0, 0.35); pout = prog(t, nt, 0.25)
        if pin <= 0 or pout >= 1: continue
        place(fr, LAB_SP[i], W / 2, 1420 + (1 - eo5(pin)) * 50 - eo3(pout) * 50, eo3(pin) * (1 - eo3(pout)))
    # end
    for i, sp in enumerate([E1, E2, E3]):
        p = prog(t, T_END + 0.25 + i * 0.3, 0.45)
        if p > 0:
            place(fr, sp, W / 2, 800 + i * 118 + (1 - eo5(p)) * 50, eo3(p), 0.9 + 0.1 * eback(p))
    place(fr, FOOT, W / 2, 1565, 0.9)
    sh = 0  # no shake (Nov 8)
    z = 1 + 0.02 * eio(prog(t, 1.7, T_END - 1.7))
    return cam(fr, z, W / 2, 980, dx=sh)

def audio():
    m = Mix(DUR)
    m.add(0.18, sfx_boom(0.5), 0.6); m.add(0.40, sfx_boom(0.5), 0.6)
    k = 0
    for kind, t0, p in EV:
        if kind == 'cmd':
            for i in range(len(p)): m.add(t0 + i * 0.055, sfx_click(k), 0.9); k += 1
            m.add(t0 + len(p) * 0.055 + 0.15, sfx_click(999), 1.4)
    for t0, *_ in LABELS: m.add(t0 - 0.1, sfx_whoosh(0.32, int(t0 * 10)), 0.3)
    m.add(T_CLEAN + 0.15, sfx_chime(), 0.55)
    for i in range(3): m.add(T_END + 0.25 + i * 0.3, sfx_pop(620, 300), 0.3)
    return m.save(os.path.join(A, 'r2_sfx.wav'))

if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs(PREV, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]: still('r2', tt, draw)
    else:
        render('reel2_git_rescue', DUR, draw, audio())
