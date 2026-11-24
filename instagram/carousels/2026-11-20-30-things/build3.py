import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
D = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))
CLAUDE_SVG = open(os.path.join(ROOT, 'brand/assets/logos/claude.svg'), encoding='utf-8').read()
CLAUDE = re.search(r'<path fill="#D97757"[^>]*/>', CLAUDE_SVG).group(0)
IG = '<span class="igl"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0B0B0F" stroke-width="2.1"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="#0B0B0F"/></svg></span>'
FONTS_DIR = os.environ.get('FONTS_DIR', '/opt/sd-google-fonts')
if os.path.isdir(FONTS_DIR):
    FONTS = f'''@font-face{{font-family:Inter;src:url("file://{FONTS_DIR}/inter/Inter%5Bopsz,wght%5D.ttf");font-weight:100 900}}
@font-face{{font-family:JBM;src:url("file://{FONTS_DIR}/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf");font-weight:100 800}}'''
else:
    FONTS = ''
V, M, O = '#6D28D9', '#C026D3', '#EA580C'
CSS = FONTS + '''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#fff;color:#0B0B0F;font-family:Inter,system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.g{background:linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:4px}
.av{object-fit:cover;display:block}
.pg{position:absolute;top:56px;right:64px;font:700 22px JBM,monospace;color:#B0B0B8;letter-spacing:1px}
.eb{position:absolute;top:56px;left:64px;font:800 21px Inter,sans-serif;letter-spacing:2.6px;color:#6D28D9}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;align-items:center;gap:10px;font:700 24px Inter,sans-serif}
.foot .r{margin-left:auto;display:flex;align-items:center;gap:14px}
.dots{display:flex;gap:8px}.dots i{width:12px;height:12px;border-radius:50%;background:#E6E6EB;display:block}
.dots i.on{background:linear-gradient(90deg,#6D28D9,#EA580C);width:30px;border-radius:6px}
.arrow{width:50px;height:50px;border-radius:50%;background:#0B0B0F;display:grid;place-items:center}
'''
ARROW = '<div class="arrow"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'
N = 8
def foot(cur, arrow=True):
    dots = '<div class="dots">' + ''.join(f'<i class="{"on" if k == cur else ""}"></i>' for k in range(N)) + '</div>'
    return f'<div class="foot">{IG}<span class="handle">@shadabdoai</span><div class="r">{dots}{ARROW if arrow else ""}</div></div>'
def wrap(body, css, js):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body>{body}
<script>const ease=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);
function frame(t){{ {js} }}
const q=new URLSearchParams(location.search);if(q.get('li')){{document.querySelectorAll('.igl').forEach(e=>e.remove());document.querySelectorAll('.handle').forEach(h=>h.textContent='Muhammad Shadab Shams');}}
frame(parseFloat(q.get('t')||'99'));</script></body></html>'''
k = lambda n: f'{n/1000:.0f}k'
out = {}
ROWCSS = '''
.h{position:absolute;left:64px;right:64px;top:112px;font:900 84px/1.0 Inter,sans-serif;letter-spacing:-3.4px}
.s{position:absolute;left:64px;top:206px;font:700 36px Inter,sans-serif;letter-spacing:-.8px;color:#55555F}
.hd{position:absolute;left:64px;right:64px;top:290px;display:flex;justify-content:space-between;font:700 16px JBM,monospace;letter-spacing:2px;color:#9A9AA6}
.rows{position:absolute;left:64px;right:64px;top:322px;display:flex;flex-direction:column;gap:14px}
.row{height:132px;border-radius:24px;border:2px solid #ECECF1;background:#fff;display:flex;align-items:center;gap:24px;padding:0 28px;box-shadow:0 8px 22px rgba(17,17,40,.05)}
.row img{width:78px;height:78px;border-radius:18px;flex:none;border:1px solid #EEE}
.tx{flex:1;min-width:0}.tx .a{display:flex;align-items:center;gap:12px}.tx b{font:800 33px Inter,sans-serif;letter-spacing:-.8px;white-space:nowrap}
.role{font:800 14px Inter,sans-serif;letter-spacing:1.4px;text-transform:uppercase;border-radius:8px;padding:5px 10px;color:#6D28D9;background:#F3EEFF}
.tx p{font:500 23px Inter,sans-serif;color:#5B5B66;margin-top:7px;white-space:nowrap}
.st{text-align:right;min-width:110px}.st b{display:block;font:800 32px Inter,sans-serif;letter-spacing:-1px}.st small{font:600 15px Inter,sans-serif;color:#9A9AA6;letter-spacing:.4px}
'''
ROWJS = '''const still=t>50;const act=still?-1:Math.min(NR-1,Math.floor((t-0.9)/1.15));
for(let j=0;j<NR;j++){const r=document.getElementById('r'+j);const a=still?1:ease((t-j*0.08)/0.45);const on=act===j;
 r.style.opacity=a;r.style.transform='translateY('+((1-a)*30)+'px)'+(on?' scale(1.02)':'');
 r.style.borderColor=on?'#8B5CF6':'#ECECF1';r.style.background=on?'#FAF7FF':'#fff';
 r.style.boxShadow=on?'0 0 0 5px rgba(139,92,246,.13),0 14px 30px rgba(76,29,149,.12)':'0 8px 22px rgba(17,17,40,.05)';
 const s=document.getElementById('s'+j);if(s)s.style.color=on?'#6D28D9':'#0B0B0F';}
const h=document.querySelector('.h');const ha=still?1:ease(t/0.5);h.style.opacity=ha;h.style.transform='translateY('+((1-ha)*20)+'px)';'''
for i, T in enumerate(D['teams']):
    rows = ''.join(f'<div class="row" id="r{j}"><img class="av" src="av/{r[0]}.png"><div class="tx"><div class="a"><b>{r[1]}</b><span class="role">{r[2]}</span></div><p>{r[3]}</p></div><div class="st"><b id="s{j}">{k(r[4])}</b><small>GitHub stars</small></div></div>' for j, r in enumerate(T['rows']))
    body = (f'<div class="eb">TEAM {i+1} OF 5</div><div class="pg">{i+2:02d} / {N:02d}</div><div class="h">{T["name"]}</div><div class="s">{T["sub"]}.</div>'
            f'<div class="hd"><span>ADD-ON AND ITS JOB</span><span>STARS</span></div><div class="rows">{rows}</div>' + foot(i + 1))
    out[f's{i+2:02d}'] = wrap(body, ROWCSS, 'const NR=6;' + ROWJS)
cx, cy, R, RA = 540, 800, 238, 372
SEG = 72
def col(f):
    st = [(0, (109, 40, 217)), (.55, (192, 38, 211)), (1, (234, 88, 12))]
    for (a, c1), (b, c2) in zip(st, st[1:]):
        if a <= f <= b:
            u = (f - a) / (b - a); return 'rgb(%d,%d,%d)' % tuple(int(c1[m] + (c2[m] - c1[m]) * u) for m in range(3))
def pt(r, ang):
    a = math.radians(ang - 90); return cx + r * math.cos(a), cy + r * math.sin(a)
segs = ''
for j in range(SEG):
    a0, a1 = 360 * j / SEG, 360 * (j + 1) / SEG + 0.15
    x0, y0 = pt(R, a0); x1, y1 = pt(R, a1)
    segs += f'<path id="g{j}" d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{col(j / SEG)}" stroke-width="30" fill="none" opacity="0"/>'
ticks = ''.join((lambda a: (lambda p, q: f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#D9D9E0" stroke-width="{3 if j % 5 == 0 else 2}" stroke-linecap="round"/>')(pt(R - 34, a), pt(R - (52 if j % 5 == 0 else 44), a)))(360 * j / 60) for j in range(60))
allr = [r for T in D['teams'] for r in T['rows']]
avs = ''
for j, r in enumerate(allr):
    x, y = pt(RA, 360 * (j + 0.5) / 30); s = 66
    avs += f'<img class="av oa" id="a{j}" src="av/{r[0]}.png" style="left:{x - s/2:.0f}px;top:{y - s/2:.0f}px;width:{s}px;height:{s}px">'
CCSS = '''
.h1{position:absolute;left:0;right:0;top:118px;text-align:center;font:900 96px/1.02 Inter,sans-serif;letter-spacing:-4px}
svg.d{position:absolute;left:0;top:0}
.oa{position:absolute;border-radius:18px;border:3px solid #fff;box-shadow:0 6px 14px rgba(17,17,40,.14)}
.core{position:absolute;left:0;right:0;top:''' + str(cy - 92) + '''px;text-align:center}
.core .lg{width:104px;height:104px;margin:0 auto;border-radius:28px;background:#FFF4EE;display:grid;place-items:center;border:2px solid #F6DCCB}
.core b{display:block;font:900 64px Inter,sans-serif;letter-spacing:-2px;margin-top:10px}.core span{font:600 22px Inter,sans-serif;color:#6B6B76}
'''
body = (f'<div class="pg">01 / {N:02d}</div><div class="h1">30 things to install<br><span class="g">in Claude Code</span></div>'
        f'<svg class="d" width="1080" height="1350"><circle cx="{cx}" cy="{cy}" r="{R}" stroke="#F0EEF6" stroke-width="30" fill="none"/>{segs}{ticks}'
        f'<g id="hand"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - R + 6}" stroke="#0B0B0F" stroke-width="7" stroke-linecap="round"/><circle cx="{cx}" cy="{cy - R + 6}" r="11" fill="#0B0B0F"/></g></svg>{avs}'
        f'<div class="core"><div class="lg"><svg width="64" height="64" viewBox="0 0 24 24">{CLAUDE}</svg></div><b><em id="cn" style="font-style:normal">0</em>/30</b><span>add-ons installed</span></div>' + foot(0))
js = f'''const still=t>50;const p=still?1:ease((t-0.3)/6.2);
for(let j=0;j<{SEG};j++)document.getElementById('g'+j).setAttribute('opacity',(j+1)/{SEG}<=p+1e-4?1:0);
document.getElementById('hand').setAttribute('transform','rotate('+(360*p)+' {cx} {cy})');document.getElementById('hand').style.opacity=still?0:1;
let n=0;for(let j=0;j<30;j++){{const e=document.getElementById('a'+j);const on=p>=(j+0.5)/30;if(on)n++;e.style.filter=on?'none':'grayscale(1)';e.style.opacity=on?1:.3;e.style.transform='scale('+(on?1:.82)+')';}}
document.getElementById('cn').textContent=n;'''
out['s01'] = wrap(body, CCSS, js)
picks = [(0, 1, 'build'), (1, 2, 'design'), (2, 1, 'research'), (3, 0, 'content'), (4, 2, 'office')]
rows = ''
for m, (ti, ri, lab) in enumerate(picks):
    r = D['teams'][ti]['rows'][ri]
    rows += f'<div class="row" id="r{m}"><img class="av" src="av/{r[0]}.png"><div class="tx"><div class="a"><b>{r[1]}</b><span class="role">{lab}</span></div><p>{r[3]}</p></div><div class="tk" id="t{m}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div></div>'
SCSS = ROWCSS + '''.tk{width:50px;height:50px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3);display:grid;place-items:center;flex:none}
.row{height:150px}.rows{gap:16px}
'''
body = (f'<div class="eb">THE STARTER FIVE</div><div class="pg">07 / {N:02d}</div><div class="h">Don\'t install all 30.</div><div class="s">Start with one per team. Add more when you feel the gap.</div>'
        f'<div class="hd"><span>IF YOU ONLY INSTALL 5</span><span></span></div><div class="rows">{rows}</div>' + foot(6))
js = 'const NR=5;' + ROWJS.replace("Math.floor((t-0.9)/1.15)", "Math.floor((t-1.2)/1.2)") + '''
for(let m=0;m<5;m++){const tk=document.getElementById('t'+m);const b=still?1:ease((t-1.5-m*1.2)/0.3);tk.style.transform='scale('+b+')';}'''
out['s07'] = wrap(body, SCSS, js)
TCSS = '''
.h{position:absolute;left:64px;right:64px;top:112px;font:900 84px/1.0 Inter,sans-serif;letter-spacing:-3.4px}
.s{position:absolute;left:64px;top:206px;font:700 36px Inter,sans-serif;letter-spacing:-.8px;color:#55555F}
.big{position:absolute;left:64px;right:64px;top:330px;font:900 132px/0.95 Inter,sans-serif;letter-spacing:-6px}
.cbox{position:absolute;left:64px;right:64px;top:640px;height:112px;border-radius:56px;border:2px solid #E4E4EA;background:#fff;box-shadow:0 12px 30px rgba(17,17,40,.08);display:flex;align-items:center;gap:20px;padding:0 34px 0 22px}
.cbox .me{width:68px;height:68px;border-radius:50%;background:#EDEDF2;flex:none}
.cbox .txt{font:800 40px Inter,sans-serif;letter-spacing:.5px;flex:1}.cbox .car{display:inline-block;width:3px;height:42px;background:#0B0B0F;vertical-align:-6px;margin-left:3px}
.cbox .post{font:800 30px Inter,sans-serif;color:#B9C7FF}
.dm{position:absolute;left:64px;right:64px;top:796px;border-radius:28px;border:2px solid #ECECF1;background:#FAF8FF;padding:28px 34px}
.dm .t{font:800 17px Inter,sans-serif;letter-spacing:2.2px;color:#6D28D9;margin-bottom:10px}
.it{display:flex;align-items:center;gap:18px;padding:14px 0;font:700 32px Inter,sans-serif;letter-spacing:-.6px}
.it i{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3);display:grid;place-items:center;flex:none}
.fl{position:absolute;left:64px;right:64px;top:1170px;font:600 28px Inter,sans-serif;color:#55555F}.fl b{color:#0B0B0F}
'''
TICK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
items = ['All 30 add-ons in one list', 'The link to every repo', "The 5 I'd install first"]
body = (f'<div class="eb">FREE LIST</div><div class="pg">08 / {N:02d}</div><div class="h">Want all 30 links?</div><div class="s">One word in the comments is enough.</div>'
        '<div class="big">Comment<br><span class="g">AGENT</span></div>'
        '<div class="cbox" id="cb"><div class="me"></div><div class="txt"><span id="typed"></span><span class="car" id="car"></span></div><div class="post" id="post">Post</div></div>'
        '<div class="dm" id="dm"><div class="t">I\'LL DM YOU</div>' + ''.join(f'<div class="it" id="i{m}"><i>{TICK}</i>{x}</div>' for m, x in enumerate(items)) + '</div>'
        '<div class="fl" id="fl">Follow <b class="handle">@shadabdoai</b> first, so the DM reaches you.</div>' + foot(7, False))
js = '''const still=t>50;const W='AGENT';const n=still?5:Math.max(0,Math.min(5,Math.floor((t-0.9)/0.22)));
document.getElementById('typed').textContent=W.slice(0,n);document.getElementById('car').style.opacity=still?0:((Math.floor(t*2.2)%2)?1:0);
document.getElementById('post').style.color=n>=5?'#2F6BFF':'#B9C7FF';
const d=document.getElementById('dm');const da=still?1:ease((t-2.4)/0.5);d.style.opacity=da;d.style.transform='translateY('+((1-da)*30)+'px)';
for(let m=0;m<3;m++){const e=document.getElementById('i'+m);const a=still?1:ease((t-3.0-m*0.5)/0.35);e.style.opacity=a;e.style.transform='translateX('+((1-a)*-20)+'px)';}
const f=document.getElementById('fl');f.style.opacity=still?1:ease((t-4.8)/0.5);
const b=document.querySelector('.big');const ba=still?1:ease(t/0.5);b.style.opacity=ba;'''
out['s08'] = wrap(body, TCSS, js)
for nm, html in out.items():
    open(os.path.join(HERE, nm + '.html'), 'w', encoding='utf-8').write(html)
print(sorted(out))
