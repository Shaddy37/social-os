# ---------- HERO v2: bigger, layered, always moving ----------
def bgfx(num):
    # faint dot grid + giant outlined numeral drifting + two very soft color glows (minimal brand color)
    dots='<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background-image:radial-gradient(#E6E6EC 1.6px,transparent 1.6px);background-size:34px 34px;opacity:.55"></div>'
    big=f'<div class="abs" data-fl="10,6,0,0" style="right:-30px;top:300px;font:900 760px/1 Inter;letter-spacing:-50px;color:transparent;-webkit-text-stroke:3px #EFEAFB;opacity:.9">{num}</div>'
    glow='<div class="abs" style="left:-200px;top:520px;width:700px;height:700px;border-radius:50%;background:radial-gradient(#F3E8FF,transparent 65%)"></div><div class="abs" style="right:-220px;top:820px;width:640px;height:640px;border-radius:50%;background:radial-gradient(#FFEDD5,transparent 65%)"></div>'
    return dots+glow+big
def badge(top,num,label,times):
    h=f'<div class="abs" {A("up",.9,.6)} style="left:0;right:0;top:{top}px;display:flex;justify-content:center"><div style="display:flex;align-items:center;gap:16px;background:#0B0B0F;color:#fff;border-radius:44px;padding:14px 30px 14px 16px;box-shadow:0 14px 34px rgba(11,11,15,.25)"><div style="width:58px;height:58px;border-radius:50%;background:{GR};display:flex;align-items:center;justify-content:center;font:900 30px Inter" id="bn">0</div><div style="font:700 28px Inter;letter-spacing:-.4px">of {num} {label}</div></div></div>'
    js=f'const BT={json.dumps(times)};FX.push(t=>{{const n=BT.filter(x=>t>=x).length;const b=document.getElementById("bn");b.textContent=n;const k=BT.find(x=>t>=x&&t<x+.25);b.style.scale=k?1.18:1}});'
    return h,js
def H(i,N,kick,h1,grad,sz=100): return bgfx('')+kicker(kick)+counter(i,N)+headline(h1,110,sz,.1,grad,False,sz)
def chip(lg,nm,s=78,w=None):
    return f'<div style="display:flex;align-items:center;gap:14px;background:#fff;border:2.5px solid #ECECF2;border-radius:24px;padding:14px 22px 14px 14px;box-shadow:0 16px 36px rgba(20,20,40,.10);{"width:%dpx;"%w if w else ""}white-space:nowrap">{logo(lg,s)}<span style="font:800 28px Inter;letter-spacing:-.8px">{nm}</span></div>'
# H1: launch. Agents fly out of a terminal along arcs into a fan, then float.
def hero_launch(N,kick,h1,grad,items,label):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    term=f'<div class="abs" {A("zoom",.2,.8)} style="left:250px;top:880px;width:580px;height:250px;background:#0F1115;border-radius:26px;box-shadow:0 30px 60px rgba(15,17,21,.35);overflow:hidden"><div style="height:48px;display:flex;align-items:center;gap:9px;padding:0 20px;background:#1A1D24"><i style="width:13px;height:13px;border-radius:50%;background:#FF5F57"></i><i style="width:13px;height:13px;border-radius:50%;background:#FEBC2E"></i><i style="width:13px;height:13px;border-radius:50%;background:#28C840"></i><span style="margin-left:12px;font:500 18px JBM;color:#8B93A1">~/my-app</span></div><div style="padding:22px 26px;font:600 27px/1.6 JBM;color:#E5E7EB"><span style="color:#A78BFA">$</span> <span data-type="pick an agent, any agent|.6|18"></span><br><span style="color:#4ADE80" {A("fade",2.2,.3)}>✓ {n} free agents ready</span></div></div>'
    LAY={7:[(215,420),(540,420),(865,420),(378,575),(702,575),(215,730),(865,730)],6:[(215,430),(540,430),(865,430),(300,620),(780,620),(540,760)],5:[(240,440),(840,440),(540,560),(240,700),(840,700)],8:[(215,410),(540,410),(865,410),(378,560),(702,560),(215,710),(540,710),(865,710)]}
    pts=LAY.get(n) or [(215+325*(j%3),420+150*(j//3)) for j in range(n)]
    times=[]; chips=''; js=''
    for j,((lg,nm),(x,y)) in enumerate(zip(items,pts)):
        t0=1.2+j*.42; times.append(t0+.55)
        chips+=f'<div class="abs fly" data-t="{t0}" data-x="{x:.0f}" data-y="{y:.0f}" style="left:0;top:0;opacity:0;z-index:3"><div style="transform:translate(-50%,-50%)"><div data-fl="9,{2.4+j*.17:.2f},{j},{t0+.7}">{chip(lg,nm,58)}</div></div></div>'
    js='FX.push(t=>{document.querySelectorAll(".fly").forEach(el=>{const t0=+el.dataset.t,x=+el.dataset.x,y=+el.dataset.y;const p=C((t-t0)/.75);const q=eo(p);const sx=540,sy=900;const mx=(sx+x)/2,my=Math.min(sy,y)-180;const X=(1-q)*(1-q)*sx+2*(1-q)*q*mx+q*q*x,Y=(1-q)*(1-q)*sy+2*(1-q)*q*my+q*q*y;el.style.opacity=p>0?1:0;el.style.transform=`translate(${X}px,${Y}px) scale(${.4+.6*q})`})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+term+chips+bh+footer(1,N),js+bj)
# H2: film strip scrolling, play button pulse, scrubber.
def hero_film(N,kick,h1,grad,items,label):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    fr=''.join(f'<div style="flex:0 0 300px;height:300px;background:#fff;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{logo(lg,110,26)}<span style="font:800 28px Inter;letter-spacing:-.8px;white-space:nowrap">{nm}</span></div>' for lg,nm in items*2)
    holes=''.join('<i style="flex:0 0 34px;height:22px;border-radius:6px;background:#2A2D35"></i>' for _ in range(60))
    strip=f'<div class="abs" {A("zoom",.2,.8)} style="left:-40px;top:470px;width:1160px;height:420px;background:#0F1115;transform:rotate(-4deg);box-shadow:0 30px 60px rgba(15,17,21,.3);overflow:hidden"><div id="hl1" style="display:flex;gap:26px;padding:18px 0 0 0">{holes}</div><div id="reel" style="display:flex;gap:26px;padding:24px 0;margin-left:40px">{fr}</div><div id="hl2" style="display:flex;gap:26px">{holes}</div></div>'
    play=f'<div class="abs" {A("pop",.9,.5)} style="left:470px;top:610px;width:140px;height:140px;border-radius:50%;background:{GR};display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(192,38,211,.35);z-index:5" id="play"><svg width="56" height="56" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></div>'
    scrub=f'<div class="abs" {A("up",.7,.6)} style="left:110px;right:110px;top:990px"><div style="display:flex;justify-content:space-between;font:600 22px JBM;color:#8A8A94"><span id="tc">00:00</span><span>00:08</span></div><div style="height:12px;border-radius:6px;background:#ECECF2;margin-top:12px;overflow:hidden"><div id="sb" style="height:100%;width:0;background:{GR}"></div></div></div>'
    times=[1.0+j*.6 for j in range(n)]
    js='FX.push(t=>{const r=document.getElementById("reel");r.style.transform=`translateX(${-((t*110)%(326*'+str(n)+'))}px)`;document.getElementById("hl1").style.transform=`translateX(${-(t*110)%60}px)`;document.getElementById("hl2").style.transform=`translateX(${-(t*110)%60}px)`;const p=document.getElementById("play");p.style.boxShadow=`0 0 0 ${(Math.sin(t*4)+1)*14}px rgba(192,38,211,.15),0 20px 50px rgba(192,38,211,.35)`;document.getElementById("sb").style.width=(C(t/8)*100)+"%";document.getElementById("tc").textContent="00:0"+Math.min(8,Math.floor(t))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+strip+play+scrub+bh+footer(1,N),js+bj)
# H3: waveform equalizer, logos speak in turn.
def hero_wave(N,kick,h1,grad,items,label):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    bars=''.join(f'<i class="bar" data-i="{k}" style="width:12px;border-radius:6px;background:{GR};height:20px"></i>' for k in range(56))
    wave=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;right:64px;top:740px;height:300px;display:flex;align-items:center;justify-content:space-between">{bars}</div>'
    live=f'<div class="abs" {A("pop",.6,.4)} style="left:64px;top:690px;display:flex;align-items:center;gap:10px;background:#FEE2E2;color:#DC2626;border-radius:20px;padding:8px 16px;font:800 20px Inter;letter-spacing:2px"><i id="ld" style="width:12px;height:12px;border-radius:50%;background:#DC2626"></i>LIVE · TEXT TO SPEECH</div>'
    row1=''; xs=[64+j*(952/n) for j in range(n)]; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=.9+j*.45; times.append(t0+.3); top=400 if j%2==0 else 520
        row1+=f'<div class="abs" {A("pop",t0,.5)} style="left:{xs[j]-6:.0f}px;top:{top}px;z-index:3"><div class="spk" data-j="{j}" style="display:flex;flex-direction:column;align-items:center;gap:8px">{logo(lg,92,24)}<span style="font:800 20px Inter;white-space:nowrap;background:#fff;padding:2px 8px;border-radius:8px">{nm}</span></div></div>'
    js='FX.push(t=>{document.querySelectorAll(".bar").forEach(el=>{const i=+el.dataset.i;const k=C((t-.4)/1);const h=24+k*(140*Math.abs(Math.sin(t*3.1+i*.45))+90*Math.abs(Math.sin(t*1.7+i*.21))+20);el.style.height=h+"px"});document.getElementById("ld").style.opacity=(Math.sin(t*6)>0)?1:.25;const cur=Math.floor((t*1.3))%'+str(n)+';document.querySelectorAll(".spk").forEach(el=>{el.style.scale=(+el.dataset.j===cur&&t>4.2)?1.14:1;el.style.transition="none"})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+wave+live+row1+bh+footer(1,N),js+bj)
# H4: chat window, assistant avatar cycles through the apps, chips pop in the reply.
def hero_chat(N,kick,h1,grad,items,label):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    avs=''.join(f'<div class="av" data-j="{j}" style="position:absolute;inset:0;opacity:0">{logo(lg,64,32)}</div>' for j,(lg,nm) in enumerate(items))
    chips=''.join(f'<div {A("pop",3.0+j*.32,.45)} style="display:inline-block;margin:8px 10px 0 0">{chip(lg,nm,52)}</div>' for j,(lg,nm) in enumerate(items))
    win=f'''<div class="abs" {A("zoom",.2,.8)} style="left:64px;right:64px;top:380px;height:760px;background:#fff;border:2.5px solid #ECECF2;border-radius:34px;box-shadow:0 30px 70px rgba(20,20,40,.12);overflow:hidden">
<div style="height:70px;border-bottom:2px solid #F1F1F4;display:flex;align-items:center;padding:0 28px;gap:12px"><i style="width:12px;height:12px;border-radius:50%;background:#28C840"></i><span style="font:700 24px Inter">your-own-chatgpt.local</span><span style="margin-left:auto;font:600 20px JBM;color:#16A34A">offline · private</span></div>
<div style="padding:30px 32px">
<div {A("inR",.6,.5)} style="margin-left:auto;width:fit-content;max-width:70%;background:#0B0B0F;color:#fff;border-radius:28px 28px 8px 28px;padding:20px 26px;font:600 30px/1.35 Inter"><span data-type="can I run my own ChatGPT for free?|.8|26"></span></div>
<div {A("up",2.1,.5)} style="display:flex;gap:18px;margin-top:34px"><div style="position:relative;width:64px;height:64px;flex:0 0 64px">{avs}</div><div style="background:#F4F4F7;border-radius:8px 28px 28px 28px;padding:20px 26px;max-width:80%"><div style="font:600 30px/1.35 Inter"><span data-type="Yes. Pick one of these {n}. All open source:|2.3|30"></span></div><div style="margin-top:6px">{chips}</div></div></div>
</div></div>'''
    times=[3.0+j*.32+.3 for j in range(n)]
    js='FX.push(t=>{const k=Math.floor(t*1.6)%'+str(n)+';document.querySelectorAll(".av").forEach(el=>el.style.opacity=(+el.dataset.j===k)?1:0)});'
    bh,bj=badge(1176,n,label,times)
    return page(b+win+bh+footer(1,N),js+bj)
# H5: knowledge graph, edges draw, nodes pulse when connected.
def hero_graph(N,kick,h1,grad,items,label):
    import math
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    cx,cy=540,760; pos=[]
    for j in range(n):
        a=-90+360*j/n; r=330 if j%2==0 else 280; pos.append((cx+r*1.25*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))))
    edges=[(None,j) for j in range(n)]+[(j,(j+1)%n) for j in range(n)]+[(j,(j+3)%n) for j in range(0,n,2)]
    svg='<svg class="abs" style="left:0;top:0;z-index:1" width="1080" height="1350"><defs><linearGradient id="ge" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs>'
    for k,(a,c) in enumerate(edges):
        x1,y1=(cx,cy) if a is None else pos[a]; x2,y2=pos[c]; d=.8+k*.22
        svg+=f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="url(#ge)" stroke-width="{4 if a is None else 2.5}" stroke-linecap="round" fill="none" opacity="{.9 if a is None else .45}" data-draw="{d},.6"/>'
    svg+='</svg>'
    core=f'<div class="abs" {A("pop",.4,.6)} style="left:{cx-95}px;top:{cy-95}px;width:190px;height:190px;border-radius:50%;background:{GR};display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font:900 34px/1.05 Inter;letter-spacing:-1px;z-index:3;box-shadow:0 24px 60px rgba(192,38,211,.35)" id="core">your<br>brain</div>'
    nodes=''; times=[]
    for j,((lg,nm),(x,y)) in enumerate(zip(items,pos)):
        t0=.8+j*.22+.4; times.append(t0)
        nodes+=f'<div class="abs" {A("pop",t0,.45)} style="left:{x-70:.0f}px;top:{y-62:.0f}px;width:140px;z-index:4;text-align:center"><div data-fl="7,{2.6+j*.2:.2f},{j},{t0+.5}"><div style="display:inline-block;padding:8px;background:#fff;border-radius:28px;box-shadow:0 12px 30px rgba(20,20,40,.14)">{logo(lg,84,22)}</div><div style="font:800 22px Inter;margin-top:6px;white-space:nowrap">{nm}</div></div></div>'
    js='FX.push(t=>{document.getElementById("core").style.boxShadow=`0 0 0 ${(Math.sin(t*3)+1)*16}px rgba(192,38,211,.10),0 24px 60px rgba(192,38,211,.35)`});'
    bh,bj=badge(1176,n,label,times)
    return page(b+svg+core+nodes+bh+footer(1,N),js+bj)
# H6: polaroids drop on the table and develop from grey blur to sharp.
def hero_polaroid(N,kick,h1,grad,items,label):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    slots=[(80,390,-8),(400,360,4),(720,400,-5),(120,720,6),(430,700,-3),(740,730,7),(260,560,0)][:n]
    pal=['linear-gradient(135deg,#EDE9FE,#FBCFE8)','linear-gradient(135deg,#FFEDD5,#FDE68A)','linear-gradient(135deg,#DBEAFE,#E9D5FF)','linear-gradient(135deg,#DCFCE7,#CFFAFE)','linear-gradient(135deg,#FCE7F3,#FFEDD5)','linear-gradient(135deg,#E0E7FF,#F5D0FE)','linear-gradient(135deg,#FEF3C7,#FCE7F3)']
    ph=''; times=[]
    for j,((lg,nm),(x,y,r)) in enumerate(zip(items,slots)):
        t0=.6+j*.5; times.append(t0+1.4)
        ph+=f'<div class="abs" {A("drop",t0,.7)} style="left:{x}px;top:{y}px;z-index:{3+j}"><div style="transform:rotate({r}deg);width:280px;background:#fff;padding:16px 16px 22px;border-radius:10px;box-shadow:0 22px 50px rgba(20,20,40,.18)"><div class="dev" data-t="{t0+.5}" style="height:240px;border-radius:4px;background:{pal[j%len(pal)]};display:flex;align-items:center;justify-content:center;filter:grayscale(1) blur(8px) brightness(.55)">{logo(lg,120,28)}</div><div style="font:800 26px Inter;letter-spacing:-.6px;text-align:center;margin-top:14px">{nm}</div></div></div>'
    js='FX.push(t=>{document.querySelectorAll(".dev").forEach(el=>{const q=eo(C((t-+el.dataset.t)/1.1));el.style.filter=`grayscale(${1-q}) blur(${(1-q)*8}px) brightness(${.55+.45*q})`})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+ph+bh+footer(1,N),js+bj)
# H7: giant GitHub star button, cursor clicks, count rolls, each click releases a repo card.
def hero_star(N,kick,h1,grad,items,label,total):
    n=len(items); b=bgfx(str(n))+kicker(kick)+counter(1,N)+headline(h1,110,100,.1,grad,False,100)
    btn=f'<div class="abs" {A("zoom",.2,.7)} style="left:250px;top:440px;width:580px;height:150px;border-radius:30px;border:3px solid #D0D0DA;background:#F6F8FA;display:flex;align-items:center;z-index:4;box-shadow:0 24px 50px rgba(20,20,40,.12)" id="btn"><div style="flex:1;display:flex;align-items:center;justify-content:center;gap:18px;font:800 52px Inter"><svg width="58" height="58" viewBox="0 0 24 24"><path id="sp" d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z" fill="none" stroke="#0B0B0F" stroke-width="1.8" stroke-linejoin="round"/></svg>Star</div><div style="width:3px;height:100%;background:#D0D0DA"></div><div style="width:230px;text-align:center;font:900 52px Inter;letter-spacing:-1.5px" data-n="0|{total/1000:.0f}|.9|5.2|k|0">0k</div></div>'
    cur='<div class="abs" id="cur" style="left:0;top:0;z-index:6"><svg width="54" height="54" viewBox="0 0 24 24"><path d="M4 2l15 10-7 1.4 4 7.6-3 1.6-4-7.7L4 20z" fill="#0B0B0F" stroke="#fff" stroke-width="1.3"/></svg></div>'
    cards=''; times=[]
    cols=[(64,680),(400,680),(736,680),(64,860),(400,860),(736,860),(232,1040),(568,1040)]
    for j,(lg,nm) in enumerate(items):
        t0=1.0+j*.6; times.append(t0); x,y=cols[j]
        cards+=f'<div class="abs" {A("pop",t0,.5)} style="left:{x}px;top:{y}px;z-index:3"><div data-fl="6,{2.5+j*.2:.2f},{j},{t0+.6}">{chip(lg,nm,58,300)}</div></div>'
    js=f'const CT={json.dumps(times)};FX.push(t=>{{const c=document.getElementById("cur");const ph=(t-0.6)%0.6;const near=t>.6&&t<1.0+{n}*.6;c.style.transform=`translate(${{430+Math.sin(t*2)*20}}px,${{510+(near&&ph<.12?14:0)}}px)`;const hit=CT.some(x=>t>=x&&t<x+.18);document.getElementById("btn").style.scale=hit?.97:1;const sp=document.getElementById("sp");sp.setAttribute("fill",t>1?"#F5B301":"none");sp.setAttribute("stroke",t>1?"#F5B301":"#0B0B0F")}});'
    bh,bj=badge(1236-60,n,label,times)
    return page(b+btn+cur+cards+bh+footer(1,N),js+bj)
