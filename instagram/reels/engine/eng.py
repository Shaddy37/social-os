import numpy as np, subprocess, math, os, random, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30

# ---------- paths (portable: Windows, Mac, Linux, Brain sandbox) ----------
HERE = os.path.dirname(os.path.abspath(__file__))          # instagram/reels/engine
REELS = os.path.dirname(HERE)                               # instagram/reels
REPO = os.path.dirname(os.path.dirname(REELS))              # repo root
WORK = os.environ.get('REELS_WORK', os.path.join(REELS, 'work'))   # gitignored scratch
OUT = os.path.join(WORK, 'out'); PREV = os.path.join(WORK, 'prev'); A = os.path.join(WORK, 'audio')
for _d in (OUT, PREV, A): os.makedirs(_d, exist_ok=True)
_FONT_FILES = {'tight': ('intertight', 'InterTight[wght].ttf'), 'inter': ('inter', 'Inter[opsz,wght].ttf'),
               'mono': ('jetbrainsmono', 'JetBrainsMono[wght].ttf')}
_FONT_DIRS = [os.environ.get('REELS_FONTS', ''), os.path.join(WORK, 'fonts'), '/opt/sd-google-fonts']
def _font_path(kind):
    sub, fn = _FONT_FILES[kind]
    for d in _FONT_DIRS:
        if not d: continue
        for p in (os.path.join(d, fn), os.path.join(d, sub, fn)):
            if os.path.exists(p): return p
    raise SystemExit(f'Font {fn} missing. Run: python instagram/reels/engine/setup.py')
FONTS = {k: None for k in _FONT_FILES}
LOGO_SVG = os.path.join(REPO, 'brand', 'assets', 'logos')
LOGO_PNG = os.path.join(WORK, 'logos')

# brand
INK = (10, 10, 10)
GREY = (104, 104, 112)
G_LIGHT = [(0, (0x6D, 0x28, 0xD9)), (0.55, (0xC0, 0x26, 0xD3)), (1, (0xEA, 0x58, 0x0C))]
G_DARK = [(0, (0xA7, 0x8B, 0xFA)), (0.55, (0xE8, 0x79, 0xF9)), (1, (0xFB, 0x92, 0x3C))]
NAVY = (0x0B, 0x12, 0x20); SURF1 = (0x11, 0x1A, 0x2E); SURF2 = (0x16, 0x20, 0x3A)
INSET = (0x08, 0x0E, 0x1A); BORDER = (0x1E, 0x2B, 0x45); RAIL = (0x24, 0x33, 0x54)
TPRI = (0xEE, 0xF2, 0xF9); TBODY = (0xC9, 0xD3, 0xE4); TSEC = (0x93, 0xA0, 0xB8); TMUTE = (0x7C, 0x8A, 0xA3)
GREEN = (0x4A, 0xDE, 0x80); BLUE = (0x5B, 0x9D, 0xFF); ORANGE = (0xFF, 0x7A, 0x3D); RED = (0xF8, 0x71, 0x71)
PURPLE = (0xB5, 0x7B, 0xFF)

_fc = {}
def F(kind, size, wght=400):
    k = (kind, size, wght)
    if k not in _fc:
        if FONTS[kind] is None: FONTS[kind] = _font_path(kind)
        f = ImageFont.truetype(FONTS[kind], size)
        vals = []
        for a in f.get_variation_axes():
            n = a['name'].decode() if isinstance(a['name'], bytes) else a['name']
            if 'eight' in n: vals.append(wght)
            elif 'ptical' in n: vals.append(max(a['minimum'], min(a['maximum'], size * 0.75)))
            else: vals.append(a['default'])
        f.set_variation_by_axes(vals)
        _fc[k] = f
    return _fc[k]

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, d): return clamp((t - t0) / d) if d > 0 else (1.0 if t >= t0 else 0.0)
def eo3(p): return 1 - (1 - p) ** 3
def eo5(p): return 1 - (1 - p) ** 5
def eio(p): return 4 * p * p * p if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2
def eback(p, s=0.9):
    p -= 1; return p * p * ((s + 1) * p + s) + 1
def spring(p, k=7.0, z=0.42):
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return 1 - math.exp(-z * k * p * 1.6) * math.cos(k * p * 1.9) * (1 - p) ** 0.3
def lerp(a, b, p): return a + (b - a) * p
def lerpc(c1, c2, p): return tuple(int(lerp(a, b, p)) for a, b in zip(c1, c2))

# ---------- sprites ----------
def grad_arr(w, h, stops, angle=0):
    x = np.linspace(0, 1, w)[None, :].repeat(h, 0)
    if angle:
        y = np.linspace(0, 1, h)[:, None].repeat(w, 1)
        a = math.radians(angle); x = (x * math.cos(a) + y * math.sin(a)); x = (x - x.min()) / (x.max() - x.min() + 1e-9)
    arr = np.zeros((h, w, 3), np.float32)
    ps = [p for p, _ in stops]
    for c in range(3): arr[:, :, c] = np.interp(x, ps, [col[c] for _, col in stops])
    return arr.astype(np.uint8)

def grad_img(w, h, stops, angle=0):
    return Image.fromarray(grad_arr(w, h, stops, angle), 'RGB').convert('RGBA')

def text_img(s, font, fill=INK, tracking=0, pad=6):
    asc, desc = font.getmetrics()
    tw = font.getlength(s) + tracking * max(0, len(s) - 1)
    w, h = int(math.ceil(tw)) + 2 * pad, asc + desc + 2 * pad
    m = Image.new('L', (max(1, w), h), 0); d = ImageDraw.Draw(m)
    if tracking:
        x = pad
        for ch in s: d.text((x, pad), ch, font=font, fill=255); x += font.getlength(ch) + tracking
    else:
        d.text((pad, pad), s, font=font, fill=255)
    if isinstance(fill, list):
        im = grad_img(w, h, fill)
    else:
        im = Image.new('RGBA', (w, h), fill + (255,) if len(fill) == 3 else fill)
    im.putalpha(m)
    return im

def rich(segs, gap=0):
    """segs: list of (text, font, fill). fill may be a gradient stop list (applied across that seg)."""
    ims = [text_img(s, f, c, pad=6) for s, f, c in segs]
    w = sum(i.width - 12 for i in ims) + 12 + gap * (len(ims) - 1)
    h = max(i.height for i in ims)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); x = 0
    for i in ims:
        out.alpha_composite(i, (x, h - i.height)); x += i.width - 12 + gap
    return out

def stack(ims, gap=0, align='c'):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for i in ims:
        x = (w - i.width) // 2 if align == 'c' else (0 if align == 'l' else w - i.width)
        out.alpha_composite(i, (x, y)); y += i.height + gap
    return out

def rrect(w, h, r, fill, outline=None, ow=0, ss=2):
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), r * ss, fill=fill, outline=outline, width=ow * ss)
    return im.resize((w, h), Image.LANCZOS)

def shadowed(sp, blur=28, alpha=0.13, dy=14, spread=0):
    """Adds a soft shadow AND padding around sp. Never paste content into the result: use fx.card + fx.lift."""
    pad = blur * 2 + abs(dy)
    out = Image.new('RGBA', (sp.width + pad * 2, sp.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    a = sp.getchannel('A').point(lambda v: int(v * alpha))
    blk = Image.new('RGBA', sp.size, (20, 10, 40, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (pad, pad + dy)); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh); out.alpha_composite(sp, (pad, pad))
    return out

def logo(name, size, color=None):
    """Real logo files only (law 11): brand/assets/logos/<name>.svg or .png. Never draw a vendor logo."""
    png = os.path.join(LOGO_PNG, name + '.png')
    if not os.path.exists(png):
        os.makedirs(LOGO_PNG, exist_ok=True)
        src_png = os.path.join(LOGO_SVG, name + '.png'); src_svg = os.path.join(LOGO_SVG, name + '.svg')
        if os.path.exists(src_png): Image.open(src_png).convert('RGBA').save(png)
        elif os.path.exists(src_svg):
            import cairosvg; cairosvg.svg2png(url=src_svg, write_to=png, output_width=512, output_height=512)
        else: raise SystemExit(f'No logo file for {name}. Add it to brand/assets/logos (npm run logos -- {name}) or use a monogram tile.')
    im = Image.open(png).convert('RGBA')
    bb = im.getbbox(); im = im.crop(bb)
    s = size / max(im.size); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if color:
        c = Image.new('RGBA', im.size, color + (255,)); c.putalpha(im.getchannel('A')); im = c
    return im

def circle(d, fill, ss=3):
    im = Image.new('RGBA', (d * ss, d * ss), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((0, 0, d * ss - 1, d * ss - 1), fill=fill)
    return im.resize((d, d), Image.LANCZOS)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if font.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

# ---------- compositing ----------
def fade(sp, a):
    if a >= 0.999: return sp
    sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v: int(v * a))); return sp

AUDIT = None   # list while an alignment audit runs (see audit())
def place(fr, sp, x, y, a=1.0, s=1.0, anchor='c', rot=0.0):
    if a <= 0.004 or sp is None: return
    if abs(s - 1.0) > 0.002:
        if s <= 0.01: return
        sp = sp.resize((max(1, int(sp.width * s)), max(1, int(sp.height * s))), Image.BILINEAR)
    if abs(rot) > 0.05: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    sp = fade(sp, a)
    if anchor == 'c': px, py = x - sp.width / 2, y - sp.height / 2
    elif anchor == 'lt': px, py = x, y
    elif anchor == 'lc': px, py = x, y - sp.height / 2
    elif anchor == 'rc': px, py = x - sp.width, y - sp.height / 2
    elif anchor == 'ct': px, py = x - sp.width / 2, y
    elif anchor == 'cb': px, py = x - sp.width / 2, y - sp.height
    else: px, py = x, y
    px, py = int(round(px)), int(round(py))
    if AUDIT is not None and fr.size == (W, H) and a > 0.5 and not (sp.width >= W * 0.9 and sp.height >= H * 0.5):
        bb = sp.getchannel('A').point(lambda v: 255 if v > 100 else 0).getbbox()
        if bb:
            import sys as _s
            f = _s._getframe(1); ln = f.f_lineno; fn = f.f_code.co_name
            if fn in ('draw',) or f.f_code.co_filename.endswith(('eng.py', 'fx.py')): f2 = f.f_back; ln, fn = (f2.f_lineno, f2.f_code.co_name) if f2 else (ln, fn)
            AUDIT.append((px + bb[0], py + bb[1], px + bb[2], py + bb[3], f'{fn}:{ln}'))
    sx0, sy0 = max(0, -px), max(0, -py)
    dx0, dy0 = max(0, px), max(0, py)
    w = min(sp.width - sx0, fr.width - dx0); h = min(sp.height - sy0, fr.height - dy0)
    if w <= 0 or h <= 0: return
    if sx0 or sy0 or w != sp.width or h != sp.height: sp = sp.crop((sx0, sy0, sx0 + w, sy0 + h))
    fr.alpha_composite(sp, (dx0, dy0))

def cam(fr, zoom=1.0, cx=W / 2, cy=H / 2, dx=0, dy=0):
    if abs(zoom - 1) < 0.001 and not dx and not dy: return fr
    zoom = max(1.0, zoom)
    w, h = W / zoom, H / zoom
    x0 = cx - w / 2 - dx; y0 = cy - h / 2 - dy
    x0 = min(max(0, x0), W - w); y0 = min(max(0, y0), H - h)
    return fr.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BILINEAR)

# ---------- render ----------
def render(name, dur, draw, audio=None, crf=18):
    out = os.path.join(OUT, f'{name}.mp4')
    n = int(round(dur * FPS))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    if audio: cmd += ['-i', audio]
    cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS)]
    if audio: cmd += ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest']
    cmd += ['-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        fr = draw(i / FPS)
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    return out

def still(name, t, draw):
    draw(t).convert('RGB').save(os.path.join(PREV, f'{name}_{t:05.2f}.jpg'), quality=85)

# ---------- sfx ----------
SR = 48000
class Mix:
    def __init__(self, dur): self.buf = np.zeros(int(SR * (dur + 1)), np.float32); self.dur = dur
    def add(self, t, sig, gain=1.0):
        i = int(t * SR)
        if i >= len(self.buf): return
        sig = sig[:len(self.buf) - i]; self.buf[i:i + len(sig)] += sig * gain
    def add_file(self, path, t=0.0, gain=1.0, fade_out=0.0):
        import subprocess as sp
        raw = sp.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        a = np.frombuffer(raw, np.float32).copy()
        L = min(len(a), len(self.buf) - int(t * SR))
        a = a[:L]
        if fade_out > 0:
            end = int(self.dur * SR) - int(t * SR)
            fo = int(fade_out * SR)
            env = np.ones(L, np.float32)
            if end < L: env[end:] = 0
            s0 = max(0, min(L, end) - fo)
            env[s0:min(L, end)] = np.linspace(1, 0, min(L, end) - s0)
            a = a * env
        self.add(t, a, gain)
    def save(self, path):
        b = self.buf[:int(SR * self.dur)]
        pk = np.max(np.abs(b)) + 1e-9
        if pk > 0.98: b = b / pk * 0.98
        st = np.stack([b, b], 1)
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((st * 32767).astype(np.int16).tobytes())
        return path

def _env(n, a=0.002, d=0.05):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def sfx_click(seed=0):
    rng = np.random.default_rng(seed); n = int(0.018 * SR)
    x = rng.standard_normal(n).astype(np.float32); x = np.diff(np.concatenate([[0], x]))
    t = np.arange(n) / SR
    x = x * 0.5 + np.sin(2 * np.pi * (2400 + rng.integers(-300, 300)) * t) * 0.6
    return (x * _env(n, 0.0005, 0.004)).astype(np.float32) * 0.25

def sfx_pop(f0=680, f1=300, d=0.09):
    n = int(d * SR); t = np.arange(n) / SR
    f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * _env(n, 0.002, d / 3.5)).astype(np.float32) * 0.5

def sfx_whoosh(d=0.38, seed=1, lo=0.02, hi=0.25):
    rng = np.random.default_rng(seed); n = int(d * SR)
    x = rng.standard_normal(n).astype(np.float32)
    out = np.zeros(n, np.float32); y = 0.0
    cut = np.concatenate([np.linspace(lo, hi, n // 2), np.linspace(hi, lo, n - n // 2)])
    for i in range(n): y += cut[i] * (x[i] - y); out[i] = y
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * env * 0.9

def sfx_tick(f=1800, d=0.03):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * _env(n, 0.0005, 0.006)).astype(np.float32) * 0.3

def sfx_chime():
    n = int(0.6 * SR); t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for k, (f, st, g) in enumerate([(1318.5, 0.0, 0.5), (1975.5, 0.09, 0.4)]):
        s0 = int(st * SR); tt = t[:n - s0]
        x[s0:] += (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt / 0.18) * np.minimum(1, tt / 0.002) * g
    return x * 0.35

def sfx_boom(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    f = 40 + 90 * np.exp(-t / 0.06); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / 0.25) * np.minimum(1, t / 0.003)).astype(np.float32) * 0.8

# ---------- captions (karaoke) ----------
def syl(w):
    import re
    over = {'mcp': 3, '/mcp': 4, '2024': 4, '10,000': 3, 'chatgpt': 3, 'vs': 2, 'ai': 2, 'gpt-6': 3, '48.5%': 6, '32': 3,
            '594': 5, 'billion': 2, 'nvidia': 3, '3': 1, '2': 1, 'exploitgym': 4, 'github.': 2, 'github': 2}
    k = w.lower().strip('.,?!').replace('_', ' ')
    if k in over: return over[k]
    k2 = re.sub('[^a-z]', '', k)
    v = len(re.findall('[aeiouy]+', k2))
    if k2.endswith('e') and v > 1: v -= 1
    return max(1, v)

def words_timed(lines):
    out = []
    for (t0, t1, text) in lines:
        ws = text.split(); wt = [syl(w) + 0.6 for w in ws]; tot = sum(wt); t = t0
        for w_, x in zip(ws, wt):
            d = (t1 - t0) * x / tot; out.append([t, t + d, w_]); t += d
    return out

def chunks(lines, maxw=3, maxc=17):
    res = []
    for (t0, t1, text) in lines:
        ws = words_timed([(t0, t1, text)]); cur = []
        for w_ in ws:
            cand = cur + [w_]
            if cur and (len(cand) > maxw or len(' '.join(x[2] for x in cand)) > maxc or cur[-1][2][-1] in '.?!,'):
                res.append(cur); cur = [w_]
            else: cur = cand
        if cur: res.append(cur)
    return res

class Captions:
    """The approved caption style: plain text, 3 to 4 words at a time, only the spoken word coloured.
    Join names that must stay together with _ (VS_Code, Claude_Code); it renders as a space."""
    def __init__(self, lines, size=70, base=INK, hi=(0x6D, 0x28, 0xD9), stroke=None, maxw=4, maxc=20):
        self.ch = chunks(lines, maxw, maxc); self.f = F('tight', size, 800); self.base = base; self.hi = hi
        self.cache = {}
    def sprite(self, ci, wi):
        k = (ci, wi)
        if k not in self.cache:
            segs = []
            for j, w_ in enumerate(self.ch[ci]):
                segs.append((w_[2].replace('_', ' ') + (' ' if j < len(self.ch[ci]) - 1 else ''), self.f, self.hi if j == wi else self.base))
            self.cache[k] = rich(segs)
        return self.cache[k]
    def draw(self, fr, t, x, y, a=1.0):
        for ci, c in enumerate(self.ch):
            st = c[0][0]; en = self.ch[ci + 1][0][0] if ci + 1 < len(self.ch) else c[-1][1] + 0.6
            en = min(en, c[-1][1] + 0.6)
            if st - 0.03 <= t < en:
                wi = 0
                for j, w_ in enumerate(c):
                    if t >= w_[0] - 0.03: wi = j
                p = prog(t, st - 0.03, 0.14)
                place(fr, self.sprite(ci, wi), x, y + (1 - eo3(p)) * 18, a * eo3(p), 0.9 + 0.1 * eback(p))
                return

# in-card check: while auditing (REELS_AUDIT=1), every sprite a reel script pastes INTO a card must sit fully inside that
# card's solid area (or fully outside it). Catches labels hanging off a card edge, text wider than its box, badges on borders.
# Intentional layering (a duck inside a box) uses Image.paste, which this check does not watch.
CARD_ISSUES = []
if os.environ.get('REELS_AUDIT'):
    _orig_ac = Image.Image.alpha_composite
    def _ac(self, im, dest=(0, 0), source=(0, 0)):
        import sys as _s
        f = _s._getframe(1); fn = f.f_code.co_filename
        if not fn.endswith(('eng.py', 'fx.py')) and self.mode == 'RGBA' and im.mode == 'RGBA':
            D = self.getchannel('A').point(lambda v: 255 if v > 200 else 0).getbbox()
            S = im.getchannel('A').point(lambda v: 255 if v > 100 else 0).getbbox()
            if D and S:
                dx, dy = (dest if len(dest) == 2 else dest[:2])
                S = (S[0] + dx, S[1] + dy, S[2] + dx, S[3] + dy)
                ix = min(S[2], D[2]) - max(S[0], D[0]); iy = min(S[3], D[3]) - max(S[1], D[1])
                inside = S[0] >= D[0] - 3 and S[1] >= D[1] - 3 and S[2] <= D[2] + 3 and S[3] <= D[3] + 3
                sw_, sh_, dw_, dh_ = S[2] - S[0], S[3] - S[1], D[2] - D[0], D[3] - D[1]
                near = min(S[0] - D[0], S[1] - D[1], D[2] - S[2], D[3] - S[3]) < 12
                fill_like = sw_ >= 0.8 * dw_ or sh_ >= 0.8 * dh_
                if ix > 4 and iy > 4 and sw_ * sh_ < dw_ * dh_ and (not inside or (near and not fill_like)):
                    CARD_ISSUES.append(f'{f.f_code.co_name}:{f.f_lineno}')
        return _orig_ac(self, im, dest, source)
    Image.Image.alpha_composite = _ac

# ---------- alignment audit (Shadab, Nov 8: "Never ever repeat alignment issue again") ----------
def _boxes(draw, t):
    global AUDIT
    AUDIT = []
    try: draw(t)
    finally: res, AUDIT = AUDIT, None
    return res

def audit(draw, dur, step=0.2, min_area=1800, safe=(48, 1032), persist=3, skip=()):
    """Run with REELS_AUDIT=1:  python <reel>.py audit
    Renders the reel every `step` seconds and FAILS on:
    1. PARTIAL OVERLAP: two things on screen cut into each other (a label half outside its card, a sticker over a card edge,
       a bubble across a phone edge). Fully inside another thing is fine, fully apart is fine.
    2. OUTSIDE SAFE AREA: anything past x 48 or x 1032, or above y 200 / below y 1600.
    3. IN-CARD SPILL: something pasted into a card that hangs over or touches its edge.
    Only on-screen problems that last `persist` samples in a row count (slide-ins and fades may pass through).
    skip = caller tags like 's1:88' allowed to overlap on purpose (only with Shadab's yes)."""
    hits = {}
    n = int(dur / step)
    for i in range(n):
        t = round(i * step, 3); bx = [b for b in _boxes(draw, t) if (b[2] - b[0]) * (b[3] - b[1]) >= min_area]
        seen = set()
        for j, A_ in enumerate(bx):
            if A_[0] < safe[0] or A_[2] > safe[1] or A_[1] < 200 or A_[3] > 1600:
                seen.add(('SAFE', A_[4], ''))
            for B_ in bx[j + 1:]:
                ix = min(A_[2], B_[2]) - max(A_[0], B_[0]); iy = min(A_[3], B_[3]) - max(A_[1], B_[1])
                if ix <= 6 or iy <= 6: continue
                ain = A_[0] >= B_[0] - 3 and A_[1] >= B_[1] - 3 and A_[2] <= B_[2] + 3 and A_[3] <= B_[3] + 3
                bin_ = B_[0] >= A_[0] - 3 and B_[1] >= A_[1] - 3 and B_[2] <= A_[2] + 3 and B_[3] <= A_[3] + 3
                if ain or bin_: continue
                k = tuple(sorted((A_[4], B_[4])))
                if k[0] in skip or k[1] in skip: continue
                seen.add(('OVERLAP',) + k)
        for k in seen: hits.setdefault(k, []).append(t)
    fails = []
    for k, ts in hits.items():
        run, best, prev = 1, 1, None
        for x in ts:
            run = run + 1 if prev is not None and abs(x - prev - step) < 1e-6 else 1; best = max(best, run); prev = x
        if best >= persist: fails.append((ts[0], k, ts[-1]))
    for tag in sorted(set(CARD_ISSUES)):
        fails.append((0.0, ('CARD', tag, ''), 0.0))
    for t0, k, t1 in sorted(fails):
        if k[0] == 'CARD': print(f'FIX {k[1]}: something pasted into a card hangs over its edge or touches it. Keep 24px inside, or move it outside'); continue
        if k[0] == 'SAFE': print(f'FIX {t0:.1f}s to {t1:.1f}s: {k[1]} goes outside the safe area')
        else: print(f'FIX {t0:.1f}s to {t1:.1f}s: {k[1]} and {k[2]} cut into each other. Move one fully inside or fully outside the other (24px gap)')
    if not os.environ.get('REELS_AUDIT'): print('NOTE: run with REELS_AUDIT=1 so the in-card check runs too')
    print('LAYOUT PASS: nothing overlaps, nothing outside the safe area' if not fails else f'LAYOUT FAIL: {len(fails)} problems')
    return not fails
