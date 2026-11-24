import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Pascio-style real-object engine: white bg, real cutouts, pixel-real UI cards, real app tiles
import html as H, sys, os, re
sys.path.insert(0,STUDIO+'/engine'); import logos
R=STUDIO+'/objects/'
def e(s): return H.escape(s)
BASE='''<html><head><meta charset="utf-8"><style>@font-face{font-family:Inter;src:url(file://'+STUDIO+'/fonts/Inter.ttf)}@font-face{font-family:JBM;src:url(file://'+STUDIO+'/fonts/JetBrainsMono.ttf)}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#fff;font-family:Inter;color:#0B0B0F;position:relative;overflow:hidden}
.ob{position:absolute;filter:drop-shadow(0 18px 22px rgba(0,0,0,.13))}.ui{position:absolute;font-family:Inter}
.h{font:800 92px/1.0 Inter;letter-spacing:-3.6px}.lab{font:600 30px/1.2 Inter;color:#0B0B0F;letter-spacing:-.4px}.mut{color:#8A8A94}
.hand{position:absolute;font:700 34px/1.15 Inter;letter-spacing:-.5px}
</style></head><body>@@B@@</body></html>'''
G='linear-gradient(90deg,#6D28D9,#DB2777,#EA580C)'
def page(b): return BASE.replace('@@B@@',b)
def bar(x,y,w=120): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:10px;border-radius:5px;background:{G}"></div>'
def ob(name,x,y,w,rot=0,z=1): return f'<img class="ob" src="{R}{name}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">'
def white(name):
    s_=open(logos.svg(name)).read()
    s_=re.sub(r'fill="(?!none)[^"]*"','fill="#FFFFFF"',s_)
    if 'fill="#FFFFFF"' not in s_: s_=s_.replace('<svg ','<svg fill="#FFFFFF" ',1)
    return logos.w(name+'_w',s_)
def tile(name,s=150):
    if name in ('googlecalendar','calendar'):
        return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s*.23)}px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.16),inset 0 0 0 1px rgba(0,0,0,.06)"><div style="font:700 {int(s*.16)}px Inter;color:#FF3B30">MON</div><div style="font:400 {int(s*.5)}px/1 Inter;letter-spacing:-1px">14</div></div>'
    if not logos.has(name):
        return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s*.23)}px;background:#8E8E96;color:#fff;display:flex;align-items:center;justify-content:center;font:800 {int(s*.42)}px Inter;box-shadow:0 10px 26px rgba(0,0,0,.16)">{e(name[:1].upper())}</div>'
    hx=logos.HEX.get(name)
    if name in ('huggingface',):
        return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s*.23)}px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.16),inset 0 0 0 1px rgba(0,0,0,.06)"><img src="{logos.svg(name)}" style="width:{int(s*.62)}px;height:{int(s*.62)}px;object-fit:contain"></div>'
    if name in logos.PREF or not hx or hx.upper() in ('000000','181717','0B0B0F','FFFFFF'):
        bg='#fff' if name in logos.PREF else '#0B0B0F'; src=logos.svg(name)
        if bg=='#0B0B0F': src=white(name)
        return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s*.23)}px;background:{bg};display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.16),inset 0 0 0 1px rgba(0,0,0,.06)"><img src="{src}" style="width:{int(s*.56)}px;height:{int(s*.56)}px;object-fit:contain"></div>'
    src=white(name)
    return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s*.23)}px;background:#{hx};display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.16)"><img src="{src}" style="width:{int(s*.56)}px;height:{int(s*.56)}px;object-fit:contain"></div>'
def at(x,y,inner,rot=0,z=2,w=None): return f'<div class="ui" style="left:{x}px;top:{y}px;{"width:%dpx;"%w if w else ""}transform:rotate({rot}deg);z-index:{z}">{inner}</div>'
def notif(app,title,body,when='now',w=560):
    return f'<div style="width:{w}px;background:rgba(245,245,247,.97);border-radius:30px;padding:22px 24px;display:flex;gap:18px;box-shadow:0 14px 40px rgba(0,0,0,.14)">{tile(app,76)}<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font:700 27px Inter"><span>{e(title)}</span><span style="font:500 23px Inter;color:#8A8A94">{e(when)}</span></div><div style="font:500 26px/1.28 Inter;color:#2A2A30;margin-top:4px">{body}</div></div></div>'
def screentime(val,sub,w=430):
    bars=''.join(f'<div style="flex:1;background:#2F7BF6;border-radius:6px;height:{h}px"></div>' for h in [60,88,72,110,96,140,124])
    return f'<div style="width:{w}px;background:#fff;border-radius:30px;padding:26px 28px;box-shadow:0 14px 40px rgba(0,0,0,.14),inset 0 0 0 1px #EEE"><div style="font:600 24px Inter;color:#8A8A94">Daily Average</div><div style="font:800 58px Inter;letter-spacing:-1.5px;margin:2px 0 6px">{e(val)}</div><div style="font:600 22px Inter;color:#8A8A94;margin-bottom:16px">{e(sub)}</div><div style="display:flex;gap:10px;align-items:flex-end;height:140px">{bars}</div></div>'
def toggle(label,on=True,w=470):
    return f'<div style="width:{w}px;background:#fff;border-radius:26px;padding:24px 28px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 14px 40px rgba(0,0,0,.13),inset 0 0 0 1px #EEE"><span style="font:700 32px Inter;letter-spacing:-.5px">{e(label)}</span><div style="width:104px;height:62px;border-radius:31px;background:{"#34C759" if on else "#E5E5EA"};position:relative;flex:none"><div style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:54px;height:54px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.2)"></div></div></div>'
def stat(label,val,delta=None,w=420):
    dl=f'<span style="font:700 26px Inter;color:#16A34A;margin-left:12px">{e(delta)}</span>' if delta else ''
    return f'<div style="width:{w}px;background:#fff;border-radius:26px;padding:24px 28px;box-shadow:0 14px 40px rgba(0,0,0,.13),inset 0 0 0 1px #EEE"><div style="font:600 24px Inter;color:#8A8A94">{e(label)}</div><div style="font:800 56px Inter;letter-spacing:-1.6px">{e(val)}{dl}</div></div>'
def deploy(proj,state='Ready',w=500,app='vercel'):
    c={'Ready':'#16A34A','Error':'#E5484D','Building':'#F5A524'}[state]
    return f'<div style="width:{w}px;background:#fff;border-radius:22px;padding:22px 26px;box-shadow:0 14px 40px rgba(0,0,0,.13),inset 0 0 0 1px #EAEAEA;display:flex;align-items:center;gap:18px">{tile(app,64)}<div style="flex:1"><div style="font:700 28px Inter">{e(proj)}</div><div style="font:500 22px Inter;color:#8A8A94;white-space:nowrap">Production · main</div></div><div style="display:flex;align-items:center;gap:10px;font:700 26px Inter;color:{c}"><span style="width:16px;height:16px;border-radius:50%;background:{c}"></span>{state}</div></div>'
def tabs(n,w=520):
    t=''.join(f'<div style="flex:1;min-width:0;background:{"#fff" if i==0 else "#E9E9EE"};border-radius:12px 12px 0 0;height:46px;margin-right:3px"></div>' for i in range(14))
    return f'<div style="width:{w}px;background:#DEDEE4;border-radius:20px;padding:12px 12px 0;box-shadow:0 14px 40px rgba(0,0,0,.13)"><div style="display:flex">{t}</div><div style="background:#fff;padding:18px 20px;font:700 28px Inter;border-radius:0 0 12px 12px">{e(n)}</div></div>'
def contrib(w=560,dense=.15):
    import random; random.seed(int(dense*100)); cells=''
    for i in range(7*20):
        v=random.random(); col='#EBEDF0' if v>dense else ['#9BE9A8','#40C463','#30A14E','#216E39'][random.randrange(4)]
        cells+=f'<div style="width:20px;height:20px;border-radius:4px;background:{col}"></div>'
    return f'<div style="width:{w}px;background:#fff;border-radius:22px;padding:22px;box-shadow:0 14px 40px rgba(0,0,0,.13),inset 0 0 0 1px #EEE"><div style="font:600 24px Inter;margin-bottom:12px">{int(dense*600)} contributions this year</div><div style="display:grid;grid-template-columns:repeat(20,20px);grid-auto-flow:column;grid-template-rows:repeat(7,20px);gap:5px">{cells}</div></div>'
def label(txt,x,y,w=300,align='left'): return f'<div class="lab" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:{align}">{txt}</div>'
def reply(word,x,y,rot=-4):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);display:flex;align-items:center;gap:14px;font:800 40px Inter;letter-spacing:-1px"><svg width="110" height="60" viewBox="0 0 110 60"><path d="M4 46 C 34 6, 70 6, 98 28" stroke="#0B0B0F" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M84 14 L100 30 L80 38" stroke="#0B0B0F" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Reply <span style="background:{G};color:#fff;padding:4px 16px;border-radius:12px">{e(word)}</span></span></div>'
def handle(): return '<div style="position:absolute;bottom:34px;left:0;right:0;text-align:center;font:600 24px Inter;color:#9A9AA4">@shadabdoai</div>'
def lines(pairs):
    return '<svg style="position:absolute;left:0;top:0;z-index:0" width="1080" height="1350">'+''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#0B0B0F" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>' for a,b,c,d in pairs)+'</svg>'
def editor(lines_,fname='app.tsx',w=600):
    L=''.join(f'<div><span style="color:#5C6370;display:inline-block;width:40px">{i+1}</span>{l}</div>' for i,l in enumerate(lines_))
    return f'<div style="width:{w}px;background:#1E1E1E;border-radius:20px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.28)"><div style="background:#2D2D2D;padding:14px 20px;display:flex;gap:10px;align-items:center"><span style="width:16px;height:16px;border-radius:50%;background:#FF5F57"></span><span style="width:16px;height:16px;border-radius:50%;background:#FEBC2E"></span><span style="width:16px;height:16px;border-radius:50%;background:#28C840"></span><span style="margin-left:16px;font:500 22px JBM;color:#CCC">{e(fname)}</span></div><div style="padding:20px 22px;font:500 25px/1.6 JBM;color:#D4D4D4">{L}</div></div>'
def term(lines_,w=600):
    L=''.join(f'<div>{l}</div>' for l in lines_)
    return f'<div style="width:{w}px;background:#0B0B0F;border-radius:20px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.28)"><div style="padding:14px 20px;display:flex;gap:10px"><span style="width:16px;height:16px;border-radius:50%;background:#FF5F57"></span><span style="width:16px;height:16px;border-radius:50%;background:#FEBC2E"></span><span style="width:16px;height:16px;border-radius:50%;background:#28C840"></span></div><div style="padding:6px 24px 24px;font:500 26px/1.55 JBM;color:#E6E6E6">{L}</div></div>'
def note(title,body,w=460):
    return f'<div style="width:{w}px;background:#FFF9DB;border-radius:22px;padding:26px 30px;box-shadow:0 18px 40px rgba(0,0,0,.14)"><div style="font:800 30px Inter;margin-bottom:10px">{e(title)}</div><div style="font:500 30px/1.35 Inter;color:#2A2A30">{body}</div></div>'
def keys(*ks,size=110):
    return '<div style="display:flex;gap:14px;align-items:center">'+'<span style="font:800 50px Inter;color:#8A8A94">+</span>'.join(f'<div style="min-width:{size}px;height:{size}px;padding:0 24px;border-radius:22px;background:#F4F4F6;box-shadow:inset 0 -8px 0 #D8D8DE,0 10px 24px rgba(0,0,0,.14);display:flex;align-items:center;justify-content:center;font:800 {int(size*.36)}px Inter">{k}</div>' for k in ks)+'</div>'
def chat(msgs,w=620):
    b=''.join(f'<div style="align-self:{"flex-end" if m=="me" else "flex-start"};max-width:84%;background:{"#0B0B0F" if m=="me" else "#F1F1F4"};color:{"#fff" if m=="me" else "#0B0B0F"};padding:18px 24px;border-radius:26px;font:500 27px/1.35 Inter">{t}</div>' for m,t in msgs)
    return f'<div style="width:{w}px;background:#fff;border-radius:28px;padding:22px;display:flex;flex-direction:column;gap:14px;box-shadow:0 18px 44px rgba(0,0,0,.14),inset 0 0 0 1px #EEE">{b}</div>'
def it(k,v,w):
    if k=='o': return f'<img src="{R}{v}.png" style="width:{w}px;max-height:{int(w*1.15)}px;object-fit:contain;filter:drop-shadow(0 16px 20px rgba(0,0,0,.13))">'
    if k=='t': return tile(v,w)
    return v
def H1(t,top=70,size=88,align='center',sub=None):
    sb=f'<div style="font:600 38px/1.25 Inter;color:#8A8A94;margin-top:18px">{sub}</div>' if sub else ''
    return f'<div style="position:absolute;top:{top}px;left:60px;right:60px;text-align:{align}"><div class="h" style="font-size:{size}px">{t}</div>{sb}</div>'
def grid(title,cells,cols=3,sub=None,top=250,cw=None):
    n=len(cells); rows=(n+cols-1)//cols; W=960//cols; Hh=(1350-top-90)//rows; cw=cw or int(W*.62)
    h=H1(title,60,84,sub=sub)
    for i,(k,v,lab) in enumerate(cells):
        x=60+(i%cols)*W; y=top+(i//cols)*Hh
        h+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W}px;height:{Hh}px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:14px"><div style="flex:1;display:flex;align-items:center;justify-content:center">{it(k,v,cw)}</div><div class="lab" style="text-align:center;margin-top:12px;font-size:28px">{lab}</div></div>'
    return page(h+handle())
def thennow(t1,i1,t2,i2):
    def band(y,t,items):
        n=len(items); ww=min(300,int(900/max(n,1)))
        row=''.join(f'<div style="transform:rotate({[-5,4,-3,5,-4][j%5]}deg)">{it(k,v,w or ww)}</div>' for j,(k,v,w) in enumerate(items))
        return f'<div style="position:absolute;left:70px;top:{y}px;font:800 64px Inter;letter-spacing:-2.2px">{t}</div><div style="position:absolute;left:40px;right:40px;top:{y+100}px;height:470px;display:flex;align-items:center;justify-content:center;gap:26px">{row}</div>'
    return page(band(50,t1,i1)+'<div style="position:absolute;left:70px;right:70px;top:640px;height:3px;background:#0B0B0F"></div>'+band(690,t2,i2)+handle())
def ages(title,rows):
    h=H1(title,60,84); rh=(1350-250-90)//len(rows)
    for i,(lab,items) in enumerate(rows):
        y=250+i*rh
        h+=f'<div style="position:absolute;left:70px;top:{y}px;height:{rh}px;display:flex;align-items:center;gap:30px"><div style="width:150px;font:900 76px Inter;letter-spacing:-3px">{lab}</div>'+''.join(it(k,v,150 if len(items)<5 else 128) for k,v in items)+'</div>'
        if i: h+=f'<div style="position:absolute;left:70px;right:70px;top:{y}px;height:2px;background:#E6E6EA"></div>'
    return page(h+handle())
def hero(title,k,v,w,sub,reply_=None,top=80):
    h=H1(title,top,96)+f'<div style="position:absolute;left:0;right:0;top:330px;height:640px;display:flex;align-items:center;justify-content:center">{it(k,v,w)}</div>'
    h+=f'<div style="position:absolute;left:80px;right:80px;top:1010px;text-align:center;font:600 42px/1.3 Inter;color:#3A3A42">{sub}</div>'
    if reply_: h+=reply(reply_,330,1180)
    return page(h+handle())
def we(title,center,ring):
    import math
    h=H1(title,60,84); cx,cy=540,760; r=380
    h+=f'<div style="position:absolute;left:{cx-170}px;top:{cy-150}px;width:340px;text-align:center">{it("o",center[0],320)}<div class="lab" style="margin-top:8px">{center[1]}</div></div>'
    for i,(t,name,role) in enumerate(ring):
        a=-math.pi/2+i*2*math.pi/len(ring); x=cx+r*math.cos(a); y=cy+r*.86*math.sin(a)
        h+=f'<div style="position:absolute;left:{x-110}px;top:{y-95}px;width:220px;text-align:center"><div style="display:flex;justify-content:center">{tile(t,112)}</div><div style="font:800 28px Inter;margin-top:10px">{name}</div><div style="font:600 24px Inter;color:#8A8A94">({role})</div></div>'
    return page(h+handle())
def step(i,n,title,body,vis,kicker='Step'):
    dots=''.join(f'<span style="display:inline-block;width:{34 if j==i else 12}px;height:12px;border-radius:6px;background:{G if j==i else "#D4D4DA"};margin:0 4px"></span>' for j in range(n))
    return page(f'<div style="position:absolute;top:60px;left:70px;font:800 30px Inter;background:{G};color:#fff;padding:8px 22px;border-radius:40px;z-index:5">{kicker} {i+1}</div>'+vis+
     f'<div style="position:absolute;top:860px;left:70px;right:70px"><div class="h" style="font-size:78px">{title}</div><div style="font:500 42px/1.32 Inter;color:#3A3A42;margin-top:26px">{body}</div></div><div style="position:absolute;bottom:80px;left:70px">{dots}</div>'+handle())
def cover(title,sub,objs):
    return page(''.join(objs)+f'<div style="position:absolute;top:600px;left:60px;right:60px"><div class="h" style="font-size:100px">{title}</div><div style="font:600 40px Inter;color:#8A8A94;margin-top:26px">{sub}</div></div>'+bar(60,570)+'<div style="position:absolute;right:60px;bottom:90px;font:700 34px Inter">Swipe →</div>'+handle())
def end(big,line,word,extra=''):
    return page(f'<div style="position:absolute;top:200px;left:60px;right:60px;text-align:center"><div style="font:900 150px/1 Inter;letter-spacing:-6px">{big}</div><div style="font:700 50px/1.25 Inter;letter-spacing:-1px;margin-top:30px">{line}</div></div>'+extra+reply(word,300,1100)+handle())
BASE=BASE.replace("'+STUDIO+'",STUDIO)
