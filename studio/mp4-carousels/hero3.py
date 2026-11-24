# HERO v3: 8 new cover motions for batch 3. Uses shs.py + hero2.py helpers.
import json, math
KF='const KF=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++){if(t<=K[i][0]){const a=K[i-1],b=K[i];const p=eo(C((t-a[0])/(b[0]-a[0])));return [a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p]}}return K[K.length-1].slice(1)};'
CUR='<svg width="44" height="44" viewBox="0 0 24 24"><path d="M4 2l16 9-7 2-3 7z" fill="#0B0B0F" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
def top(n,N,kick,h1,grad): return bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
def card(x,y,w,h,inner,a=('zoom',.2,.8),extra=''):
    return f'<div class="abs" {A(*a)} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border:2.5px solid #ECECF2;border-radius:34px;box-shadow:0 30px 70px rgba(20,20,40,.12);overflow:hidden;{extra}">{inner}</div>'

# S1 SEARCH: query types in a big search bar, sources land as numbered cards, answer lines resolve.
def hero_search(N,kick,h1,grad,items,label,q):
    n=len(items); b=top(n,N,kick,h1,grad)
    bar=f'<div class="abs" {A("zoom",.2,.7)} style="left:64px;top:380px;width:952px;height:116px;background:#fff;border:3px solid #0B0B0F;border-radius:58px;box-shadow:0 22px 50px rgba(20,20,40,.14);display:flex;align-items:center;padding:0 34px;gap:22px"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#0B0B0F" stroke-width="2.6" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span style="font:700 38px Inter;letter-spacing:-1px"><span data-type="{e(q)}|.7|22"></span><i id="caret" style="display:inline-block;width:4px;height:42px;background:#C026D3;vertical-align:-8px;margin-left:4px"></i></span><div style="margin-left:auto;width:72px;height:72px;border-radius:50%;background:{GR};display:flex;align-items:center;justify-content:center"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>'
    t1=.7+len(q)/22+.2
    lines=''.join(f'<div style="height:22px;border-radius:11px;background:#F1F1F4;margin-top:18px;overflow:hidden"><div data-w="{w},{t1+.2+k*.25},.7" style="height:100%;width:0;background:linear-gradient(90deg,#E9D5FF,#FBCFE8,#FED7AA)"></div></div>' for k,w in enumerate([860,800,620]))
    ans=f'<div class="abs" {A("up",t1,.6)} style="left:64px;top:540px;width:952px"><div style="font:800 22px JBM;letter-spacing:3px;color:#9A9AA4">ANSWER · WITH SOURCES</div>{lines}</div>'
    cols=2 if n>4 else 2; cw=466; src=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=t1+.9+j*.38; times.append(t0+.2); x=64+(j%2)*(cw+20); y=720+(j//2)*128
        src+=f'<div class="abs" {A("inR" if j%2 else "inL",t0,.55)} style="left:{x}px;top:{y}px;width:{cw}px;height:108px;background:#fff;border:2.5px solid #ECECF2;border-radius:26px;box-shadow:0 14px 32px rgba(20,20,40,.08);display:flex;align-items:center;gap:18px;padding:0 20px"><div style="width:44px;height:44px;border-radius:12px;background:#0B0B0F;color:#fff;font:800 22px JBM;display:flex;align-items:center;justify-content:center">{j+1}</div>{logo(lg,62)}<span style="font:800 30px Inter;letter-spacing:-.8px;white-space:nowrap">{nm}</span></div>'
    js='FX.push(t=>{document.getElementById("caret").style.opacity=(Math.floor(t*2.4)%2)?0:1});'
    bh,bj=badge(1176,n,label,times)
    return page(b+bar+ans+src+bh+footer(1,N),js+bj)

# S2 TRAIN: a training chart. Loss curve draws, a dot rides it, checkpoints pop as tool pins.
def hero_train(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    W,Hh=952,650; X0,Y0=90,90; PW,PH=820,420
    pts=[]
    for k in range(61):
        u=k/60; y=.08+.82*math.exp(-3.6*u)+.035*math.sin(u*31)*(1-u); pts.append((X0+u*PW,Y0+(1-y)*PH))
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    grid=''.join(f'<path d="M{X0} {Y0+PH*k/4:.0f} H{X0+PW}" stroke="#F1F1F4" stroke-width="2"/>' for k in range(5))
    svg=f'<svg width="{W}" height="{Hh}" style="position:absolute;left:0;top:0"><defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs>{grid}<path d="M{X0} {Y0} V{Y0+PH} H{X0+PW}" stroke="#0B0B0F" stroke-width="3" fill="none"/><path id="loss" d="{d}" stroke="url(#lg)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" data-draw=".8,5.6"/><circle id="dot" r="14" fill="#fff" stroke="#C026D3" stroke-width="6"/></svg>'
    head=f'<div style="position:absolute;left:34px;top:26px;font:800 22px JBM;letter-spacing:3px;color:#9A9AA4">TRAINING LOSS</div><div style="position:absolute;right:34px;top:20px;font:800 26px JBM;background:#0B0B0F;color:#fff;border-radius:16px;padding:6px 16px">epoch <span id="ep">1</span>/3</div><div style="position:absolute;left:{X0}px;top:{Y0+PH+20}px;font:600 20px JBM;color:#9A9AA4">steps</div>'
    pins=''; times=[]
    for j,(lg,nm) in enumerate(items):
        u=(j+.6)/(n+.2); k=int(u*60); x,y=pts[k]; t0=.8+5.6*(1-(1-u)**(1/3))*0+.8+j*.7; times.append(t0+.2)
        up=34 if y<Y0+170 else (-122 if j%2==0 else 34)
        pins+=f'<div style="position:absolute;left:{x-70:.0f}px;top:{y+up:.0f}px;width:140px;text-align:center;z-index:3" {A("pop",t0,.45)}><div style="display:inline-flex;flex-direction:column;align-items:center;gap:4px;background:#fff;border:2px solid #ECECF2;border-radius:20px;padding:8px 10px;box-shadow:0 10px 24px rgba(20,20,40,.12)">{logo(lg,52)}<span style="font:800 18px Inter;white-space:nowrap">{nm}</span></div></div>'
    chart=card(64,380,W,Hh,svg+head+pins)
    gpu=f'<div class="abs" {A("up",.6,.6)} style="left:64px;top:1054px;width:952px;display:flex;gap:16px;align-items:center;font:700 24px JBM;color:#55555E"><span style="background:#F4F4F7;border-radius:14px;padding:8px 16px">your data</span><span>→</span><span style="background:#F4F4F7;border-radius:14px;padding:8px 16px">open model</span><span>→</span><span style="background:{GR};color:#fff;border-radius:14px;padding:8px 16px">your own model</span></div>'
    js='FX.push(t=>{const p=document.getElementById("loss");const L=p.getTotalLength();const k=eo(C((t-.8)/5.6));const q=p.getPointAtLength(L*k);const c=document.getElementById("dot");c.setAttribute("cx",q.x);c.setAttribute("cy",q.y);document.getElementById("ep").textContent=Math.min(3,1+Math.floor(k*3))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+chart+gpu+bh+footer(1,N),js+bj)

# S3 BROWSER: tabs open one per tool, an agent cursor fills a form and clicks.
def hero_browser(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    tw=int((952-40)/n)-6; tabs=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=.6+j*.3; times.append(t0+.2)
        tabs+=f'<div {A("drop",t0,.5)} style="flex:0 0 {tw}px;height:62px;background:{"#fff" if j==0 else "#F4F4F7"};border-radius:16px 16px 0 0;display:flex;align-items:center;gap:8px;padding:0 10px;overflow:hidden">{logo(lg,34,9)}<span style="font:800 17px Inter;white-space:nowrap;overflow:hidden">{nm}</span></div>'
    fld=lambda y,lab,val,d: f'<div style="position:absolute;left:50px;top:{y}px;width:852px"><div style="font:700 22px Inter;color:#9A9AA4">{lab}</div><div style="margin-top:10px;height:78px;border:2.5px solid #E1E1E7;border-radius:20px;display:flex;align-items:center;padding:0 24px;font:700 32px Inter"><span data-type="{val}|{d}|16"></span></div></div>'
    inner=f'<div style="height:84px;background:#ECECF2;display:flex;align-items:flex-end;gap:6px;padding:0 20px">{tabs}</div><div style="height:58px;border-bottom:2px solid #F1F1F4;display:flex;align-items:center;padding:0 24px;font:600 22px JBM;color:#8B93A1">https://any-website.com/form</div>'
    inner+=fld(170,'Name','Alex Rivera',2.9)+fld(320,'Email','alex@mail.com',4.0)
    inner+=f'<div id="btn" style="position:absolute;left:50px;top:480px;width:300px;height:84px;border-radius:22px;background:#0B0B0F;color:#fff;display:flex;align-items:center;justify-content:center;font:800 32px Inter">Submit</div><div id="ok" style="position:absolute;left:380px;top:496px;font:800 30px Inter;color:#16A34A;opacity:0">✓ done by the agent</div><div id="rip" style="position:absolute;left:200px;top:522px;width:20px;height:20px;border-radius:50%;border:4px solid #C026D3;opacity:0;transform:translate(-50%,-50%)"></div>'
    win=card(64,380,952,640,inner)
    cur=f'<div class="abs" id="cur" style="left:0;top:0;z-index:6"><div style="display:flex;align-items:flex-start;gap:4px">{CUR}<span style="margin-top:30px;background:{GR};color:#fff;font:800 20px Inter;border-radius:10px;padding:4px 10px">AI agent</span></div></div>'
    K=[[0,900,1250],[2.3,900,1250],[2.8,300,640],[3.8,300,640],[4.0,300,790],[5.4,320,790],[5.7,240,900],[6.0,240,900]]
    js=KF+f'const K={json.dumps(K)};FX.push(t=>{{const [x,y]=KF(K,t);const c=document.getElementById("cur");c.style.transform=`translate(${{x}}px,${{y}}px)`;const r=document.getElementById("rip");const p=C((t-6.0)/.6);r.style.opacity=p>0&&p<1?1-p:0;r.style.width=r.style.height=(20+p*160)+"px";document.getElementById("btn").style.scale=(t>6&&t<6.2)?.95:1;document.getElementById("ok").style.opacity=C((t-6.3)/.4)}});'
    tip=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:1052px;font:700 28px Inter;color:#55555E">It reads the page, types, clicks. You watch.</div>'
    bh,bj=badge(1176,n,label,times)
    return page(b+win+tip+cur+bh+footer(1,N),js+bj)

# S4 RAG: files fly into a vector grid that lights up, then an answer bubble cites them.
def hero_rag(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    files=[('PDF','#DC2626','report.pdf'),('DOCX','#2563EB','notes.docx'),('MD','#0B0B0F','wiki.md'),('CSV','#16A34A','sales.csv'),('PPTX','#EA580C','deck.pptx')]
    fl=''
    for j,(ext,col,nm) in enumerate(files):
        fl+=f'<div class="abs fly" data-t="{.5+j*.4}" data-y="{390+j*124}" style="left:0;top:0;opacity:0;z-index:3"><div style="width:250px;height:104px;background:#fff;border:2.5px solid #ECECF2;border-radius:22px;box-shadow:0 12px 28px rgba(20,20,40,.10);display:flex;align-items:center;gap:14px;padding:0 16px"><div style="width:62px;height:72px;border-radius:12px;background:{col};color:#fff;font:900 17px Inter;display:flex;align-items:flex-end;justify-content:center;padding-bottom:10px">{ext}</div><span style="font:700 24px Inter">{nm}</span></div></div>'
    dots=''.join(f'<i class="vd" data-i="{k}" style="width:22px;height:22px;border-radius:7px;background:#EFEAFB;display:block"></i>' for k in range(70))
    grid=f'<div class="abs" {A("zoom",.3,.7)} style="left:400px;top:390px;width:616px;height:430px;background:#0F1115;border-radius:34px;padding:34px;box-shadow:0 30px 60px rgba(15,17,21,.3)"><div style="font:700 20px JBM;color:#8B93A1;letter-spacing:3px">VECTOR INDEX</div><div style="display:grid;grid-template-columns:repeat(10,22px);gap:26px 32px;margin-top:22px">{dots}</div></div>'
    done=f'<div class="abs" {A("pop",3.4,.5)} style="left:64px;top:520px;width:300px;background:#fff;border:2.5px solid #ECECF2;border-radius:26px;box-shadow:0 14px 32px rgba(20,20,40,.10);padding:22px 24px"><div style="font:900 64px/1 Inter;letter-spacing:-2px">5 files</div><div style="font:800 24px Inter;color:#16A34A;margin-top:10px">✓ indexed</div><div style="font:600 20px JBM;color:#9A9AA4;margin-top:8px">pdf · docx · md · csv · pptx</div></div>'
    ans=f'<div class="abs" {A("up",4.0,.6)} style="left:64px;top:850px;width:952px;background:#F4F4F7;border-radius:8px 30px 30px 30px;padding:22px 28px;font:600 30px/1.35 Inter"><span data-type="Q3 sales grew in two regions, see sales.csv and deck.pptx.|4.2|34"></span></div>'
    chips=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=1.0+j*.42; times.append(t0+.2)
    row=''.join(f'<div {A("pop",1.0+j*.42,.45)} style="display:inline-block;margin:0 10px 12px 0">{chip(lg,nm,46)}</div>' for j,(lg,nm) in enumerate(items))
    chipwrap=f'<div class="abs" style="left:64px;top:985px;width:1160px;transform:scale(.82);transform-origin:left top">{row}</div>'
    js='FX.push(t=>{document.querySelectorAll(".fly").forEach(el=>{const t0=+el.dataset.t,y=+el.dataset.y;const p=C((t-t0)/2.2);const a=eo(C(p*2.2));const s=C((p-.55)/.45);el.style.opacity=p>0?(1-s):0;const x=64+a*0+s*480;el.style.transform=`translate(${x}px,${y+(1-a)*-60+s*(620-y)*.35}px) scale(${1-s*.6})`});document.querySelectorAll(".vd").forEach(el=>{const i=+el.dataset.i;const on=C((t-1.4-(i%23)*.12)/.4);const tw=.5+.5*Math.sin(t*4+i);el.style.background=on>0?`rgba(${192},${38+Math.round(80*tw)},${211-Math.round(120*tw*on)},${.35+.65*on})`:"#262A33"})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+grid+fl+done+ans+chipwrap+bh+footer(1,N),js+bj)

# S5 MEMORY: a fact gets saved into memory slots, then recalled in a new chat.
def hero_memory(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    c1=f'<div class="abs" {A("inR",.4,.5)} style="right:64px;top:390px;max-width:640px;background:#0B0B0F;color:#fff;border-radius:28px 28px 8px 28px;padding:20px 26px;font:600 30px/1.35 Inter"><span data-type="I’m vegan and I live in Lisbon.|.6|26"></span></div>'
    saved=f'<div class="abs" {A("pop",2.0,.45)} style="right:64px;top:486px;display:flex;gap:10px"><span style="background:#F3E8FF;color:#6D28D9;border-radius:14px;padding:6px 14px;font:800 20px JBM">+ diet: vegan</span><span style="background:#FFEDD5;color:#C2410C;border-radius:14px;padding:6px 14px;font:800 20px JBM">+ city: Lisbon</span></div>'
    slots=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=2.5+j*.35; times.append(t0+.2)
        slots+=f'<div {A("drop",t0,.5)} style="height:120px;background:#fff;border-radius:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;box-shadow:0 10px 24px rgba(0,0,0,.25)">{logo(lg,56)}<span style="font:800 20px Inter;white-space:nowrap">{nm}</span></div>'
    cols=min(4,n)
    box=f'<div class="abs" {A("zoom",1.2,.7)} style="left:64px;top:580px;width:952px;background:#0F1115;border-radius:34px;padding:28px 30px 30px;box-shadow:0 30px 60px rgba(15,17,21,.3)"><div style="display:flex;justify-content:space-between;font:700 20px JBM;color:#8B93A1;letter-spacing:3px"><span>LONG-TERM MEMORY</span><span id="sv" style="color:#4ADE80">saving…</span></div><div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:16px;margin-top:22px">{slots}</div></div>'
    c2=f'<div class="abs" {A("inR",4.6,.5)} style="right:64px;top:{620+((n+cols-1)//cols)*136+80}px;background:#0B0B0F;color:#fff;border-radius:28px 28px 8px 28px;padding:18px 24px;font:600 28px Inter">dinner ideas tonight?</div>'
    c3=f'<div class="abs" {A("up",5.4,.5)} style="left:64px;top:{620+((n+cols-1)//cols)*136+176}px;max-width:860px;background:#F4F4F7;border-radius:8px 28px 28px 28px;padding:18px 24px;font:600 28px/1.35 Inter"><span data-type="3 vegan spots near you in Lisbon:|5.6|30"></span></div>'
    js='FX.push(t=>{document.getElementById("sv").textContent=t>4.4?"saved ✓":"saving…"});'
    bh,bj=badge(1176,n,label,times)
    return page(b+c1+saved+box+c2+c3+bh+footer(1,N),js+bj)

# S6 CAPTIONS: a video frame with karaoke subtitles, transcript rows stamp in with timecodes.
def hero_caption(N,kick,h1,grad,items,label,words):
    n=len(items); b=top(n,N,kick,h1,grad)
    ws=words.split(); span=''.join(f'<span class="kw" data-k="{k}" style="padding:0 6px;border-radius:10px">{e(w)}</span>' for k,w in enumerate(ws))
    bars=''.join(f'<i class="wb" data-i="{k}" style="width:7px;border-radius:4px;background:#fff;opacity:.7;height:10px;display:block"></i>' for k in range(70))
    frame=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:440px;border-radius:34px;background:radial-gradient(120% 120% at 20% 10%,#3B1D6E,#0F1115 60%);overflow:hidden;box-shadow:0 30px 60px rgba(15,17,21,.3)"><div style="position:absolute;left:30px;top:26px;display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.12);color:#fff;border-radius:16px;padding:6px 14px;font:700 20px JBM"><i id="rec" style="width:12px;height:12px;border-radius:50%;background:#EF4444"></i><span id="tc2">00:00</span></div><div style="position:absolute;left:40px;right:40px;top:150px;height:110px;display:flex;align-items:center;justify-content:space-between">{bars}</div><div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;font:900 46px Inter;letter-spacing:-1px;color:#fff">{span}</div></div>'
    rows=''; times=[]
    for j,(lg,nm,txt) in enumerate(items):
        t0=1.2+j*.5; times.append(t0+.2)
        rows+=f'<div class="abs" {A("inL",t0,.5)} style="left:64px;top:{846+j*62}px;width:952px;display:flex;align-items:center;gap:16px;font:600 24px Inter;color:#55555E"><span style="font:700 20px JBM;color:#9A9AA4;width:80px">00:0{j*2}</span>{logo(lg,44,11)}<b style="color:#0B0B0F;font-weight:800;white-space:nowrap">{nm}</b><span style="white-space:nowrap;overflow:hidden">{txt}</span></div>'
    js=f'const NW={len(ws)};'+'FX.push(t=>{const k=Math.floor((t-.6)*2.6)%(NW+3);document.querySelectorAll(".kw").forEach(el=>{const on=+el.dataset.k===k;el.style.background=on?"linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)":"transparent";el.style.opacity=t<.6?0:(+el.dataset.k<=k?1:.45)});document.querySelectorAll(".wb").forEach(el=>{const i=+el.dataset.i;el.style.height=(10+90*Math.abs(Math.sin(t*5+i*.5))*Math.abs(Math.sin(t*1.3+i*.13)))+"px"});document.getElementById("rec").style.opacity=Math.sin(t*6)>0?1:.25;document.getElementById("tc2").textContent="00:0"+Math.min(8,Math.floor(t))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+frame+rows+bh+footer(1,N),js+bj)

# S7 CANVAS: multiplayer whiteboard. Each tool is a live cursor drawing a shape.
def hero_canvas(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    cols=['#6D28D9','#DB2777','#EA580C','#0EA5E9','#16A34A','#0B0B0F']
    shapes=[('M90 110 H410 V300 H90 Z',.8),('M560 120 C 700 80, 840 160, 860 300',1.6),('M120 420 C 220 360, 320 480, 420 420 S 600 380, 640 460',2.4),('M700 380 m -90 0 a 90 90 0 1 0 180 0 a 90 90 0 1 0 -180 0',3.2)]
    svg='<svg width="952" height="640" style="position:absolute;left:0;top:0">'+''.join(f'<path d="{d}" stroke="{cols[k%len(cols)]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none" data-draw="{t0},1.1"/>' for k,(d,t0) in enumerate(shapes))+'</svg>'
    sticky=f'<div style="position:absolute;left:470px;top:180px;width:170px;height:150px;background:#FEF08A;border-radius:10px;box-shadow:0 10px 20px rgba(0,0,0,.12);transform:rotate(-4deg);padding:16px;font:800 24px/1.2 Inter" {A("pop",4.2,.45)}>ship the landing page</div>'
    inner=f'<div style="position:absolute;inset:0;background-image:radial-gradient(#E1E1E7 1.6px,transparent 1.6px);background-size:30px 30px"></div>{svg}{sticky}'
    board=card(64,380,952,640,inner)
    curs=''; js=KF; times=[]
    paths=[[[.4,600,700],[.8,154,490],[1.9,474,490],[2.4,474,680],[3.0,154,680]],[[.4,900,600],[1.6,624,500],[2.6,924,680]],[[.4,200,1000],[2.4,184,800],[3.6,704,840]],[[.4,980,1000],[3.2,674,760],[4.4,764,700]],[[.4,500,1100],[4.2,560,600],[5.2,600,620]],[[.4,100,700],[5.0,300,900]]]
    for j,(lg,nm) in enumerate(items):
        c=cols[j%len(cols)]; times.append(.6+j*.5)
        curs+=f'<div class="abs" id="mc{j}" style="left:0;top:0;z-index:6"><div style="display:flex;align-items:flex-start;gap:2px"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M4 2l16 9-7 2-3 7z" fill="{c}" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg><div style="margin-top:28px;display:flex;align-items:center;gap:8px;background:{c};color:#fff;border-radius:14px;padding:5px 12px 5px 5px;font:800 20px Inter;white-space:nowrap">{logo(lg,32,8)}{nm}</div></div></div>'
        js+=f'FX.push(t=>{{const [x,y]=KF({json.dumps(paths[j%len(paths)])},t);const c=document.getElementById("mc{j}");c.style.transform=`translate(${{x+Math.sin(t*2+{j})*6}}px,${{y+Math.cos(t*2.3+{j})*6}}px)`;c.style.opacity=C((t-{.3+j*.5})/.4)}});'
    tip=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:1052px;font:700 28px Inter;color:#55555E">Free, open source, and you own the files.</div>'
    bh,bj=badge(1176,n,label,times)
    return page(b+board+tip+curs+bh+footer(1,N),js+bj)

# S8 DATA: a sheet, a plain-English question, then a chart grows from the answer.
def hero_data(N,kick,h1,grad,items,label,q):
    n=len(items); b=top(n,N,kick,h1,grad)
    months=['Jan','Feb','Mar','Apr','May','Jun']; hs=[.45,.6,.38,.82,.7,.95]
    rows=''.join(f'<div style="display:grid;grid-template-columns:120px 1fr 1fr;border-top:2px solid #F1F1F4;height:46px;align-items:center;font:600 22px JBM;color:#55555E"><span style="padding-left:20px">{m}</span><span><i style="display:inline-block;height:12px;width:{int(60+h*140)}px;border-radius:6px;background:#ECECF2"></i></span><span><i style="display:inline-block;height:12px;width:{int(40+h*90)}px;border-radius:6px;background:#ECECF2"></i></span></div>' for m,h in zip(months,hs))
    sheet=card(64,380,440,400,f'<div style="height:58px;background:#16A34A;color:#fff;display:flex;align-items:center;padding:0 20px;font:800 24px Inter">sales.csv</div><div style="display:grid;grid-template-columns:120px 1fr 1fr;height:44px;align-items:center;font:800 18px JBM;color:#9A9AA4"><span style="padding-left:20px">MONTH</span><span>ORDERS</span><span>REVENUE</span></div>{rows}')
    qb=f'<div class="abs" {A("inR",.8,.5)} style="left:540px;top:400px;width:476px;background:#0B0B0F;color:#fff;border-radius:28px 28px 8px 28px;padding:20px 24px;font:600 29px/1.3 Inter"><span data-type="{e(q)}|1.0|24"></span></div>'
    t1=1.0+len(q)/24+.3
    bars=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:220px;gap:8px"><div class="gb" data-h="{h}" data-d="{t1+k*.18}" style="width:44px;border-radius:12px 12px 4px 4px;background:{GR if h==max(hs) else "#E9D5FF"};height:0"></div><span style="font:700 18px JBM;color:#9A9AA4">{m}</span></div>' for k,(m,h) in enumerate(zip(months,hs)))
    chart=f'<div class="abs" {A("up",t1-.2,.5)} style="left:540px;top:560px;width:476px;height:300px;background:#F4F4F7;border-radius:8px 28px 28px 28px;padding:20px 24px"><div style="font:800 22px Inter">Jun is your best month.</div><div style="display:flex;justify-content:space-between;margin-top:14px">{bars}</div></div>'
    row=''.join(f'<div {A("pop",1.0+j*.4,.45)} style="display:inline-block;margin:0 12px 14px 0">{chip(lg,nm,50)}</div>' for j,(lg,nm) in enumerate(items))
    times=[1.0+j*.4+.2 for j in range(n)]
    chipwrap=f'<div class="abs" style="left:64px;top:900px;width:980px">{row}</div>'
    js='FX.push(t=>{document.querySelectorAll(".gb").forEach(el=>{el.style.height=(eo(C((t-+el.dataset.d)/.7))*170*+el.dataset.h)+"px"})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+sheet+qb+chart+chipwrap+bh+footer(1,N),js+bj)
