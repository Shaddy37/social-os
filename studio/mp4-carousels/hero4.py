# HERO v4: 9 new cover motions (deploy log, OCR boxes, slash menu, secret scanner, step sequencer, talking face, 3D cube, road map, test runner)
import json, math
def term(x,y,w,h,title,body,a=('zoom',.2,.8)):
    return f'<div class="abs" {A(*a)} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#0F1115;border-radius:30px;box-shadow:0 30px 60px rgba(15,17,21,.32);overflow:hidden"><div style="height:52px;display:flex;align-items:center;gap:9px;padding:0 22px;background:#1A1D24"><i style="width:13px;height:13px;border-radius:50%;background:#FF5F57"></i><i style="width:13px;height:13px;border-radius:50%;background:#FEBC2E"></i><i style="width:13px;height:13px;border-radius:50%;background:#28C840"></i><span style="margin-left:12px;font:500 19px JBM;color:#8B93A1">{title}</span></div>{body}</div>'

# V1 DEPLOY: git push, build log scrolls, progress fills, the app goes live; tools light up as server units.
def hero_deploy(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    log=[('$ git push origin main','#E5E7EB',.5),('→ building image','#A78BFA',1.4),('→ installing packages','#8B93A1',1.9),('→ running build','#8B93A1',2.4),('→ starting container','#8B93A1',2.9),('→ SSL certificate ready','#8B93A1',3.4),('✓ live in production','#4ADE80',4.0)]
    body='<div style="padding:22px 28px;font:600 25px/1.75 JBM">'+''.join(f'<div {A("fade",d,.25)} style="color:{c}">{e(t)}</div>' for t,c,d in log)+'</div>'
    body+=f'<div style="position:absolute;left:28px;right:28px;bottom:26px;height:14px;border-radius:7px;background:#262A33;overflow:hidden"><div data-w="520,.6,3.4" style="height:100%;width:0;background:{GR}"></div></div>'
    t=term(64,380,580,470,'deploy',body)
    rack=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=.9+j*.55; times.append(t0+.2)
        rack+=f'<div {A("inR",t0,.5)} style="height:82px;background:#fff;border:2.5px solid #ECECF2;border-radius:20px;display:flex;align-items:center;gap:12px;padding:0 14px;box-shadow:0 10px 24px rgba(20,20,40,.08)">{logo(lg,48)}<span style="font:800 22px Inter;white-space:nowrap">{nm}</span><i class="led" data-t="{t0+.4}" style="margin-left:auto;width:14px;height:14px;border-radius:50%;background:#D4D4DC"></i></div>'
    rackw=f'<div class="abs" style="left:670px;top:380px;width:346px;display:flex;flex-direction:column;gap:14px">{rack}</div>'
    live=f'<div class="abs" {A("pop",4.3,.55)} style="left:64px;top:880px;width:952px;height:150px;background:#fff;border:3px solid #0B0B0F;border-radius:32px;display:flex;align-items:center;gap:24px;padding:0 34px;box-shadow:0 24px 50px rgba(20,20,40,.14)"><div id="pulse" style="width:26px;height:26px;border-radius:50%;background:#22C55E"></div><div><div style="font:900 46px Inter;letter-spacing:-1.5px">your-app.com</div><div style="font:700 22px JBM;color:#16A34A">live · on your own server</div></div><div style="margin-left:auto;background:{GR};color:#fff;font:800 26px Inter;border-radius:20px;padding:14px 24px">Visit</div></div>'
    js='FX.push(t=>{document.querySelectorAll(".led").forEach(el=>{const on=t>+el.dataset.t;el.style.background=on?((Math.floor(t*3+ +el.dataset.t*7)%2)?"#22C55E":"#86EFAC"):"#D4D4DC"});document.getElementById("pulse").style.boxShadow=`0 0 0 ${(Math.sin(t*4)+1)*10}px rgba(34,197,94,.18)`});'
    bh,bj=badge(1176,n,label,times)
    return page(b+t+rackw+live+bh+footer(1,N),js+bj)

# V2 OCR: a tilted scan, detection boxes find blocks one by one, clean markdown types out on the right.
def hero_ocr(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    lines=[(40,60,300,26),(40,110,380,14),(40,136,350,14),(40,162,330,14),(40,220,400,90),(40,340,260,14),(40,366,380,14),(40,392,300,14)]
    blk=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{"#DCDCE2" if h<80 else "repeating-linear-gradient(0deg,#E4E4EA 0 14px,transparent 14px 30px)"};border-radius:4px"></div>' for x,y,w,h in lines)
    boxes=''.join(f'<div class="bx" data-t="{.9+k*.45}" style="position:absolute;left:{x-8}px;top:{y-8}px;width:{w+16}px;height:{h+16}px;border:3px solid #C026D3;border-radius:8px;opacity:0;background:rgba(192,38,211,.06)"></div>' for k,(x,y,w,h) in enumerate([lines[0],(40,110,380,66),lines[4],(40,340,380,66)]))
    paper=f'<div class="abs" {A("drop",.2,.7)} style="left:70px;top:400px;z-index:2"><div style="transform:rotate(-3deg);width:480px;height:450px;background:#FAFAF7;border-radius:10px;box-shadow:0 26px 50px rgba(20,20,40,.18);position:relative;filter:contrast(.95)"><div id="beam" style="position:absolute;left:0;right:0;height:6px;background:{GR};opacity:.8;box-shadow:0 0 24px #C026D3"></div>{blk}{boxes}</div></div>'
    md='# Invoice 2041\\n\\nBilled to: Ada Park\\n\\n| item | qty |\\n|------|-----|\\n| design | 1 |\\n\\nPaid on time.'
    out=f'<div class="abs" {A("inR",1.2,.5)} style="left:580px;top:400px;width:436px;height:450px;background:#0F1115;border-radius:26px;padding:24px 26px;box-shadow:0 26px 50px rgba(15,17,21,.3)"><div style="font:700 18px JBM;color:#8B93A1;letter-spacing:3px">OUTPUT.MD</div><pre style="margin-top:14px;font:600 23px/1.5 JBM;color:#E5E7EB;white-space:pre-wrap"><span id="md"></span></pre></div>'
    arrow=f'<div class="abs" {A("pop",1.0,.4)} style="left:528px;top:600px;width:64px;height:64px;border-radius:50%;background:{GR};z-index:3;display:flex;align-items:center;justify-content:center"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'
    row=''.join(f'<div {A("pop",1.6+j*.35,.45)} style="display:inline-block;margin:0 12px 14px 0">{chip(lg,nm,46)}</div>' for j,(lg,nm) in enumerate(items))
    times=[1.6+j*.35+.2 for j in range(n)]
    cw=f'<div class="abs" style="left:64px;top:900px;width:1160px;transform:scale(.86);transform-origin:left top">{row}</div>'
    js=f'const MD={json.dumps(md.replace(chr(92)+"n",chr(10)))};'+'FX.push(t=>{const b=document.getElementById("beam");b.style.top=(((t*120)%470)-10)+"px";document.querySelectorAll(".bx").forEach(el=>{el.style.opacity=C((t-+el.dataset.t)/.3)});document.getElementById("md").textContent=MD.slice(0,Math.max(0,Math.floor((t-1.4)*30)))});'
    bh,bj=badge(1176,n,label,times)
    return page(b+paper+arrow+out+cw+bh+footer(1,N),js+bj)

# V3 SLASH MENU: typing "/" in a terminal opens a command palette; the highlight walks down the add-ons.
def hero_slash(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    rows=''; times=[]
    for j,(lg,nm,cmd) in enumerate(items):
        t0=1.3+j*.22; times.append(2.2+j*.9)
        rows+=f'<div class="mi" data-j="{j}" {A("fade",t0,.3)} style="height:96px;display:flex;align-items:center;gap:18px;padding:0 22px;border-radius:20px">{logo(lg,58)}<div><div style="font:800 28px Inter;color:#fff;white-space:nowrap">{nm}</div><div style="font:600 19px JBM;color:#8B93A1">{e(cmd)}</div></div><span style="margin-left:auto;font:700 18px JBM;color:#8B93A1;border:2px solid #333844;border-radius:10px;padding:4px 10px">↵</span></div>'
    body=f'<div style="padding:22px 28px;font:600 30px JBM;color:#E5E7EB"><span style="color:#A78BFA">&gt;</span> <span data-type="/|.5|4"></span><i id="cr" style="display:inline-block;width:14px;height:30px;background:#E5E7EB;vertical-align:-4px;margin-left:4px"></i></div><div {A("up",1.0,.4)} style="margin:0 22px;background:#1A1D24;border:2px solid #2A2E38;border-radius:24px;padding:10px">{rows}</div>'
    t=term(64,380,952,150+n*100+40,'claude',body)
    js=f'const NN={n};'+'FX.push(t=>{const k=t<2.2?-1:Math.min(NN-1,Math.floor((t-2.2)/.9));document.querySelectorAll(".mi").forEach(el=>{const on=+el.dataset.j===k;el.style.background=on?"linear-gradient(90deg,rgba(109,40,217,.55),rgba(192,38,211,.35),rgba(234,88,12,.25))":"transparent"});document.getElementById("cr").style.opacity=(Math.floor(t*2.4)%2)?0:1});'
    bh,bj=badge(1176,n,label,times)
    return page(b+t+bh+footer(1,N),js+bj)

# V4 SECRET SCANNER: a beam sweeps a code file, leaked keys flash red, get redacted, a shield says clean.
def hero_shield(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    code=[('import { db } from "./db"',0),('const STRIPE_KEY = "sk_live_51Hx…"',1),('export async function pay(user) {',0),('  const res = await fetch(url, {',0),('    headers: { auth: "ghp_9fA2c…" }',1),('  })',0),('  return res.json()',0),('}',0)]
    rows=''
    for k,(ln,bad) in enumerate(code):
        rows+=f'<div class="cl" data-bad="{bad}" data-y="{k}" style="display:flex;gap:22px;height:52px;align-items:center;padding:0 22px;border-radius:10px"><span style="width:28px;color:#4B5160">{k+1}</span><span class="tx" data-full="{e(ln)}" style="white-space:pre;color:#E5E7EB">{e(ln)}</span><span class="fl" style="margin-left:auto;opacity:0;font:800 18px Inter;background:#EF4444;color:#fff;border-radius:10px;padding:4px 10px">secret found</span></div>'
    body=f'<div style="position:relative;padding:18px 6px;font:600 23px JBM">{rows}<div id="sweep" style="position:absolute;left:0;right:0;height:56px;background:linear-gradient(180deg,transparent,rgba(192,38,211,.35),transparent)"></div></div>'
    t=term(64,380,952,510,'pay.ts',body)
    shield=f'<div class="abs" {A("pop",5.0,.55)} style="left:64px;top:920px;width:952px;height:120px;border-radius:30px;background:#F0FDF4;border:3px solid #22C55E;display:flex;align-items:center;gap:22px;padding:0 30px"><svg width="64" height="64" viewBox="0 0 24 24"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="#22C55E"/><path d="M8 12l3 3 5-6" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div style="font:900 40px Inter;letter-spacing:-1px">Keys caught before you push.</div></div>'
    row=''.join(f'<div {A("pop",1.0+j*.3,.4)} style="display:inline-flex;align-items:center;gap:10px;margin:0 10px 0 0;background:#fff;border:2px solid #ECECF2;border-radius:18px;padding:8px 14px 8px 8px;box-shadow:0 8px 18px rgba(20,20,40,.06)">{logo(lg,40,10)}<b style="font:800 21px Inter">{nm}</b></div>' for j,(lg,nm) in enumerate(items))
    times=[1.0+j*.3+.2 for j in range(n)]
    cw=f'<div class="abs" style="left:64px;top:1060px;width:1200px;transform:scale(.78);transform-origin:left top;white-space:nowrap">{row}</div>'
    js='FX.push(t=>{const y=Math.min(7.6,Math.max(0,(t-.8)*2));document.getElementById("sweep").style.top=(18+y*52-2)+"px";document.getElementById("sweep").style.opacity=t>4.8?0:1;document.querySelectorAll(".cl").forEach(el=>{const k=+el.dataset.y,bad=+el.dataset.bad;const hit=y>=k;const tx=el.querySelector(".tx"),fl=el.querySelector(".fl");if(bad&&hit){el.style.background="rgba(239,68,68,.18)";fl.style.opacity=1;const red=t>(.8+k/2)+1.4;tx.textContent=red?tx.dataset.full.replace(/"[^"]+"/,"\\"••••••••••\\""):tx.dataset.full;fl.textContent=red?"redacted":"secret found";fl.style.background=red?"#22C55E":"#EF4444"}})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+t+shield+cw+bh+footer(1,N),js+bj)

# V5 STEP SEQUENCER: tools are tracks; a playhead sweeps 16 steps and active pads glow.
def hero_beat(N,kick,h1,grad,items,label,pattern):
    n=len(items); b=top(n,N,kick,h1,grad)
    lanes=''; times=[]
    for j,(lg,nm) in enumerate(items):
        t0=.5+j*.3; times.append(t0+.2)
        pads=''.join(f'<i class="pd" data-s="{s}" data-on="{pattern[j%len(pattern)][s]}" style="width:36px;height:56px;border-radius:9px;background:{"#2C2F3A" if pattern[j%len(pattern)][s]=="0" else "#4C1D95"};display:block"></i>' for s in range(16))
        lanes+=f'<div {A("inL",t0,.45)} style="display:flex;align-items:center;gap:16px;height:76px"><div style="width:190px;display:flex;align-items:center;gap:10px">{logo(lg,46,12)}<span style="font:800 20px Inter;color:#fff;white-space:nowrap;overflow:hidden">{nm}</span></div><div style="display:flex;gap:6px">{pads}</div></div>'
    head=f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px"><span style="font:700 20px JBM;color:#8B93A1;letter-spacing:3px">AI MUSIC · 120 BPM</span><span style="display:flex;gap:10px"><i style="width:44px;height:44px;border-radius:50%;background:{GR};display:flex;align-items:center;justify-content:center"><svg width="20" height="20" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></i></span></div>'
    box=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;background:#0F1115;border-radius:32px;padding:26px 28px;box-shadow:0 30px 60px rgba(15,17,21,.3)">{head}<div style="position:relative">{lanes}<div id="ph" style="position:absolute;top:-4px;bottom:-4px;width:40px;border-radius:10px;border:3px solid #FBBF24;left:206px"></div></div></div>'
    note=f'<div class="abs" {A("up",.9,.6)} style="left:64px;top:{380+60+n*76+90}px;font:700 28px Inter;color:#55555E">Type a prompt. Get a track. Runs on your GPU.</div>'
    js='FX.push(t=>{const s=Math.floor(t*4)%16;document.getElementById("ph").style.left=(206+s*42)+"px";document.querySelectorAll(".pd").forEach(el=>{const on=el.dataset.on=="1";const hit=on&&+el.dataset.s===s&&t>.6;el.style.background=on?(hit?"linear-gradient(180deg,#F0ABFC,#C026D3)":"#6D28D9"):"#2C2F3A";el.style.transform=hit?"scale(1.12)":"none";el.style.boxShadow=hit?"0 0 18px rgba(240,171,252,.8)":"none"})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+box+note+bh+footer(1,N),js+bj)

# V6 TALKING FACE: an illustrated face (not a real person) gets a tracking mesh, blinks and lip-syncs to a waveform.
def hero_face(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    pts=[(170,170),(230,150),(290,170),(150,240),(310,240),(190,300),(270,300),(230,330),(230,250),(200,215),(260,215),(180,360),(280,360),(230,390)]
    mesh=''.join(f'<circle class="mp" data-k="{k}" cx="{x}" cy="{y}" r="6" fill="#F0ABFC"/>' for k,(x,y) in enumerate(pts))
    lines=''.join(f'<path d="M{pts[a][0]} {pts[a][1]} L{pts[c][0]} {pts[c][1]}" stroke="#F0ABFC" stroke-width="1.6" opacity=".6" data-draw="{1.0+k*.05},.4"/>' for k,(a,c) in enumerate([(0,1),(1,2),(0,3),(2,4),(3,5),(4,6),(5,7),(6,7),(9,8),(10,8),(8,7),(5,11),(6,12),(11,13),(12,13),(9,0),(10,2)]))
    face=f'<svg width="460" height="520" viewBox="0 0 460 520"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDE7D3"/><stop offset="1" stop-color="#F6CFAE"/></linearGradient></defs><rect width="460" height="520" rx="30" fill="#EDE9FE"/><path d="M90 520 C 110 420, 350 420, 370 520 Z" fill="#6D28D9"/><ellipse cx="230" cy="260" rx="135" ry="165" fill="url(#sk)"/><path d="M95 220 C 100 90, 360 90, 365 220 C 330 150, 140 150, 95 220 Z" fill="#1F1B2E"/><g id="eyes"><ellipse cx="185" cy="240" rx="16" ry="16" fill="#1F1B2E" id="e1"/><ellipse cx="275" cy="240" rx="16" ry="16" fill="#1F1B2E" id="e2"/></g><path d="M160 205 Q185 192 210 205 M250 205 Q275 192 300 205" stroke="#1F1B2E" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse id="mouth" cx="230" cy="340" rx="34" ry="8" fill="#9F1239"/><g id="mesh" opacity="0">{lines}{mesh}</g></svg>'
    card=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:460px;height:520px;border-radius:30px;overflow:hidden;box-shadow:0 30px 60px rgba(20,20,40,.18)">{face}</div>'
    bars=''.join(f'<i class="wv" data-i="{k}" style="width:8px;border-radius:4px;background:{GR};height:10px;display:block"></i>' for k,_ in enumerate(range(36)))
    audio=f'<div class="abs" {A("inR",.7,.5)} style="left:560px;top:380px;width:456px;height:150px;background:#0F1115;border-radius:26px;padding:20px 24px"><div style="font:700 18px JBM;color:#8B93A1;letter-spacing:3px">VOICE.WAV</div><div style="display:flex;align-items:center;justify-content:space-between;height:80px;margin-top:8px">{bars}</div></div>'
    rows=''; times=[]
    for j,(lg,nm,job) in enumerate(items):
        t0=1.2+j*.45; times.append(t0+.2)
        rows+=f'<div {A("inR",t0,.45)} style="height:76px;background:#fff;border:2.5px solid #ECECF2;border-radius:20px;display:flex;align-items:center;gap:14px;padding:0 16px;box-shadow:0 10px 24px rgba(20,20,40,.07)">{logo(lg,46,12)}<b style="font:800 23px Inter">{nm}</b><span style="margin-left:auto;font:700 18px JBM;color:#9A9AA4">{job}</span></div>'
    list_=f'<div class="abs" style="left:560px;top:556px;width:456px;display:flex;flex-direction:column;gap:12px">{rows}</div>'
    warn=f'<div class="abs" {A("up",2.2,.5)} style="left:64px;top:930px;width:952px;font:700 26px Inter;color:#55555E">Only animate photos you own, or with clear permission.</div>'
    js='FX.push(t=>{const bl=(t%3.2)>3.05;["e1","e2"].forEach(id=>document.getElementById(id).setAttribute("ry",bl?2:16));const talk=t>1.6;const a=talk?Math.abs(Math.sin(t*9))*Math.abs(Math.sin(t*2.3)):0;document.getElementById("mouth").setAttribute("ry",8+a*24);document.getElementById("mesh").setAttribute("opacity",C((t-.9)/.5)*.9);document.querySelectorAll(".wv").forEach(el=>{const i=+el.dataset.i;el.style.height=(8+(talk?62:6)*Math.abs(Math.sin(t*7+i*.6))*Math.abs(Math.sin(t*1.9+i*.2)))+"px"});document.querySelectorAll(".mp").forEach(el=>{const k=+el.dataset.k;el.setAttribute("r",5+Math.max(0,Math.sin(t*4+k))*2)})});'
    bh,bj=badge(1176,n,label,times)
    return page(b+card+audio+list_+warn+bh+footer(1,N),js+bj)

# V7 3D CUBE: a flat photo card on the left, an arrow, and a rotating 3D cube with the tools on its faces over a perspective grid.
def hero_cube(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    S=300; faces=[('rotateY(0deg)',0),('rotateY(90deg)',1),('rotateY(180deg)',2),('rotateY(-90deg)',3),('rotateX(90deg)',4),('rotateX(-90deg)',0)]
    fc=''.join(f'<div style="position:absolute;width:{S}px;height:{S}px;transform:{tr} translateZ({S//2}px);background:#fff;border:3px solid #0B0B0F;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;backface-visibility:hidden">{logo(items[k%n][0],110,26)}<b style="font:800 26px Inter">{items[k%n][1]}</b></div>' for tr,k in faces)
    cube=f'<div class="abs" {A("zoom",.6,.8)} style="left:640px;top:520px;width:{S}px;height:{S}px;perspective:1400px;z-index:3"><div id="cb" style="position:relative;width:{S}px;height:{S}px;transform-style:preserve-3d">{fc}</div></div>'
    grid='<div class="abs" style="left:440px;top:860px;width:640px;height:260px;perspective:600px;overflow:hidden"><div id="fl" style="position:absolute;left:-200px;right:-200px;top:0;height:900px;transform:rotateX(70deg);transform-origin:top;background-image:linear-gradient(#E4DDF7 2px,transparent 2px),linear-gradient(90deg,#E4DDF7 2px,transparent 2px);background-size:60px 60px"></div></div>'
    photo=f'<div class="abs" {A("drop",.3,.6)} style="left:64px;top:500px;z-index:3"><div style="transform:rotate(-5deg);width:300px;background:#fff;padding:14px 14px 20px;border-radius:10px;box-shadow:0 22px 44px rgba(20,20,40,.18)"><div style="height:250px;border-radius:6px;background:linear-gradient(135deg,#FDE68A,#FBCFE8 60%,#C4B5FD);display:flex;align-items:center;justify-content:center"><svg width="150" height="150" viewBox="0 0 100 100"><ellipse cx="50" cy="82" rx="30" ry="6" fill="rgba(0,0,0,.12)"/><path d="M28 70 Q30 40 50 30 Q70 40 72 70 Z" fill="#7C3AED"/><circle cx="50" cy="28" r="12" fill="#EA580C"/></svg></div><div style="font:800 24px Inter;text-align:center;margin-top:12px">one photo</div></div></div>'
    arrow=f'<div class="abs" {A("pop",1.0,.4)} style="left:460px;top:620px;width:110px;height:70px;z-index:3"><svg width="110" height="70" viewBox="0 0 110 70"><path d="M6 35 H90" stroke="#0B0B0F" stroke-width="7" stroke-linecap="round" data-draw="1.0,.5"/><path d="M74 16 L96 35 L74 54" stroke="#0B0B0F" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" data-draw="1.3,.3"/></svg></div>'
    lab=f'<div class="abs" {A("up",1.6,.5)} style="left:640px;top:372px;width:300px;text-align:center;font:800 22px JBM;letter-spacing:3px;color:#9A9AA4">3D MODEL</div>'
    times=[1.4+j*.6 for j in range(n)]
    js='FX.push(t=>{document.getElementById("cb").style.transform=`rotateX(${-18+Math.sin(t*.7)*8}deg) rotateY(${t*52}deg)`;document.getElementById("fl").style.backgroundPosition=`0 ${t*40}px`});'
    bh,bj=badge(1176,n,label,times)
    return page(b+grid+photo+arrow+lab+cube+bh+footer(1,N),js+bj)

# V8 ROAD MAP: a winding road draws itself, flags with each repo pop along it, a walker dot travels the route.
def hero_road(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    d='M120 1100 C 120 990, 900 1020, 900 920 S 160 860, 160 760 S 920 700, 920 600 S 420 520, 300 520'
    svg=f'<svg class="abs" style="left:0;top:0;z-index:1" width="1080" height="1350"><path d="{d}" stroke="#ECECF2" stroke-width="54" fill="none" stroke-linecap="round"/><path id="rd" d="{d}" stroke="url(#rg)" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="2 26" data-draw=".3,5"/><defs><linearGradient id="rg" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><circle id="wk" r="20" fill="#0B0B0F" stroke="#fff" stroke-width="6"/></svg>'
    flags=''; times=[]
    for j,(lg,nm) in enumerate(items):
        u=(j+.5)/n; t0=.3+5*u; times.append(t0)
        flags+=f'<div class="abs fg" data-u="{u:.3f}" {A("pop",t0,.45)} style="left:0;top:0;z-index:4"><div style="transform:translate(-50%,-115%)"><div style="display:flex;align-items:center;gap:10px;background:#fff;border:2.5px solid #ECECF2;border-radius:20px;padding:8px 14px 8px 8px;box-shadow:0 12px 26px rgba(20,20,40,.12);white-space:nowrap">{logo(lg,48,12)}<b style="font:800 22px Inter">{nm}</b></div></div></div>'
    start=f'<div class="abs" {A("fade",.3,.4)} style="left:70px;top:1100px;font:800 22px JBM;color:#9A9AA4;letter-spacing:3px">START</div>'
    js='FX.push(t=>{const p=document.getElementById("rd");const L=p.getTotalLength();document.querySelectorAll(".fg").forEach(el=>{if(!el.dataset.x){const q=p.getPointAtLength(L*(+el.dataset.u));el.dataset.x=q.x;el.dataset.y=q.y}el.style.left=el.dataset.x+"px";el.style.top=el.dataset.y+"px"});const k=eo(C((t-.3)/5));const q=p.getPointAtLength(L*k);const w=document.getElementById("wk");w.setAttribute("cx",q.x);w.setAttribute("cy",q.y)});'
    bh,bj=badge(1176,n,label,times)
    # road is drawn from the start (bottom) to the top, so draw the path reversed
    return page(b+svg+start+flags+bh+footer(1,N),js+bj)

# V9 TEST RUNNER: prompt v1 runs and fails, prompt v2 runs and passes; tools appear as the test suite.
def hero_tests(N,kick,h1,grad,items,label):
    n=len(items); b=top(n,N,kick,h1,grad)
    cases=['answers in under 100 words','cites a source','no made-up prices','stays polite','follows the format']
    def col(x,title,res,t0):
        r=''.join(f'<div class="abs" {A("inL",t0+k*.35,.3)} style="left:{x}px;top:{470+k*70}px;width:448px;height:58px;display:flex;align-items:center;gap:14px;font:600 22px Inter;color:#E5E7EB"><span style="width:38px;height:38px;border-radius:10px;background:{"#22C55E" if ok else "#EF4444"};display:flex;align-items:center;justify-content:center;font:900 22px Inter;color:#fff">{"✓" if ok else "✕"}</span>{c}</div>' for k,(c,ok) in enumerate(zip(cases,res)))
        return f'<div class="abs" {A("fade",t0-.3,.3)} style="left:{x}px;top:410px;font:800 24px JBM;color:#8B93A1;letter-spacing:2px">{title}</div>'+r
    panel=f'<div class="abs" {A("zoom",.2,.8)} style="left:64px;top:380px;width:952px;height:500px;background:#0F1115;border-radius:32px;box-shadow:0 30px 60px rgba(15,17,21,.3)"></div>'
    c1=col(100,'PROMPT V1',[1,0,0,1,0],.8)
    c2=col(560,'PROMPT V2',[1,1,1,1,1],3.0)
    bar=f'<div class="abs" {A("up",4.9,.5)} style="left:100px;top:822px;width:880px;display:flex;align-items:center;gap:16px;font:800 24px Inter;color:#4ADE80"><span id="sp" style="width:30px;height:30px;border-radius:50%;border:4px solid #4ADE80;border-top-color:transparent"></span>v2 ships. v1 never would have.</div>'
    row=''.join(f'<div {A("pop",1.2+j*.35,.4)} style="display:inline-block;margin:0 12px 14px 0">{chip(lg,nm,46)}</div>' for j,(lg,nm) in enumerate(items))
    times=[1.2+j*.35+.2 for j in range(n)]
    cw=f'<div class="abs" style="left:64px;top:915px;width:1160px;transform:scale(.86);transform-origin:left top">{row}</div>'
    js='FX.push(t=>{document.getElementById("sp").style.transform=`rotate(${t*360}deg)`});'
    bh,bj=badge(1176,n,label,times)
    return page(b+panel+c1+c2+bar+cw+bh+footer(1,N),js+bj)
