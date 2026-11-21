# Run from the carousel folder (the one with data.json and lg/). Paths:
#   FONTS  = folder with inter/Inter[opsz,wght].ttf (Brain sandbox: /opt/sd-google-fonts)
#   CLAUDE_SVG = brand/assets/logos/claude.svg ; IG glyph = ig.svg.frag next to this script
import os
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get('FONTS', '/opt/sd-google-fonts')
CLAUDE_SVG = os.environ.get('CLAUDE_SVG', os.path.join(HERE, '..', '..', 'brand', 'assets', 'logos', 'claude.svg'))
# MP4 carousel engine, "Plug & Switch" (Nov 20 2026). White canvas, Inter, one gradient phrase on the cover.
# data.json -> s01..s07.html, each exposes frame(t) (t in seconds, t>50 = still). ?li=1 swaps the IG handle for the name.
import json, math, re
D = json.load(open('data.json'))
CL = re.search(r'<path[^>]*/>', open(CLAUDE_SVG).read()).group(0)
IG = open(os.path.join(HERE, 'ig.svg.frag')).read()
INK = '#0B0B0F'; GREY = '#5E5E6B'; MUTED = '#9A9AA6'; LINE = '#E8E8EE'

CSS = '''@font-face{font-family:Inter;src:url("file://__FONTS__/inter/Inter%5Bopsz,wght%5D.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#fff;color:#0B0B0F;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.g{background:linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:6px}
.top{position:absolute;top:52px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center}
.eb{font:800 20px Inter;letter-spacing:2.6px}
.pg{font:700 20px Inter;color:#B4B4BE;letter-spacing:1px}
.ttl{position:absolute;left:64px;right:64px;top:104px;font:900 86px/1 Inter;letter-spacing:-3.4px}
.sub{position:absolute;left:66px;right:64px;top:204px;font:600 32px/1.25 Inter;color:#5E5E6B;letter-spacing:-.5px}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;align-items:center;gap:12px;font:800 24px Inter}
.foot svg.ig{width:30px;height:30px}
.dots{margin-left:auto;display:flex;gap:10px;align-items:center}
.dots i{width:12px;height:12px;border-radius:50%;background:#E3E3EA}
.dots i.on{width:38px;border-radius:7px;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)}
.nx{width:58px;height:58px;border-radius:50%;background:#0B0B0F;display:grid;place-items:center;margin-left:18px}
.port{position:absolute;width:104px;height:104px;border-radius:28px;background:#fff;border:2px solid #ECECF2;box-shadow:0 16px 40px rgba(20,20,50,.10);display:grid;place-items:center}
.port svg{width:58px;height:58px}
.row{position:absolute;left:258px;right:64px;height:146px;border-radius:26px;background:#fff;border:2px solid #ECECF2;display:flex;align-items:center;gap:24px;padding:0 28px 0 24px;transition:none}
.lg{width:84px;height:84px;border-radius:20px;background:#fff;border:1.5px solid #EEEEF3;display:grid;place-items:center;overflow:hidden;flex:none}
.lg img{width:100%;height:100%;object-fit:cover}
.lg img.si{width:56%;height:56%;object-fit:contain}
.tx{flex:1;min-width:0}
.tx b{display:block;font:800 31px/1.1 Inter;letter-spacing:-.8px}
.tx p{font:500 21px/1.3 Inter;color:#5E5E6B;margin-top:7px}
.rt{display:flex;flex-direction:column;align-items:flex-end;gap:12px;flex:none}
.tg{width:70px;height:40px;border-radius:20px;background:#E4E4EA;position:relative}
.tg i{position:absolute;top:4px;left:4px;width:32px;height:32px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.18)}
.st{font:800 22px Inter;color:#0B0B0F;letter-spacing:-.3px;font-variant-numeric:tabular-nums}
.st small{font:600 15px Inter;color:#9A9AA6;margin-left:4px}
svg.wires{position:absolute;left:0;top:0;width:1080px;height:1350px;pointer-events:none}
'''

def logo(it, size_cls=''):
    if it.get('si'):
        return f'<div class="lg {size_cls}"><img class="si" src="lg/si/{it["si"]}.svg"></div>'
    return f'<div class="lg {size_cls}"><img src="lg/av/{it["owner"]}.png"></div>'

def kfmt(n):
    return f'{n/1000:.1f}k'.replace('.0k', 'k') if n >= 1000 else str(n)

def foot(active, n):
    dots = ''.join(f'<i class="{"on" if i == active else ""}"></i>' for i in range(n))
    return (f'<div class="foot">{IG}<span id="hd">@shadabdoai</span><div class="dots">{dots}</div>'
            f'<div class="nx"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>')

LIJS = '''<script>if(location.search.includes('li=1')){const h=document.getElementById('hd');if(h)h.textContent='Muhammad Shadab Shams';const i=document.querySelector('.foot svg.ig');if(i)i.remove();document.querySelectorAll('.fhd').forEach(e=>e.textContent='Muhammad Shadab Shams');}</script>'''

def page(name, body, js):
    open(name + '.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('__FONTS__', FONTS)}</style></head><body>{body}{LIJS}<script>{js}\nconst T=parseFloat(new URLSearchParams(location.search).get("t")||"99");frame(T);</script></body></html>')

EASE = 'const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);const cl=x=>Math.max(0,Math.min(1,x));'

# ---------- cover ----------
def cover():
    items = [it for g in D['groups'] for it in g['items']]
    cx, cy = 540, 500
    tiles, wires = '', ''
    for k, it in enumerate(items):
        r, c = divmod(k, 5)
        x = 112 + c * 174; y = 664 + r * 124
        gcol = D['groups'][r]['color']
        tiles += (f'<div class="tl" id="t{k}" style="left:{x}px;top:{y}px">{logo(it)}<span>{it["short"]}</span>'
                  f'<em style="background:{gcol}"></em></div>')
        tx, ty = x + 76, y
        wires += (f'<path id="w{k}" d="M{cx} {cy+70} C {cx} {cy+150}, {tx} {ty-90}, {tx} {ty}" stroke="{gcol}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
                  f'<path d="M{cx} {cy+70} C {cx} {cy+150}, {tx} {ty-90}, {tx} {ty}" stroke="#EDEDF2" stroke-width="2" fill="none" class="bg"/>')
    css = ('<style>.tl{position:absolute;width:152px;height:108px;border-radius:22px;background:#fff;border:2px solid #ECECF2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}'
           '.tl .lg{width:52px;height:52px;border-radius:14px}.tl span{font:700 15px Inter;color:#3A3A46;letter-spacing:-.2px;white-space:nowrap}'
           '.tl em{position:absolute;top:10px;right:10px;width:12px;height:12px;border-radius:50%}'
           '.core{position:absolute;left:470px;top:430px;width:140px;height:140px;border-radius:38px;background:#fff;border:2px solid #ECECF2;box-shadow:0 22px 60px rgba(109,40,217,.16);display:grid;place-items:center}'
           '.core svg{width:78px;height:78px}.cnt{position:absolute;left:0;right:0;top:1170px;text-align:center;font:600 26px Inter;color:#5E5E6B}'
           '.cnt b{font:900 40px Inter;color:#0B0B0F;font-variant-numeric:tabular-nums}</style>')
    body = (css + f'<div class="top"><div class="eb" style="color:#6D28D9">FREE · OPEN SOURCE</div><div class="pg">01 / 07</div></div>'
            f'<div style="position:absolute;left:0;right:0;top:122px;text-align:center;font:900 82px/1.04 Inter;letter-spacing:-3.2px">{D["hook1"]}<br><span class="g">{D["hook2"]}</span></div>'
            f'<svg class="wires" id="wsv">{wires}</svg><div class="core"><svg viewBox="0 0 24 24">{CL}</svg></div>{tiles}'
            f'<div class="cnt"><b id="cn">0</b> / 20 connected</div>' + foot(0, 7))
    js = EASE + '''
const W=[...Array(20).keys()].map(k=>document.getElementById('w'+k));W.forEach(w=>{const L=w.getTotalLength();w.dataset.l=L;w.style.strokeDasharray=L;});
function frame(t){let n=0;for(let k=0;k<20;k++){const s=0.5+k*0.27,p=t>50?1:ease((t-s)/0.45);const w=W[k];w.style.strokeDashoffset=w.dataset.l*(1-p);
const tl=document.getElementById('t'+k);const on=p>=0.98;tl.style.borderColor=on?'#DCD3F5':'#ECECF2';tl.style.opacity=on?1:0.42;tl.style.filter=on?'none':'grayscale(1)';
tl.querySelector('em').style.opacity=on?1:0;tl.style.transform=`scale(${on?1:0.94}) translateY(${on?0:4}px)`;if(on)n++;}
document.getElementById('cn').textContent=n;}'''
    page('s01', body, js)

# ---------- group slides ----------
def group(gi):
    g = D['groups'][gi]; col = g['color']
    top0 = 316; RH = 146; GAP = 22
    rows, wires = '', ''
    portY = top0 + (5 * RH + 4 * GAP) / 2
    for i, it in enumerate(g['items']):
        y = top0 + i * (RH + GAP); yc = y + RH / 2
        rows += (f'<div class="row" id="r{i}" style="top:{y}px">{logo(it)}<div class="tx"><b>{it["name"]}</b><p>{it["job"]}</p></div>'
                 f'<div class="rt"><div class="tg" id="g{i}"><i></i></div><div class="st">{kfmt(it["stars"])}<small>stars</small></div></div></div>')
        wires += (f'<path d="M168 {portY} C 214 {portY}, 214 {yc}, 258 {yc}" stroke="#EDEDF2" stroke-width="3" fill="none"/>'
                  f'<path id="w{i}" d="M168 {portY} C 214 {portY}, 214 {yc}, 258 {yc}" stroke="{col}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    body = (f'<div class="top"><div class="eb" style="color:{col}">{g["eyebrow"]}</div><div class="pg">0{gi+2} / 07</div></div>'
            f'<div class="ttl">{g["title"]}</div><div class="sub">{g["sub"]}</div>'
            f'<svg class="wires">{wires}</svg><div class="port" style="left:64px;top:{portY-52}px"><svg viewBox="0 0 24 24">{CL}</svg></div>{rows}' + foot(gi + 1, 7))
    js = EASE + f'''const COL="{col}";const W=[0,1,2,3,4].map(i=>document.getElementById('w'+i));W.forEach(w=>{{const L=w.getTotalLength();w.dataset.l=L;w.style.strokeDasharray=L;}});
function frame(t){{for(let i=0;i<5;i++){{const s=0.6+i*1.3;const p=t>50?1:ease((t-s)/0.5);const q=t>50?1:ease((t-s-0.45)/0.3);
W[i].style.strokeDashoffset=W[i].dataset.l*(1-p);const r=document.getElementById('r'+i);const live=t<50&&t>=s&&t<s+1.3;
r.style.borderColor=live?COL:(q>=1?'#E3DDF3':'#ECECF2');r.style.boxShadow=live?'0 18px 44px rgba(20,20,50,.12)':'none';r.style.transform=live?'scale(1.015)':'none';
r.style.opacity=(t>50||t>=s-0.3)?1:0.5;const g=document.getElementById('g'+i);g.style.background=q>0.5?'linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)':'#E4E4EA';g.querySelector('i').style.left=(4+30*q)+'px';}}}}'''
    page(f's0{gi+2}', body, js)

# ---------- start-with slide ----------
def start():
    picks = D['start']; rows = ''
    for i, it in enumerate(picks):
        y = 356 + i * 200
        rows += (f'<div class="row" id="r{i}" style="left:64px;top:{y}px;height:168px">{logo(it)}<div class="tx"><b>{it["name"]}</b><p>{it["why"]}</p></div>'
                 f'<div class="rt"><div class="tg" id="g{i}"><i></i></div></div></div>')
    body = (f'<div class="top"><div class="eb" style="color:#6D28D9">START HERE</div><div class="pg">06 / 07</div></div>'
            f'<div class="ttl">Don\'t connect all 20.</div><div class="sub">Plug in these 3 first, then add one at a time.</div>{rows}'
            f'<div id="nt" style="position:absolute;left:64px;right:64px;top:982px;border-radius:24px;background:#F7F5FC;padding:34px 36px;font:600 27px/1.38 Inter;color:#3A3A46">'
            f'<b style="color:#0B0B0F;font-weight:800">Why fewer wins:</b> {D["note"]}</div>' + foot(5, 7))
    js = EASE + '''function frame(t){for(let i=0;i<3;i++){const s=0.5+i*0.9,p=t>50?1:ease((t-s)/0.5),q=t>50?1:ease((t-s-0.4)/0.3);const r=document.getElementById('r'+i);
r.style.opacity=p;r.style.transform=`translateX(${(1-p)*60}px)`;const g=document.getElementById('g'+i);g.style.background=q>0.5?'linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)':'#E4E4EA';g.querySelector('i').style.left=(4+30*q)+'px';}
const n=document.getElementById('nt');const p=t>50?1:ease((t-3.6)/0.6);n.style.opacity=p;n.style.transform=`translateY(${(1-p)*30}px)`;}'''
    page('s06', body, js)

# ---------- comment trigger ----------
def trigger():
    W = D['word']
    ticks = ''.join(f'<div class="ck" id="k{i}"><i><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></i>{x}</div>' for i, x in enumerate(D['gets']))
    css = ('<style>.big{position:absolute;left:64px;right:64px;top:300px;font:900 128px/0.98 Inter;letter-spacing:-5px}'
           '.cb{position:absolute;left:64px;right:64px;top:600px;height:112px;border-radius:56px;border:2px solid #E6E6EC;display:flex;align-items:center;padding:0 22px 0 26px;gap:18px;background:#fff;box-shadow:0 14px 40px rgba(20,20,50,.08)}'
           '.cb .av{width:64px;height:64px;border-radius:50%;background:#EDEDF2}.cb .ty{flex:1;font:700 36px Inter;letter-spacing:.5px}.cb .ty u{text-decoration:none;display:inline-block;width:3px;height:38px;background:#0B0B0F;vertical-align:-6px;margin-left:3px}'
           '.cb .po{font:800 30px Inter;color:#C7C7D1}.dm{position:absolute;left:64px;right:64px;top:770px;border-radius:30px;background:#F7F5FC;padding:34px 38px}'
           '.dm h4{font:800 26px Inter;color:#6D28D9;letter-spacing:2px;margin-bottom:20px}.ck{display:flex;align-items:center;gap:20px;font:700 33px Inter;letter-spacing:-.6px;padding:13px 0}'
           '.ck i{width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3,#EA580C);display:grid;place-items:center;flex:none}'
           '.fl{position:absolute;left:64px;right:64px;top:1150px;font:600 27px/1.35 Inter;color:#5E5E6B}.fl b{color:#0B0B0F;font-weight:800}</style>')
    body = (css + f'<div class="top"><div class="eb" style="color:#6D28D9">FREE LIST</div><div class="pg">07 / 07</div></div>'
            f'<div class="ttl">{D["trig_title"]}</div><div class="sub">{D["trig_sub"]}</div>'
            f'<div class="big">Comment<br>{W}</div>'
            f'<div class="cb"><div class="av"></div><div class="ty"><span id="ty"></span><u id="cu"></u></div><div class="po" id="po">Post</div></div>'
            f'<div class="dm" id="dm"><h4>I\'LL DM YOU</h4>{ticks}</div>'
            f'<div class="fl" id="fl">Follow <b class="fhd">@shadabdoai</b> first, so my DM lands in your inbox, not in requests.</div>' + foot(6, 7))
    js = EASE + f'''const WD="{W}";function frame(t){{const n=t>50?WD.length:Math.floor(cl((t-0.6)/1.2)*WD.length+0.0001);document.getElementById('ty').textContent=WD.slice(0,n);
document.getElementById('cu').style.opacity=(t>50||Math.floor(t*2.5)%2==0)?1:0;document.getElementById('po').style.color=n==WD.length?'#2F6BFF':'#C7C7D1';
const d=document.getElementById('dm');const p=t>50?1:ease((t-2.2)/0.6);d.style.opacity=p;d.style.transform=`translateY(${{(1-p)*36}}px)`;
for(let i=0;i<{len(D['gets'])};i++){{const k=document.getElementById('k'+i);const q=t>50?1:ease((t-2.8-i*0.55)/0.4);k.style.opacity=q;k.style.transform=`translateX(${{(1-q)*28}}px)`;}}
const f=document.getElementById('fl');const r=t>50?1:ease((t-4.8)/0.6);f.style.opacity=r;}}'''
    page('s07', body, js)

cover()
for gi in range(4): group(gi)
start(); trigger()
print('built 7 slides')
