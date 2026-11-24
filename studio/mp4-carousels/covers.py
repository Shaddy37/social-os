# ---- extra cover motions + row variants ----
def emit(name,P):
    os.makedirs(name,exist_ok=True); J=[]
    for i,h in enumerate(P):
        f=f'/home/user/work/shs/{name}/s{i+1:02d}'; open(f+'.html','w').write(h); J.append(dict(html=f+'.html',frames=f+'_f',still=f+'.png',dur=8,fps=30))
    json.dump(J,open(f'/tmp/{name}.json','w')); return J
def cnt_line(top,total,label,times):
    return (f'<div class="abs" style="left:0;right:0;top:{top}px;text-align:center;font:600 38px Inter;color:#55555E"><b id="cnt" style="font:900 56px Inter;color:#0B0B0F">0</b> / {total} {label}</div>',
            f'const TT={json.dumps(times)};FX.push(t=>{{document.getElementById("cnt").textContent=TT.filter(x=>t>=x).length}});')
def cover_stack(N,kick,h1,grad,items,label):
    # logo blocks drop and stack into a 3-wide tower, bottom row first
    b=kicker(kick)+counter(1,N)+headline(h1,112,92,.1,grad,False,92)
    W=300; H=150; cols=3; base=1150; times=[]
    for j,(lg,nm) in enumerate(items):
        r=j//cols; c=j%cols; n_in=min(cols,len(items)-r*cols); x=540-(n_in*W+(n_in-1)*16)//2+c*(W+16); y=base-(r+1)*(H+16); t=.7+j*.55; times.append(t+.5)
        b+=f'<div class="abs" {A("drop",t,.7)} style="left:{x}px;top:{y}px;width:{W}px;height:{H}px;border:2.5px solid #E8E8EE;border-radius:24px;background:#fff;display:flex;align-items:center;gap:18px;padding:0 20px;box-shadow:0 10px 26px rgba(0,0,0,.08)">{logo(lg,70)}<span style="font:800 27px Inter;letter-spacing:-.8px;white-space:nowrap">{nm}</span></div>'
    c1,c2=cnt_line(1176,len(items),label,times)
    return page(b+c1+footer(1,N),c2)
def cover_pipe(N,kick,h1,grad,stages,label):
    # 4 stage columns; a glowing packet travels left to right, each stage's logos light as it passes
    b=kicker(kick)+counter(1,N)+headline(h1,112,92,.1,grad,False,92)
    xs=[64+i*248 for i in range(4)]; times=[]
    b+='<svg class="abs" style="left:0;top:0" width="1080" height="1350"><line x1="150" y1="455" x2="930" y2="455" stroke="#ECECF2" stroke-width="10" stroke-linecap="round"/><line id="pl" x1="150" y1="455" x2="930" y2="455" stroke="url(#gp)" stroke-width="10" stroke-linecap="round"/><defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs></svg>'
    for i,(st,items) in enumerate(stages):
        x=xs[i]; ts=.8+i*1.5
        b+=f'<div class="abs" {A("pop",ts,.45)} style="left:{x+46}px;top:420px;width:136px;height:70px;border-radius:35px;background:#0B0B0F;color:#fff;display:flex;align-items:center;justify-content:center;font:800 22px Inter;letter-spacing:1px">{st}</div>'
        for k,(lg,nm) in enumerate(items):
            tt=ts+.35+k*.3; times.append(tt)
            b+=f'<div class="abs" {A("lit",tt,.45)} style="left:{x}px;top:{540+k*150}px;width:228px;height:128px;border:2.5px solid #E8E8EE;border-radius:22px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;filter:grayscale(1) opacity(.35)">{logo(lg,62)}<span style="font:800 22px Inter;white-space:nowrap">{nm}</span></div>'
    c1,c2=cnt_line(1176,len(times),label,times)
    js=c2+'FX.push(t=>{const l=document.getElementById("pl");const q=Math.min(1,Math.max(0,(t-.8)/4.6));l.style.strokeDasharray=780;l.style.strokeDashoffset=780*(1-q)});'
    return page(b+c1+footer(1,N),js)
def cover_swap(N,kick,h1,grad,pairs,label):
    # paid app names get struck through, the open-source logo slides in on top
    b=kicker(kick)+counter(1,N)+headline(h1,112,92,.1,grad,False,92); times=[]
    for j,(paid,lg,nm) in enumerate(pairs):
        r=j//2; c=j%2; x=64+c*486; y=380+r*150; t=.7+j*.5; times.append(t+.7)
        b+=f'''<div class="abs" style="left:{x}px;top:{y}px;width:466px;height:128px;border-radius:24px;border:2.5px dashed #E1E1E7;display:flex;align-items:center;padding:0 26px"><span style="font:800 32px Inter;color:#B4B4BE;position:relative">{paid}<i data-w="{len(paid)*19},{t},.4" style="position:absolute;left:0;top:52%;height:4px;width:0;background:#EF4444;border-radius:2px"></i></span></div>
<div class="abs" {A("inR",t+.45,.5)} style="left:{x+150}px;top:{y+10}px;width:306px;height:108px;border:2.5px solid #E8E8EE;border-radius:22px;background:#fff;display:flex;align-items:center;gap:16px;padding:0 18px;box-shadow:0 12px 28px rgba(0,0,0,.10)">{logo(lg,62)}<div><div style="font:800 25px Inter;letter-spacing:-.6px;white-space:nowrap">{nm}</div><div style="font:800 15px Inter;letter-spacing:2px;color:#16A34A;margin-top:4px">$0 · OPEN SOURCE</div></div></div>'''
    c1,c2=cnt_line(1176,len(pairs),label,times)
    return page(b+c1+footer(1,N),c2)
def cover_bars(N,kick,h1,grad,items,label):
    b=kicker(kick)+counter(1,N)+headline(h1,112,92,.1,grad,False,92); mx=max(s for *_,s in items)
    for j,(lg,nm,st) in enumerate(items):
        y=370+j*78; t=.6+j*.18; w=int(560*st/mx)
        b+=f'<div class="abs" {A("fade",t,.3)} style="left:64px;top:{y}px;width:952px;height:64px;display:flex;align-items:center;gap:16px"><span style="font:800 24px JBM;color:#9A9AA4;width:40px">{j+1:02d}</span>{logo(lg,52,12)}<span style="font:800 24px Inter;width:190px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{nm}</span><div style="height:40px;border-radius:12px;background:{GR};width:0" data-w="{w},{t+.2},2.2"></div><span data-n="0|{st/1000:.0f}|{t+.2}|2.2|k|0" style="font:900 26px Inter;margin-left:4px">0k</span></div>'
    b+=f'<div class="abs" {A("up",3.2,.6)} style="left:0;right:0;top:1176px;text-align:center;font:600 34px Inter;color:#55555E">{label}</div>'
    return page(b+footer(1,N))
def cover_scan(N,kick,h1,grad,label):
    b=kicker(kick)+counter(1,N)+headline(h1,112,92,.1,grad,False,92)
    web='<div style="height:46px;background:#F1F1F4;display:flex;align-items:center;gap:8px;padding:0 18px;border-radius:22px 22px 0 0"><i style="width:12px;height:12px;border-radius:50%;background:#FF5F57"></i><i style="width:12px;height:12px;border-radius:50%;background:#FEBC2E"></i><i style="width:12px;height:12px;border-radius:50%;background:#28C840"></i><span style="margin-left:12px;font:500 17px JBM;color:#8A8A94">any-website.com/pricing</span></div><div style="padding:24px"><div style="height:120px;border-radius:14px;background:linear-gradient(135deg,#EDE9FE,#FCE7F3)"></div><div style="display:flex;gap:12px;margin-top:18px">'+''.join('<div style="flex:1;height:110px;border-radius:12px;background:#F4F4F7"></div>' for _ in range(3))+'</div><div style="height:16px;width:80%;background:#EEE;border-radius:8px;margin-top:20px"></div><div style="height:16px;width:60%;background:#EEE;border-radius:8px;margin-top:12px"></div><div style="height:16px;width:70%;background:#EEE;border-radius:8px;margin-top:12px"></div></div>'
    b+=f'<div class="abs" {A("inL",.5,.6)} style="left:64px;top:380px;width:460px;height:560px;border:2.5px solid #E8E8EE;border-radius:24px;background:#fff;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.08)">{web}<div id="laser" style="position:absolute;left:0;right:0;height:6px;background:{GR};box-shadow:0 0 24px #C026D3;top:46px"></div></div>'
    md=['# Pricing','','## Starter','- $0 / month','- 3 projects','','## Pro','- 1 seat, all features','- priority support']
    lines=''.join(f'<div {A("inR",1.4+k*.42,.35)} style="font:600 25px/1.55 JBM;color:{"#C084FC" if l.startswith("#") else "#E5E7EB"};height:40px;white-space:pre">{l}</div>' for k,l in enumerate(md))
    b+=f'<div class="abs" {A("inR",.9,.6)} style="left:556px;top:380px;width:460px;height:560px;background:#0F1115;border-radius:24px;padding:28px 30px;box-shadow:0 14px 34px rgba(15,17,21,.25)"><div style="font:700 18px JBM;letter-spacing:3px;color:#8B93A1;margin-bottom:14px">PAGE.MD</div>{lines}</div>'
    b+=f'<div class="abs" {A("pop",1.1,.4)} style="left:500px;top:620px;width:80px;height:80px;border-radius:50%;background:#0B0B0F;display:flex;align-items:center;justify-content:center;z-index:5"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'
    b+=f'<div class="abs" {A("up",5.4,.6)} style="left:0;right:0;top:1010px;text-align:center;font:700 40px Inter;letter-spacing:-1px;color:#0B0B0F">{label}</div>'
    js='FX.push(t=>{const l=document.getElementById("laser");const q=((Math.max(0,t-1.2))%3.2)/3.2;l.style.top=(46+q*500)+"px"});'
    return page(b+footer(1,N),js)
def toggle_slide(i,n,kick,acc,title,subt,items,colL='TOOL AND WHAT IT DOES'):
    # his MCP style: rows appear dim, then each toggle switches on in turn
    c,pill,bg=ACC[acc]; k=len(items); h={3:150,4:140}.get(k,120); gap=22
    b=kicker(kick,c)+counter(i,n)+headline(title,110,100)+sub(subt,222)+colhead(colL,'ON',312)
    for j,(lg,nm,tg,ds,st) in enumerate(items):
        y=352+j*(h+gap); t=1.0+j*1.0
        b+=f'''<div class="abs" {A("up",.45+j*.15,.5)} style="left:64px;right:64px;top:{y}px;height:{h}px"><div data-hl="{t}|0|{c}|{bg}" style="height:100%;border:2.5px solid #E8E8EE;border-radius:26px;background:#fff;display:flex;align-items:center;padding:0 30px;gap:24px"><div {A("lit",t,.4)} style="filter:grayscale(1) opacity(.35)">{logo(lg,72)}</div><div style="flex:1;min-width:0"><div style="display:flex;align-items:center;gap:12px"><span style="font:800 32px Inter;letter-spacing:-1px">{nm}</span><span style="font:800 14px Inter;letter-spacing:2px;color:{c};background:{pill};padding:6px 10px;border-radius:8px;white-space:nowrap">{tg}</span></div><div style="font:500 23px Inter;color:#55555E;margin-top:6px">{ds}</div></div>
<div style="text-align:right;margin-right:10px"><div class="st" style="font:900 30px Inter">{st}</div><div style="font:500 15px Inter;color:#8A8A94">GitHub stars</div></div>
<div style="width:84px;height:48px;border-radius:24px;background:#E4E4EA;position:relative"><div data-w="84,{t},.3" style="position:absolute;left:0;top:0;height:48px;border-radius:24px;background:{c};width:0"></div><div class="knob" data-t="{t}" style="position:absolute;top:4px;left:4px;width:40px;height:40px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.2)"></div></div></div></div>'''
    js=HLJS+'FX.push(t=>{document.querySelectorAll(".knob").forEach(k=>{const s=+k.dataset.t;const q=Math.min(1,Math.max(0,(t-s)/.3));k.style.left=(4+36*q)+"px"})});'
    return page(b+footer(i,n),js)
def rank_slide(i,n,kick,acc,title,subt,items,start=1):
    c,pill,bg=ACC[acc]; h=150; gap=18
    b=kicker(kick,c)+counter(i,n)+headline(title,110,96)+sub(subt,216)+colhead('RANK AND WHAT IT DOES','STARS',312)
    for j,(lg,nm,tg,ds,st) in enumerate(items):
        y=352+j*(h+gap); d=.5+j*.35; s=1.6+j*.9; e_=0 if j==len(items)-1 else s+.9
        b+=f'''<div class="abs" {A("up",d,.5)} style="left:64px;right:64px;top:{y}px;height:{h}px"><div data-hl="{s}|{e_}|{c}|{bg}" style="height:100%;border:2.5px solid #E8E8EE;border-radius:26px;background:#fff;display:flex;align-items:center;padding:0 32px 0 24px;gap:22px"><div style="font:900 44px Inter;letter-spacing:-2px;color:{c};width:62px;text-align:center">{start+j}</div>{logo(lg,72)}<div style="flex:1;min-width:0"><div style="display:flex;align-items:center;gap:12px"><span style="font:800 31px Inter;letter-spacing:-1px;white-space:nowrap">{nm}</span><span style="font:800 14px Inter;letter-spacing:2px;color:{c};background:{pill};padding:6px 10px;border-radius:8px;white-space:nowrap">{tg}</span></div><div style="font:500 22px/1.3 Inter;color:#55555E;margin-top:6px">{ds}</div></div><div style="text-align:right"><div class="st" data-n="0|{st/1000:.0f}|{d+.2}|1.2|k|0" style="font:900 34px Inter;letter-spacing:-1.4px">0k</div><div style="font:500 16px Inter;color:#8A8A94">GitHub stars</div></div></div></div>'''
    return page(b+footer(i,n),HLJS)
