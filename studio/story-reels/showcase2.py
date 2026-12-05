# Showcase world, second cut (story reel): "7 free repos that give Claude Code the powers it's missing" (keyword UPGRADE).
# Same look as showcase.py (reel 172): dreamy photo backdrop, glass cards, big gradient keywords with selection handles, one mini demo per tool.
# New backdrop (lake at dusk) and seven new demos. Needs WORK/<name>_segs.json (14 beats: {t0,t1,text}), WORK/<name>_vo.wav, ASSETS (bg_src.png, gh/<owner>.png, logo/*.svg, logo/claude.png).
import os, sys, json, math, random, io
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, ctakw
_S=common._S
NAME=os.environ.get('REEL','upgrade'); WORK=os.environ.get('REEL_WORK','/home/user/sh5/work'); AS=os.environ.get('ASSETS','/home/user/sh5/assets'); KW=os.environ.get('KW','UPGRADE')
SG=json.load(open(f'{WORK}/{NAME}_segs.json')); NC=len(SG)-1; assert NC==13,NC
S=[(g['t0'],g['t1']) for g in SG]
WT=[]
for si,g in enumerate(SG): WT+=[(a,b,w,si) for a,b,w,_ in word_times([(g['t0'],g['t1'],g['text'])])]
def wt(si,sub,k=0,end=False):
    c=0
    for a,b,w,s in WT:
        if s==si and sub.lower() in w.lower():
            if c==k: return b if end else a
            c+=1
    return S[si][1] if end else S[si][0]
def st(i): return S[i][0]-0.12
T_CTA=S[NC][0]-0.15
DUR=round(max(S[NC][1]+2.2,T_CTA+4.6),2)
def appear(t,t0,d=0.35): return spring(clamp((t-t0)/d))
def fade(t,t0,d=0.25): return clamp((t-t0)/d)
# ---------- images ----------
def _pil(path): return Image.open(path).convert('RGBA')
def cover(im,w,h):
    r=max(w/im.width,h/im.height); im=im.resize((int(im.width*r+1),int(im.height*r+1)),Image.LANCZOS)
    x0=(im.width-w)//2; y0=(im.height-h)//2; return im.crop((x0,y0,x0+w,y0+h))
def bgs():
    if 'sh_day' in _S: return
    src=cover(_pil(f'{AS}/bg_src.png'),W,H).convert('RGB')
    day=src.filter(ImageFilter.GaussianBlur(5))
    a=np.asarray(day).astype(np.float32); yy0=np.linspace(0,1,H)[:,None,None]; a=a*(0.80-0.10*yy0)+255*(0.20+0.10*yy0)                      # soft haze
    _S['sh_day']=surf_from_pil(Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'))
    bl=np.asarray(src.filter(ImageFilter.GaussianBlur(46))).astype(np.float32)
    _S['sh_dayb']=surf_from_pil(Image.fromarray((bl*0.9+255*0.1).clip(0,255).astype(np.uint8)).convert('RGBA'))
    n=np.asarray(src.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)
    lum=n.mean(2,keepdims=True)
    night=(lum*0.55+n*0.45)*np.array([0.20,0.20,0.42])+np.array([10,8,26])
    yy=np.linspace(0,1,H)[:,None,None]; night=night*(0.75+0.35*yy)                  # darker sky
    im=Image.fromarray(night.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im); rnd=random.Random(5)
    for _ in range(150):
        x=rnd.randint(0,W); y=rnd.randint(0,int(H*0.55)); r=rnd.choice([1,1,1,2,2,3]); b=rnd.randint(150,255)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(b,b,min(255,b+20)))
    _S['sh_night']=surf_from_pil(im.convert('RGBA'))
    _S['sh_nightb']=surf_from_pil(im.filter(ImageFilter.GaussianBlur(40)).convert('RGBA'))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); c.paint()
    for y in range(18,H,40):
        for x in range(18,W,40): c.arc(x,y,1.7,0,2*math.pi); c.set_source_rgba(*hexc('#E6DEF0')); c.fill()
    c.set_source_rgba(*hexc('#EDE6F6')); c.set_line_width(1.5)
    for x in (90,990): c.move_to(x,0); c.line_to(x,H)
    for y in (300,1400): c.move_to(0,y); c.line_to(W,y)
    c.stroke(); _S['sh_grid']=s
def paint(ctx,key,a=1.0):
    if a<=0.003: return
    ctx.set_source_surface(_S[key],0,0); ctx.paint_with_alpha(min(1,a))
def bokeh(ctx,t,a=1.0,night=False):
    rnd=random.Random(11)
    for i in range(16):
        x=rnd.uniform(0,W); y0=rnd.uniform(H*0.45,H); sp=rnd.uniform(14,34); r=rnd.uniform(5,16); ph=rnd.uniform(0,6)
        y=y0-((t*sp)%(H*0.5)); x+=18*math.sin(t*0.6+ph); al=(0.10+0.10*math.sin(t*1.3+ph))*a
        ctx.set_source(rad(x,y,0,r,[(0,'#FFFFFF',al*2.2),(1,'#FFFFFF',0)])); circle(ctx,x,y,r); ctx.fill()
_L={}
def lg(key,size):
    k=(key,size)
    if k in _L: return _L[k]
    p='logo/claude.png' if key=='claude' else f'gh/{key}.png'
    path=f'{AS}/{p}'; S4=size*4
    im=Image.new('RGBA',(S4,S4),(255,255,255,255))
    if os.path.exists(path):
        src=_pil(path)
        if key=='claude':
            pad=0.20 if key=='claude' else 0.10; inner=int(S4*(1-2*pad)); r=min(inner/src.width,inner/src.height)
            src=src.resize((max(1,int(src.width*r)),max(1,int(src.height*r))),Image.LANCZOS); im.alpha_composite(src,((S4-src.width)//2,(S4-src.height)//2))
        else: im=Image.alpha_composite(im,cover(src,S4,S4))
    else:
        d=ImageDraw.Draw(im)
        for q in range(12):
            an=q*math.pi/6; l=S4*(0.32 if q%2==0 else 0.25)
            d.line([S4/2+math.cos(an)*S4*0.06,S4/2+math.sin(an)*S4*0.06,S4/2+math.cos(an)*l,S4/2+math.sin(an)*l],fill=(217,119,87,255),width=int(S4*0.07))
    m=Image.new('L',(S4,S4),0); ImageDraw.Draw(m).ellipse([0,0,S4-1,S4-1],fill=255); im.putalpha(m)
    _L[k]=surf_from_pil(im.resize((size,size),Image.LANCZOS)); return _L[k]
def logo_at(ctx,key,cx,cy,size,a=1.0,sc=1.0,ring=True):
    if a<=0.01 or sc<=0.01: return
    ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc)
    if ring: draw_shadow(ctx,-size/2,-size/2,size,size,size/2,14,0.16,a)
    blit(ctx,lg(key,int(size)),-size/2,-size/2,a)
    if ring: circle(ctx,0,0,size/2); stroke(ctx,'#FFFFFF',3,a*0.9)
    ctx.restore()
# ---------- pieces ----------
def glass(ctx,x,y,w,h,r=40,a=1.0,night=False,tint=0.58):
    if a<=0.01: return
    m=ctx.get_matrix(); ox,oy=m.x0,m.y0
    draw_shadow(ctx,x,y,w,h,r,40,0.16 if not night else 0.30,a)
    ctx.save(); rr(ctx,x,y,w,h,r); ctx.clip()
    ctx.set_source_surface(_S['sh_nightb' if night else 'sh_dayb'],-ox,-oy); ctx.paint_with_alpha(a)
    if night: ctx.set_source_rgba(0.09,0.07,0.20,0.55*a)
    else: ctx.set_source_rgba(1,1,1,tint*a)
    ctx.paint(); ctx.restore()
    rr(ctx,x,y,w,h,r); stroke(ctx,'#FFFFFF',2.5,(0.85 if not night else 0.22)*a)
def gtext(ctx,s,f,x,y,a=1.0,anchor='lt',sc=1.0):
    sf=txt(s,f,'#FFFFFF'); w,h=sf.get_width()*sc,sf.get_height()*sc
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc)
    ctx.set_source(G(0,0,sf.get_width(),sf.get_height()*0.7,a)); ctx.mask_surface(sf,0,0); ctx.restore(); return w
def handles(ctx,bx,by,bw,bh,a=1.0,col=V):
    ctx.rectangle(bx,by,bw,bh); stroke(ctx,col,3,a*0.85)
    for (hx,hy) in [(bx,by),(bx+bw,by),(bx,by+bh),(bx+bw,by+bh)]:
        ctx.rectangle(hx-8,hy-8,16,16); fill(ctx,'#FFFFFF',a); ctx.rectangle(hx-8,hy-8,16,16); stroke(ctx,col,3,a)
def kword(ctx,s,cx,cy,size,p,a=1.0,box=True):
    if p<=0 or a<=0.01: return
    f=('Black',size); w=tw(s,f); h=size*1.08; sc=0.72+0.28*spring(p); a=a*min(1,p*3)
    ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc)
    text(ctx,s,f,0,7,'#3B1D6E',a*0.16,'cm'); gtext(ctx,s,f,0,0,a,'cm')
    if box: handles(ctx,-w/2-26,-h/2-2,w+52,h+10,a*clamp(p*2-0.3))
    ctx.restore()
def badge(ctx,key,name,sub,cy,a=1.0,night=False,dy=0):
    if a<=0.01: return
    f1=('ExtraBold',40); f2=('Medium',28); w1=tw(name,f1); w2=tw(sub,f2) if sub else 0
    w=18+60+18+w1+(18+w2 if sub else 0)+34; h=84; x=W/2-w/2; y=cy-h/2+dy
    draw_shadow(ctx,x,y,w,h,h/2,22,0.14,a); rr(ctx,x,y,w,h,h/2)
    if night: fill(ctx,'#1B1533',0.78*a); rr(ctx,x,y,w,h,h/2); stroke(ctx,'#FFFFFF',2,0.18*a)
    else: fill(ctx,'#FFFFFF',0.96*a)
    logo_at(ctx,key,x+12+30,y+h/2,60,a,1.0,ring=False)
    text(ctx,name,f1,x+96,y+h/2,'#FFFFFF' if night else INK,a,'lm')
    if sub: text(ctx,sub,f2,x+96+w1+18,y+h/2+2,'#C9BFE6' if night else MUTED,a,'lm')
def tick(ctx,cx,cy,s,col,w,p=1.0,a=1.0):
    pts=[(cx-s*0.5,cy+s*0.02),(cx-s*0.12,cy+s*0.38),(cx+s*0.52,cy-s*0.36)]
    L1=math.dist(pts[0],pts[1]); L2=math.dist(pts[1],pts[2]); L=(L1+L2)*clamp(p)
    if L<=0.5: return
    ctx.new_path(); ctx.move_to(*pts[0])
    if L<=L1: q=L/L1; ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*q,pts[0][1]+(pts[1][1]-pts[0][1])*q)
    else:
        ctx.line_to(*pts[1]); q=(L-L1)/L2; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q,pts[1][1]+(pts[2][1]-pts[1][1])*q)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke(ctx,col,w,a)
def cross(ctx,cx,cy,s,col,w,a=1.0):
    ctx.new_path(); ctx.move_to(cx-s*0.4,cy-s*0.4); ctx.line_to(cx+s*0.4,cy+s*0.4); ctx.move_to(cx+s*0.4,cy-s*0.4); ctx.line_to(cx-s*0.4,cy+s*0.4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,col,w,a)
def cbox(ctx,x,y,s,state,p=1.0,a=1.0):
    # state: 'empty' | 'ok' | 'bad'
    col={'empty':'#FFFFFF','ok':V,'bad':RED}[state]
    rr(ctx,x,y,s,s,s*0.28); fill(ctx,col,a)
    if state=='empty': rr(ctx,x,y,s,s,s*0.28); stroke(ctx,'#CFC4E4',3,a)
    elif state=='ok': tick(ctx,x+s/2,y+s/2,s*0.62,'#FFFFFF',5,p,a)
    else: cross(ctx,x+s/2,y+s/2,s*0.62,'#FFFFFF',5,a)
def chip(ctx,s,x,y,a=1.0,f=('SemiBold',28),bg='#F1EAFE',fg=V,sc=1.0,h=None):
    if a<=0.01: return 0
    w=tw(s,f)+40; h=h or f[1]+28
    ctx.save(); ctx.translate(x+w/2,y+h/2); ctx.scale(sc,sc); rr(ctx,-w/2,-h/2,w,h,h/2); fill(ctx,bg,a); text(ctx,s,f,0,0,fg,a,'cm'); ctx.restore(); return w

def glyph(name):
    k=('gl',name)
    if k not in _S:
        p=f'{AS}/logo/{name}.svg'
        if os.path.exists(p):
            import cairosvg
            svg=open(p).read().replace('<path ','<path fill="#FFFFFF" ')
            _S[k]=surf_from_pil(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=256,output_height=256))).convert('RGBA'))
        else: _S[k]=None
    return _S[k]
def mlogo(ctx,name,label,col,cx,cy,d,a=1.0):
    circle(ctx,cx,cy,d/2); fill(ctx,col,a); g=glyph(name)
    if g is not None: k=d*0.56/256; ctx.save(); ctx.translate(cx,cy); ctx.scale(k,k); ctx.set_source_surface(g,-128,-128); ctx.paint_with_alpha(clamp(a)); ctx.restore()
    else: text(ctx,label[0],('Black',int(d*0.5)),cx,cy,'#FFFFFF',a,'cm')
def win(ctx,x,y,w,h,a=1.0,r=30,bar=64,title=None,dark=False):
    draw_shadow(ctx,x,y,w,h,r,34,0.18,a); rr(ctx,x,y,w,h,r); fill(ctx,'#1A1524' if dark else '#FFFFFF',a)
    ctx.save(); rr(ctx,x,y,w,h,r); ctx.clip(); ctx.rectangle(x,y,w,bar); fill(ctx,'#241D33' if dark else '#F3EEF9',a); ctx.restore()
    for i,c in enumerate(['#F87171','#FBBF24','#34D399']): circle(ctx,x+36+i*30,y+bar/2,9); fill(ctx,c,a)
    if title: text(ctx,title,('Mono',24),x+w/2,y+bar/2,'#B9B0CC' if dark else MUTED,a,'cm')
def cmdbar(ctx,x,y,w,h,s,n,a,f=('MonoB',38),hi=0):
    draw_shadow(ctx,x,y,w,h,28,26,0.2,a); rr(ctx,x,y,w,h,28); fill(ctx,INK,a)
    text(ctx,'>',f,x+34,y+h/2,'#8B7FA8',a,'lm'); n=int(n); k=len(s)-hi
    text(ctx,s[:min(n,k)],f,x+80,y+h/2,'#FFFFFF',a,'lm')
    if n>k: text(ctx,s[k:n],f,x+80+tw(s[:k],f),y+h/2,'#FDBA74',a,'lm')
    if n<len(s) or int(n*0+1): pass
def autok(s,maxw,size):
    while size>70 and tw(s,('Black',size))+60>maxw: size-=4
    return size
# ---------- scene 0: hook ----------
TILES=[('microsoft','Playwright MCP'),('upstash','Context7'),('musistudio','CC Router'),('slopus','Happy'),('ccusage','ccusage'),('oraios','Serena'),('BloopAI','Vibe Kanban')]
def scene_hook(ctx,t,a):
    ctx.new_path(); ctx.arc(W/2,980,600,math.pi*1.08,math.pi*1.92); ctx.set_source(G(0,0,W,0,0.55*a)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(W/2,980,640,math.pi*1.12,math.pi*1.88); stroke(ctx,'#FFFFFF',3,0.55*a)
    e=appear(t,-0.30,0.45); by=300+10*math.sin(t*2.2)
    circle(ctx,W/2,by,96*max(e,0.01)); ctx.set_source(rad(W/2,by,20,150,[(0,'#FFFFFF',0.55*a),(1,'#FFFFFF',0)])); ctx.fill()
    logo_at(ctx,'claude',W/2,by,150,a,0.4+0.6*e)
    e1=appear(t,-0.22,0.4); f=('Black',112); f7=('Black',170); w7=tw('7',f7); wr=tw('free repos',f); tot=w7+70+wr; x0=W/2-tot/2; y=560
    ctx.save(); ctx.translate(W/2,y); ctx.scale(0.8+0.2*e1,0.8+0.2*e1); ctx.translate(-W/2,-y)
    kword(ctx,'7',x0+w7/2,y,170,max(e1,0.01),a)
    text(ctx,'free repos',f,x0+w7+70,y+6,INK,a*min(1,e1),'lm'); ctx.restore()
    e2=appear(t,wt(0,'give')-0.1,0.4)
    if e2>0: text(ctx,'that give Claude Code the',('Bold',56),W/2,712+(1-e2)*20,INK,a*min(1,e2)*0.92,'cm')
    e3=clamp((t-wt(0,'powers')+0.1)/0.4)
    kword(ctx,'missing powers',W/2,836,autok('missing powers',900,116),e3,a)
    sz=196; gap=28
    for i,(key,nm) in enumerate(TILES):
        row=0 if i<4 else 1; n=4 if row==0 else 3; j=i if row==0 else i-4
        x=W/2-(n*sz+(n-1)*gap)/2+j*(sz+gap); y=990+row*(sz+gap)
        p=appear(t,0.18+i*0.10,0.45)
        if p<=0: continue
        dy=(1-min(1,p))*50+5*math.sin(t*1.6+i); al=a*min(1,p*1.5)
        glass(ctx,x,y+dy,sz,sz,44,al,False,0.62)
        logo_at(ctx,key,x+sz/2,y+dy+82,96,al,1.0)
        fs=24 if tw(nm,('SemiBold',24))<sz-20 else 20
        text(ctx,nm,('SemiBold',fs),x+sz/2,y+dy+162,INK,al,'cm')
        q=appear(t,wt(0,'free')+0.15+i*0.06,0.35)
        if q>0:
            ctx.save(); ctx.translate(x+sz-22,y+dy+16); ctx.scale(q,q); rr(ctx,-40,-24,80,48,24); fill(ctx,INK,al); text(ctx,'$0',('ExtraBold',26),0,0,'#FFFFFF',al,'cm'); ctx.restore()
# ---------- scene 1: Playwright MCP ----------
STEPS=['open site','fill form','click','screenshot']
def pw_times():
    to=wt(2,'opens')-0.1; tc=wt(2,'clicks')-0.1; bt=tc+0.15+15*0.045+0.25; tf=max(wt(2,'screenshot')-0.15,bt+0.2); return to,tc,bt,tf
def scene_pw(ctx,t,a):
    badge(ctx,'microsoft','Playwright MCP','★ 40.6K on GitHub',200,a)
    kword(ctx,'real browser',W/2,372,128,clamp((t-wt(1,'real')+0.12)/0.4),a)
    x,y,w,h=80,490,920,650; t0=st(1)+0.15; e=appear(t,t0,0.45)
    if e<=0: return
    al=a*min(1,e*1.5); to,tc,bt,tf=pw_times()
    ctx.save(); ctx.translate(0,(1-min(1,e))*40)
    win(ctx,x,y,w,h,al)
    url='your-site.com/signup'; k=int(clamp((t-t0-0.25)/0.05,0,len(url)))
    rr(ctx,x+140,y+12,w-180,40,20); fill(ctx,'#FFFFFF',al); text(ctx,url[:k],('Mono',24),x+164,y+32,INK,al,'lm')
    op=fade(t,to,0.3)
    if op<1:
        for i in range(4): rr(ctx,x+60,y+130+i*74,[520,700,640,380][i],28,14); fill(ctx,'#EFE9F6',al*(1-op)*(0.6+0.4*math.sin(t*5+i)))
    if op>0:
        ao=al*op
        text(ctx,'Create your account',('ExtraBold',50),x+60,y+140,INK,ao,'lm'); text(ctx,'Email',('SemiBold',26),x+60,y+214,MUTED,ao,'lm')
        fx,fy,fw,fh=x+60,y+240,w-120,92; typing=t>=tc
        rr(ctx,fx,fy,fw,fh,20); fill(ctx,'#F7F4FB',ao); rr(ctx,fx,fy,fw,fh,20); stroke(ctx,V if (typing and t<bt) else '#E3DBEF',3,ao)
        em='sam@example.com'; k2=int(clamp((t-tc-0.15)/0.045,0,len(em))) if typing else 0
        text(ctx,em[:k2] if k2 else 'you@email.com',('SemiBold',36),fx+30,fy+fh/2,INK if k2 else '#B3AAC2',ao,'lm')
        ok=t>=bt; bx,by,bw,bh=x+60,y+370,w-120,96
        kk=1+0.05*math.exp(-7*(t-bt))*math.cos(16*(t-bt)) if ok else 1
        ctx.save(); ctx.translate(bx+bw/2,by+bh/2); ctx.scale(kk,kk); rr(ctx,-bw/2,-bh/2,bw,bh,24)
        if ok: fill(ctx,GREEN,ao); text(ctx,'Signed up',('ExtraBold',38),-18,0,'#FFFFFF',ao,'cm'); tick(ctx,tw('Signed up',('ExtraBold',38))/2+22,0,26,'#FFFFFF',5,clamp((t-bt)/0.25),ao)
        else: ctx.set_source(G(-bw/2,0,bw/2,0,ao)); ctx.fill(); text(ctx,'Sign up',('ExtraBold',38),0,0,'#FFFFFF',ao,'cm')
        ctx.restore()
        text(ctx,'example page',('Medium',24),x+60,y+h-56,'#B3AAC2',ao,'lm')
        sx0,sy0=x+w-160,y+h-110; fx1,fy1=fx+240,fy+54; bx1,by1=bx+bw*0.62,by+56
        if t<tc+0.5: u=eio(clamp((t-to)/max(0.2,tc-to))); cxp=sx0+(fx1-sx0)*u; cyp=sy0+(fy1-sy0)*u
        else: u=eio(clamp((t-tc-0.5)/max(0.2,bt-tc-0.5))); cxp=fx1+(bx1-fx1)*u; cyp=fy1+(by1-fy1)*u
        cursor(ctx,cxp,cyp,ao,2.4*(0.86 if 0<t-bt<0.12 else 1))
    if 0<t-tf<0.35: q=(t-tf)/0.35; rr(ctx,x,y,w,h,30); fill(ctx,'#FFFFFF',(1-q)*0.92*a)
    p=appear(t,tf+0.1,0.45)
    if p>0:
        ctx.save(); ctx.translate(x+w-190,y+h-130); ctx.rotate(0.06); s=0.5+0.5*min(p,1.08); ctx.scale(s,s); al2=a*min(1,p*1.5)
        draw_shadow(ctx,-150,-105,300,210,18,26,0.30,al2); rr(ctx,-150,-105,300,210,18); fill(ctx,'#FFFFFF',al2); rr(ctx,-150,-105,300,210,18); stroke(ctx,V,4,al2)
        rr(ctx,-126,-80,170,18,9); fill(ctx,INK,al2); rr(ctx,-126,-44,252,28,8); fill(ctx,'#EFE9F6',al2); rr(ctx,-126,0,252,32,10); fill(ctx,GREEN,al2)
        text(ctx,'screenshot.png',('Mono',22),0,66,MUTED,al2,'cm'); ctx.restore()
    ctx.restore()
    times=[to+0.3,tc+0.8,bt,tf+0.1]; f=('SemiBold',28); ws=[tw(s,f)+82 for s in STEPS]; gap=(920-sum(ws))/3; cx0=80
    for i,s in enumerate(STEPS):
        on=t>=times[i]; pp=appear(t,t0+0.5+i*0.08,0.35)
        if pp>0:
            al3=a*min(1,pp*1.5); rr(ctx,cx0,1196,ws[i],64,32); fill(ctx,'#FFFFFF',0.96*al3)
            circle(ctx,cx0+32,1228,16); fill(ctx,GREEN if on else '#E3DBEF',al3)
            if on: tick(ctx,cx0+32,1228,16,'#FFFFFF',3.5,clamp((t-times[i])/0.2),al3)
            text(ctx,s,f,cx0+60,1228,INK if on else MUTED,al3,'lm')
        cx0+=ws[i]+gap
# ---------- scene 2: Context7 ----------
def scene_c7(ctx,t,a):
    badge(ctx,'upstash','Context7','★ 65.9K on GitHub',200,a)
    kword(ctx,"today's docs",W/2,372,128,clamp((t-wt(3,'today')+0.12)/0.4),a)
    x,w=80,920; t0=st(3)+0.1; s='add login to my app. use context7'
    cmdbar(ctx,x,480,w,104,s,clamp((t-t0-0.1)/0.032,0,len(s)),a,('MonoB',34),hi=12)
    th=wt(3,'hands')-0.1; p=appear(t,th,0.45)
    if p>0:
        al=a*min(1,p*1.5); y=624+(1-min(p,1))*40
        draw_shadow(ctx,x,y,w,300,34,30,0.14,al); rr(ctx,x,y,w,300,34); fill(ctx,'#FFFFFF',al); rr(ctx,x,y,w,300,34); stroke(ctx,'#ECE4F6',2,al)
        logo_at(ctx,'upstash',x+78,y+78,80,al,1.0,False); text(ctx,'Docs for your version',('ExtraBold',42),x+138,y+60,INK,al,'lm'); text(ctx,'pulled straight from the source',('Medium',27),x+140,y+106,MUTED,al,'lm')
        f=('Bold',30); so='v2 · old'; wo=tw(so,f)+48; rr(ctx,x+40,y+156,wo,60,30); fill(ctx,'#EFEAF5',al); text(ctx,so,f,x+40+wo/2,y+186,'#8A8098',al,'cm')
        strike(ctx,x+52,y+188,x+28+wo,clamp((t-th-0.45)/0.25),RED,5,al)
        q=appear(t,th+0.6,0.4)
        if q>0:
            ax=x+40+wo+26; ctx.new_path(); ctx.move_to(ax,y+186); ctx.line_to(ax+44,y+186); ctx.move_to(ax+30,y+174); ctx.line_to(ax+44,y+186); ctx.line_to(ax+30,y+198); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,V,5,al*min(1,q))
            sn='v5 · current'; wn=tw(sn,f)+48; nx=ax+70; ctx.save(); ctx.translate(nx+wn/2,y+186); ctx.scale(0.7+0.3*min(q,1.08),0.7+0.3*min(q,1.08)); rr(ctx,-wn/2,-30,wn,60,30); ctx.set_source(G(-wn/2,0,wn/2,0,al*min(1,q))); ctx.fill(); text(ctx,sn,f,0,0,'#FFFFFF',al*min(1,q),'cm'); ctx.restore()
        for i in range(2): rr(ctx,x+40,y+238+i*26,[760,540][i],14,7); fill(ctx,'#EFE9F6',al)
    p2=appear(t,th+0.25,0.45)
    if p2>0:
        al=a*min(1,p2*1.5); yy=964+(1-min(p2,1))*40; win(ctx,x,yy,w,336,al,dark=True,title='login.ts')
        ts=wt(4,'stops')-0.05; sw=clamp((t-ts-0.2)/0.3); f=('MonoB',36); fl=clamp((t-st(4)-0.05)/0.3)
        text(ctx,'const auth =',('Mono',32),x+44,yy+116,'#B9B0CC',al,'lm')
        if sw<1:
            s1='  createClient(url, key)'; text(ctx,s1,f,x+44,yy+176,'#FFFFFF',al*(1-sw),'lm')
            if fl>0:
                lw=tw(s1.strip(),f); xs=x+44+tw('  ',f); ctx.new_path(); n=int(lw*fl/14)
                for q in range(n+1): ctx.line_to(xs+q*14,yy+206+(5 if q%2 else -5))
                if n>0: ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,'#FF6B6B',4.5,al*(1-sw))
                chip(ctx,'outdated',x+44,yy+244,al*fl*(1-sw),('Bold',27),bg='#4A1D24',fg='#FF8A8A')
        if sw>0:
            text(ctx,'  createClient({ url, key })',f,x+44,yy+176,'#86EFAC',al*sw,'lm')
            cw=chip(ctx,'matches the docs',x+44+52,yy+244,al*sw,('Bold',27),bg='#12351F',fg='#86EFAC')
            circle(ctx,x+44+22,yy+244+27,20); fill(ctx,GREEN,al*sw); tick(ctx,x+44+22,yy+244+27,20,'#FFFFFF',4,clamp((t-ts-0.3)/0.25),al*sw)
# ---------- scene 3: Claude Code Router ----------
MODELS=[('openrouter','OpenRouter','#6467F2'),('deepseek','DeepSeek','#4D6BFE'),('googlegemini','Gemini','#4285F4'),('mistralai','Mistral','#FA520F')]
def scene_rt(ctx,t,a):
    badge(ctx,'musistudio','Claude Code Router','★ 38.5K on GitHub',200,a)
    kword(ctx,'another model',W/2,372,autok('another model',900,124),clamp((t-wt(5,'another')+0.12)/0.4),a)
    t0=st(5)+0.1; e=appear(t,t0,0.45)
    if e<=0: return
    al=a*min(1,e*1.5); x,y,w,h=250,484,580,124; hx,hy=W/2,790; pos=[(300,1010),(780,1010),(300,1176),(780,1176)]
    ts=wt(5,'sends')-0.05; ph=(t-ts)/0.6; k=int(ph)%4 if t>ts else -1; u=ph%1.0 if t>ts else 0
    ctx.new_path(); ctx.move_to(hx,y+h); ctx.line_to(hx,hy); stroke(ctx,'#FFFFFF',6,0.85*al)
    for i,(px,py) in enumerate(pos):
        ctx.new_path(); ctx.move_to(hx,hy); ctx.line_to(px,py-62)
        if i==k: ctx.set_source(G(min(hx,px),0,max(hx,px),0,al)); ctx.set_line_width(8); ctx.stroke()
        else: stroke(ctx,'#FFFFFF',5,0.6*al)
    glass(ctx,x,y,w,h,40,al,False,0.72)
    logo_at(ctx,'claude',x+72,y+62,76,al,1.0,False); text(ctx,'Claude Code',('ExtraBold',40),x+128,y+46,INK,al,'lm'); text(ctx,'your request',('Medium',26),x+130,y+90,MUTED,al,'lm')
    if k>=0:
        px,py=pos[k]
        if u<0.35: q=u/0.35; dx,dy=hx,y+h+(hy-y-h)*q
        else: q=eio((u-0.35)/0.5); dx,dy=hx+(px-hx)*q,hy+(py-62-hy)*q
        circle(ctx,dx,dy,26); ctx.set_source(rad(dx,dy,4,30,[(0,'#F97316',0.55*al),(1,'#F97316',0)])); ctx.fill(); circle(ctx,dx,dy,12); fill(ctx,'#FFFFFF',al); circle(ctx,dx,dy,12); stroke(ctx,O,4,al)
    circle(ctx,hx,hy,78); fill(ctx,'#FFFFFF',al); ctx.new_path(); ctx.arc(hx,hy,78,0,2*math.pi); ctx.set_source(G(hx-78,hy-78,hx+78,hy+78,al)); ctx.set_line_width(8); ctx.stroke()
    for q in range(3):
        an=t*2.4+q*2.094; ctx.new_path(); ctx.arc(hx,hy,52,an,an+1.2); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,[V,M,O][q],9,al)
    text(ctx,'router',('Black',22),hx,hy,INK,al,'cm')
    for i,(lg_,nm,col) in enumerate(MODELS):
        px,py=pos[i]; p=appear(t,t0+0.25+i*0.08,0.4)
        if p<=0: continue
        ap=a*min(1,p*1.5); on=(i==k and u>0.55); cw,ch=430,124; cx,cy=px-cw/2,py-62+(1-min(p,1))*30
        glass(ctx,cx,cy,cw,ch,36,ap,False,0.78 if not on else 0.95)
        if on: rr(ctx,cx,cy,cw,ch,36); ctx.set_source(G(cx,0,cx+cw,0,ap)); ctx.set_line_width(6); ctx.stroke()
        mlogo(ctx,lg_,nm,col,cx+66,cy+62,76,ap); text(ctx,nm,('ExtraBold',38),cx+122,cy+62,INK,ap,'lm')
# ---------- scene 4: Happy ----------
def scene_hp(ctx,t,a):
    badge(ctx,'slopus','Happy','★ 25.0K on GitHub',200,a,night=True)
    kword(ctx,'your phone',W/2,372,140,clamp((t-wt(6,'phone')+0.12)/0.4),a)
    tpg=wt(7,'pings')-0.1; t0=st(6)+0.1; e=appear(t,t0,0.5)
    if e<=0: return
    al=a*min(1,e*1.5); px,py,pw,ph=300,476,480,830
    if 0<t-tpg<0.9:
        for q in range(2):
            uu=clamp((t-tpg-q*0.25)/0.6)
            if 0<uu<1: rr(ctx,px-40*uu,py-40*uu,pw+80*uu,ph+80*uu,70+40*uu); stroke(ctx,'#FFFFFF',5,(1-uu)*0.6*a)
    shk=0.03*math.exp(-5*(t-tpg))*math.sin(42*(t-tpg)) if t>tpg else 0
    ctx.save(); ctx.translate(W/2,py+ph/2+(1-min(e,1))*60); ctx.rotate(shk); ctx.translate(-W/2,-(py+ph/2))
    draw_shadow(ctx,px,py,pw,ph,70,50,0.4,al); rr(ctx,px,py,pw,ph,70); fill(ctx,'#0E0B16',al); rr(ctx,px,py,pw,ph,70); stroke(ctx,'#3A3350',3,al)
    sx,sy,sw_,sh_=px+16,py+16,pw-32,ph-32; ctx.save(); rr(ctx,sx,sy,sw_,sh_,56); ctx.clip()
    ctx.rectangle(sx,sy,sw_,sh_); fill(ctx,'#F7F4FB',al)
    rr(ctx,W/2-60,sy+18,120,32,16); fill(ctx,'#0E0B16',al)
    logo_at(ctx,'claude',sx+60,sy+116,60,al,1.0,False); text(ctx,'my-app',('ExtraBold',34),sx+104,sy+100,INK,al,'lm')
    circle(ctx,sx+110,sy+140,6); fill(ctx,GREEN,al); text(ctx,'Claude Code is running',('Medium',22),sx+124,sy+140,MUTED,al,'lm')
    ctx.new_path(); ctx.move_to(sx,sy+176); ctx.line_to(sx+sw_,sy+176); stroke(ctx,'#E8E1F2',2,al)
    ub='Add dark mode'; f=('SemiBold',28); bw=tw(ub,f)+48; rr(ctx,sx+sw_-28-bw,sy+206,bw,64,32); fill(ctx,INK,al); text(ctx,ub,f,sx+sw_-28-bw/2,sy+238,'#FFFFFF',al,'cm')
    for i,s in enumerate(['Read theme.css','Edit 4 files','Run the tests']):
        tk=t0+0.5+i*0.5; p=appear(t,tk,0.35)
        if p>0:
            yy=sy+306+i*86; ap=al*min(1,p*1.5); rr(ctx,sx+28,yy,sw_-56,70,20); fill(ctx,'#FFFFFF',ap); done=t>=tk+0.45
            circle(ctx,sx+66,yy+35,16); fill(ctx,GREEN if done else '#E3DBEF',ap)
            if done: tick(ctx,sx+66,yy+35,16,'#FFFFFF',3.5,clamp((t-tk-0.45)/0.2),ap)
            text(ctx,s,('SemiBold',27),sx+100,yy+35,INK,ap,'lm')
    q=appear(t,tpg+0.25,0.4)
    if q>0:
        yy=sy+580; ap=al*min(1,q*1.5); rr(ctx,sx+28,yy,sw_-56,150,26); fill(ctx,'#F1EAFE',ap); rr(ctx,sx+28,yy,sw_-56,150,26); stroke(ctx,V,3,ap)
        text(ctx,'Claude asks:',('Bold',24),sx+52,yy+40,V,ap,'lm'); text(ctx,'Keep the light theme',('SemiBold',28),sx+52,yy+82,INK,ap,'lm'); text(ctx,'as an option?',('SemiBold',28),sx+52,yy+118,INK,ap,'lm')
    n=appear(t,tpg,0.45)
    if n>0:
        ny=sy+64-(1-min(n,1))*200; nx=sx+14; nw=sw_-28; nh=132
        draw_shadow(ctx,nx,ny,nw,nh,34,30,0.32,al); rr(ctx,nx,ny,nw,nh,34); fill(ctx,'#FFFFFF',al)
        logo_at(ctx,'slopus',nx+54,ny+66,64,al,1.0,False); text(ctx,'Happy',('ExtraBold',26),nx+100,ny+42,INK,al,'lm'); text(ctx,'now',('Medium',22),nx+nw-28,ny+42,MUTED,al,'rm')
        text(ctx,'Claude needs you',('Bold',30),nx+100,ny+84,INK,al,'lm')
    ctx.restore(); ctx.restore()
    cs=['iOS','Android','web','end-to-end encrypted']; f=('SemiBold',28); ws=[tw(s,f)+40 for s in cs]; cx0=W/2-(sum(ws)+16*3)/2
    for i,s in enumerate(cs):
        p=appear(t,tpg+0.45+i*0.09,0.35)
        if p>0: chip(ctx,s,cx0,1340,a*min(1,p*1.5),f,bg='#FFFFFF',fg=INK,sc=0.8+0.2*min(p,1.05))
        cx0+=ws[i]+16
# ---------- scene 5: ccusage ----------
ROWS=[('fix checkout bug','412K',1.86),('new landing page','1.2M',5.40),('refactor auth','890K',3.95),('write tests','260K',1.12)]
def scene_cu(ctx,t,a):
    badge(ctx,'ccusage','ccusage','★ 19.7K on GitHub',200,a)
    x,w=80,920; t0=st(8)+0.1; s='npx ccusage@latest'
    cmdbar(ctx,x,300,w,104,s,clamp((t-t0-0.05)/0.035,0,len(s)),a,('MonoB',42))
    p=appear(t,t0+0.3,0.45)
    if p<=0: return
    al=a*min(1,p*1.5); ty=440+(1-min(p,1))*40; th=640
    draw_shadow(ctx,x,ty,w,th,36,34,0.14,al); rr(ctx,x,ty,w,th,36); fill(ctx,'#FFFFFF',al); rr(ctx,x,ty,w,th,36); stroke(ctx,'#ECE4F6',2,al)
    text(ctx,'Session report',('ExtraBold',42),x+44,ty+62,INK,al,'lm'); cw=tw('sample numbers',('SemiBold',24))+40; chip(ctx,'sample numbers',x+w-44-cw,ty+38,al,('SemiBold',24),bg='#F1EAFE',fg=V)
    text(ctx,'SESSION',('Black',20),x+44,ty+124,MUTED,al,'lm',track=2); text(ctx,'TOKENS',('Black',20),x+640,ty+124,MUTED,al,'rm',track=2); text(ctx,'COST',('Black',20),x+w-44,ty+124,MUTED,al,'rm',track=2)
    tr=wt(8,'shows')-0.15; tot=0.0
    for i,(nm,tk,c) in enumerate(ROWS):
        ry=ty+150+i*92; q=appear(t,tr+i*0.16,0.35)
        if q<=0: continue
        aq=al*min(1,q*1.5); g=ease(clamp((t-tr-i*0.16)/0.5)); tot+=c*g
        text(ctx,nm,('SemiBold',34),x+44,ry+30,INK,aq,'lm'); text(ctx,tk,('Mono',30),x+640,ry+30,'#5C5470',aq,'rm'); text(ctx,f'${c*g:.2f}',('ExtraBold',36),x+w-44,ry+30,INK,aq,'rm')
        rr(ctx,x+44,ry+62,w-88,10,5); fill(ctx,'#F1ECF7',aq); rr(ctx,x+44,ry+62,max(10,(w-88)*c/5.4*g),10,5); ctx.set_source(G(x+44,0,x+w-44,0,aq)); ctx.fill()
    ly=ty+150+4*92+6; ctx.new_path(); ctx.move_to(x+44,ly); ctx.line_to(x+w-44,ly); stroke(ctx,'#E3DBEF',3,al)
    text(ctx,'This week',('Bold',38),x+44,ly+58,INK,al,'lm'); gtext(ctx,f'${tot:.2f}',('Black',64),x+w-44,ly+58,al,'rm')
    tc=wt(8,'cost')-0.15
    kword(ctx,'cost',W/2,1262,160,clamp((t-tc)/0.4),a)
# ---------- scene 6: Serena ----------
FILES=['cart.ts','checkout.ts','orders.ts']
def minibars(ctx,x,y,w,h,a,seed,skip=None):
    rnd=random.Random(seed); cols=['#A78BFA','#F472B6','#FDBA74','#7DD3FC','#6B6480','#6B6480','#6B6480']; yy=y+10
    while yy<y+h-14:
        ind=rnd.choice([0,0,1,1,2])*22; xx=x+18+ind
        for _ in range(rnd.choice([1,2,2])):
            ww=rnd.uniform(34,110); c=rnd.choice(cols)
            if xx+ww<x+w-14 and not (skip and skip[0]-6<yy<skip[1]): rr(ctx,xx,yy,ww,11,5.5); fill(ctx,c,a*0.85)
            xx+=ww+10
        yy+=27
def scene_sr(ctx,t,a):
    badge(ctx,'oraios','Serena','★ 32.0K on GitHub',200,a)
    tf=wt(9,'exact')-0.1; kword(ctx,'exact function',W/2,372,autok('exact function',900,120),clamp((t-tf)/0.4),a)
    t0=st(9)+0.1; tw0=wt(10,'without')-0.05; dim=clamp((t-tw0)/0.4); hi=clamp((t-tf-0.05)/0.35); s='find_symbol("checkoutTotal")'
    cmdbar(ctx,80,480,920,96,s,clamp((t-t0-0.05)/0.03,0,len(s)),a,('MonoB',36))
    fy,fh=612,560; hy0,hy1=fy+226,fy+226+178
    for i,fn in enumerate(FILES):
        x=80+i*313; w=294; p=appear(t,t0+0.12+i*0.1,0.45)
        if p<=0: continue
        al=a*min(1,p*1.5); yy=fy+(1-min(p,1))*40; k=1-0.74*dim
        rr(ctx,x,yy,w,fh,24); fill(ctx,'#1A1524',al*(k if i!=1 else 1)); text(ctx,fn,('Mono',23),x+22,yy+36,'#B9B0CC',al*(k if i!=1 else 1),'lm')
        minibars(ctx,x,yy+62,w,fh-72,al*k,7+i,(hy0,hy1) if i==1 else None)
        if i!=1 and dim>0:
            lb='not opened'; f=('Bold',25); lw=tw(lb,f)+36; rr(ctx,x+w/2-lw/2,yy+fh/2-26,lw,52,26); fill(ctx,'#FFFFFF',0.94*a*dim); text(ctx,lb,f,x+w/2,yy+fh/2,'#5C5470',a*dim,'cm')
    bx,bw=80+313+12,270
    if hi>0:
        ah=a*hi; rr(ctx,bx,hy0,bw,hy1-hy0,14); fill(ctx,'#2E2548',ah)
        text(ctx,'function',('MonoB',24),bx+16,hy0+36,'#F472B6',ah,'lm'); text(ctx,'checkoutTotal()',('MonoB',24),bx+16,hy0+76,'#FDBA74',ah,'lm')
        text(ctx,'  sum + tax',('Mono',23),bx+16,hy0+116,'#E9E2F8',ah,'lm'); text(ctx,'}',('Mono',23),bx+16,hy0+150,'#E9E2F8',ah,'lm')
        handles(ctx,bx-8,hy0-8,bw+16,hy1-hy0+16,ah,O)
    q=appear(t,tw0+0.35,0.4)
    if q>0:
        s2='reads 1 function, not 3 files'; f=('Bold',36); w2=tw(s2,f)+116; px=W/2-w2/2; py=1206
        ctx.save(); ctx.translate(W/2,py+42); ctx.scale(0.7+0.3*min(q,1.08),0.7+0.3*min(q,1.08)); ctx.translate(-W/2,-(py+42))
        draw_shadow(ctx,px,py,w2,84,42,20,0.16,a); rr(ctx,px,py,w2,84,42); fill(ctx,'#FFFFFF',a*min(1,q))
        circle(ctx,px+44,py+42,22); fill(ctx,GREEN,a*min(1,q)); tick(ctx,px+44,py+42,22,'#FFFFFF',4,clamp((t-tw0-0.45)/0.25),a*min(1,q)); text(ctx,s2,f,px+84,py+42,INK,a*min(1,q),'lm'); ctx.restore()
# ---------- scene 7: Vibe Kanban ----------
KC=[('Fix login bug','fix-login'),('Add search','add-search'),('Dark mode','dark-mode')]
def vk_times(): t0=st(11)+0.1; to=wt(12,'one')-0.12; return t0,to,[t0+0.55+i*0.38 for i in range(3)],[to+0.15+i*0.35 for i in range(2)]
def scene_vk(ctx,t,a):
    badge(ctx,'BloopAI','Vibe Kanban','★ 28.9K on GitHub',200,a)
    t0,to,m1,m2=vk_times(); tb=wt(11,'own')-0.12
    if t<to: kword(ctx,'own branch',W/2,372,132,clamp((t-tb)/0.4),a)
    else: kword(ctx,'one board',W/2,372,140,clamp((t-to)/0.4),a)
    e=appear(t,t0,0.45)
    if e<=0: return
    al=a*min(1,e*1.5); bx,by,bw,bh=50,484,980,800
    ctx.save(); ctx.translate(0,(1-min(e,1))*40); glass(ctx,bx,by,bw,bh,48,al,False,0.5)
    cw=300; gap=15; x0=bx+25; col=[]
    for i in range(3):
        u1=eio(clamp((t-m1[i])/0.4)); u2=eio(clamp((t-m2[i])/0.4)) if i<2 else 0; col.append(u1+u2)
    for j,c in enumerate(['To do','In progress','In review']):
        cx=x0+j*(cw+gap); rr(ctx,cx,by+24,cw,bh-48,30); fill(ctx,'#FFFFFF',0.62*al); text(ctx,c.upper(),('Black',22),cx+24,by+64,'#5C5470',al,'lm',track=2)
        n=sum(1 for v in col if int(round(v))==j); circle(ctx,cx+cw-40,by+64,19); fill(ctx,INK if n else '#D9D1E6',al); text(ctx,str(n),('ExtraBold',22),cx+cw-40,by+64,'#FFFFFF',al,'cm')
    for i,(title,br) in enumerate(KC):
        p=appear(t,t0+0.15+i*0.1,0.4)
        if p<=0: continue
        ap=al*min(1,p*1.5); v=col[i]; fr=v-int(v) if v<2 else 0; lift=math.sin(math.pi*fr)*16
        cx=x0+v*(cw+gap)+14; cy=by+100+i*222-lift; w=cw-28; h=200
        draw_shadow(ctx,cx,cy,w,h,26,26,0.14+lift*0.012,ap); rr(ctx,cx,cy,w,h,26); fill(ctx,'#FFFFFF',ap)
        if 0.5<=v<1.5: rr(ctx,cx,cy,w,h,26); ctx.set_source(G(cx,0,cx+w,0,ap)); ctx.set_line_width(4); ctx.stroke()
        text(ctx,title,('Bold',30),cx+20,cy+42,INK,ap,'lm')
        logo_at(ctx,'claude',cx+40,cy+98,40,ap,1.0,False); text(ctx,f'agent {i+1}',('Medium',24),cx+70,cy+98,MUTED,ap,'lm')
        if v>=0.5:
            q=appear(t,m1[i]+0.2,0.35); chip(ctx,'branch: '+br,cx+16,cy+138,ap*min(1,q*1.5),('Mono',20),bg='#F1EAFE',fg=V,h=42)
        else: rr(ctx,cx+16,cy+146,150,14,7); fill(ctx,'#EFE9F6',ap)
        if v>=1.5:
            circle(ctx,cx+w-34,cy+98,17); fill(ctx,GREEN,ap); tick(ctx,cx+w-34,cy+98,17,'#FFFFFF',3.5,clamp((t-m2[i]-0.3)/0.2),ap)
        elif v>=0.5:
            an=t*5+i; ctx.new_path(); ctx.arc(cx+w-34,cy+98,15,an,an+4.2); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,M,5,ap)
    ctx.restore()
# ---------- CTA ----------
_OT=ctakw.text; _OW=ctakw.tw
_MAP={'Want all 7 links?':'Want the install commands?','Here are all 7 links':'All 7 repos + install commands'}
ctakw.text=lambda ctx,s,*a,**k: _OT(ctx,_MAP.get(s,s),*a,**k)
ctakw.tw=lambda s,f,track=0: _OW(_MAP.get(s,s),f,track)
def scene_cta(ctx,u,a):
    ctx.save(); ctx.translate(0,90); ctakw.kw_scene(ctx,u,KW,7,NAME); ctx.restore()
    te,tp,td=ctakw.timeline(KW)
    for i,(key,_) in enumerate(TILES):
        p=appear(u,td+0.35+i*0.07,0.4)
        if p>0: logo_at(ctx,key,W/2-3*118+i*118,1380-(1-min(p,1))*30,92,a*min(1,p*1.5),0.5+0.5*min(p,1.1))
# ---------- captions (display words can differ from spoken words: "MCP*3" covers 3 spoken words) ----------
DISP={0:"7 free repos that give Claude Code the powers it's missing.",1:"Playwright MCP*3 gives it a real browser.",3:"Context7*2 hands it today's docs,",8:"ccusage*3 shows what every session cost."}
CW_=[]
for si in range(NC):
    sp=[w for w in WT if w[3]==si]; toks=DISP.get(si,SG[si]['text']).split(); j=0
    for tk in toks:
        n=1
        if '*' in tk: tk,n=tk.split('*'); n=int(n)
        CW_.append((sp[j][0],sp[j+n-1][1],tk,si)); j+=n
    assert j==len(sp),(si,j,len(sp))
CF=('ExtraBold',50); CL=build_lines(CW_,CF,820)
def captions(ctx,t,a=1.0):
    L=None
    for ln in CL:
        if CW_[ln[0]][0]-0.05<=t<=CW_[ln[-1]][1]+0.22: L=ln
    if L is None: return
    t0=CW_[L[0]][0]; pop=spring(clamp((t-t0+0.05)/0.3)); sc=0.88+0.12*pop; y=1516
    ws=[tw(CW_[j][2],CF) for j in L]; tot=sum(ws)+20*(len(L)-1)
    ctx.save(); ctx.translate(W/2,y); ctx.scale(sc,sc)
    draw_shadow(ctx,-tot/2-34,-22,tot+68,104,52,24,0.14,a); rr(ctx,-tot/2-34,-22,tot+68,104,52); fill(ctx,'#FFFFFF',0.96*a)
    x=-tot/2
    for j,wd in zip(L,ws):
        a0,b0,w,_=CW_[j]
        if a0<=t<b0: gtext(ctx,w,CF,x-4,-4,a)
        else: text(ctx,w,CF,x,0,INK if t>=b0 else '#B3AAC2',a)
        x+=wd+20
    ctx.restore()
# ---------- master ----------
def xf(t,t0,d=0.4): return ease(clamp((t-t0)/d))
def draw(ctx,t):
    bgs()
    T=[st(1),st(3),st(5),st(6),st(8),st(9),st(11)]
    paint(ctx,'sh_day')
    nt=xf(t,T[3])-xf(t,T[4]); paint(ctx,'sh_night',max(0,nt))
    g=max(0,xf(t,T[1])-xf(t,T[2]))+max(0,xf(t,T[4])-xf(t,T[6]))
    paint(ctx,'sh_grid',g)
    if g<0.98: bokeh(ctx,t,1-g)
    def io_(t0,t1,d=0.3): return ease(clamp((t-t0)/d))*(1-ease(clamp((t-t1+0.04)/0.22)))
    def sc(fn,t0,t1):
        a=io_(t0,t1)
        if a<=0.004: return
        dy=(1-ease(clamp((t-t0)/0.35)))*46-ease(clamp((t-t1+0.04)/0.22))*46
        ctx.save(); ctx.translate(0,dy); fn(ctx,t,a); ctx.restore()
    if t<T[0]+0.3:
        a=1-ease(clamp((t-T[0]+0.04)/0.22))
        if a>0.004: ctx.save(); ctx.translate(0,-ease(clamp((t-T[0]+0.04)/0.22))*46); scene_hook(ctx,t,a); ctx.restore()
    sc(scene_pw,T[0],T[1]); sc(scene_c7,T[1],T[2]); sc(scene_rt,T[2],T[3]); sc(scene_hp,T[3],T[4]); sc(scene_cu,T[4],T[5]); sc(scene_sr,T[5],T[6]); sc(scene_vk,T[6],T_CTA)
    if t>=T_CTA: scene_cta(ctx,t-T_CTA,1.0)
    header(ctx)
    if t<T_CTA: captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,'#5C5470' if (g>0.5 and t<T_CTA) else '#FFFFFF',0.92,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.4,0.14)),(0.05,sfx_pop(700,500,0.08,0.16))]
EV+=[(0.18+i*0.10,sfx_pop(760+i*70,560,0.07,0.12)) for i in range(7)]
EV+=[(wt(0,'free')+0.15+i*0.06,sfx_tick(0.06)) for i in range(7)]+[(wt(0,'powers')-0.1,sfx_thud(0.22))]
for i in (1,3,5,6,8,9,11): EV.append((st(i),sfx_whoosh(0.45,0.16)))
_to,_tc,_bt,_tf=pw_times()
EV+=[(st(1)+0.4,sfx_type(10,0.05,0.07)),(wt(1,'real')-0.12,sfx_thud(0.2)),(_to,sfx_pop(900,650,0.07,0.14)),(_tc+0.15,sfx_type(12,0.05,0.08)),(_bt,sfx_pop(1200,900,0.06,0.2)),(_bt+0.1,sfx_ding(0.12)),(_tf,sfx_pop(1500,300,0.12,0.2)),(_tf+0.15,sfx_ding(0.14))]
EV+=[(st(3)+0.2,sfx_type(14,0.05,0.08)),(wt(3,'today')-0.12,sfx_thud(0.2)),(wt(3,'hands')-0.1,sfx_pop(820,600,0.07,0.14)),(wt(3,'hands')+0.5,sfx_pop(900,700,0.07,0.13)),(st(4),sfx_pop(300,180,0.16,0.2)),(wt(4,'stops')+0.15,sfx_whoosh(0.3,0.12)),(wt(4,'stops')+0.3,sfx_ding(0.15))]
_ts=wt(5,'sends')-0.05
EV+=[(wt(5,'another')-0.12,sfx_thud(0.22))]+[(_ts+i*0.6+0.5,sfx_pop(760+i*90,560,0.07,0.14)) for i in range(int(max(1,(st(6)-_ts)/0.6)))]
_tp=wt(7,'pings')-0.1
EV+=[(wt(6,'phone')-0.12,sfx_thud(0.2))]+[(st(6)+0.6+i*0.5+0.45,sfx_tick(0.08)) for i in range(3)]+[(_tp,sfx_ding(0.2)),(_tp+0.16,sfx_ding(0.16))]+[(_tp+0.45+i*0.09,sfx_pop(820+i*60,640,0.05,0.10)) for i in range(4)]
EV+=[(st(8)+0.15,sfx_type(10,0.06,0.08))]+[(wt(8,'shows')-0.15+i*0.16,sfx_pop(700+i*70,520,0.06,0.12)) for i in range(4)]+[(wt(8,'cost')-0.15,sfx_thud(0.26)),(wt(8,'cost')+0.1,sfx_ding(0.13))]
EV+=[(st(9)+0.15,sfx_type(14,0.05,0.08)),(wt(9,'exact')-0.1,sfx_thud(0.22)),(wt(9,'exact')+0.15,sfx_pop(1000,760,0.07,0.15)),(wt(10,'without')-0.05,sfx_whoosh(0.4,0.13)),(wt(10,'without')+0.4,sfx_ding(0.14))]
_t0,_tov,_m1,_m2=vk_times()
EV+=[(wt(11,'own')-0.12,sfx_thud(0.2))]+[(m,sfx_whoosh(0.3,0.11)) for m in _m1+_m2]+[(m+0.35,sfx_pop(820,620,0.06,0.12)) for m in _m1]+[(m+0.35,sfx_ding(0.12)) for m in _m2]+[(_tov,sfx_thud(0.22))]
EV+=[(T_CTA,sfx_whoosh(0.5,0.16))]+ctakw.events(KW,T_CTA)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[4]) if len(sys.argv)>4 else 0.3; ims=[still(draw,t,'/tmp/x.jpg',sc_) for t in ts]
        n=min(len(ims),int(sys.argv[5]) if len(sys.argv)>5 else 8); S2=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'white')
        for i,im in enumerate(ims): S2.paste(im,((i%n)*im.width,(i//n)*im.height))
        S2.save(sys.argv[3],quality=84)
    elif m=='audio': mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('audio',DUR)
    elif m=='dur': print(DUR, int(round(DUR*30)))
    elif m=='times':
        for i in range(len(SG)): print(i,round(S[i][0],2),round(S[i][1],2),SG[i]['text'])
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
