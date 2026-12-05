# Showcase world (story reel): "7 free plugins that fix Claude Code's worst habits" (keyword FIX).
# Each plugin gets a mini demo of what it does. Dreamy photo backdrop + glass cards + big gradient keywords with selection handles.
# Needs WORK/<name>_segs.json (13 beats: {t0,t1,text}), WORK/<name>_vo.wav, ASSETS dir (bg_src.png, logos).
import os, sys, json, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, ctakw
_S=common._S
NAME=os.environ.get('REEL','fix'); WORK=os.environ.get('REEL_WORK','/home/user/sh1/work'); AS=os.environ.get('ASSETS','/home/user/sh1/assets'); KW=os.environ.get('KW','FIX')
SG=json.load(open(f'{WORK}/{NAME}_segs.json'))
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
T_CTA=S[12][0]-0.15
DUR=round(max(S[12][1]+2.2,T_CTA+4.6),2)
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
    a=np.asarray(day).astype(np.float32); a=a*0.90+255*0.10                      # soft haze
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
    p={'obra':'gh/obra.png','ponytail':'logo/ponytail.png','claude':'logo/claude.png','anthropic':'gh/anthropics.png'}[key]
    path=f'{AS}/{p}'; S4=size*4
    im=Image.new('RGBA',(S4,S4),(255,255,255,255))
    if os.path.exists(path):
        src=_pil(path)
        if key in('claude','ponytail'):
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
# ---------- scene 0: hook ----------
TILES=[('obra','Superpowers'),('claude','Hookify'),('claude','Ralph Loop'),('ponytail','Ponytail'),('claude','Frontend Design'),('claude','Security Guidance'),('claude','Code Review')]
def scene_hook(ctx,t,a):
    # big soft arc + orb
    ctx.new_path(); ctx.arc(W/2,980,600,math.pi*1.08,math.pi*1.92); ctx.set_source(G(0,0,W,0,0.55*a)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(W/2,980,640,math.pi*1.12,math.pi*1.88); stroke(ctx,'#FFFFFF',3,0.55*a)
    e=appear(t,-0.30,0.45); by=300+10*math.sin(t*2.2)
    circle(ctx,W/2,by,96*max(e,0.01)); ctx.set_source(rad(W/2,by,20,150,[(0,'#FFFFFF',0.55*a),(1,'#FFFFFF',0)])); ctx.fill()
    logo_at(ctx,'claude',W/2,by,150,a,0.4+0.6*e)
    # line 1: [7] free plugins
    e1=appear(t,-0.22,0.4); f=('Black',104); f7=('Black',170); w7=tw('7',f7); wr=tw('free plugins',f); tot=w7+70+wr; x0=W/2-tot/2; y=560
    ctx.save(); ctx.translate(W/2,y); ctx.scale(0.8+0.2*e1,0.8+0.2*e1); ctx.translate(-W/2,-y)
    kword(ctx,'7',x0+w7/2,y,170,max(e1,0.01),a)
    text(ctx,'free plugins',f,x0+w7+70,y+6,INK,a*min(1,e1),'lm'); ctx.restore()
    e2=appear(t,wt(0,'fix')-0.1,0.4)
    if e2>0: text(ctx,"that fix Claude Code's",('Bold',58),W/2,712+(1-e2)*20,INK,a*min(1,e2)*0.9,'cm')
    e3=clamp((t-wt(0,'worst')+0.1)/0.4)
    kword(ctx,'worst habits',W/2,836,116,e3,a)
    # tiles
    sz=196; gap=28
    for i,(key,nm) in enumerate(TILES):
        row=0 if i<4 else 1; n=4 if row==0 else 3; j=i if row==0 else i-4
        x=W/2-(n*sz+(n-1)*gap)/2+j*(sz+gap); y=990+row*(sz+gap)
        p=appear(t,0.18+i*0.10,0.45)
        if p<=0: continue
        dy=(1-min(1,p))*50+5*math.sin(t*1.6+i); al=a*min(1,p*1.5)
        glass(ctx,x,y+dy,sz,sz,44,al,False,0.50)
        logo_at(ctx,key,x+sz/2,y+dy+82,96,al,1.0)
        fs=24 if tw(nm,('SemiBold',24))<sz-20 else 20
        text(ctx,nm,('SemiBold',fs),x+sz/2,y+dy+162,INK,al,'cm')
        q=appear(t,wt(0,'free')+0.15+i*0.06,0.35)
        if q>0:
            ctx.save(); ctx.translate(x+sz-22,y+dy+16); ctx.scale(q,q); rr(ctx,-40,-24,80,48,24); fill(ctx,INK,al); text(ctx,'$0',('ExtraBold',26),0,0,'#FFFFFF',al,'cm'); ctx.restore()
# ---------- scene 1: Superpowers ----------
PLAN=['Calendar with open slots','Payment step','Reminder emails','A test for every part']
TESTS=['shows open slots','takes the payment','sends the reminder','blocks double booking']
def scene_sp(ctx,t,a):
    badge(ctx,'obra','Superpowers','★ 333K on GitHub',200,a)
    tp=wt(1,'plan')-0.12; tt=wt(2,'tests')-0.12
    if t<tt: kword(ctx,'plan',W/2,372,160,clamp((t-tp)/0.4),a)
    else: kword(ctx,'test',W/2,372,160,clamp((t-tt)/0.4),a)
    x,y,w,h=80,490,920,372; t0=st(1)+0.15
    e=appear(t,t0,0.45); glass(ctx,x,y+(1-min(1,e))*40,w,h,44,a*min(1,e*1.5))
    if e>0.2:
        logo_at(ctx,'claude',x+62,y+60,52,a,1.0,False); text(ctx,'Claude',('Bold',30),x+100,y+60,INK,a,'lm')
        p=appear(t,t0+0.25,0.35); ub="Build me a booking page"; f=('SemiBold',34); bw=tw(ub,f)+60
        if p>0:
            ctx.save(); ctx.translate(x+w-36-bw/2,y+148); ctx.scale(0.7+0.3*min(p,1.1),0.7+0.3*min(p,1.1)); rr(ctx,-bw/2,-38,bw,76,38); fill(ctx,INK,a*min(1,p)); text(ctx,ub,f,0,0,'#FFFFFF',a*min(1,p),'cm'); ctx.restore()
        done=t>=S[2][1]-0.35
        if not done:
            p2=fade(t,t0+0.85,0.3); text(ctx,'Before I write any code, three questions:',('SemiBold',33),x+40,y+246,INK,a*p2,'lm')
            cx=x+40
            for i,c in enumerate(['Who books it?','Pay upfront?','Email reminders?']):
                p3=appear(t,t0+1.25+i*0.22,0.35)
                cx+=chip(ctx,c,cx,y+290,a*min(1,p3),('SemiBold',29),sc=0.8+0.2*min(p3,1.05))+16 if p3>0 else tw(c,('SemiBold',29))+56
        else:
            p4=appear(t,S[2][1]-0.35,0.35); cbox(ctx,x+40,y+232,56,'ok',clamp(p4),a*min(1,p4))
            text(ctx,'Done. All 4 tests pass.',('ExtraBold',40),x+116,y+260,INK,a*min(1,p4),'lm')
    # second card
    x2,y2,w2,h2=80,892,920,440; e2=appear(t,tp+0.1,0.45)
    if e2<=0: return
    glass(ctx,x2,y2+(1-min(1,e2))*40,w2,h2,44,a*min(1,e2*1.5))
    sw=clamp((t-tt)/0.3)   # 0 plan -> 1 tests
    if sw<1:
        al=a*(1-sw)*min(1,e2); text(ctx,'PLAN',('Black',26),x2+44,y2+56,V,al,'lm',track=4)
        for i,s in enumerate(PLAN):
            ry=y2+104+i*78; tk=tp+0.45+i*0.32; on=t>=tk
            pr=appear(t,tp+0.2+i*0.12,0.3)
            cbox(ctx,x2+44,ry,52,'ok' if on else 'empty',clamp((t-tk)/0.25),al*min(1,pr)); text(ctx,s,('SemiBold',36),x2+120,ry+26,INK,al*min(1,pr),'lm')
    if sw>0:
        al=a*sw; d2=S[2][1]-0.45-tt-0.4; n=sum(1 for i in range(4) if t>=tt+0.5+i*d2/4)
        text(ctx,'TESTS',('Black',26),x2+44,y2+56,V,al,'lm',track=4); text(ctx,f'{n} / 4 passing',('Bold',28),x2+w2-44,y2+56,GREEN if n==4 else RED,al,'rm')
        for i,s in enumerate(TESTS):
            ry=y2+104+i*78; tk=tt+0.5+i*d2/4; ok=t>=tk
            cbox(ctx,x2+44,ry,52,'ok' if ok else 'bad',clamp((t-tk)/0.25),al); text(ctx,s,('SemiBold',36),x2+120,ry+26,INK,al,'lm')
# ---------- scene 2: Hookify ----------
FIXES=[('You, Mon','no console.log in this file','said 3×','BLOCK','console.log'),('You, Wed','stop adding comments everywhere','said 4×','WARN','extra comments'),('You, Fri',"don't touch my .env file",'said 2×','BLOCK','editing .env')]
def scene_hk(ctx,t,a):
    badge(ctx,'claude','Hookify','by Anthropic',200,a)
    x,y,w,h=80,300,920,112; t0=st(3)+0.1
    draw_shadow(ctx,x,y,w,h,30,26,0.2,a); rr(ctx,x,y,w,h,30); fill(ctx,INK,a)
    cmd='/hookify'; k=int(clamp((t-t0-0.1)/0.075,0,len(cmd))); f=('MonoB',46)
    text(ctx,'>',f,x+40,y+h/2,'#8B7FA8',a,'lm'); text(ctx,cmd[:k],f,x+96,y+h/2,'#FFFFFF',a,'lm')
    if int(t*2.6)%2==0: ctx.rectangle(x+100+tw(cmd[:k],f),y+h/2-26,22,52); fill(ctx,'#FFFFFF',a*0.9)
    tr=wt(3,'reads')-0.05; tm=wt(3,'turns')-0.1
    for i,(who,s,said,tag,rule) in enumerate(FIXES):
        ry=470+i*166; p=appear(t,tr+i*0.33,0.4)
        if p<=0: continue
        m=clamp((t-tm-i*0.16)/0.3); al=a*min(1,p*1.5); dx=(1-min(1,p))*60
        if m<1:
            ctx.save(); ctx.translate(dx,0); sy=1-m
            ctx.translate(0,ry+70); ctx.scale(1,max(sy,0.02)); ctx.translate(0,-(ry+70))
            draw_shadow(ctx,x,ry,w,140,28,22,0.10,al); rr(ctx,x,ry,w,140,28); fill(ctx,'#FFFFFF',al); rr(ctx,x,ry,w,140,28); stroke(ctx,'#ECE4F6',2,al)
            text(ctx,who,('Medium',24),x+36,ry+40,MUTED,al,'lm'); text(ctx,s,('SemiBold',36),x+36,ry+92,INK,al,'lm')
            cw=tw(said,('Bold',26))+36; rr(ctx,x+w-36-cw,ry+68,cw,48,24); fill(ctx,'#FDE8E8',al); text(ctx,said,('Bold',26),x+w-36-cw/2,ry+92,RED,al,'cm')
            ctx.restore()
        if m>0:
            ctx.save(); ctx.translate(0,ry+70); ctx.scale(1,max(m,0.02)); ctx.translate(0,-(ry+70))
            draw_shadow(ctx,x,ry+14,w,112,28,22,0.18,a*m); rr(ctx,x,ry+14,w,112,28); fill(ctx,INK,a)
            col=RED if tag=='BLOCK' else '#F59E0B'; cw=tw(tag,('Black',26))+40
            rr(ctx,x+30,ry+42,cw,56,16); fill(ctx,col,a); text(ctx,tag,('Black',26),x+30+cw/2,ry+70,'#FFFFFF',a,'cm',track=1)
            text(ctx,rule,('MonoB',38),x+30+cw+28,ry+70,'#FFFFFF',a,'lm'); ctx.restore()
    to=wt(4,'once')-0.15
    kword(ctx,'once',W/2,1110,190,clamp((t-to)/0.4),a)
    text(ctx,'say it once. it stays a rule.',('SemiBold',38),W/2,1270,'#5C5470',a*fade(t,to+0.25,0.3),'cm')
# ---------- scene 3: Ralph Loop ----------
def rl_p(t): return eio(clamp((t-st(5)-0.2)/(S[5][1]-S[5][0]-0.1)))
def scene_rl(ctx,t,a):
    p=rl_p(t); dawn=clamp((t-S[5][1]+0.25)/0.7)
    badge(ctx,'claude','Ralph Loop','by Anthropic',200,a,night=dawn<0.5)
    cx,cy,r=W/2,740,300; e=appear(t,st(5)+0.05,0.5)
    circle(ctx,cx,cy,r); stroke(ctx,'#FFFFFF',6,0.20*a*min(1,e))
    turns=3.0; ang=-math.pi/2+p*turns*2*math.pi
    if p>0:
        ctx.new_path(); ctx.arc(cx,cy,r,ang-min(p*turns*2*math.pi,math.pi*1.7),ang); ctx.set_source(lin(cx-r,cy,cx+r,cy,[(0,V),(0.5,M),(1,O)],a)); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ox,oy=cx+math.cos(ang)*r,cy+math.sin(ang)*r
    circle(ctx,ox,oy,70); ctx.set_source(rad(ox,oy,10,74,[(0,'#F97316',0.45*a),(1,'#F97316',0)])); ctx.fill()
    logo_at(ctx,'claude',ox,oy,80,a,min(1,e))
    cw,ch=430,236; x=cx-cw/2; y=cy-ch/2
    glass(ctx,x,y,cw,ch,34,a*min(1,e),night=True)
    text(ctx,'SAME TASK, EVERY LOOP',('Black',20),x+34,y+46,'#C9BFE6',a,'lm',track=2)
    text(ctx,'Finish the checkout',('ExtraBold',38),x+34,y+98,'#FFFFFF',a,'lm'); text(ctx,'page',('ExtraBold',38),x+34,y+144,'#FFFFFF',a,'lm')
    n=1+int(p*26+0.001); mins=int(23*60+p*8*60)%(24*60); hh=mins//60; mm=(mins%60)//5*5
    clock=f"{(hh-1)%12+1}:{mm:02d} {'PM' if hh>=12 else 'AM'}"
    text(ctx,f'loop {n}',('ExtraBold',30),x+34,y+196,'#FDBA74',a,'lm'); text(ctx,clock,('Bold',30),x+cw-34,y+196,'#FFFFFF',a,'rm')
    q=appear(t,S[5][1]-0.2,0.4)
    if q>0:
        s='Finished by morning'; f=('Bold',34); w=tw(s,f)+110; px=W/2-w/2; py=1100
        ctx.save(); ctx.translate(W/2,py+38); ctx.scale(0.7+0.3*min(q,1.08),0.7+0.3*min(q,1.08)); ctx.translate(-W/2,-(py+38))
        draw_shadow(ctx,px,py,w,76,38,20,0.16,a); rr(ctx,px,py,w,76,38); fill(ctx,'#FFFFFF',a*min(1,q))
        circle(ctx,px+40,py+38,20); fill(ctx,GREEN,a*min(1,q)); tick(ctx,px+40,py+38,20,'#FFFFFF',4,1,a*min(1,q)); text(ctx,s,f,px+76,py+38,INK,a*min(1,q),'lm'); ctx.restore()
    to=wt(6,'overnight')-0.2
    kword(ctx,'overnight',W/2,1268,124,clamp((t-to)/0.4),a)
    q2=fade(t,to+0.2,0.3); s2='6 repos in one night, per the Ralph Loop README'; f2=('SemiBold',27); w2=tw(s2,f2)+48
    rr(ctx,W/2-w2/2,1372,w2,52,26); fill(ctx,'#FFFFFF',0.92*a*q2); text(ctx,s2,f2,W/2,1398,'#3F3654',a*q2,'cm')
# ---------- scenes 4-7: carousel cards ----------
CX,CY,CW,CH=90,300,900,1100
def cardframe(ctx,key,name,sub,pre,hi,a=1.0):
    draw_shadow(ctx,CX,CY,CW,CH,52,44,0.14,a); rr(ctx,CX,CY,CW,CH,52); fill(ctx,'#FFFFFF',a); rr(ctx,CX,CY,CW,CH,52); stroke(ctx,'#EEE7F7',2,a)
    logo_at(ctx,key,CX+96,CY+100,96,a,1.0)
    text(ctx,name,('ExtraBold',56),CX+170,CY+82,INK,a,'lm'); text(ctx,sub,('Medium',28),CX+172,CY+136,MUTED,a,'lm')
    x=CX+50; x+=text(ctx,pre,('Bold',40),x,CY+222,INK,a,'lm')+12; gtext(ctx,hi,('ExtraBold',40),x,CY+222,a,'lm')
def codebars(ctx,x,y,w,h,scroll,a,seed=3):
    rnd=random.Random(seed); cols=['#A78BFA','#F472B6','#FDBA74','#7DD3FC','#6B6480','#6B6480','#6B6480']
    ctx.save(); ctx.rectangle(x,y,w,h); ctx.clip(); yy=y+20-scroll
    for i in range(120):
        ind=rnd.choice([0,0,1,1,2,3])*34; xx=x+30+ind
        for _ in range(rnd.choice([1,2,2,3])):
            ww=rnd.uniform(50,230)
            if y-30<yy<y+h+10 and xx+ww<x+w-20: rr(ctx,xx,yy,ww,14,7); fill(ctx,rnd.choice(cols),a*0.85)
            else: rnd.choice(cols)
            xx+=ww+16
        yy+=34
    ctx.restore()
def card_pt(ctx,t,a):
    cardframe(ctx,'ponytail','Ponytail','★ 205K on GitHub','stops the','over-building',a)
    tb=wt(8,'became')-0.15; m=eio(clamp((t-tb)/0.5))
    x,y,w=CX+50,CY+290,800; h=590-(590-210)*m
    rr(ctx,x,y,w,h,26); fill(ctx,'#1A1524',a)
    if m<1:
        codebars(ctx,x,y+56,w,h-56,(t-st(7))*150,a*(1-m))
        tabs=['Calendar.tsx','DatePicker.tsx','useCalendar.ts']; tx=x+20
        for i,s in enumerate(tabs):
            p=appear(t,st(7)+0.25+i*0.22,0.3)
            if p>0: tx+=chip(ctx,s,tx,y+12,a*min(1,p)*(1-m),('Mono',20),bg='#2B2440',fg='#D8CFEE',h=40)+8
        lb='335 lines'; lw=tw(lb,('ExtraBold',30))+40; rr(ctx,x+w-lw-20,y+h-70,lw,52,26); fill(ctx,RED,a*(1-m)); text(ctx,lb,('ExtraBold',30),x+w-lw/2-20,y+h-44,'#FFFFFF',a*(1-m),'cm')
    if m>0:
        f=('MonoB',33); text(ctx,'<Input type="date"',f,x+36,y+72,'#FDBA74',a*m,'lm'); text(ctx,'  value={date} onChange={setDate} />',('Mono',30),x+36,y+132,'#E9E2F8',a*m,'lm')
        kword(ctx,'10 lines',W/2,CY+690,150,clamp((t-tb-0.2)/0.4),a)
        p=fade(t,tb+0.5,0.3); s='was 335 lines for one date picker'; f2=('SemiBold',36); sw=tw(s,f2)
        text(ctx,s,f2,W/2,CY+832,'#5C5470',a*p,'cm'); strike(ctx,W/2-sw/2+tw('was ',f2),CY+834,W/2-sw/2+tw('was 335 lines',f2),clamp((t-tb-0.7)/0.3),RED,5,a*p)
        text(ctx,"from Ponytail's README",('Medium',26),W/2,CY+900,MUTED,a*p,'cm')
def card_fd(ctx,t,a):
    cardframe(ctx,'claude','Frontend Design','by Anthropic','kills the','purple AI look',a)
    tf=wt(9,'kills')+0.25; u=clamp((t-tf)/0.5); sx=abs(math.cos(u*math.pi)); after=u>=0.5
    x,y,w,h=CX+50,CY+290,800,640
    ctx.save(); ctx.translate(x+w/2,0); ctx.scale(max(sx,0.02),1); ctx.translate(-(x+w/2),0)
    draw_shadow(ctx,x,y,w,h,26,26,0.16,a); ctx.save(); rr(ctx,x,y,w,h,26); ctx.clip()
    if not after:
        ctx.set_source(lin(x,y,x+w,y+h,[(0,'#5B5BF0'),(0.55,'#8B5CF6'),(1,'#C454E8')],a)); ctx.paint()
        text(ctx,'Welcome to Your App',('ExtraBold',58),x+w/2,y+270,'#FFFFFF',a,'cm'); text(ctx,'The all-in-one platform for everything',('Medium',27),x+w/2,y+340,'#E9E0FF',a,'cm')
        rr(ctx,x+w/2-110,y+400,220,68,34); fill(ctx,'#FFFFFF',a); text(ctx,'Get Started',('Bold',28),x+w/2,y+434,'#5B5BF0',a,'cm')
    else:
        ctx.set_source_rgba(*hexc('#F3EBDD',a)); ctx.paint()
        text(ctx,'SECOND SHELF',('Black',22),x+48,y+120,'#2A2118',a,'lm',track=4)
        text(ctx,'Old books,',('Serif',92),x+44,y+250,'#1F1810',a,'lm'); text(ctx,'new owners.',('Serif',92),x+44,y+346,'#1F1810',a,'lm')
        rr(ctx,x+48,y+470,330,74,10); fill(ctx,'#1F1810',a); text(ctx,'Browse the shelves',('SemiBold',28),x+48+165,y+507,'#F3EBDD',a,'cm')
        ax=x+w-250; ctx.new_path(); ctx.move_to(ax,y+h); ctx.line_to(ax,y+330); ctx.arc(ax+105,y+330,105,math.pi,0); ctx.line_to(ax+210,y+h); ctx.close_path(); fill(ctx,'#C8643C',a)
        circle(ctx,ax+105,y+345,62); fill(ctx,'#E9B872',a)
    rr(ctx,x,y,w,58,0); fill(ctx,'#FFFFFF' if after else '#EDEBFA',a*0.96)
    for i,c in enumerate(['#F87171','#FBBF24','#34D399']): circle(ctx,x+34+i*30,y+29,9); fill(ctx,c,a)
    ctx.restore(); ctx.restore()
    if not after: chip(ctx,'the AI default',W/2-tw('the AI default',('Bold',30))/2-20,CY+965,a,('Bold',30),bg='#EEE9F7',fg='#6B6480')
    else:
        s='looks designed'; f=('ExtraBold',32); w2=tw(s,f)+56; p=appear(t,tf+0.3,0.35)
        ctx.save(); ctx.translate(W/2,CY+993); ctx.scale(0.7+0.3*min(p,1.08),0.7+0.3*min(p,1.08)); rr(ctx,-w2/2,-34,w2,68,34); ctx.set_source(G(-w2/2,0,w2/2,0,a)); ctx.fill(); text(ctx,s,f,0,0,'#FFFFFF',a,'cm'); ctx.restore()
def card_sg(ctx,t,a):
    cardframe(ctx,'claude','Security Guidance','by Anthropic','flags','risky code',a)
    x,y,w,h=CX+50,CY+290,800,372; rr(ctx,x,y,w,h,26); fill(ctx,'#1A1524',a)
    tf=wt(10,'flags')+0.1; fl=clamp((t-tf)/0.35); f=('MonoB',33)
    L=[('// show the comment','#7C7491'),('const box = find("#comment")','#E9E2F8'),('box.innerHTML = userInput','#FFFFFF'),('save(box)','#E9E2F8')]
    for i,(s,c) in enumerate(L):
        ly=y+76+i*72
        if i==2 and fl>0:
            rr(ctx,x+16,ly-34,w-32,68,12); fill(ctx,RED,0.26*fl*a)
            lw=tw(s,f); ctx.new_path(); n=int(lw*fl/14)
            for q in range(n+1): ctx.line_to(x+40+q*14,ly+30+(5 if q%2 else -5))
            if n>0: ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,'#FF6B6B',4.5,a)
        text(ctx,s,f,x+40,ly,c,a,'lm')
    p=appear(t,tf+0.2,0.4)
    if p>0:
        wy=CY+700+(1-min(1,p))*40; al=a*min(1,p*1.5)
        rr(ctx,x,wy,w,196,26); fill(ctx,'#FEF2F2',al); rr(ctx,x,wy,w,196,26); stroke(ctx,'#FCA5A5',3,al)
        ctx.new_path(); ctx.move_to(x+62,wy+34); ctx.line_to(x+92,wy+86); ctx.line_to(x+32,wy+86); ctx.close_path(); fill(ctx,'#DC2626',al); text(ctx,'!',('Black',30),x+62,wy+67,'#FFFFFF',al,'cm')
        text(ctx,'Security warning',('ExtraBold',36),x+116,wy+62,'#B91C1C',al,'lm')
        text(ctx,'This line lets someone run their own',('Medium',30),x+36,wy+122,'#7F1D1D',al,'lm'); text(ctx,'code on your page.',('Medium',30),x+36,wy+160,'#7F1D1D',al,'lm')
        cx2=x
        for i,c in enumerate(['XSS','injection','secrets','SSRF','+25 more']):
            q=appear(t,tf+0.40+i*0.07,0.3)
            if q>0: cx2+=chip(ctx,c,cx2,CY+940,a*min(1,q),('Bold',27),bg='#F1EAFE',fg=V,sc=0.8+0.2*min(q,1.05))+12
def card_cr(ctx,t,a):
    cardframe(ctx,'claude','Code Review','by Anthropic','finds bugs','before you ship',a)
    t0=st(11)+0.2; x=CX+50; w=800
    for i,lab in enumerate(['rules','rules','bugs','history']):
        p=appear(t,t0+i*0.12,0.4); ax=x+100+i*200
        if p>0:
            logo_at(ctx,'claude',ax,CY+350-(1-min(p,1))*30,92,a*min(1,p*1.5),0.5+0.5*min(p,1.1)); text(ctx,lab,('SemiBold',24),ax,CY+424,MUTED,a*min(1,p),'cm')
    text(ctx,'4 agents, each bug scored 0 to 100',('Medium',27),W/2,CY+478,'#5C5470',a*fade(t,t0+0.6,0.3),'cm')
    tl=wt(11,'find')-0.3; rows=[(92,'Refund total is wrong'),(87,'Crashes when cart is empty'),(54,'Maybe rename this'),(31,'Extra blank line')]
    for i,(sc,s) in enumerate(rows):
        ry=CY+530+i*104+(40 if i>=2 else 0); p=appear(t,tl+i*0.2,0.35)
        if p<=0: continue
        ok=sc>=80; flt=clamp((t-tl-1.15)/0.35) if not ok else 0; al=a*min(1,p*1.5)*(1-0.62*flt); dx=(1-min(1,p))*50
        rr(ctx,x+dx,ry,w,88,22); fill(ctx,'#F7F4FB',al)
        rr(ctx,x+dx+16,ry+14,84,60,16); fill(ctx,GREEN if ok else '#B8B0C6',al); text(ctx,str(sc),('Black',32),x+dx+58,ry+44,'#FFFFFF',al,'cm')
        tw_=text(ctx,s,('SemiBold',34),x+dx+124,ry+44,INK,al,'lm')
        if not ok: strike(ctx,x+dx+124,ry+46,x+dx+124+tw_,flt,'#8A8098',4,a)
    q=fade(t,tl+0.95,0.3)
    if q>0:
        ly=CY+530+2*104+14; ctx.set_dash([10,9]); ctx.new_path(); ctx.move_to(x,ly); ctx.line_to(x+w*q,ly); stroke(ctx,V,3,a*q); ctx.set_dash([])
        s='under 80 gets filtered out'; f=('Bold',24); sw=tw(s,f)+28; rr(ctx,x+w-sw,ly-20,sw,40,20); fill(ctx,'#FFFFFF',a*q); text(ctx,s,f,x+w-sw/2,ly,V,a*q,'cm')
CARDS=[(7,card_pt),(9,card_fd),(10,card_sg),(11,card_cr)]
def scene_cards(ctx,t,a):
    for j,(si,fn) in enumerate(CARDS):
        tin=st(si); tout=st(CARDS[j+1][0]) if j+1<len(CARDS) else 1e9
        if t<tin-0.02 or t>tout+0.5: continue
        dx=(1-ease(clamp((t-tin)/0.45)))*W - ease(clamp((t-tout)/0.45))*W
        ctx.save(); ctx.translate(dx,0); fn(ctx,t,a); ctx.restore()
# ---------- CTA ----------
_OT=ctakw.text; _OW=ctakw.tw
_MAP={'Want all 7 links?':'Want the install commands?','Here are all 7 links':'All 7 plugins + install commands'}
ctakw.text=lambda ctx,s,*a,**k: _OT(ctx,_MAP.get(s,s),*a,**k)
ctakw.tw=lambda s,f,track=0: _OW(_MAP.get(s,s),f,track)
def scene_cta(ctx,u,a):
    ctx.save(); ctx.translate(0,90); ctakw.kw_scene(ctx,u,KW,7,NAME); ctx.restore()
    te,tp,td=ctakw.timeline(KW)
    for i,(key,_) in enumerate(TILES):
        p=appear(u,td+0.35+i*0.07,0.4)
        if p>0: logo_at(ctx,key,W/2-3*118+i*118,1380-(1-min(p,1))*30,92,a*min(1,p*1.5),0.5+0.5*min(p,1.1))
# ---------- captions ----------
CW_=[w for w in WT if w[3]<12]; CF=('ExtraBold',50); CL=build_lines(CW_,CF,820)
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
    tA,tB,tC,tD=st(1),st(3),st(5),st(7)
    # backgrounds
    paint(ctx,'sh_day')
    g=xf(t,tB)-xf(t,tC)            # grid for hookify
    paint(ctx,'sh_grid',g)
    nt=xf(t,tC)-clamp((t-S[5][1]+0.25)/0.7)
    paint(ctx,'sh_night',max(0,nt))
    g2=xf(t,tD)-xf(t,T_CTA)
    paint(ctx,'sh_grid',g2)
    if max(g,g2)<0.98: bokeh(ctx,t,1-max(g,g2))
    def io(t0,t1,d=0.3): return ease(clamp((t-t0)/d))*(1-ease(clamp((t-t1+0.04)/0.22)))
    def sc(fn,t0,t1):
        a=io(t0,t1)
        if a<=0.004: return
        dy=(1-ease(clamp((t-t0)/0.35)))*46-ease(clamp((t-t1+0.04)/0.22))*46
        ctx.save(); ctx.translate(0,dy); fn(ctx,t,a); ctx.restore()
    if t<tA+0.3:
        a=1-ease(clamp((t-tA+0.04)/0.22))
        if a>0.004: ctx.save(); ctx.translate(0,-ease(clamp((t-tA+0.04)/0.22))*46); scene_hook(ctx,t,a); ctx.restore()
    sc(scene_sp,tA,tB); sc(scene_hk,tB,tC); sc(scene_rl,tC,tD)
    if tD-0.05<=t<T_CTA+0.3:
        a=1-ease(clamp((t-T_CTA+0.04)/0.22))
        if a>0.004: scene_cards(ctx,t,a)
    if t>=T_CTA: scene_cta(ctx,t-T_CTA,1.0)
    header(ctx)
    if t<T_CTA: captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,'#5C5470' if (max(g,g2)>0.5 and t<T_CTA) else '#FFFFFF',0.92,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.4,0.14)),(0.05,sfx_pop(700,500,0.08,0.16))]
EV+=[(0.18+i*0.10,sfx_pop(760+i*70,560,0.07,0.12)) for i in range(7)]
EV+=[(wt(0,'free')+0.15+i*0.06,sfx_tick(0.06)) for i in range(7)]
EV+=[(wt(0,'worst')-0.1,sfx_thud(0.22))]
EV+=[(st(1),sfx_whoosh(0.45,0.16)),(st(1)+0.4,sfx_pop(900,650,0.07,0.15))]
EV+=[(st(1)+1.4+i*0.22,sfx_pop(1000+i*90,800,0.06,0.11)) for i in range(3)]
EV+=[(wt(1,'plan')-0.12,sfx_thud(0.2))]+[(wt(1,'plan')+0.33+i*0.32,sfx_tick(0.10)) for i in range(4)]
_tt=wt(2,'tests')-0.12; _d2=S[2][1]-0.45-_tt-0.4
EV+=[(_tt,sfx_thud(0.2))]+[(_tt+0.5+i*_d2/4,sfx_ding(0.09)) for i in range(4)]+[(S[2][1]-0.35,sfx_ding(0.16))]
EV+=[(st(3),sfx_whoosh(0.45,0.16)),(st(3)+0.2,sfx_type(8,0.075,0.09))]
EV+=[(wt(3,'reads')-0.05+i*0.33,sfx_pop(820+i*60,600,0.07,0.13)) for i in range(3)]
EV+=[(wt(3,'turns')-0.1+i*0.16,sfx_thud(0.16)) for i in range(3)]
EV+=[(wt(4,'once')-0.15,sfx_thud(0.26)),(wt(4,'once')+0.1,sfx_ding(0.12))]
EV+=[(st(5),sfx_whoosh(0.6,0.18))]
_n5=int((S[5][1]-S[5][0])/0.16)
EV+=[(st(5)+0.3+i*0.16,sfx_tick(0.05)) for i in range(_n5)]
EV+=[(S[5][1]-0.2,sfx_ding(0.16)),(wt(6,'overnight')-0.2,sfx_thud(0.24))]
EV+=[(st(si),sfx_whoosh(0.4,0.17)) for si,_ in CARDS]
EV+=[(st(7)+0.25+i*0.22,sfx_pop(700+i*60,520,0.06,0.10)) for i in range(3)]
EV+=[(wt(8,'became')-0.15,sfx_whoosh(0.35,0.14)),(wt(8,'became')+0.1,sfx_thud(0.24)),(wt(8,'became')+0.6,sfx_ding(0.10))]
EV+=[(wt(9,'kills')+0.25,sfx_whoosh(0.4,0.16)),(wt(9,'kills')+0.55,sfx_ding(0.12))]
EV+=[(wt(10,'flags')+0.1,sfx_pop(300,180,0.16,0.22)),(wt(10,'flags')+0.3,sfx_thud(0.2))]
EV+=[(st(11)+0.2+i*0.12,sfx_pop(840+i*80,640,0.06,0.11)) for i in range(4)]
EV+=[(wt(11,'find')-0.3+i*0.2,sfx_tick(0.09)) for i in range(4)]+[(wt(11,'find')+0.85,sfx_whoosh(0.3,0.10))]
EV+=[(T_CTA,sfx_whoosh(0.5,0.16))]+ctakw.events(KW,T_CTA)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[4]) if len(sys.argv)>4 else 0.3; ims=[still(draw,t,'/tmp/x.jpg',sc_) for t in ts]
        n=min(len(ims),8); S2=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'white')
        for i,im in enumerate(ims): S2.paste(im,((i%n)*im.width,(i//n)*im.height))
        S2.save(sys.argv[3],quality=82)
    elif m=='audio': mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('audio',DUR)
    elif m=='dur': print(DUR, int(round(DUR*30)))
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
