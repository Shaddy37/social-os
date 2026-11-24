# HERO v5: schema builder, live dot map, CMS editor, screenshot to code, desktop agent, editing timeline, bookshelf, tmux panes, language switcher
import json, math
def chiprow(items,top_,t0=1.2,step=.35,scale=.86,s=46):
    row=''.join(f'<div {A("pop",t0+j*step,.4)} style="display:inline-block;margin:0 12px 14px 0">{chip(lg,nm,s)}</div>' for j,(lg,nm) in enumerate(items))
    return f'<div class="abs" style="left:64px;top:{top_}px;width:{int(952/scale)}px;transform:scale({scale});transform-origin:left top">{row}</div>',[t0+j*step+.2 for j in range(len(items))]

# W1 SCHEMA: backend tables appear, relations draw, API endpoints light up.
def hero_schema(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    T=[('users',['id','email','name'],80,400,.5),('posts',['id','user_id','title'],600,400,1.0),('files',['id','post_id','url'],340,640,1.5)]
    tb=''
    for nm,cols,x,y,d in T:
        rows=''.join(f'<div style="display:flex;justify-content:space-between;padding:8px 18px;border-top:2px solid #F1F1F4;font:600 21px JBM;color:#55555E"><span>{c}</span><span style="color:#A3A3AD">{"uuid" if c=="id" or c.endswith("_id") else "text"}</span></div>' for c in cols)
        tb+=f'<div class="abs" {A("pop",d,.5)} style="left:{x}px;top:{y}px;width:400px;background:#fff;border:2.5px solid #ECECF2;border-radius:22px;box-shadow:0 16px 36px rgba(20,20,40,.10);overflow:hidden;z-index:2"><div style="padding:12px 18px;font:800 26px Inter;background:#F8F5FF">{nm}</div>{rows}</div>'
    svg=f'<svg class="abs" style="left:0;top:0;z-index:1" width="1080" height="1350"><defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><path d="M480 500 C 540 500, 540 520, 600 520" stroke="url(#sg)" stroke-width="5" fill="none" data-draw="1.5,.5"/><path d="M800 590 C 800 700, 760 700, 740 720" stroke="url(#sg)" stroke-width="5" fill="none" data-draw="2.0,.5"/></svg>'
    eps=['GET /users','POST /posts','PUT /files','auth: on','realtime: on']
    ep=''.join(f'<span class="ep" data-t="{2.4+k*.4}" style="display:inline-block;margin:0 10px 12px 0;padding:8px 14px;border-radius:14px;background:#F4F4F7;font:700 21px JBM;color:#9A9AA4">{e(x)}</span>' for k,x in enumerate(eps))
    epw=f'<div class="abs" {A("up",2.2,.5)} style="left:770px;top:640px;width:250px">{ep}</div>'
    cw,times=chiprow(items,920,1.2)
    js='FX.push(t=>{document.querySelectorAll(".ep").forEach(el=>{const on=t>+el.dataset.t;el.style.background=on?"#0B0B0F":"#F4F4F7";el.style.color=on?"#4ADE80":"#9A9AA4"})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+svg+tb+epw+cw+bh+footer(1,N),js+bj)

# W2 LIVE MAP: a dot-matrix world, visitor pings pop across it, a sparkline draws. No fake numbers.
def hero_map(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    import random; random.seed(7)
    # crude continents as ellipses in a 40x18 dot grid
    blobs=[(8,6,6,4),(12,12,3,4),(21,5,4,3),(22,11,4,5),(30,6,8,4),(34,13,3,2)]
    dots=''; land=[]
    for gy in range(18):
        for gx in range(40):
            inside=any(((gx-cx)/rx)**2+((gy-cy)/ry)**2<1 for cx,cy,rx,ry in blobs)
            if inside: land.append((gx,gy))
            dots+=f'<i style="position:absolute;left:{gx*23}px;top:{gy*23}px;width:9px;height:9px;border-radius:50%;background:{"#D4D4DC" if inside else "#F4F4F7"}"></i>'
    pings=''
    for k in range(22):
        gx,gy=random.choice(land); d=.8+k*.28
        pings+=f'<i class="pg" data-t="{d}" style="position:absolute;left:{gx*23-6}px;top:{gy*23-6}px;width:21px;height:21px;border-radius:50%;background:#C026D3;opacity:0"></i>'
    mp=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:520px;background:#fff;border:2.5px solid #ECECF2;border-radius:34px;box-shadow:0 30px 70px rgba(20,20,40,.10);overflow:hidden"><div style="position:absolute;left:30px;top:24px;display:flex;align-items:center;gap:10px;font:800 24px Inter"><i id="lv" style="width:14px;height:14px;border-radius:50%;background:#22C55E"></i>Live visitors</div><div style="position:absolute;right:30px;top:26px;font:700 20px JBM;color:#16A34A">no cookies</div><div style="position:absolute;left:30px;top:80px;width:920px;height:420px">{dots}{pings}</div></div>'
    pts=' '.join(f'{x*30},{90-60*(.4+.4*math.sin(x*.7)+.2*x/30)}' for x in range(31))
    spark=f'<svg class="abs" style="left:64px;top:910px" width="952" height="0"></svg>'
    cw,times=chiprow(items,930,1.2)
    js='FX.push(t=>{document.querySelectorAll(".pg").forEach(el=>{const p=(t-+el.dataset.t);if(p<0){el.style.opacity=0;return}const c=(p%2.4)/2.4;el.style.opacity=(1-c)*.9;el.style.transform=`scale(${.5+c*1.8})`});document.getElementById("lv").style.boxShadow=`0 0 0 ${(Math.sin(t*4)+1)*7}px rgba(34,197,94,.2)`});'
    bh,bj=badge(1176,n,label,times)
    return page(b+mp+cw+bh+footer(1,N),js+bj)

# W3 CMS EDITOR: a title types, blocks slide in, Publish is clicked, a phone preview pops up.
def hero_editor(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    blocks=f'''<div style="padding:26px 30px"><div style="font:900 40px Inter;letter-spacing:-1px"><span data-type="How I host my blog for free|.6|22"></span></div>
<div {A("inL",2.0,.4)} style="margin-top:20px;height:150px;border-radius:18px;background:linear-gradient(135deg,#EDE9FE,#FBCFE8,#FFEDD5)"></div>
<div {A("inL",2.5,.4)} style="margin-top:18px;border-left:6px solid #C026D3;padding:6px 18px;font:600 26px/1.35 Inter;color:#55555E">Own your content. Pick any frontend.</div>
<div {A("inL",3.0,.4)} style="margin-top:18px;height:16px;width:90%;border-radius:8px;background:#ECECF2"></div><div {A("inL",3.2,.4)} style="margin-top:12px;height:16px;width:70%;border-radius:8px;background:#ECECF2"></div></div>'''
    ed=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:620px;height:560px;background:#fff;border:2.5px solid #ECECF2;border-radius:30px;box-shadow:0 30px 70px rgba(20,20,40,.12);overflow:hidden"><div style="height:64px;border-bottom:2px solid #F1F1F4;display:flex;align-items:center;padding:0 22px;gap:12px;font:700 20px JBM;color:#9A9AA4">content / posts / new<span id="pub" style="margin-left:auto;background:#0B0B0F;color:#fff;font:800 20px Inter;border-radius:14px;padding:8px 16px">Publish</span></div>{blocks}</div>'
    phone=f'<div class="abs" {A("drop",4.4,.6)} style="left:720px;top:420px;width:296px;height:560px;background:#0B0B0F;border-radius:46px;padding:14px;box-shadow:0 30px 60px rgba(15,17,21,.35)"><div style="height:100%;background:#fff;border-radius:34px;overflow:hidden;padding:44px 18px 18px"><div style="font:900 26px/1.1 Inter;letter-spacing:-.6px">How I host my blog for free</div><div style="margin-top:14px;height:110px;border-radius:14px;background:linear-gradient(135deg,#EDE9FE,#FBCFE8,#FFEDD5)"></div><div style="margin-top:14px;height:10px;border-radius:5px;background:#ECECF2"></div><div style="margin-top:8px;height:10px;width:80%;border-radius:5px;background:#ECECF2"></div><div style="margin-top:16px;font:800 16px JBM;color:#16A34A">● live</div></div></div>'
    cw,times=chiprow(items,980,1.3,scale=.8)
    js='FX.push(t=>{const p=document.getElementById("pub");const on=t>3.9;p.style.background=on?"#16A34A":"#0B0B0F";p.textContent=on?"Published":"Publish";p.style.transform=(t>3.8&&t<4.0)?"scale(.92)":"none"});'
    bh,bj=badge(1176,n,label,times)
    return page(b+ed+phone+cw+bh+footer(1,N),js+bj)

# W4 CLONE: a screenshot is scanned, code streams out, then the rebuilt page renders next to it.
def hero_clone(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    mock=lambda: '<div style="height:40px;border-radius:10px;background:#0B0B0F;width:60%"></div><div style="margin-top:14px;height:14px;border-radius:7px;background:#D4D4DC;width:85%"></div><div style="margin-top:8px;height:14px;border-radius:7px;background:#D4D4DC;width:70%"></div><div style="margin-top:18px;display:flex;gap:10px"><div style="height:44px;width:130px;border-radius:12px;background:#C026D3"></div><div style="height:44px;width:110px;border-radius:12px;border:3px solid #0B0B0F"></div></div><div style="margin-top:20px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px"><div style="height:80px;border-radius:12px;background:#F3E8FF"></div><div style="height:80px;border-radius:12px;background:#FCE7F3"></div><div style="height:80px;border-radius:12px;background:#FFEDD5"></div></div>'
    shot=f'<div class="abs" {A("drop",.2,.6)} style="left:64px;top:390px;width:440px;height:330px;background:#fff;border:2.5px solid #ECECF2;border-radius:24px;padding:22px;box-shadow:0 20px 44px rgba(20,20,40,.12);overflow:hidden"><div style="font:700 16px JBM;color:#9A9AA4;margin-bottom:12px">screenshot.png</div>{mock()}<div id="scan" style="position:absolute;left:0;right:0;height:5px;background:{GR};box-shadow:0 0 22px #C026D3"></div></div>'
    code='<section class="hero">\n  <h1>Ship faster</h1>\n  <p>Build in a weekend.</p>\n  <button>Start free</button>\n</section>'
    cd=f'<div class="abs" {A("inR",1.0,.5)} style="left:540px;top:390px;width:476px;height:330px;background:#0F1115;border-radius:24px;padding:22px 24px;box-shadow:0 20px 44px rgba(15,17,21,.3)"><div style="font:700 16px JBM;color:#8B93A1;letter-spacing:3px">PAGE.TSX</div><pre style="margin-top:12px;font:600 21px/1.5 JBM;color:#E5E7EB;white-space:pre-wrap"><span id="cd"></span></pre></div>'
    out=f'<div class="abs" {A("up",4.0,.6)} style="left:64px;top:750px;width:952px;height:170px;background:#fff;border:3px solid #0B0B0F;border-radius:28px;padding:22px 28px;display:flex;align-items:center;gap:28px;box-shadow:0 22px 44px rgba(20,20,40,.12)"><div><div style="font:900 44px Inter;letter-spacing:-1.5px">Ship faster</div><div style="font:600 24px Inter;color:#55555E">Build in a weekend.</div></div><div style="margin-left:auto;background:#C026D3;color:#fff;font:800 26px Inter;border-radius:18px;padding:16px 26px">Start free</div><div style="position:absolute;right:22px;top:-18px;background:#22C55E;color:#fff;font:800 18px JBM;border-radius:12px;padding:4px 12px">rebuilt as code</div></div>'
    cw,times=chiprow(items,960,1.4,step=.5,scale=.9,s=50)
    js=f'const CD={json.dumps(code)};'+'FX.push(t=>{document.getElementById("scan").style.top=(((t*140)%340)-6)+"px";document.getElementById("cd").textContent=CD.slice(0,Math.max(0,Math.floor((t-1.3)*40)))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+shot+cd+out+cw+bh+footer(1,N),js+bj)

# W5 DESKTOP AGENT: a mini desktop. The agent cursor opens the dock apps one by one and drags a file to a folder.
def hero_desktop(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    dock=''.join(f'<div class="dk" data-j="{j}" style="display:flex;flex-direction:column;align-items:center;gap:6px">{logo(lg,72,18)}<span style="font:800 17px Inter;color:#fff;white-space:nowrap">{nm}</span></div>' for j,(lg,nm) in enumerate(items))
    desk=f'''<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:640px;border-radius:30px;overflow:hidden;background:linear-gradient(160deg,#4C1D95,#9D174D 60%,#C2410C);box-shadow:0 30px 60px rgba(20,20,40,.25)">
<div style="height:40px;background:rgba(0,0,0,.25);display:flex;align-items:center;padding:0 20px;font:700 18px Inter;color:#fff;gap:20px"><span>Finder</span><span>File</span><span>Edit</span><span style="margin-left:auto;font:700 18px JBM">agent: working</span></div>
<div style="position:absolute;left:60px;top:90px;display:flex;flex-direction:column;align-items:center;gap:6px"><div style="width:90px;height:70px;border-radius:12px;background:#93C5FD"></div><span style="font:700 18px Inter;color:#fff">Reports</span></div>
<div id="file" style="position:absolute;left:300px;top:120px;display:flex;flex-direction:column;align-items:center;gap:6px"><div style="width:64px;height:80px;border-radius:8px;background:#fff;border-top-right-radius:22px"></div><span style="font:700 18px Inter;color:#fff">q4.pdf</span></div>
<div {A("pop",3.6,.5)} style="position:absolute;left:420px;top:160px;width:460px;height:250px;background:#fff;border-radius:18px;box-shadow:0 20px 40px rgba(0,0,0,.3);padding:20px"><div style="font:800 24px Inter">Task</div><div style="margin-top:10px;font:600 22px/1.4 Inter;color:#55555E"><span data-type="Move q4.pdf to Reports, then email it to the team.|3.8|30"></span></div></div>
<div style="position:absolute;left:50%;bottom:20px;transform:translateX(-50%);display:flex;gap:22px;background:rgba(255,255,255,.18);backdrop-filter:blur(10px);border-radius:28px;padding:14px 26px">{dock}</div></div>'''
    cur=f'<div class="abs" id="cur" style="left:0;top:0;z-index:6"><div style="display:flex;align-items:flex-start;gap:4px">{CUR}<span style="margin-top:30px;background:#fff;color:#0B0B0F;font:800 18px Inter;border-radius:10px;padding:4px 10px">AI agent</span></div></div>'
    K=[[0,900,1000],[.8,330,520],[1.6,330,520],[2.4,140,500],[2.8,140,500],[3.4,560,920],[8,560,920]]
    times=[.8+j*.5 for j in range(n)]
    js=KF+f'const K={json.dumps(K)};'+'FX.push(t=>{const [x,y]=KF(K,t);document.getElementById("cur").style.transform=`translate(${x}px,${y}px)`;const f=document.getElementById("file");const p=eo(C((t-1.6)/.8));f.style.transform=`translate(${-240*p}px,${-30*p}px) scale(${1-.5*C((t-2.4)/.3)})`;f.style.opacity=1-C((t-2.5)/.3);document.querySelectorAll(".dk").forEach(el=>{const j=+el.dataset.j;const hot=Math.floor((t-4.4)/.7)===j;el.style.transform=hot?"translateY(-16px) scale(1.12)":"none"})});'
    note=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:1046px;font:700 28px Inter;color:#55555E">It sees the screen, then moves the mouse.</div>'
    bh,bj=badge(1176,n,label,times)
    return page(b+desk+note+cur+bh+footer(1,N),js+bj)

# W6 EDIT TIMELINE: video, audio and caption tracks; clips (the tools) slide into place, a playhead scrubs.
def hero_timeline(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    cols=['#6D28D9','#DB2777','#EA580C','#0EA5E9','#16A34A','#7C3AED','#BE185D']
    tracks=['V1','V2','A1']; clips=''; times=[]
    for j,(lg,nm) in enumerate(items):
        tr=j%3; x=40+(j//3)*300+(tr*60); w=250; t0=.8+j*.4; times.append(t0+.2)
        clips+=f'<div class="abs" {A("inR",t0,.5)} style="left:{140+x}px;top:{140+tr*96}px;width:{w}px;height:80px;border-radius:14px;background:{cols[j%len(cols)]};display:flex;align-items:center;gap:10px;padding:0 12px;box-shadow:0 8px 18px rgba(0,0,0,.25)">{logo(lg,48,12)}<b style="font:800 21px Inter;color:#fff;white-space:nowrap">{nm}</b></div>'
    lab=''.join(f'<div class="abs" style="left:30px;top:{164+k*96}px;font:800 22px JBM;color:#8B93A1">{t}</div>' for k,t in enumerate(tracks))
    ruler=''.join(f'<div class="abs" style="left:{180+k*100}px;top:96px;font:600 16px JBM;color:#4B5160">00:{k:02d}</div>' for k in range(8))
    prev=f'<div class="abs" style="left:300px;top:26px;width:352px;height:56px;border-radius:12px;background:#1A1D24;display:flex;align-items:center;justify-content:center;font:700 20px JBM;color:#8B93A1">preview <span id="tc3" style="margin-left:10px;color:#fff">00:00</span></div>'
    box=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:460px;background:#0F1115;border-radius:32px;overflow:hidden;box-shadow:0 30px 60px rgba(15,17,21,.3)">{prev}{ruler}{lab}{clips}<div id="phd" style="position:absolute;top:90px;bottom:20px;width:4px;background:#FBBF24;left:180px"><i style="position:absolute;top:-10px;left:-9px;width:22px;height:22px;border-radius:6px;background:#FBBF24"></i></div></div>'
    note=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:872px;width:952px;font:700 30px/1.3 Inter;color:#55555E">Record, cut, export. No watermark, no subscription.</div>'
    js='FX.push(t=>{const x=180+((t*110)%760);document.getElementById("phd").style.left=x+"px";document.getElementById("tc3").textContent="00:0"+Math.min(7,Math.floor(((t*110)%760)/100))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+box+note+bh+footer(1,N),js+bj)

# W7 BOOKSHELF: books (the repos) slide onto a shelf one by one, a bookmark ribbon drops in each.
def hero_shelf(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    cols=['#6D28D9','#0B0B0F','#DB2777','#EA580C','#1E3A8A','#065F46','#7C2D12']
    books=''; times=[]; x=110
    for j,(lg,nm) in enumerate(items):
        w=150 if j%2 else 130; h=440+(j%3)*30; t0=.6+j*.45; times.append(t0+.2)
        books+=f'<div class="abs" {A("drop",t0,.55)} style="left:{x}px;top:{900-h}px;width:{w}px;height:{h}px;background:{cols[j%len(cols)]};border-radius:10px 10px 4px 4px;box-shadow:inset -10px 0 0 rgba(0,0,0,.18),0 14px 26px rgba(20,20,40,.18);display:flex;flex-direction:column;align-items:center;padding-top:24px;gap:18px;z-index:2"><div style="background:#fff;border-radius:16px;padding:6px">{logo(lg,64,14)}</div><div style="writing-mode:vertical-rl;transform:rotate(180deg);font:900 30px Inter;letter-spacing:-.5px;color:#fff;white-space:nowrap">{nm}</div><i {A("drop",t0+.5,.4)} style="position:absolute;top:-6px;right:18px;width:22px;height:70px;background:#FBBF24;clip-path:polygon(0 0,100% 0,100% 100%,50% 80%,0 100%)"></i></div>'
        x+=w+22
    shelf='<div class="abs" style="left:64px;top:900px;width:952px;height:34px;border-radius:8px;background:#E7E1D6;box-shadow:0 18px 30px rgba(20,20,40,.12)"></div>'
    note=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:980px;font:700 30px Inter;color:#55555E">Bookmark these. Read one a week.</div>'
    bh,bj=badge(1176,n,label,times)
    return page(b+books+shelf+note+bh+footer(1,N),bj)

# W8 TMUX PANES: four terminal panes, each tool doing its thing at once.
def hero_panes(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    files=['src/app.tsx','src/api/users.ts','src/lib/db.ts','README.md','package.json','src/ui/button.tsx']
    p1=f'<div style="font:600 20px/1.55 JBM;color:#E5E7EB"><span style="color:#A78BFA">&gt;</span> <span data-type="usr|.8|5"></span><div id="fz"></div></div>'
    p2='<div style="font:600 20px/1.55 JBM">'+''.join(f'<div {A("fade",1.0+k*.3,.2)} style="color:{c}">{e(t)}</div>' for k,(t,c) in enumerate([('* a1f3 add login','#4ADE80'),('|\\','#8B93A1'),('| * 9c2e fix api','#FBBF24'),('|/','#8B93A1'),('* 7d10 init','#60A5FA')]))+'</div>'
    p3='<div style="font:600 20px/1.55 JBM">'+''.join(f'<div {A("fade",1.4+k*.25,.2)}><span style="color:#C084FC">{f}</span><span style="color:#8B93A1">:{12+k*7}:</span> <span style="color:#E5E7EB">const </span><span style="background:#C026D3;color:#fff">user</span></div>' for k,f in enumerate(files[:4]))+'</div>'
    p4='<div style="font:600 20px/1.55 JBM;color:#E5E7EB"><span style="color:#4ADE80">~/app</span> <span style="color:#A78BFA">on  main</span><br><span style="color:#8B93A1">↑ ctrl-r history</span><br><span data-type="npm run dev|2.0|10"></span></div>'
    def pane(x,y,lg,nm,body,d): return f'<div class="abs" {A("zoom",d,.5)} style="left:{x}px;top:{y}px;width:468px;height:300px;background:#0F1115;border-radius:22px;overflow:hidden;box-shadow:0 20px 40px rgba(15,17,21,.28)"><div style="height:52px;background:#1A1D24;display:flex;align-items:center;gap:10px;padding:0 14px">{logo(lg,34,8)}<b style="font:800 19px JBM;color:#E5E7EB">{nm}</b></div><div style="padding:14px 18px">{body}</div></div>'
    P=[p1,p2,p3,p4]; pos=[(64,380),(548,380),(64,696),(548,696)]
    panes=''.join(pane(x,y,items[k][0],items[k][1],P[k],.2+k*.25) for k,(x,y) in enumerate(pos))
    rest=items[4:]
    cw,times2=chiprow(rest,1020,2.0,step=.3,scale=.86,s=44)
    times=[.4+k*.25 for k in range(4)]+times2
    js=f'const FL={json.dumps(files)};'+'FX.push(t=>{const q="usr".slice(0,Math.max(0,Math.floor((t-.8)*5)));const L=FL.filter(f=>{let i=0;for(const c of f){if(c===q[i])i++}return i>=q.length});document.getElementById("fz").innerHTML=L.slice(0,5).map((f,k)=>`<div style="color:${k==0?"#fff":"#8B93A1"};background:${k==0?"#2A2E38":"none"}">${k==0?"▶ ":"  "}${f}</div>`).join("")});'
    bh,bj=badge(1176,n,label,sorted(times))
    return page(b+panes+cw+bh+footer(1,N),js+bj)

# W9 LANGUAGE SWITCH: one video frame, the subtitle line cycles through languages, the language pill slides.
def hero_lang(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    L=[('EN','Learn this in 5 minutes.'),('ES','Aprende esto en 5 minutos.'),('FR','Apprends ça en 5 minutes.'),('DE','Lerne das in 5 Minuten.'),('PT','Aprenda isso em 5 minutos.'),('IT','Imparalo in 5 minuti.'),('HI','इसे 5 मिनट में सीखें।')]
    subs=''.join(f'<div class="sb" data-k="{k}" style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font:900 44px Inter;letter-spacing:-1px;color:#fff;opacity:0">{e(s)}</div>' for k,(c,s) in enumerate(L))
    pills=''.join(f'<span class="lp" data-k="{k}" style="display:inline-block;margin:0 8px;padding:8px 16px;border-radius:14px;font:800 22px JBM;background:#F4F4F7;color:#9A9AA4">{c}</span>' for k,(c,s) in enumerate(L))
    frame=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:500px;border-radius:34px;overflow:hidden;background:radial-gradient(120% 100% at 30% 10%,#7C2D12,#0F1115 65%);box-shadow:0 30px 60px rgba(15,17,21,.3)"><div style="position:absolute;left:30px;top:26px;background:rgba(255,255,255,.14);color:#fff;border-radius:16px;padding:6px 14px;font:700 20px JBM">dubbed + subtitled</div><svg style="position:absolute;left:376px;top:110px" width="200" height="200" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1"/><ellipse id="gl" cx="12" cy="12" rx="4" ry="10" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1"/><path d="M2 12h20M4 7h16M4 17h16" stroke="rgba(255,255,255,.35)" stroke-width="1"/></svg>{subs}</div>'
    pw=f'<div class="abs" {A("up",.8,.5)} style="left:0;right:0;top:905px;text-align:center">{pills}</div>'
    cw,times=chiprow(items,990,1.4,step=.45,scale=.9,s=50)
    js=f'const NL={len(L)};'+'FX.push(t=>{const k=Math.floor(Math.max(0,t-.6)/1.05)%NL;document.querySelectorAll(".sb").forEach(el=>{el.style.opacity=(+el.dataset.k===k&&t>.6)?1:0});document.querySelectorAll(".lp").forEach(el=>{const on=+el.dataset.k===k;el.style.background=on?"linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)":"#F4F4F7";el.style.color=on?"#fff":"#9A9AA4"});document.getElementById("gl").setAttribute("rx",Math.abs(Math.cos(t*1.5))*10)});'
    bh,bj=badge(1176,n,label,times)
    return page(b+frame+pw+cw+bh+footer(1,N),js+bj)
