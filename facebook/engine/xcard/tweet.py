import json, html, sys, os
SPEC = json.load(open(sys.argv[1]))
ICONS = {
 'reply': '<path d="M9.5 5h5a7 7 0 0 1 0 14H12l-4.5 3.2V18.3A7 7 0 0 1 9.5 5z" fill="none" stroke="#536471" stroke-width="1.9" stroke-linejoin="round"/>',
 'repost': '<path d="M4.5 9.5 8 6l3.5 3.5M8 6.5V15a3 3 0 0 0 3 3h3.5M19.5 14.5 16 18l-3.5-3.5M16 17.5V9a3 3 0 0 0-3-3H9.5" fill="none" stroke="#536471" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
 'like': '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z" fill="none" stroke="#536471" stroke-width="1.9" stroke-linejoin="round"/>',
 'views': '<path d="M5 19V12M10 19V6M15 19v-9M20 19V9" fill="none" stroke="#536471" stroke-width="1.9" stroke-linecap="round"/>',
 'save': '<path d="M7 4.5h10v15l-5-3.6-5 3.6z" fill="none" stroke="#536471" stroke-width="1.9" stroke-linejoin="round"/>',
 'share': '<path d="M12 15V4.5M8 8.5l4-4 4 4M5 13v5.5h14V13" fill="none" stroke="#536471" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'}
def ic(k): return f'<svg width="38" height="38" viewBox="0 0 24 24">{ICONS[k]}</svg>'
def para(t):
    t = html.escape(t)
    import re
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return f'<p>{t}</p>'
for c in SPEC:
    n = len(c['text']); fs = 52 if n < 160 else 47 if n < 240 else 43
    body = ''.join(para(p) for p in c['text'].split('\n\n'))
    h = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file://{os.getcwd()}/Inter.ttf)}}
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:1350px;background:#fff}}
body{{font-family:I;color:#0F1419;display:flex;align-items:center;justify-content:center}}
.post{{width:1080px;padding:0 72px}}
.hd{{display:flex;align-items:center;gap:22px}}
#avatar{{width:108px;height:108px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3,#EA580C);flex:none}}
.nm{{font-weight:700;font-size:38px;letter-spacing:-.4px;font-variation-settings:"wght" 700}}
.hl{{font-size:31px;color:#536471;margin-top:4px}}
.dots{{margin-left:auto;align-self:flex-start;margin-top:18px;display:flex;gap:7px}}.dots i{{width:8px;height:8px;border-radius:50%;background:#536471;display:block}}
.tx{{margin-top:34px;font-size:{fs}px;line-height:1.3;letter-spacing:-.3px}}.tx p+p{{margin-top:{int(fs*0.62)}px}}.tx b{{font-variation-settings:"wght" 700;font-weight:700}}
.ts{{margin-top:38px;font-size:30px;color:#536471}}
.ln{{height:1.5px;background:#EFF3F4;margin-top:30px}}
.ac{{display:flex;justify-content:space-between;align-items:center;padding:24px 6px 0}}.ac .r{{display:flex;gap:30px}}
.wm{{position:fixed;right:30px;bottom:26px;font-size:24px;color:rgba(20,20,28,.55);font-variation-settings:"wght" 600}}
</style><div class="post"><div class="hd"><div id="avatar"></div><div><div class="nm">Shadab Shams</div><div class="hl">@shadabshams</div></div><div class="dots"><i></i><i></i><i></i></div></div>
<div class="tx">{body}</div><div class="ts">{html.escape(c["time"])} · {html.escape(c["date"])}</div><div class="ln"></div>
<div class="ac">{ic("reply")}{ic("repost")}{ic("like")}{ic("views")}<div class="r">{ic("save")}{ic("share")}</div></div></div><div class="wm">@shadabshams</div>'''
    open(c['slug'] + '.html', 'w').write(h)
print('ok', len(SPEC))
