import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from fx import *
# CLASSIC STYLE (ON HOLD since Nov 9, see ../../STYLES.md: only when the owner says "Classic" or "the harness style").
# F1 voiceover explainer, light. "Model vs harness". Facts read Nov 9, 2026:
# code.claude.com/docs/en/how-claude-code-works (loop: gather context, take action, verify results; "agentic harness"; permission modes)
# arXiv 2610.04433 "What Does a Harness Buy? Tokens, Mostly." (Shandong University, per VentureBeat Oct 23, 2026): same models,
# Claude Code / OpenCode / mini-SWE-agent, pass rates equivalent, cost per task up to 3x; first-call preamble 16,581 / 7,025 / 829 tokens.
DUR = 54.8
L = [
 (0.25, 1.36, "Claude is the model."), (1.64, 3.15, "Claude_Code is the harness."), (3.40, 6.51, "And the harness decides how much your AI agent costs."),
 (7.07, 8.64, "A model on its own can't do anything."), (8.94, 9.76, "Text goes in,"), (9.98, 10.54, "text comes out."), (10.98, 11.60, "Then it stops."),
 (12.14, 14.02, "The harness is everything around it."), (14.42, 15.57, "It builds the context,"), (15.79, 16.95, "hands the model tools,"),
 (17.10, 17.65, "runs them,"), (17.80, 19.21, "and feeds the results back."),
 (19.93, 21.55, "Claude_Code's docs call it a loop."), (21.88, 22.70, "Gather context."), (22.85, 23.60, "Take action."), (23.80, 24.25, "Verify."),
 (24.76, 26.95, "It also decides what the agent can touch."), (27.25, 28.59, "Ask first, or just run."),
 (29.39, 30.37, "Here's why that matters."), (30.60, 33.93, "A Shandong University study ran the same models through"),
 (34.29, 35.95, "Claude_Code, OpenCode, and a third harness."), (36.37, 37.20, "Same pass rate."), (37.41, 38.94, "Up to 3x the cost."),
 (39.40, 40.17, "Same brain."), (40.46, 41.30, "Different harness."), (41.53, 42.01, "Different bill."),
 (42.70, 46.13, "Claude_Code, Codex, OpenCode, DeepSeek_Harness."), (46.39, 47.20, "All harnesses."),
 (47.40, 50.31, "So when you pick an AI agent, check the harness too."), (50.82, 53.65, "Save this for the next time someone says, just use a better model."),
]
CAP = Captions(L, size=70, base=INK, hi=(0x6D, 0x28, 0xD9))
bg = BG((255, 255, 255))
WIPES = [6.75, 11.85, 19.55, 24.5, 29.05, 42.35, 47.25, 50.55]
VIO = (0x6D, 0x28, 0xD9); LINE = (214, 214, 222)

def logo_card(name, sz=250, lg=140, fill=(255, 255, 255)):
    c = card(sz, sz, int(sz * 0.26), fill); put(c, logo(name, lg), sz / 2, sz / 2, 'c'); return lift(c)
def tag(txt, dark=True):
    return pill(txt, (255, 255, 255) if dark else INK, INK if dark else (244, 244, 248), 30, kind='mono', w=700)
def box(txt, w=380, h=120, sub=None, accent=False):
    c = card(w, h, 32)
    if accent: c = rrect(w, h, 32, (255, 255, 255, 255), outline=VIO + (255,), ow=4)
    tt = fit(T(txt, 40), w - 60)
    if sub:
        put(c, tt, w / 2, h / 2 - 22, 'c'); put(c, fit(lab(sub, 26), w - 60), w / 2, h / 2 + 28, 'c')
    else: put(c, tt, w / 2, h / 2, 'c')
    return lift(c)

# S1 model vs harness
M_CARD = logo_card('claude'); H_CARD = logo_card('claudecode')
M_LAB = tag('MODEL'); H_LAB = tag('HARNESS')
PRICE = pill('$ sets the bill', (255, 255, 255), VIO, 32, kind='tight', w=800)
def s1(fr, t, a):
    al, sc, _ = pop(t, 0.2, 0.4); place(fr, M_CARD, 320, 620, al * a, sc); place(fr, M_LAB, 320, 840, al * a)
    al, sc, _ = pop(t, 1.6, 0.4); place(fr, H_CARD, 760, 620, al * a, sc); place(fr, H_LAB, 760, 840, al * a)
    al, sc, _ = pop(t, 4.6, 0.4); place(fr, PRICE, 760, 980, al * a, sc)

# S2 model alone
MID = logo_card('claude', 230, 130)
def bub(txt, col, fg=(255, 255, 255)):
    tx = text_img(txt, F('inter', 36, 600), fg); c = rrect(tx.width + 60, tx.height + 30, 34, col + (255,)); c.alpha_composite(tx, (30, 15)); return lift(c, 18, 0.14, 8)
B_IN = bub('Text in', VIO); B_OUT = bub('Text out', (244, 244, 248), INK)
STOP = pill('then it stops', (0xDC, 0x26, 0x26), (0xFE, 0xE2, 0xE2), 34, kind='tight', w=800)
ARR = T('\u2192', 80, (190, 190, 200))
def s2(fr, t, a):
    al, sc, _ = pop(t, 6.95, 0.4); place(fr, MID, W / 2, 650, al * a, sc)
    al, sc, _ = pop(t, 8.9, 0.35); place(fr, B_IN, 230, 650, al * a, sc); place(fr, ARR, 375, 650, al * a)
    al, sc, _ = pop(t, 9.95, 0.35); place(fr, ARR, 705, 650, al * a); place(fr, B_OUT, 860, 650, al * a, sc)
    al, sc, _ = pop(t, 10.95, 0.35); place(fr, STOP, W / 2, 900, al * a, sc)

# S3 harness ring
HUB = (540, 700); CORE = logo_card('claude', 190, 110)
PARTS = [('Context', 'what it sees', (270, 420), 14.42), ('Tools', 'read, edit, run', (810, 420), 15.79), ('Runs them', 'in your terminal', (810, 980), 17.10), ('Results back', 'into the next step', (270, 980), 17.80)]
PSP = [box(n, 380, 150, s) for n, s, _, _ in PARTS]
HTAG = tag('THE HARNESS')
def s3(fr, t, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (n, s, pos, tk) in enumerate(PARTS):
        p = eo3(prog(t, tk - 0.1, 0.4))
        if p > 0: d.line((HUB[0], HUB[1], lerp(HUB[0], pos[0], p), lerp(HUB[1], pos[1], p)), fill=VIO + (int(200 * p),), width=6)
    place(fr, lay, W / 2, H / 2, a)
    al, sc, _ = pop(t, 12.1, 0.4); place(fr, CORE, HUB[0], HUB[1], al * a, sc)
    for i, (n, s, pos, tk) in enumerate(PARTS):
        al, sc, _ = pop(t, tk - 0.1, 0.4); place(fr, PSP[i], pos[0], pos[1], al * a, sc)
    al, sc, _ = pop(t, 12.6, 0.4); place(fr, HTAG, W / 2, 255, al * a, sc)

# S4 the loop (Claude Code docs)
LP = [('Gather context', (540, 420), 21.88), ('Take action', (830, 860), 22.85), ('Verify results', (250, 860), 23.80)]
LSP = [box(n, 400, 120) for n, _, _ in LP]; LSA = [box(n, 400, 120, accent=True) for n, _, _ in LP]
LOOP_T = rich([('The agentic ', F('tight', 64, 800), INK), ('loop', F('tight', 64, 800), G_LIGHT)])
SRC4 = lab('Source: code.claude.com/docs, How Claude Code works', 24, GREY, 500)
DOT = circle(26, VIO + (255,))
def s4(fr, t, a):
    al, sc, _ = pop(t, 19.95, 0.4); place(fr, LOOP_T, W / 2, 250, al * a, sc); place(fr, SRC4, W / 2, 1150, al * a)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pa = eo3(prog(t, 21.0, 0.6))
    if pa > 0: d.ellipse((540 - 300, 700 - 300, 540 + 300, 700 + 300), outline=LINE + (int(255 * pa),), width=6)
    place(fr, lay, W / 2, H / 2, a)
    if t > 24.3:
        ang = (t - 24.3) * 2.4 - math.pi / 2; place(fr, DOT, 540 + 300 * math.cos(ang), 700 + 300 * math.sin(ang), a)
    for i, (n, pos, tk) in enumerate(LP):
        al, sc, _ = pop(t, tk - 0.1, 0.4)
        on = t >= tk - 0.05 and (i == 2 or t < LP[i + 1][2] - 0.05) and t < 24.35
        place(fr, LSA[i] if on else LSP[i], pos[0], pos[1], al * a, sc)

# S5 what it can touch (permission modes from the docs)
MODES = [('Manual', 'asks before edits and commands', 27.25), ('Auto', 'runs, blocks the risky ones', 28.05)]
MSP = [box(n, 820, 150, s) for n, s, _ in MODES]; MSA = [box(n, 820, 150, s, accent=True) for n, s, _ in MODES]
TOUCH = rich([('What it can ', F('tight', 64, 800), INK), ('touch', F('tight', 64, 800), G_LIGHT)])
KEY = pill('Shift + Tab cycles the modes', INK, (244, 244, 248), 30, kind='mono', w=600)
def s5(fr, t, a):
    al, sc, _ = pop(t, 24.75, 0.4); place(fr, TOUCH, W / 2, 330, al * a, sc)
    for i, (n, s, tk) in enumerate(MODES):
        al, sc, _ = pop(t, 25.4 + i * 0.25, 0.4); on = t >= tk - 0.05 and (i == 1 or t < MODES[1][2] - 0.05)
        place(fr, MSA[i] if on else MSP[i], W / 2, 560 + i * 200, al * a, sc)
    al, sc, _ = pop(t, 26.0, 0.4); place(fr, KEY, W / 2, 1000, al * a, sc)

# S6 the study
ST = rich([('Same model. ', F('tight', 60, 800), INK), ('3 harnesses.', F('tight', 60, 800), G_LIGHT)])
SSUB = lab('Tokens sent on the first call, before any work', 30, GREY, 600)
BARS = [('Claude Code', 'claudecode', 16581), ('OpenCode', 'opencode', 7025), ('mini-SWE-agent', None, 829)]
def bar_row(name, lg, n, p):
    c = card(900, 130, 30)
    x = 32
    if lg: put(c, logo(lg, 44), x, 46, 'lc'); x += 62
    put(c, T(name, 36), x, 44, 'lc')
    bw = int(520 * (n / 16581) * p); d = ImageDraw.Draw(c)
    if bw > 2: d.rounded_rectangle((32, 82, 32 + bw, 104), 11, fill=VIO if n > 1000 else (0xC0, 0x26, 0xD3))
    put(c, mono(f'{int(n * p):,}', 32, INK, 800), 868, 50, 'rc')
    return lift(c)
EQ = pill('Pass rate: about the same', INK, (244, 244, 248), 34, kind='tight', w=800)
X3 = text_img('up to 3x the cost', F('tight', 92, 900), G_LIGHT)
SRC6 = lab('arXiv 2610.04433, Shandong University, via VentureBeat (Oct 2026)', 24, GREY, 500)
from PIL import Image as _I
_FIG = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'harness_fig1a_tokens.png')).convert('RGBA')
def fig_card():
    w = 640; fg = _FIG.resize((600, int(600 * _FIG.height / _FIG.width)), _I.LANCZOS); c = card(w, fg.height + 40, 36); c.alpha_composite(fg, (20, 20)); return lift(c)
FIG = fig_card()
FIGH = rich([('The study\'s ', F('tight', 56, 800), INK), ('own chart', F('tight', 56, 800), G_LIGHT)])
FIGS = lab('Fig. 1a, from the study\'s GitHub repo (arXiv 2610.04433)', 24, GREY, 500)
FIGN = pill('same models, very different token bills', (255, 255, 255), INK, 30, kind='tight', w=700)
def s6(fr, t, a):
    out = eo3(prog(t, 39.1, 0.3))
    al, sc, _ = pop(t, 29.3, 0.4); place(fr, ST, W / 2, 250, al * a * (1 - out), sc)
    al, sc, _ = pop(t, 31.6, 0.4); place(fr, SSUB, W / 2, 330, al * a * (1 - out))
    for i, (n, lg, v) in enumerate(BARS):
        tk = 34.29 + i * 0.6; al, sc, _ = pop(t, tk, 0.4)
        if al > 0: place(fr, bar_row(n, lg, v, eo3(prog(t, tk + 0.1, 0.9))), W / 2, 470 + i * 150, al * a * (1 - out), sc)
    al, sc, _ = pop(t, 36.35, 0.35); place(fr, EQ, W / 2, 900, al * a * (1 - out), sc)
    al, sc, _ = pop(t, 37.4, 0.35); place(fr, X3, W / 2, 1020, al * a * (1 - out), sc)
    place(fr, SRC6, W / 2, 1120, show(t, 31.6) * a * (1 - out))
    al, sc, _ = pop(t, 39.35, 0.45); place(fr, FIGH, W / 2, 250, al * a, sc)
    al, sc, _ = pop(t, 39.45, 0.5); place(fr, FIG, W / 2, 690 + 6 * math.sin(t * 1.4), al * a, sc)
    al, sc, _ = pop(t, 40.46, 0.4); place(fr, FIGN, W / 2, 1110, al * a, sc)
    place(fr, FIGS, W / 2, 1185, show(t, 39.8) * a)

# S7 all harnesses
HS = [('claudecode', 'Claude Code', 42.70), ('codex', 'Codex', 43.55), ('opencode', 'OpenCode', 44.25), ('deepseek', 'DeepSeek Harness', 45.0)]
def hcard(lg, n):
    c = card(420, 210, 36); put(c, logo(lg, 80), 210, 78, 'c'); put(c, fit(T(n, 34), 370), 210, 155, 'c'); return lift(c)
HSP = [hcard(l, n) for l, n, _ in HS]
ALLH = pill('All harnesses', (255, 255, 255), INK, 44, kind='tight', w=800)
def s7(fr, t, a):
    for i, (l, n, tk) in enumerate(HS):
        al, sc, _ = pop(t, tk - 0.05, 0.4); place(fr, HSP[i], 300 if i % 2 == 0 else 780, 480 + (i // 2) * 250, al * a, sc)
    al, sc, _ = pop(t, 46.35, 0.4); place(fr, ALLH, W / 2, 1010, al * a, sc)

# S8 check the harness too
CK = [('The model', 48.0), ('The harness', 49.3)]
def ckrow(txt, on):
    c = card(760, 150, 34); put(c, T(txt, 52), 50, 75, 'lc')
    if on: put(c, check_badge(70), 680, 75, 'c')
    else: put(c, circle(70, (236, 236, 242, 255)), 680, 75, 'c')
    return lift(c)
CKS = [(ckrow(n, False), ckrow(n, True)) for n, _ in CK]
PICK = rich([('Picking an ', F('tight', 64, 800), INK), ('AI agent?', F('tight', 64, 800), G_LIGHT)])
def s8(fr, t, a):
    al, sc, _ = pop(t, 47.35, 0.4); place(fr, PICK, W / 2, 360, al * a, sc)
    for i, (n, tk) in enumerate(CK):
        al, sc, _ = pop(t, 47.6 + i * 0.2, 0.4); place(fr, CKS[i][1 if t >= tk else 0], W / 2, 600 + i * 200, al * a, sc)

# S9 save, with the line crossed out
SV = T('Save this.', 120); SV2 = lab('for the next time someone says', 40, GREY, 600)
QQ = T('\u201cjust use a better model\u201d', 66)
def s9(fr, t, a):
    al, sc, _ = pop(t, 50.8, 0.4); place(fr, SV, W / 2, 560, al * a, sc)
    al, sc, _ = pop(t, 51.4, 0.4); place(fr, SV2, W / 2, 700, al * a)
    al, sc, _ = pop(t, 52.2, 0.4); p = eo3(prog(t, 53.3, 0.45))
    q = QQ.copy()
    if p > 0: ImageDraw.Draw(q).rounded_rectangle((6, q.height // 2 - 4, 6 + int((q.width - 12) * p), q.height // 2 + 8), 6, fill=(0xDC, 0x26, 0x26, 255))
    place(fr, q, W / 2, 820, al * a, sc)

FOOT = text_img('@shadabdoai', F('inter', 30, 500), GREY)
SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
def draw(t):
    fr = bg.draw(t); SC[scene_at(t, WIPES)](fr, t, 1)
    CAP.draw(fr, t, W / 2, 1350)
    place(fr, FOOT, W / 2, 1565, 0.9)
    for w_ in WIPES: wipe(fr, t, w_, G_LIGHT, 0.5)
    return fr
def audio():
    m = Mix(DUR); bed_and_voice(m, 'harness_bed.mp3', 'harness_vo.wav')
    for w_ in WIPES: m.add(w_, sfx_whoosh(0.45, int(w_ * 3), 0.02, 0.3), 0.22)
    for tk in [0.2, 1.6, 4.6, 6.95, 8.9, 9.95, 10.95, 12.1] + [p[3] for p in PARTS] + [p[2] for p in LP] + [m_[2] for m_ in MODES] + [h[2] for h in HS] + [46.35]: m.add(tk, sfx_pop(640, 320, 0.08), 0.15)
    for i in range(3): m.add(34.29 + i * 0.6, sfx_tick(1600 + i * 200), 0.25)
    m.add(37.4, sfx_chime(), 0.22); m.add(48.0, sfx_tick(2200), 0.4); m.add(49.3, sfx_tick(2400), 0.4); m.add(53.3, sfx_whoosh(0.3, 7, 0.02, 0.2), 0.3)
    return m.save(os.path.join(A, 'harness_mix.wav'))
run_cli('harness', 'd10_harness_explained_vo', DUR, draw, audio)
