# HERO v6: budget bars, mail blast, mermaid render, ad zapper, automation wires, homelab dashboard, offline phone, agent code, API client
import json, math
# X1 BUDGET: a phone budget app, spending bars fill by category, a savings line climbs. No real figures.
def hero_budget(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    cats=[('Rent','#6D28D9',.82),('Food','#DB2777',.55),('Travel','#EA580C',.38),('Tools','#0EA5E9',.24),('Fun','#16A34A',.3)]
    bars=''.join(f'<div style="margin-top:18px"><div style="display:flex;justify-content:space-between;font:800 22px Inter"><span>{c}</span><span style="color:#9A9AA4;font:700 18px JBM">{"on track" if v<.6 else "near limit"}</span></div><div style="height:22px;border-radius:11px;background:#F1F1F4;margin-top:8px;overflow:hidden"><div data-w="{int(250*v)},{.8+k*.35},.8" style="height:100%;width:0;border-radius:11px;background:{col}"></div></div></div>' for k,(c,col,v) in enumerate(cats))
    phone=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:330px;height:660px;background:#0B0B0F;border-radius:52px;padding:14px;box-shadow:0 30px 60px rgba(15,17,21,.35)"><div style="height:100%;background:#fff;border-radius:40px;padding:50px 22px 22px;overflow:hidden"><div style="font:700 18px JBM;color:#9A9AA4">THIS MONTH</div><div style="font:900 40px Inter;letter-spacing:-1px;margin-top:4px">Budget</div>{bars}</div></div>'
    pts=[(0,200),(80,185),(160,190),(240,150),(320,140),(400,100),(480,90),(560,50)]
    d='M'+' L'.join(f'{x} {y}' for x,y in pts)
    chart=f'<div class="abs" {A("inR",.6,.5)} style="left:430px;top:380px;width:586px;height:330px;background:#fff;border:2.5px solid #ECECF2;border-radius:30px;padding:24px;box-shadow:0 20px 44px rgba(20,20,40,.10)"><div style="font:800 24px Inter">Savings</div><svg width="560" height="230" style="margin-top:10px"><defs><linearGradient id="bg" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><path d="{d}" stroke="url(#bg)" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round" data-draw="1.2,3"/></svg></div>'
    rows=''; times=[]
    for j,(lg,nm,job) in enumerate(items):
        t0=1.4+j*.5; times.append(t0+.2)
        rows+=f'<div {A("inR",t0,.45)} style="height:70px;background:#fff;border:2.5px solid #ECECF2;border-radius:20px;display:flex;align-items:center;gap:14px;padding:0 16px">{logo(lg,44,11)}<b style="font:800 23px Inter">{nm}</b><span style="margin-left:auto;font:700 18px JBM;color:#9A9AA4">{job}</span></div>'
    lst=f'<div class="abs" style="left:430px;top:736px;width:586px;display:flex;flex-direction:column;gap:12px">{rows}</div>'
    bh,bj=badge(1176,n,label,times)
    return page(b+phone+chart+lst+bh+footer(1,N),bj)

# X2 MAIL BLAST: a newsletter draft, Send, envelopes fly out to an inbox list that fills.
def hero_mail(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    draft=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:470px;height:520px;background:#fff;border:2.5px solid #ECECF2;border-radius:30px;padding:24px;box-shadow:0 26px 60px rgba(20,20,40,.12)"><div style="font:700 18px JBM;color:#9A9AA4">SUBJECT</div><div style="font:900 32px/1.15 Inter;letter-spacing:-.8px;margin-top:6px"><span data-type="5 free tools I used this week|.5|24"></span></div><div style="margin-top:20px;height:150px;border-radius:16px;background:linear-gradient(135deg,#EDE9FE,#FBCFE8,#FFEDD5)"></div><div style="margin-top:16px;height:14px;border-radius:7px;background:#ECECF2"></div><div style="margin-top:10px;height:14px;width:80%;border-radius:7px;background:#ECECF2"></div><div id="snd" style="position:absolute;left:24px;bottom:24px;background:#0B0B0F;color:#fff;font:800 24px Inter;border-radius:16px;padding:14px 26px">Send</div></div>'
    env=''.join(f'<div class="ev" data-t="{2.4+k*.18}" data-y="{k}" style="position:absolute;left:0;top:0;opacity:0;z-index:4"><svg width="54" height="40" viewBox="0 0 54 40"><rect x="2" y="2" width="50" height="36" rx="6" fill="#fff" stroke="#C026D3" stroke-width="3"/><path d="M4 6 L27 22 L50 6" stroke="#C026D3" stroke-width="3" fill="none"/></svg></div>' for k in range(10))
    inbox=''.join(f'<div {A("inR",2.8+k*.3,.35)} style="height:64px;border-bottom:2px solid #F1F1F4;display:flex;align-items:center;gap:14px;padding:0 18px"><i style="width:12px;height:12px;border-radius:50%;background:#6D28D9"></i><b style="font:800 21px Inter">Shadab</b><span style="font:600 20px Inter;color:#55555E;white-space:nowrap;overflow:hidden">5 free tools I used…</span></div>' for k in range(6))
    ib=f'<div class="abs" {A("inR",.6,.5)} style="left:566px;top:380px;width:450px;height:520px;background:#fff;border:2.5px solid #ECECF2;border-radius:30px;overflow:hidden;box-shadow:0 26px 60px rgba(20,20,40,.10)"><div style="padding:18px 20px;font:800 24px Inter;border-bottom:2px solid #F1F1F4">Inbox</div>{inbox}</div>'
    cw,times=chiprow(items,930,1.2,scale=.86)
    js='FX.push(t=>{const s=document.getElementById("snd");s.style.background=t>2.2?"#16A34A":"#0B0B0F";s.textContent=t>2.2?"Sent ✓":"Send";document.querySelectorAll(".ev").forEach(el=>{const p=C((t-+el.dataset.t)/.9);const q=eo(p);const k=+el.dataset.y;const x=150+q*620,y=860-q*(330-k*12)-Math.sin(q*3.14)*120;el.style.opacity=p>0&&p<1?1:0;el.style.transform=`translate(${x}px,${y}px) rotate(${(1-q)*-20}deg)`})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+draft+ib+env+cw+bh+footer(1,N),js+bj)

# X3 MERMAID: diagram code types on the left, the flowchart builds node by node on the right.
def hero_mermaid(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    code='flowchart TD\n  A[Idea] --> B[Build]\n  B --> C{Works?}\n  C -->|yes| D[Ship]\n  C -->|no| B'
    cd=f'<div class="abs" {A("zoom",.2,.7)} style="left:64px;top:380px;width:430px;height:520px;background:#0F1115;border-radius:28px;padding:24px;box-shadow:0 26px 50px rgba(15,17,21,.3)"><div style="font:700 18px JBM;color:#8B93A1;letter-spacing:3px">DIAGRAM.MMD</div><pre style="margin-top:14px;font:600 24px/1.6 JBM;color:#E5E7EB;white-space:pre-wrap"><span id="mm"></span></pre></div>'
    nodes=[('Idea',760,420,1.4,'r'),('Build',760,560,2.1,'r'),('Works?',760,710,2.8,'d'),('Ship',900,850,3.6,'r')]
    nd=''
    for nm,x,y,d,sh in nodes:
        if sh=='d': nd+=f'<div class="abs" {A("pop",d,.45)} style="left:{x-70}px;top:{y-40}px;width:140px;height:80px;z-index:3"><svg width="140" height="80"><path d="M70 2 L138 40 L70 78 L2 40 Z" fill="#FFF7ED" stroke="#EA580C" stroke-width="3"/></svg><b style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:800 22px Inter">{nm}</b></div>'
        else: nd+=f'<div class="abs" {A("pop",d,.45)} style="left:{x-85}px;top:{y-34}px;width:170px;height:68px;border-radius:18px;background:#fff;border:3px solid #6D28D9;display:flex;align-items:center;justify-content:center;font:800 24px Inter;z-index:3;box-shadow:0 10px 24px rgba(20,20,40,.10)">{nm}</div>'
    svg='<svg class="abs" style="left:0;top:0;z-index:2" width="1080" height="1350"><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#0B0B0F"/></marker></defs><path d="M760 454 V524" stroke="#0B0B0F" stroke-width="4" marker-end="url(#ah)" data-draw="1.8,.3"/><path d="M760 594 V668" stroke="#0B0B0F" stroke-width="4" marker-end="url(#ah)" data-draw="2.5,.3"/><path d="M800 732 C 860 760, 900 780, 900 814" stroke="#16A34A" stroke-width="4" fill="none" marker-end="url(#ah)" data-draw="3.3,.4"/><path d="M690 710 C 600 700, 600 570, 672 560" stroke="#DC2626" stroke-width="4" fill="none" marker-end="url(#ah)" data-draw="3.9,.4"/></svg>'
    cv=f'<div class="abs" {A("fade",.4,.5)} style="left:526px;top:380px;width:490px;height:520px;border-radius:28px;background-image:radial-gradient(#E1E1E7 1.6px,transparent 1.6px);background-size:28px 28px;border:2.5px solid #ECECF2"></div>'
    cw,times=chiprow(items,930,1.2,scale=.86)
    js=f'const MM={json.dumps(code)};'+'FX.push(t=>{document.getElementById("mm").textContent=MM.slice(0,Math.max(0,Math.floor((t-.5)*26)))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+cd+cv+svg+nd+cw+bh+footer(1,N),js+bj)

# X4 AD ZAPPER: a cluttered page, ads and trackers get zapped one by one, the page snaps clean.
def hero_block(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    ads=[(30,90,300,120),(380,90,520,60),(30,330,250,200),(620,300,280,90),(330,520,570,70)]
    ad=''.join(f'<div class="ad" data-t="{1.0+k*.55}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:12px;background:repeating-linear-gradient(45deg,#FDE68A 0 14px,#FCD34D 14px 28px);display:flex;align-items:center;justify-content:center;font:900 26px Inter;color:#92400E;overflow:hidden">AD</div>' for k,(x,y,w,h) in enumerate(ads))
    content='<div style="position:absolute;left:30px;top:230px;width:560px"><div style="font:900 34px Inter">The article you wanted</div><div style="margin-top:12px;height:14px;border-radius:7px;background:#ECECF2"></div><div style="margin-top:10px;height:14px;width:85%;border-radius:7px;background:#ECECF2"></div><div style="margin-top:10px;height:14px;width:70%;border-radius:7px;background:#ECECF2"></div></div>'
    pageb=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:620px;background:#fff;border:2.5px solid #ECECF2;border-radius:30px;overflow:hidden;box-shadow:0 26px 60px rgba(20,20,40,.12)"><div style="height:58px;background:#F4F4F7;display:flex;align-items:center;padding:0 22px;font:600 20px JBM;color:#9A9AA4">news-site.com/article<span style="margin-left:auto;display:flex;align-items:center;gap:8px;background:#0B0B0F;color:#fff;border-radius:12px;padding:4px 12px;font:800 18px JBM">blocked <span id="bk">0</span></span></div><div style="position:relative">{content}{ad}</div></div>'
    cw,times=chiprow(items,1030,1.2,step=.3,scale=.82)
    js='FX.push(t=>{let c=0;document.querySelectorAll(".ad").forEach(el=>{const p=C((t-+el.dataset.t)/.35);if(p>0)c++;el.style.transform=`scale(${1-p})`;el.style.opacity=1-p;el.style.filter=p>0&&p<1?"brightness(2)":"none"});document.getElementById("bk").textContent=c});'
    bh,bj=badge(1176,n,label,times)
    return page(b+pageb+cw+bh+footer(1,N),js+bj)

# X5 FLOW WIRES: trigger card, branching action cards, glowing packets run along the wires on repeat.
def hero_flow(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    trig=f'<div class="abs" {A("pop",.3,.5)} style="left:64px;top:600px;width:250px;height:120px;border-radius:24px;background:#0B0B0F;color:#fff;padding:18px 20px;z-index:3"><div style="font:700 17px JBM;color:#A78BFA">TRIGGER</div><div style="font:800 26px Inter;margin-top:6px">New form reply</div></div>'
    acts=[('Save to sheet',420),('Ask AI to sort',600),('Send a reply',780)]
    ac=''.join(f'<div class="abs" {A("inR",.9+k*.4,.45)} style="left:700px;top:{y-60}px;width:316px;height:120px;border-radius:24px;background:#fff;border:2.5px solid #ECECF2;box-shadow:0 14px 30px rgba(20,20,40,.10);padding:18px 20px;z-index:3"><div style="font:700 17px JBM;color:#C026D3">STEP {k+1}</div><div style="font:800 26px Inter;margin-top:6px">{t}</div></div>' for k,(t,y) in enumerate(acts))
    paths=[f'M314 660 C 500 660, 520 {y}, 700 {y}' for _,y in acts]
    svg='<svg class="abs" style="left:0;top:0;z-index:2" width="1080" height="1350">'+''.join(f'<path id="w{k}" d="{d}" stroke="#E4DDF7" stroke-width="8" fill="none" stroke-linecap="round" data-draw="{.8+k*.3},.6"/>' for k,d in enumerate(paths))+''.join(f'<circle class="pk" data-k="{k}" r="12" fill="#C026D3"/>' for k in range(3))+'</svg>'
    cw,times=chiprow(items,940,1.4,step=.3,scale=.84)
    js='FX.push(t=>{document.querySelectorAll(".pk").forEach(el=>{const k=+el.dataset.k;const p=document.getElementById("w"+k);const L=p.getTotalLength();const u=((t-1.8-k*.35)%1.6)/1.6;if(t<1.8){el.setAttribute("opacity",0);return}const q=p.getPointAtLength(L*u);el.setAttribute("cx",q.x);el.setAttribute("cy",q.y);el.setAttribute("opacity",1)})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+svg+trig+ac+cw+bh+footer(1,N),js+bj)

# X6 HOMELAB DASHBOARD: app tiles pop in with status dots, an uptime heartbeat runs across the bottom.
def hero_dash(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    tiles=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=.5+j*.35; times.append(t0+.2); x=64+(j%3)*322; y=380+(j//3)*190
        tiles+=f'<div class="abs" {A("pop",t0,.45)} style="left:{x}px;top:{y}px;width:304px;height:170px;background:#fff;border:2.5px solid #ECECF2;border-radius:28px;padding:22px;box-shadow:0 14px 30px rgba(20,20,40,.08)">{logo(lg,64,16)}<div style="font:800 26px Inter;margin-top:12px;white-space:nowrap">{nm}</div><i class="st" data-t="{t0+.5}" style="position:absolute;right:22px;top:24px;width:18px;height:18px;border-radius:50%;background:#D4D4DC"></i></div>'
    rowsN=(n+2)//3; hy=380+rowsN*190+10
    hb=f'<div class="abs" {A("up",1.0,.5)} style="left:64px;top:{hy}px;width:952px;height:150px;background:#0F1115;border-radius:28px;padding:18px 24px;overflow:hidden"><div style="display:flex;justify-content:space-between;font:700 18px JBM;color:#8B93A1;letter-spacing:2px"><span>UPTIME</span><span style="color:#4ADE80">all systems up</span></div><svg width="904" height="90" style="margin-top:6px"><path id="hb" stroke="#4ADE80" stroke-width="4" fill="none" stroke-linejoin="round"/></svg></div>'
    js='FX.push(t=>{document.querySelectorAll(".st").forEach(el=>{const on=t>+el.dataset.t;el.style.background=on?"#22C55E":"#D4D4DC";el.style.boxShadow=on?`0 0 0 ${(Math.sin(t*4+ +el.dataset.t)+1)*5}px rgba(34,197,94,.2)`:"none"});let d="M0 45";for(let x=0;x<=904;x+=8){const ph=(x/8+t*16)%24;const y=ph<1?45:ph<2?10:ph<3?80:ph<4?30:45;d+=` L${x} ${y}`}document.getElementById("hb").setAttribute("d",d)});'
    bh,bj=badge(1176,n,label,times)
    return page(b+tiles+hb+bh+footer(1,N),js+bj)

# X7 OFFLINE PHONE: airplane mode flips on, the chat still answers on-device.
def hero_phone(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    phone=f'''<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:360px;height:700px;background:#0B0B0F;border-radius:56px;padding:14px;box-shadow:0 30px 60px rgba(15,17,21,.35)"><div style="height:100%;background:#fff;border-radius:44px;overflow:hidden;position:relative">
<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 26px;font:800 18px Inter"><span>9:41</span><span id="ap" style="display:flex;align-items:center;gap:6px;border-radius:12px;padding:4px 10px;background:#F4F4F7"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" fill="currentColor"/></svg><span id="apt">off</span></span></div>
<div style="padding:10px 18px"><div {A("inR",1.6,.4)} style="margin-left:auto;width:fit-content;max-width:85%;background:#0B0B0F;color:#fff;border-radius:22px 22px 6px 22px;padding:14px 18px;font:600 21px/1.35 Inter">Summarize my notes from today</div>
<div {A("up",2.6,.4)} style="margin-top:16px;max-width:90%;background:#F4F4F7;border-radius:6px 22px 22px 22px;padding:14px 18px;font:600 21px/1.4 Inter"><span data-type="Here are your 3 key points, made on this phone. No internet used.|2.8|26"></span></div>
<div {A("fade",5.4,.4)} style="margin-top:14px;font:800 16px JBM;color:#16A34A">● on-device model</div></div></div></div>'''
    rows=''; times=[]
    for j,(lg,nm,job) in enumerate(items):
        t0=1.0+j*.45; times.append(t0+.2)
        rows+=f'<div {A("inR",t0,.45)} style="height:84px;background:#fff;border:2.5px solid #ECECF2;border-radius:22px;display:flex;align-items:center;gap:14px;padding:0 18px;box-shadow:0 10px 24px rgba(20,20,40,.07)">{logo(lg,50,12)}<div><b style="font:800 24px Inter;white-space:nowrap">{nm}</b><div style="font:700 17px JBM;color:#9A9AA4">{job}</div></div></div>'
    lst=f'<div class="abs" style="left:460px;top:380px;width:556px;display:flex;flex-direction:column;gap:14px">{rows}</div>'
    js='FX.push(t=>{const on=t>1.0;const a=document.getElementById("ap");a.style.background=on?"#F97316":"#F4F4F7";a.style.color=on?"#fff":"#0B0B0F";document.getElementById("apt").textContent=on?"airplane":"off"});'
    bh,bj=badge(1176,n,label,times)
    return page(b+phone+lst+bh+footer(1,N),js+bj)

# X8 AGENT CODE: an agent is defined in TypeScript line by line, then a run trace shows tool calls.
def hero_code(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    code='const agent = new Agent({\n  name: "support",\n  model: "your-model",\n  tools: [searchDocs, sendEmail],\n})\n\nawait agent.run("refund order 1042")'
    ed=f'<div class="abs" {A("zoom",.2,.7)} style="left:64px;top:380px;width:952px;height:330px;background:#0F1115;border-radius:28px;padding:22px 26px;box-shadow:0 26px 50px rgba(15,17,21,.3)"><div style="font:700 18px JBM;color:#8B93A1;letter-spacing:3px">AGENT.TS</div><pre style="margin-top:12px;font:600 24px/1.5 JBM;color:#E5E7EB;white-space:pre-wrap"><span id="cc"></span></pre></div>'
    steps=[('▶','run started','#8B93A1',3.2),('⚙','tool: searchDocs("refund policy")','#A78BFA',3.8),('⚙','tool: sendEmail(customer)','#A78BFA',4.5),('✓','done in 2 steps','#16A34A',5.2)]
    tr=''.join(f'<div {A("inL",d,.35)} style="display:flex;gap:14px;align-items:center;height:52px;font:700 22px JBM;color:{c}"><span style="width:30px">{i}</span>{e(t)}</div>' for i,t,c,d in steps)
    trace=f'<div class="abs" {A("up",3.0,.4)} style="left:64px;top:730px;width:952px;background:#fff;border:2.5px solid #ECECF2;border-radius:26px;padding:16px 26px;box-shadow:0 16px 36px rgba(20,20,40,.08)"><div style="font:800 20px JBM;color:#9A9AA4;letter-spacing:3px">TRACE</div>{tr}</div>'
    cw,times=chiprow(items,1030,1.0,step=.35,scale=.82)
    js=f'const CC={json.dumps(code)};'+'FX.push(t=>{document.getElementById("cc").textContent=CC.slice(0,Math.max(0,Math.floor((t-.4)*60)))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+ed+trace+cw+bh+footer(1,N),js+bj)

# X9 API CLIENT: method + URL type in, Send is pressed, a 200 badge and pretty JSON stream back.
def hero_api(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    bar=f'<div class="abs" {A("zoom",.2,.7)} style="left:64px;top:380px;width:952px;height:100px;background:#fff;border:3px solid #0B0B0F;border-radius:26px;display:flex;align-items:center;gap:16px;padding:0 18px;box-shadow:0 20px 44px rgba(20,20,40,.12)"><span style="background:#DCFCE7;color:#15803D;font:900 26px JBM;border-radius:14px;padding:10px 16px">GET</span><span style="font:700 28px JBM"><span data-type="api.example.com/users/42|.6|22"></span></span><span id="sd" style="margin-left:auto;background:{GR};color:#fff;font:800 26px Inter;border-radius:18px;padding:14px 26px">Send</span></div>'
    js_='{\n  "id": 42,\n  "name": "Ada Park",\n  "plan": "free",\n  "projects": 3,\n  "active": true\n}'
    resp=f'<div class="abs" {A("up",2.2,.5)} style="left:64px;top:510px;width:952px;height:430px;background:#0F1115;border-radius:28px;padding:22px 28px;box-shadow:0 26px 50px rgba(15,17,21,.3)"><div style="display:flex;gap:14px;align-items:center"><span id="ok" style="background:#16A34A;color:#fff;font:900 22px JBM;border-radius:12px;padding:6px 14px;opacity:0">200 OK</span><span style="font:700 20px JBM;color:#8B93A1">application/json</span></div><pre style="margin-top:14px;font:600 26px/1.5 JBM;color:#E5E7EB"><span id="js"></span></pre></div>'
    cw,times=chiprow(items,970,1.2,step=.35,scale=.86)
    js=f'const JS={json.dumps(js_)};'+'FX.push(t=>{const s=document.getElementById("sd");s.style.transform=(t>1.8&&t<2.0)?"scale(.92)":"none";document.getElementById("ok").style.opacity=C((t-2.4)/.3);const raw=JS.slice(0,Math.max(0,Math.floor((t-2.5)*40)));document.getElementById("js").innerHTML=raw.replace(/("[^"]*")(:)/g,"<span style=color:#C084FC>$1</span>$2").replace(/: ("[^"]*")/g,": <span style=color:#4ADE80>$1</span>")});'
    bh,bj=badge(1176,n,label,times)
    return page(b+bar+resp+cw+bh+footer(1,N),js+bj)
