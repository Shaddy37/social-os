# Showcase world, countdown cut (list reel, spec driven): "N free repos that ...", ranked N to 1 by GitHub stars.
# Same glass look as showcase.py / showcase2.py (reels 172, 176). Built for watch time: number 1 stays locked on a rank rail until the end.
# Needs specs/sc_<name>.py (KW, SENT, HOOK, TOOLS, REPL), WORK/<name>_segs.json (from engine/align.py), WORK/<name>_vo.wav, ASSETS (bg_src.png, gh/<owner>.png, logo/*.svg, logo/claude.png).
import os, sys, json, math, random, io, re, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'specs'))
from common import *
import common, ctakw
_S=common._S
NAME=os.environ.get('REEL','plan'); WORK=os.environ.get('REEL_WORK','/home/user/b6/'+NAME+'/work'); AS=os.environ.get('ASSETS','/home/user/b6/'+NAME+'/assets')
SP=importlib.import_module('sc_'+NAME); KW=SP.KW; TOOLS=SP.TOOLS; NT=len(TOOLS); HK=SP.HOOK; REPL=getattr(SP,'REPL',{})
SG=json.load(open(f'{WORK}/{NAME}_segs.json')); NC=len(SG)-1; assert len(SG)==len(SP.SENT),(len(SG),len(SP.SENT))
S=[(g['t0'],g['t1']) for g in SG]
def wtimes(g):
    ws=g['text'].split(); wts=[len(re.sub(r'[^A-Za-z0-9]','',w))+2.5 for w in ws]; cum=[0]
    for w in wts: cum.append(cum[-1]+w)
    anc=[(0,g['t0'])]+[tuple(a) for a in g.get('anc',[])]+[(len(ws),g['t1'])]; out=[]
    for (i0,ta),(i1,tb) in zip(anc,anc[1:]):
        tot=max(1e-6,cum[i1]-cum[i0])
        for i in range(i0,i1): out.append((ta+(tb-ta)*(cum[i]-cum[i0])/tot,ta+(tb-ta)*(cum[i+1]-cum[i0])/tot,ws[i]))
    return out
WT=[]
for si,g in enumerate(SG): WT+=[(a,b,w,si) for a,b,w in wtimes(g)]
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
import demokit as DK
DK.AV[0]=lambda ctx,key,cx,cy,d,a=1.0: logo_at(ctx,key,cx,cy,d,a,1.0,ring=False)
BRC={'reddit':'#FF4500','youtube':'#FF0000','github':'#181717','tiktok':'#000000','instagram':'#DD2A7B','react':'#149ECA','claude':'#D97757'}
DK.TILE[0]=lambda ctx,name,cx,cy,s,a=1.0: mlogo(ctx,name,name.capitalize(),BRC.get(name,INK),cx,cy,s,a)
TS=[st(T_['seg']) for T_ in TOOLS]; TE=TS[1:]+[T_CTA]
def lockg(ctx,cx,cy,s,col,a=1.0): DK.lock(ctx,cx,cy,s,col,a)
# ---------- hook: the number, the promise, and a locked number 1 ----------
def tile_xy(i):
    n1=(NT+1)//2; row=0 if i<n1 else 1; n=n1 if row==0 else NT-n1; j=i if row==0 else i-n1; sz=196; gap=28
    return W/2-(n*sz+(n-1)*gap)/2+j*(sz+gap),990+row*(sz+gap),sz
def scene_hook(ctx,t,a):
    ctx.new_path(); ctx.arc(W/2,980,600,math.pi*1.08,math.pi*1.92); ctx.set_source(G(0,0,W,0,0.55*a)); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(W/2,980,640,math.pi*1.12,math.pi*1.88); stroke(ctx,'#FFFFFF',3,0.55*a)
    e=appear(t,-0.30,0.45); by=290+10*math.sin(t*2.2)
    circle(ctx,W/2,by,96*max(e,0.01)); ctx.set_source(rad(W/2,by,20,150,[(0,'#FFFFFF',0.55*a),(1,'#FFFFFF',0)])); ctx.fill()
    logo_at(ctx,'claude',W/2,by,140,a,0.4+0.6*e)
    if HK.get('pre'): text(ctx,HK['pre'],('Bold',44),W/2,430,INK,a*0.9,'cm')
    e1=appear(t,-0.22,0.4); f=('Black',112); f7=('Black',170); w7=tw(HK['num'],f7); wr=tw(HK['big'],f); tot=w7+70+wr; x0=W/2-tot/2; y=572
    ctx.save(); ctx.translate(W/2,y); ctx.scale(0.8+0.2*e1,0.8+0.2*e1); ctx.translate(-W/2,-y)
    kword(ctx,HK['num'],x0+w7/2,y,170,max(e1,0.01),a); text(ctx,HK['big'],f,x0+w7+70,y+6,INK,a*min(1,e1),'lm'); ctx.restore()
    e2=appear(t,wt(*HK['midw'])-0.1,0.4)
    if e2>0: text(ctx,HK['mid'],('Bold',56),W/2,718+(1-e2)*20,INK,a*min(1,e2)*0.92,'cm')
    e3=clamp((t-wt(*HK['keyw'])+0.1)/0.4); kword(ctx,HK['key'],W/2,840,autok(HK['key'],900,116),e3,a)
    tt=wt(*HK['teasew'])-0.15
    for i,T_ in enumerate(TOOLS):
        x,y,sz=tile_xy(i); p=appear(t,0.18+i*0.10,0.45)
        if p<=0: continue
        dy=(1-min(1,p))*50+5*math.sin(t*1.6+i); al=a*min(1,p*1.5); top=(i==NT-1)
        if top and t>tt: dy+=0; x+=10*math.exp(-5*(t-tt))*math.sin(40*(t-tt))
        glass(ctx,x,y+dy,sz,sz,44,al,False,0.62)
        if top:
            circle(ctx,x+sz/2,y+dy+84,52); ctx.set_source(G(x+sz/2-52,0,x+sz/2+52,0,al)); ctx.fill(); lockg(ctx,x+sz/2,y+dy+88,44,'#FFFFFF',al)
            text(ctx,'number 1',('Bold',24),x+sz/2,y+dy+162,INK,al,'cm'); q=appear(t,tt,0.4)
            if q>0:
                s_='★ '+HK['tease']; w_=tw(s_,('ExtraBold',30))+40; ctx.save(); ctx.translate(x+sz/2,y+dy-6); ctx.rotate(-0.06); ctx.scale(0.5+0.5*min(q,1.12),0.5+0.5*min(q,1.12)); draw_shadow(ctx,-w_/2,-30,w_,60,30,16,0.25,al); rr(ctx,-w_/2,-30,w_,60,30); fill(ctx,INK,al); text(ctx,s_,('ExtraBold',30),0,0,'#FFFFFF',al,'cm'); ctx.restore()
        else:
            logo_at(ctx,T_['key'],x+sz/2,y+dy+82,96,al,1.0); nm=T_.get('short',T_['name']); fs=24 if tw(nm,('SemiBold',24))<sz-20 else 20
            if tw(nm,('SemiBold',fs))>sz-12: fs=17
            text(ctx,nm,('SemiBold',fs),x+sz/2,y+dy+162,INK,al,'cm'); q=appear(t,wt(*HK['freew'])+0.15+i*0.06,0.35)
            if q>0: ctx.save(); ctx.translate(x+sz-22,y+dy+16); ctx.scale(q,q); rr(ctx,-40,-24,80,48,24); fill(ctx,INK,al); text(ctx,'$0',('ExtraBold',26),0,0,'#FFFFFF',al,'cm'); ctx.restore()
# ---------- rank badge + rank rail (number 1 stays locked until its turn) ----------
def rbadge(ctx,rank,key,name,sub,cy,a=1.0):
    if a<=0.01: return
    f1=('ExtraBold',40); f2=('Medium',28); fr=('Black',38); w1=tw(name,f1); w2=tw(sub,f2); rw=tw(f'#{rank}',fr)+38
    w=10+rw+14+60+16+w1+18+w2+34; h=84; k=min(1.0,1000/w); ctx.save(); ctx.translate(W/2,cy); ctx.scale(k,k); x=-w/2; y=-h/2
    draw_shadow(ctx,x,y,w,h,h/2,22,0.14,a); rr(ctx,x,y,w,h,h/2); fill(ctx,'#FFFFFF',0.96*a)
    rr(ctx,x+10,y+10,rw,h-20,(h-20)/2); ctx.set_source(G(x+10,0,x+10+rw,0,a)); ctx.fill(); text(ctx,f'#{rank}',fr,x+10+rw/2,0,'#FFFFFF',a,'cm')
    logo_at(ctx,key,x+10+rw+14+30,0,60,a,1.0,ring=False); xx=x+10+rw+14+60+16; text(ctx,name,f1,xx,0,INK,a,'lm'); text(ctx,sub,f2,xx+w1+18,2,MUTED,a,'lm'); ctx.restore()
RY=1296
def rail(ctx,t,a=1.0):
    if a<=0.01: return
    d=88; d1=118; gap=22; tot=(NT-1)*d+d1+(NT-1)*gap; x=W/2-tot/2; cur=-1
    for k in range(NT):
        if t>=TS[k]: cur=k
    draw_shadow(ctx,x-34,RY-84,tot+68,168,84,26,0.14,a); rr(ctx,x-34,RY-84,tot+68,168,84); fill(ctx,'#FFFFFF',0.80*a); rr(ctx,x-34,RY-84,tot+68,168,84); stroke(ctx,'#FFFFFF',2.5,0.9*a)
    for k,T_ in enumerate(TOOLS):
        top=(k==NT-1); dd=d1 if top else d; cx=x+dd/2; rank=NT-k; tr=TS[k]+0.3; shown=t>=tr; on=(k==cur)
        circle(ctx,cx,RY,dd/2); fill(ctx,'#F1EAFE' if not shown else '#FFFFFF',a)
        if shown:
            p=appear(t,tr,0.4); logo_at(ctx,T_['key'],cx,RY,dd-8,a*min(1,p*1.5),0.6+0.4*min(p,1.08),ring=False)
            rr(ctx,cx+dd/2-34,RY+dd/2-30,46,32,16); fill(ctx,INK,a); text(ctx,f'#{rank}',('ExtraBold',20),cx+dd/2-11,RY+dd/2-14,'#FFFFFF',a,'cm')
        elif top:
            circle(ctx,cx,RY,dd/2); ctx.set_source(G(cx-dd/2,0,cx+dd/2,0,a)); ctx.fill(); k_=1+0.05*math.sin(t*4); lockg(ctx,cx,RY+2,40*k_,'#FFFFFF',a)
            rr(ctx,cx+dd/2-34,RY+dd/2-30,46,32,16); fill(ctx,INK,a); text(ctx,'#1',('ExtraBold',20),cx+dd/2-11,RY+dd/2-14,'#FFFFFF',a,'cm')
        else: text(ctx,f'#{rank}',('Black',32),cx,RY,'#B3AAC2',a,'cm')
        if on: circle(ctx,cx,RY,dd/2+5); ctx.set_source(G(cx-dd/2,0,cx+dd/2,0,a)); ctx.set_line_width(6); ctx.stroke()
        x+=dd+gap
def mk_scene(k):
    T_=TOOLS[k]; s0=T_['seg']; rank=NT-k
    def fn(ctx,t,a):
        rbadge(ctx,rank,T_['key'],T_['name'],'★ '+T_['stars'],200,a)
        tkw=(wt(s0,T_['kww'])-0.12) if T_.get('kww') else st(s0)+0.5
        kword(ctx,T_['kw'],W/2,372,autok(T_['kw'],900,128),clamp((t-tkw)/0.4),a)
        DK.DEMOS[T_['demo']](ctx,t,a,st(s0)+0.15,TE[k]-0.3,T_.get('col',V),80,490,T_['P'])
    return fn
SCN=[mk_scene(k) for k in range(NT)]
# ---------- CTA ----------
_OT=ctakw.text; _OW=ctakw.tw
_MAP={f'Want all {NT} links?':SP.CTA[0],f'Here are all {NT} links':SP.CTA[1]}
ctakw.text=lambda ctx,s,*a,**k: _OT(ctx,_MAP.get(s,s),*a,**k)
ctakw.tw=lambda s,f,track=0: _OW(_MAP.get(s,s),f,track)
def scene_cta(ctx,u,a):
    ctx.save(); ctx.translate(0,90); ctakw.kw_scene(ctx,u,KW,NT,NAME); ctx.restore()
    te,tp,td=ctakw.timeline(KW)
    for i,T_ in enumerate(TOOLS):
        p=appear(u,td+0.35+i*0.07,0.4)
        if p>0: logo_at(ctx,T_['key'],W/2-(NT-1)/2*118+i*118,1380-(1-min(p,1))*30,92,a*min(1,p*1.5),0.5+0.5*min(p,1.1))
# ---------- captions ----------
def disp(tok):
    m=re.match(r"^([A-Za-z0-9_']+)(.*)$",tok)
    if not m: return tok.replace('_',' ')
    return REPL.get(m.group(1),m.group(1).replace('_',' '))+m.group(2)
CW_=[(a,b,disp(w),si) for a,b,w,si in WT if si<NC]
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
    bgs(); paint(ctx,'sh_day'); g=0.0
    for k,T_ in enumerate(TOOLS):
        if T_.get('bg')=='grid': g+=max(0,xf(t,TS[k])-xf(t,TE[k]))
    g=min(1.0,g); paint(ctx,'sh_grid',g)
    if g<0.98: bokeh(ctx,t,1-g)
    def io_(t0,t1,d=0.3): return ease(clamp((t-t0)/d))*(1-ease(clamp((t-t1+0.04)/0.22)))
    def sc(fn,t0,t1):
        a=io_(t0,t1)
        if a<=0.004: return
        dy=(1-ease(clamp((t-t0)/0.35)))*46-ease(clamp((t-t1+0.04)/0.22))*46
        ctx.save(); ctx.translate(0,dy); fn(ctx,t,a); ctx.restore()
    if t<TS[0]+0.3:
        a=1-ease(clamp((t-TS[0]+0.04)/0.22))
        if a>0.004: ctx.save(); ctx.translate(0,-ease(clamp((t-TS[0]+0.04)/0.22))*46); scene_hook(ctx,t,a); ctx.restore()
    for k in range(NT): sc(SCN[k],TS[k],TE[k])
    if t>=T_CTA: scene_cta(ctx,t-T_CTA,1.0)
    header(ctx)
    if t<T_CTA: rail(ctx,t,ease(clamp((t-TS[0])/0.3))*(1-ease(clamp((t-T_CTA+0.25)/0.2)))); captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,'#5C5470' if (g>0.5 and t<T_CTA) else '#FFFFFF',0.92,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.4,0.14)),(0.05,sfx_pop(700,500,0.08,0.16))]
EV+=[(0.18+i*0.10,sfx_pop(760+i*70,560,0.07,0.12)) for i in range(NT)]
EV+=[(wt(*HK['freew'])+0.15+i*0.06,sfx_tick(0.06)) for i in range(NT-1)]+[(wt(*HK['keyw'])-0.1,sfx_thud(0.22)),(wt(*HK['teasew'])-0.15,sfx_thud(0.24)),(wt(*HK['teasew']),sfx_ding(0.13))]
for k,T_ in enumerate(TOOLS):
    s0=T_['seg']; a_=st(s0)+0.15; b_=TE[k]-0.3; D_=b_-a_
    EV+=[(TS[k],sfx_whoosh(0.45,0.16)),(TS[k]+0.3,sfx_pop(900,640,0.06,0.13)),((wt(s0,T_['kww'])-0.12) if T_.get('kww') else TS[k]+0.5,sfx_thud(0.2))]
    EV+=[(a_+D_*f_,sfx_pop(720+j*80,560,0.06,0.11)) for j,f_ in enumerate(T_.get('pops',(0.25,0.42,0.6)))]+[(a_+D_*T_.get('ding',0.85),sfx_ding(0.13))]
    if k==NT-1: EV+=[(TS[k]+0.3,sfx_ding(0.16)),(TS[k]+0.42,sfx_ding(0.12))]
EV+=[(T_CTA,sfx_whoosh(0.5,0.16))]+ctakw.events(KW,T_CTA)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[4]) if len(sys.argv)>4 else 0.3; ims=[still(draw,t,'/tmp/x_'+NAME+'.jpg',sc_) for t in ts]
        n=min(len(ims),int(sys.argv[5]) if len(sys.argv)>5 else 8); S2=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'white')
        for i,im in enumerate(ims): S2.paste(im,((i%n)*im.width,(i//n)*im.height))
        S2.save(sys.argv[3],quality=84)
    elif m=='audio': mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('audio',DUR)
    elif m=='dur': print(DUR, int(round(DUR*30)))
    elif m=='times':
        for i in range(len(SG)): print(i,round(S[i][0],2),round(S[i][1],2),SG[i]['text'])
        print('scenes',[round(x,2) for x in TS],round(T_CTA,2))
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
