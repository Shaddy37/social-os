# Agent map world, spec driven (story reel): "Build these six agents once". Same look as agents6.py (reel 175): light grid system map,
# a camera that flies into each agent card, then a mini demo of what that agent does, outlined captions at the bottom.
# Needs specs/mp_<name>.py (KW, SENT, PH, AG, MAP, STICK, FIN, FINAL, CTA), WORK/<name>_segs.json (from engine/align.py), WORK/<name>_vo.wav, ASSETS (logo/, gh/, fonts/).
import os, sys, json, math, random, re, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'specs'))
from common import *
import common, gfx
_S=common._S
NAME=os.environ.get('REEL','merge'); WORK=os.environ.get('REEL_WORK','/home/user/b6/'+NAME+'/work'); AS=os.environ.get('ASSETS','/home/user/b6/'+NAME+'/assets')
SP=importlib.import_module('mp_'+NAME); KW=SP.KW; AG=SP.AG; PH=SP.PH; MT=SP.MAP; H0=SP.H0; NA=len(AG); assert NA==6
BG='#F5F4F9'; INK='#16131F'; MUT='#6E6A80'; DIM='#A8A4B8'; LINE='#E2DFEC'; WHITE='#FFFFFF'; GRN='#16A34A'; RD='#EF4444'; AMB='#F59E0B'; TERRA='#D97757'
_of=gfx.font
_FM={'JB':('JetBrainsMono-wght.ttf',700),'JBR':('JetBrainsMono-wght.ttf',450)}
def _font(w,s):
    k=(w,s)
    if k in gfx._F: return gfx._F[k]
    if w in _FM:
        fn,wg=_FM[w]; fo=ImageFont.truetype(f'{AS}/fonts/{fn}',s)
        try: fo.set_variation_by_axes([wg])
        except Exception: pass
        gfx._F[k]=fo; return fo
    return _of(w,s)
gfx.font=_font
SG=json.load(open(f'{WORK}/{NAME}_segs.json')); assert len(SG)==len(PH),(len(SG),len(PH))
P=[(g['t0'],g['t1']) for g in SG]
def wtimes(g):
    ws=g['text'].split(); wts=[len(re.sub(r'[^A-Za-z0-9]','',w))+2.5 for w in ws]; cum=[0]
    for w in wts: cum.append(cum[-1]+w)
    anc=[(0,g['t0'])]+[tuple(a) for a in g.get('anc',[])]+[(len(ws),g['t1'])]; out=[]
    for (i0,ta),(i1,tb) in zip(anc,anc[1:]):
        tot=max(1e-6,cum[i1]-cum[i0])
        for i in range(i0,i1): out.append((ta+(tb-ta)*(cum[i]-cum[i0])/tot,ta+(tb-ta)*(cum[i+1]-cum[i0])/tot,ws[i]))
    return out
CAP=[]; WORDS=[]
for i,spec in enumerate(PH):
    wtm=wtimes(SG[i]); chunks=[]; k=0; ws=[]
    for ch in spec.split(' | '):
        items=[]
        for m in re.finditer(r'\[([^\]]+)\]|(\S+)',ch):
            raw=m.group(1) or m.group(2); assert k<len(wtm),(i,raw); items.append(dict(txt=raw,hl=m.group(1) is not None,t=wtm[k][0]))
            for w in raw.split(' '): ws.append((re.sub(r'[^a-z0-9]','',w.lower()),wtm[k][0])); k+=1
        chunks.append(items)
    assert k==len(wtm),(i,k,len(wtm)); CAP.append(chunks); WORDS.append(ws)
def wd(i,key,k=0):
    n=0
    for w,t in WORDS[i]:
        if w.startswith(key.lower()):
            if n==k: return t
            n+=1
    raise KeyError((i,key))
def c(i): return P[i][0]-0.10
CTAI=len(PH)-1; SK=[H0+k for k in range(NA)]; F0=SK[-1]+1
DUR=round(P[CTAI][1]+1.9,2)
# ---------- small helpers ----------
def pop(t,t0,d=0.4): return spring((t-t0)/d) if t>t0 else 0.0
def fin(t,t0,d=0.2): return clamp((t-t0)/d)
def at(ctx,cx,cy,sc): ctx.translate(cx,cy); ctx.scale(sc,sc); ctx.translate(-cx,-cy)
ZQ=[1]
def mtext(ctx,s,f,x,y,col=INK,a=1.0,anchor='lt'):
    q=ZQ[0]; sf=txt(s,(f[0],max(6,int(round(f[1]*q)))),col); w=sf.get_width()/q; h=sf.get_height()/q
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    ctx.save(); ctx.translate(x,y); ctx.scale(1/q,1/q); ctx.set_source_surface(sf,0,0); ctx.paint_with_alpha(clamp(a)); ctx.restore(); return w
def mtw(s,f): return txt(s,(f[0],int(round(f[1]*3))),'#FFFFFF').get_width()/3
def scard(ctx,x,y,w,h,r=28,a=1.0,fc=WHITE,lc=LINE,lw=2.5,sh=True,blur=34,al=0.14):
    if sh: draw_shadow(ctx,x,y,w,h,r,blur,al,a)
    rr(ctx,x,y,w,h,r); fill(ctx,fc,a)
    if lc: rr(ctx,x,y,w,h,r); stroke(ctx,lc,lw,a)
def tick(ctx,cx,cy,r,col=GRN,a=1.0,p=1.0,solid=False):
    circle(ctx,cx,cy,r); fill(ctx,col,a if solid else a*0.16)
    if not solid: circle(ctx,cx,cy,r); stroke(ctx,col,max(1.5,r*0.14),a)
    if p>0:
        pts=[(cx-r*0.42,cy+r*0.02),(cx-r*0.1,cy+r*0.34),(cx+r*0.46,cy-r*0.3)]; ctx.new_path(); ctx.move_to(*pts[0])
        if p<0.5: q=p/0.5; ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*q,pts[0][1]+(pts[1][1]-pts[0][1])*q)
        else: ctx.line_to(*pts[1]); q=(p-0.5)/0.5; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q,pts[1][1]+(pts[2][1]-pts[1][1])*q)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke(ctx,'#FFFFFF' if solid else col,r*0.24,a)
def bar(ctx,x,y,w,h,col=LINE,a=1.0): rr(ctx,x,y,max(w,0.5),h,h/2); fill(ctx,col,a)
def gfill(ctx,x0,x1,a=1.0): ctx.set_source(G(x0,0,x1,0,a)); ctx.fill()
def chip(ctx,s,cx,cy,a=1.0,f=('JB',26),fg=INK,bg=WHITE,lc=LINE,h=56,grad=False,sc=1.0,sh=False):
    w=tw(s,f)+44; x=cx-w/2; ctx.save(); at(ctx,cx,cy,sc)
    if sh: draw_shadow(ctx,x,cy-h/2,w,h,h/2,20,0.14,a)
    rr(ctx,x,cy-h/2,w,h,h/2)
    if grad: gfill(ctx,x,x+w,a)
    else:
        fill(ctx,bg,a)
        if lc: rr(ctx,x,cy-h/2,w,h,h/2); stroke(ctx,lc,2,a)
    text(ctx,s,f,cx,cy,'#FFFFFF' if grad else fg,a,'cm'); ctx.restore(); return w
def typed(s,t,t0,t1): return s[:int(clamp((t-t0)/max(0.05,t1-t0))*len(s)+0.5)]
def arrow(ctx,x0,y0,x1,y1,col,lw=3,a=1.0,hs=9):
    ctx.new_path(); ctx.move_to(x0,y0); ctx.line_to(x1,y1); stroke(ctx,col,lw,a); an=math.atan2(y1-y0,x1-x0)
    ctx.new_path(); ctx.move_to(x1,y1); ctx.line_to(x1-hs*math.cos(an-0.5),y1-hs*math.sin(an-0.5)); ctx.line_to(x1-hs*math.cos(an+0.5),y1-hs*math.sin(an+0.5)); ctx.close_path(); fill(ctx,col,a)
def dline(ctx,pts,col='#C9C5D6',lw=2,a=1.0,dash=(5,5)):
    ctx.set_dash(list(dash)); line(ctx,pts); stroke(ctx,col,lw,a); ctx.set_dash([])
BOT=["..X.....X..","...X...X...",".XXXXXXXXX.",".XXXXXXXXX.",".XX.XXX.XX.",".XXXXXXXXX.","XXXXXXXXXXX",".XXXXXXXXX.",".XX.X.X.XX."]
def bot(ctx,cx,cy,px,col,a=1.0,blink=False):
    x0=cx-5.5*px; y0=cy-4.5*px; ctx.new_path()
    for r,row in enumerate(BOT):
        for q,ch in enumerate(row):
            if ch=='X': ctx.rectangle(x0+q*px,y0+r*px,px*1.03,px*1.03)
    fill(ctx,col,a); ctx.new_path()
    for q in (3,7): ctx.rectangle(x0+q*px,y0+4*px+(px*0.4 if blink else 0),px*1.03,px*(0.25 if blink else 1.03))
    fill(ctx,'#FFFFFF',a)
BR={'reddit':'#FF4500','youtube':'#FF0000','x':'#000000','tiktok':'#000000','linkedin':'#0A66C2','facebook':'#0866FF','threads':'#000000','pinterest':'#BD081C','github':'#181717','ycombinator':'#F0652F','html5':'#E34F26','claude':'#D97757','ffmpeg':'#007808','openai':'#000000'}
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
def ptile(ctx,name,cx,cy,s,a=1.0):
    x=cx-s/2; y=cy-s/2; rr(ctx,x,y,s,s,s*0.25)
    if name=='instagram': ctx.set_source(lin(x,y+s,x+s,y,[(0,'#F58529'),(0.5,'#DD2A7B'),(1,'#8134AF')],a)); ctx.fill()
    else: fill(ctx,BR.get(name,INK),a)
    g=glyph(name)
    if g is not None: k=s*0.58/256; ctx.save(); ctx.translate(cx,cy); ctx.scale(k,k); ctx.set_source_surface(g,-128,-128); ctx.paint_with_alpha(clamp(a)); ctx.restore()
    else:
        sf=txt(name[:2].capitalize() if name!='x' else 'X',('ExtraBold',120),'#FFFFFF'); k=s*0.5/sf.get_height()
        ctx.save(); ctx.translate(cx,cy); ctx.scale(k,k); ctx.set_source_surface(sf,-sf.get_width()/2,-sf.get_height()/2); ctx.paint_with_alpha(clamp(a)); ctx.restore()
def av(ctx,owner,cx,cy,d,a=1.0,col=INK):
    k=('av',owner)
    if k not in _S:
        p=f'{AS}/gh/{owner}.png'
        if os.path.exists(p):
            im=Image.open(p).convert('RGBA'); bgim=Image.new('RGBA',im.size,(255,255,255,255)); bgim.alpha_composite(im); im=bgim.convert('RGB').resize((240,240),Image.LANCZOS)
            m=Image.new('L',(240,240),0); ImageDraw.Draw(m).ellipse((0,0,239,239),fill=255); im.putalpha(m); _S[k]=surf_from_pil(im)
        else: _S[k]=None
    sf=_S[k]
    if sf is not None: ctx.save(); ctx.translate(cx,cy); ctx.scale(d/240,d/240); ctx.set_source_surface(sf,-120,-120); ctx.paint_with_alpha(clamp(a)); ctx.restore()
    else: circle(ctx,cx,cy,d/2); fill(ctx,col,a)
    circle(ctx,cx,cy,d/2); stroke(ctx,LINE,2,a)
def kfmt(v): return f'{v/1000:.1f}K' if v<1e6 else f'{v/1e6:.1f}M'
def ell(ctx,cx,cy,rx,ry,a0=0.0,a1=2*math.pi): ctx.save(); ctx.translate(cx,cy); ctx.scale(rx,ry); ctx.arc(0,0,1,a0,a1); ctx.restore()
def person(ctx,cx,cy,r,col,a=1.0):
    circle(ctx,cx,cy,r); fill(ctx,col,a); ctx.save(); circle(ctx,cx,cy,r); ctx.clip(); circle(ctx,cx,cy-r*0.2,r*0.32); fill(ctx,'#FFFFFF',a); circle(ctx,cx,cy+r*0.85,r*0.62); fill(ctx,'#FFFFFF',a); ctx.restore()
def flame(ctx,cx,cy,s,a=1.0):
    for k,col in ((1.0,'#F97316'),(0.55,'#FDE047')):
        q=s*k; y=cy+s*(1-k)*0.8; ctx.new_path(); ctx.move_to(cx,y-q); ctx.curve_to(cx+q*0.95,y-q*0.2,cx+q*0.75,y+q*0.9,cx,y+q*0.9); ctx.curve_to(cx-q*0.75,y+q*0.9,cx-q*0.95,y-q*0.05,cx-q*0.3,y-q*0.4); ctx.curve_to(cx-q*0.1,y-q*0.1,cx+q*0.05,y-q*0.55,cx,y-q); fill(ctx,col,a)
import demokit as DK
DK.AV[0]=lambda ctx,key,cx,cy,d,a=1.0: (ptile(ctx,'claude',cx,cy,d,a) if key=='claude' else av(ctx,key,cx,cy,d,a))
DK.TILE[0]=lambda ctx,name,cx,cy,s,a=1.0: ptile(ctx,name,cx,cy,s,a)
BR.update({'git':'#F05032','react':'#149ECA','markdown':'#16131F','googlechrome':'#4285F4','lighthouse':'#F44B21'})
# ---------- the map (1080 x 1920 map space, pre-rendered at 3x) ----------
CXS=[60,390,720]; CYS=[630,980]; CW,CHT=300,310
def cpos(k): return CXS[k%3],CYS[k//3]
def cc(k): x,y=cpos(k); return (x+CW/2,y+CHT/2+20)
def poolx(i): return 140+i*160
def draw_map(c):
    c.rectangle(0,0,1080,1920); fill(c,BG)
    for yy in range(15,1920,30):
        for xx in range(15,1080,30): c.rectangle(xx-1.2,yy-1.2,2.4,2.4)
    fill(c,'#DAD6E6')
    mtext(c,MT['top'],('JB',11),60,54,MUT)
    for i,n in enumerate(MT['tiles']): ptile(c,n,80+i*52,104,40)
    rr(c,770,84,250,40,20); fill(c,WHITE); rr(c,770,84,250,40,20); stroke(c,LINE,1.5)
    scard(c,60,150,960,236,20,lw=1.5); mtext(c,'AGENT POOL',('JB',11),80,164,MUT)
    for i,A in enumerate(AG):
        mtext(c,A['short'],('Bold',15),poolx(i),306,INK,1,'cm'); mtext(c,A.get('tshort',A['tool']),('JBR',10),poolx(i),326,MUT,1,'cm')
        dline(c,[(poolx(i),386),(poolx(i),410)])
    dline(c,[(140,410),(940,410)]); dline(c,[(540,410),(540,440)])
    for x0,key in ((60,'left'),(800,'right')):
        scard(c,x0,440,220,92,18,lw=1.5); mtext(c,MT[key][0],('JB',10),x0+16,452,MUT); mtext(c,MT[key][1],('Bold',19),x0+16,470,INK); mtext(c,MT[key][2],('Regular',11.5),x0+16,500,MUT)
    dline(c,[(280,486),(300,486)]); dline(c,[(780,486),(800,486)])
    draw_shadow(c,300,440,480,92,24,30,0.22); rr(c,300,440,480,92,24); fill(c,INK)
    ptile(c,'claude',352,486,54); mtext(c,MT['node'][0],('Bold',25),394,458,WHITE); mtext(c,MT['node'][1],('JBR',12.5),394,496,'#B9B3C7')
    for i in range(3): circle(c,716+i*18,486,5); fill(c,'#4ADE80')
    dline(c,[(540,532),(540,596)]); dline(c,[(210,596),(870,596)])
    for x in (210,540,870): dline(c,[(x,596),(x,630)])
    for y in (785,1135):
        for x in (360,690): arrow(c,x+4,y,x+27,y,'#B8B3C9',2.5,1,7)
    dline(c,[(870,940),(870,960),(210,960),(210,980)])
    dline(c,[(540,1290),(540,1310)]); dline(c,[(292,1310),(787,1310)]); dline(c,[(292,1310),(292,1330)]); dline(c,[(787,1310),(787,1330)])
    for k,A in enumerate(AG):
        x,y=cpos(k); scard(c,x,y,CW,CHT,20,lc=A['col'],lw=2.5)
        rr(c,x+16,y+16,48,48,12); fill(c,A['col'],0.12); bot(c,x+40,y+40,3.2,A['col'])
        mtext(c,A['name'],('Bold',20 if len(A['name'])<14 else 18 if len(A['name'])<19 else 15.5),x+76,y+16,INK); mtext(c,'5 jobs · runs on '+A.get('tshort',A['tool']),('JBR',10.5),x+76,y+46,MUT)
        c.new_path(); c.move_to(x+16,y+78); c.line_to(x+CW-16,y+78); stroke(c,LINE,1.5)
        for j,jn in enumerate(A['jobs']):
            ry=y+92+j*42; rr(c,x+14,ry,CW-28,34,10); fill(c,A['col'],0.05)
            rr(c,x+24,ry+10,14,14,4); fill(c,A['col'],0.85); mtext(c,jn,('SemiBold',14.5 if len(jn)<19 else 12.5),x+50,ry+17,INK,1,'lm'); bar(c,x+218,ry+13,58,8,LINE)
    scard(c,60,1330,465,200,20,lw=1.5); mtext(c,MT['app'][0],('JB',11),80,1346,MUT)
    rr(c,80,1374,74,132,12); c.set_source(G(80,1374,154,1506)); c.fill()
    for i in range(3): bar(c,96,1404+i*24,42-(12 if i==2 else 0),8,WHITE,0.9)
    mtext(c,MT['app'][1],('Bold',21),174,1374,INK); mtext(c,MT['app'][2],('Regular',12.5),174,1404,MUT)
    rr(c,316,1444,96,46,12); fill(c,'#EFEDF5'); mtext(c,'View',('SemiBold',15),364,1467,MUT,1,'cm')
    scard(c,555,1330,465,200,20,lw=1.5); mtext(c,MT['sched'][0],('JB',11),575,1346,MUT)
    for i,A in enumerate(AG): rr(c,607+i*72-25,1383,50,50,12); fill(c,A['col'],0.14); bot(c,607+i*72,1408,3.0,A['col'])
    bar(c,579,1458,417,10,LINE)
    rr(c,60,1570,300,220,20); fill(c,INK)
    for i,cc_ in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(c,82+i*16,1590,5); fill(c,cc_)
    for i,s in enumerate(MT['term']): mtext(c,s,('JBR',12.5),80,1612+i*27,'#B9B3C7' if i==0 else '#FDBA74' if i==len(MT['term'])-1 else '#4ADE80')
    scard(c,390,1570,300,220,20,lw=1.5); mtext(c,MT['cal'],('JB',11),410,1586,MUT); rng=random.Random(7)
    for r in range(4):
        for q in range(7): rr(c,412+q*38,1616+r*40,30,30,7); fill(c,M,[0.10,0.28,0.5,0.8][rng.randrange(4)])
    scard(c,720,1570,300,220,20,lw=1.5); mtext(c,MT['out'],('JB',11),740,1586,MUT)
    for i in range(8):
        hh=26+i*17+rng.randrange(0,14); rr(c,744+i*32,1770-hh,22,hh,6); c.set_source(G(744,1770-hh,744,1770)); c.fill()
    mtext(c,MT['foot'],('JB',12),540,1838,DIM,1,'cm')
def build_map():
    if 'map' in _S: return
    S=3; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080*S,1920*S); c=cairo.Context(s); c.scale(S,S); ZQ[0]=3; draw_map(c); s.flush()
    arr=np.frombuffer(s.get_data(),np.uint8).reshape(1920*S,1080*S,4)[...,[2,1,0,3]].copy(); im=Image.fromarray(arr,'RGBA')
    _S['map']={3:s,2:surf_from_pil(im.resize((2160,3840),Image.LANCZOS)),1:surf_from_pil(im.resize((1080,1920),Image.LANCZOS))}
    d=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(d); c.rectangle(0,0,W,H); fill(c,'#F7F6FB')
    for k in range(-30,60):
        c.new_path(); c.move_to(0,k*96); c.line_to(W,k*96+W*0.5); c.move_to(0,k*96); c.line_to(W,k*96-W*0.5)
    stroke(c,'#EAE7F2',2); c.set_source(rad(540,800,0,900,[(0,'#FFFFFF',0.9),(1,'#FFFFFF',0.0)])); c.paint(); _S['dbg']=d
SPAN=[(c(SK[k]),c(SK[k]+1)) for k in range(NA)]
TD=[max(c(SK[k])+0.85,wd(SK[k],AG[k]['trig'])-0.1) for k in range(NA)]
def jobp(k,j,t): cs,de=SPAN[k]; t0=cs+0.25+max(0.3,de-cs-0.9)*j/5; return clamp((t-t0)/0.5)
T_APP=wd(*SP.FINAL['clickw'])+0.05
def nsched(t): return sum(1 for k in range(NA) if t>=SPAN[k][1])
def dyn(ctx,t):
    n=int(clamp((t+0.02)/0.11,0,5))+1
    circle(ctx,792,104,5+1.2*math.sin(t*6)); fill(ctx,'#22C55E'); mtext(ctx,f'{n} AGENTS ONLINE',('JB',13),806,104,INK,1,'lm')
    for i,A in enumerate(AG):
        on=t>=i*0.11-0.02; y=244+2.2*math.sin(t*2.6+i*1.1); k=pop(t,i*0.11-0.02,0.35) if t<2 else 1
        bot(ctx,poolx(i),y,7*(0.8+0.2*min(k,1.1)) if on else 5.6,A['col'] if on else '#CFCBDB',1,blink=(int(t*3+i*1.7)%9==0))
        for j in range(5): circle(ctx,poolx(i)-32+j*16,354,5); fill(ctx,A['col'] if jobp(i,j,t)>=1 else '#D9D5E4')
    for u0 in (0.0,0.5):
        u=(t*0.6+u0)%1.0
        for x in (210,540,870): circle(ctx,x,596+34*u,3); fill(ctx,M,0.8*(1-u))
        circle(ctx,540,532+64*u,3); fill(ctx,V,0.8*(1-u))
    for k,A in enumerate(AG):
        x,y=cpos(k); cs,de=SPAN[k]
        if cs<=t<de: rr(ctx,x-3,y-3,CW+6,CHT+6,22); stroke(ctx,A['col'],4,0.55+0.25*math.sin(t*7))
        for j in range(5):
            p=jobp(k,j,t)
            if p>0: ry=y+92+j*42; bar(ctx,x+218,ry+13,58*p,8,A['col'])
        if t>=de:
            q=pop(t,de,0.4); ctx.save(); ctx.translate(x+CW-52,y+2); ctx.rotate(0.10); ctx.scale(0.6+0.4*min(q,1.1),0.6+0.4*min(q,1.1))
            rr(ctx,-48,-17,96,34,17); fill(ctx,GRN); mtext(ctx,'DONE',('ExtraBold',14),-12,0,WHITE,1,'cm'); tick(ctx,28,0,9,WHITE,1,1,solid=False); ctx.restore()
    if t>=T_APP: rr(ctx,174,1444,130,46,12); fill(ctx,GRN); mtext(ctx,MT['app'][4],('Bold',15),239,1467,WHITE,1,'cm')
    else: rr(ctx,174,1444,130,46,12); fill(ctx,WHITE); rr(ctx,174,1444,130,46,12); stroke(ctx,GRN,2); mtext(ctx,MT['app'][3],('Bold',15),239,1467,GRN,1,'cm')
    ns=nsched(t)
    if ns: bar(ctx,579,1458,417*ns/6,10,GRN)
    for i in range(ns): tick(ctx,607+i*72+20,1408-20,9,GRN,1,1,solid=True)
    mtext(ctx,f"{MT['sched'][1]} {ns} / 6",('JB',12.5),579,1490,INK if ns else MUT,1,'lm')
KEYS=[(0.30,540,960,1.0,1.1)]+[(c(SK[k]),*cc(k),2.9,0.5) for k in range(NA)]+[(c(F0),540,960,1.0,0.7)]
def cam(t):
    cur=(540.0,600.0,1.6)
    for (tk,x,y,z,d) in KEYS:
        if t<tk: break
        p=eio((t-tk)/d); cur=(cur[0]+(x-cur[0])*p,cur[1]+(y-cur[1])*p,cur[2]*(z/cur[2])**p)
    return cur
def mapview(ctx,t):
    cx,cy,z=cam(t); lvl=1 if z<=1.02 else 2 if z<=2.02 else 3
    ctx.rectangle(0,0,W,H); fill(ctx,BG); ctx.save(); ctx.translate(W/2,H/2); ctx.scale(z,z); ctx.translate(-cx,-cy)
    ctx.save(); ctx.scale(1/lvl,1/lvl); ctx.set_source_surface(_S['map'][lvl],0,0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    ZQ[0]=lvl; dyn(ctx,t); ctx.restore()
    q=clamp((z-1.25)/0.9)
    if q>0:
        r_,g_,b_,_x=hexc(BG)
        for y0,y1,st in ((0,440,[(0,0.97),(0.7,0.94),(1,0.0)]),(1330,1920,[(0,0.0),(0.14,0.93),(1,0.97)])):
            g=cairo.LinearGradient(0,y0,0,y1)
            for o,al in st: g.add_color_stop_rgba(o,r_,g_,b_,al*q)
            ctx.rectangle(0,y0,W,y1-y0); ctx.set_source(g); ctx.fill()
# ---------- captions (bottom, outlined) ----------
CF=('ExtraBold',74); SW=10; CY=1446
def otx(s,hl):
    k=('otx',s,hl)
    if k in _S: return _S[k]
    fo=gfx.font(*CF); adv=fo.getlength(s); asc,desc=fo.getmetrics(); w=int(adv)+2*SW+10; h=asc+desc+2*SW+10
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).text((SW+5,SW+5),s,font=fo,fill=(22,19,31,255),stroke_width=SW,stroke_fill=(22,19,31,255))
    top=Image.new('L',(w,h),0); ImageDraw.Draw(top).text((SW+5,SW+5),s,font=fo,fill=255)
    if hl:
        xs=np.linspace(0,1,w)[None,:,None]; c0=np.array([251,146,60],np.float32); c1=np.array([244,114,182],np.float32)
        colr=np.broadcast_to(c0+(c1-c0)*xs,(h,w,3)).astype(np.uint8); ci=Image.fromarray(np.ascontiguousarray(colr),'RGB').convert('RGBA')
    else: ci=Image.new('RGBA',(w,h),(255,255,255,255))
    ci.putalpha(top); im.alpha_composite(ci); sf=surf_from_pil(im); _S[k]=(sf,adv,h); return _S[k]
def captions(ctx,t):
    cur=None
    for i in range(len(PH)):
        if t>=P[i][0]-0.06: cur=i
    if cur is None: return
    end=P[cur][1]+0.4
    if t>end+0.12: return
    aout=1-clamp((t-end)/0.12); chs=CAP[cur]; k=0
    for j,ch in enumerate(chs):
        if t>=ch[0]['t']-0.05: k=j
    ch=chs[k]; gap=22; ws=[otx(it['txt'],it['hl'])[1] for it in ch]; tot=sum(ws)+gap*(len(ch)-1); sc=min(1.0,960/tot)
    ctx.save(); ctx.translate(W/2,CY); ctx.scale(sc,sc); x=-tot/2
    for it,w_ in zip(ch,ws):
        p=(t-it['t']+0.05)/0.12
        if p>0:
            sf,adv,h=otx(it['txt'],it['hl']); kk=0.82+0.18*spring(clamp(p*0.45)) if p<2.2 else 1.0
            ctx.save(); ctx.translate(x+w_/2,0); ctx.scale(kk,kk); ctx.set_source_surface(sf,-w_/2-SW-5,-h/2); ctx.paint_with_alpha(aout*min(1,p)); ctx.restore()
        x+=w_+gap
    ctx.restore()
# ---------- overlays ----------
def sticker(ctx,s,cx,cy,rot,t,ts,bg=INK,grad=False):
    p=pop(t,ts,0.38)
    if p<=0: return
    f=('Black',66); w=tw(s,f)+56; h=104; ctx.save(); ctx.translate(cx,cy); ctx.rotate(rot); k=0.5+0.5*min(p,1.12); ctx.scale(k,k); a=min(1,p*3)
    draw_shadow(ctx,-w/2,-h/2,w,h,18,24,0.25,a); rr(ctx,-w/2,-h/2,w,h,18)
    if grad: gfill(ctx,-w/2,w/2,a)
    else: fill(ctx,bg,a)
    rr(ctx,-w/2,-h/2,w,h,18); stroke(ctx,WHITE,5,a); text(ctx,s,f,0,0,WHITE,a,'cm'); ctx.restore()
def badge(ctx,k,a=1.0,y=236):
    A=AG[k]; f=('Bold',32); n=f'0{k+1} / 06'; w1=tw(n,('JB',24))+36; w=w1+tw(A['name'],f)+66; x=540-w/2
    draw_shadow(ctx,x,y-40,w,80,40,24,0.2,a); rr(ctx,x,y-40,w,80,40); fill(ctx,INK,a); rr(ctx,x+10,y-30,w1,60,30); fill(ctx,A['col'],a)
    text(ctx,n,('JB',24),x+10+w1/2,y,WHITE,a,'cm'); text(ctx,A['name'],f,x+w1+30,y,WHITE,a,'lm')
def toolchip(ctx,k,t,ts,cy=1296):
    p=pop(t,ts,0.42)
    if p<=0: return
    A=AG[k]; a=min(1,p*3); f1=('Medium',28); f2=('ExtraBold',32); f3=('JB',28); s3=kfmt(A['stars'])
    w=30+64+18+tw('runs on ',f1)+tw(A['tool'],f2)+34+30+tw(s3,f3)+34; x=540-w/2; h=84
    ctx.save(); at(ctx,540,cy,0.7+0.3*min(p,1.06)); scard(ctx,x,cy-h/2,w,h,h/2,a,lw=2)
    av(ctx,A['owner'],x+16+32,cy,60,a,A['col']); xx=x+16+64+18; xx+=text(ctx,'runs on ',f1,xx,cy,MUT,a,'lm'); xx+=text(ctx,A['tool'],f2,xx,cy,INK,a,'lm')+22
    star(ctx,xx+12,cy,14,AMB,a); text(ctx,s3,f3,xx+34,cy,INK,a,'lm'); ctx.restore()
def cyl(ctx,cx,y,w,h,col,level,a=1.0):
    ry=w*0.15
    def body():
        ctx.new_path(); ctx.move_to(cx-w/2,y); ctx.line_to(cx-w/2,y+h); ell(ctx,cx,y+h,w/2,ry,math.pi,0) if False else None
        ctx.save(); ctx.translate(cx,y+h); ctx.scale(w/2,ry); ctx.arc_negative(0,0,1,math.pi,0); ctx.restore(); ctx.line_to(cx+w/2,y); ctx.close_path()
    body(); fill(ctx,WHITE,a)
    if level>0:
        ctx.save(); body(); ctx.clip(); ly=y+h+ry-(h+ry)*level; ctx.rectangle(cx-w/2,ly,w,h+ry*2); fill(ctx,col,0.28*a); ctx.restore()
        ctx.new_path(); ell(ctx,cx,max(ly,y),w/2,ry); fill(ctx,col,0.35*a)
    body(); stroke(ctx,col,3.5,a); ctx.new_path(); ell(ctx,cx,y,w/2,ry); fill(ctx,WHITE,a); ctx.new_path(); ell(ctx,cx,y,w/2,ry); stroke(ctx,col,3.5,a)
# ---------- demos (engine/demokit.py), the ending and the CTA ----------
def mk_demo(k):
    A=AG[k]
    def fn(ctx,t,ds,de):
        hp=pop(t,ds+0.05,0.4)
        if hp>0: text(ctx,A['head'],('ExtraBold',64 if len(A['head'])<21 else 54),540,394,INK,min(1,hp*3),'cm')
        DK.DEMOS[A['demo']](ctx,t,1.0,ds+0.1,de-0.35,A['col'],80,462,A['P']); toolchip(ctx,k,t,ds+0.25,1216)
    return fn
def d_toolsF(ctx,t,ds,de):
    for i,A in enumerate(AG):
        r,q=divmod(i,2); x=80+q*470; y=400+r*236; tp=ds+0.08+i*0.08; p=pop(t,tp,0.42)
        if p<=0: continue
        a=min(1,p*3); ctx.save(); at(ctx,x+225,y+105,0.7+0.3*min(p,1.06)); scard(ctx,x,y,450,210,30,a,lc=A['col'],lw=3)
        av(ctx,A['owner'],x+74,y+80,100,a,A['col']); text(ctx,A['name'].upper(),('JB',19 if len(A['name'])<18 else 16),x+144,y+44,A['col'],a,'lm')
        f=('ExtraBold',38) if len(A['tool'])<12 else ('ExtraBold',27); text(ctx,A['tool'],f,x+144,y+92,INK,a,'lm')
        star(ctx,x+50,y+166,15,AMB,a); v=A['stars']*(0.9+0.1*ease((t-tp)/0.8)); text(ctx,kfmt(v)+' stars',('JB',28),x+76,y+166,INK,a,'lm')
        tick(ctx,x+400,y+166,20,GRN,a,clamp((t-tp-0.3)/0.25),solid=True); ctx.restore()
def d_final(ctx,t,ds,de):
    F=SP.FINAL; ta=T_APP; x,y,w,h=100,440,880,690
    if F.get('cmd'):
        p0=pop(t,ds,0.4); a0=min(1,p0*3); draw_shadow(ctx,100,326,880,92,26,24,0.2,a0); rr(ctx,100,326,880,92,26); fill(ctx,INK,a0); text(ctx,'>',('JB',32),134,372,'#8B7FA8',a0,'lm'); text(ctx,typed(F['cmd'],t,ds+0.15,ds+0.95),('JB',32),176,372,WHITE,a0,'lm')
    tc=(wd(*F['tcard'])-0.15) if F.get('tcard') else ds; p=pop(t,tc,0.42)
    if p<=0: return
    a=min(1,p*3); ctx.save(); at(ctx,540,y+h/2,0.85+0.15*min(p,1.05)); scard(ctx,x,y,w,h,36,a); text(ctx,F['label'],('JB',26),x+48,y+56,MUT,a,'lm')
    text(ctx,F['title'],('ExtraBold',62),x+48,y+140,INK,a,'lm'); text(ctx,F['sub'],('Regular',28),x+48,y+204,MUT,a,'lm')
    for i,A in enumerate(AG):
        cx=x+48+(i%2)*400; cy=y+292+(i//2)*86; tq=tc+0.12+i*0.06; rr(ctx,cx,cy-33,384,70,16); fill(ctx,'#F1FBF4',a)
        if t>tq: tick(ctx,cx+38,cy,20,GRN,a,clamp((t-tq)/0.25),solid=True)
        text(ctx,A['short'],('SemiBold',28),cx+76,cy,INK,a,'lm')
    ok=t>=ta; k=1+0.08*math.exp(-7*(t-ta))*math.cos(16*(t-ta)) if ok else 1; bx,by,bw,bh=x+48,y+544,w-96,112
    ctx.save(); at(ctx,bx+bw/2,by+bh/2,k); rr(ctx,bx,by,bw,bh,28)
    if ok: fill(ctx,GRN,a); text(ctx,F['done'],('ExtraBold',42),bx+bw/2-22,by+bh/2,WHITE,a,'cm'); tick(ctx,bx+bw/2+tw(F['done'],('ExtraBold',42))/2+20,by+bh/2,18,WHITE,a,clamp((t-ta)/0.25))
    else: gfill(ctx,bx,bx+bw,a); text(ctx,F['btn'],('ExtraBold',42),bx+bw/2,by+bh/2,WHITE,a,'cm')
    ctx.restore(); ctx.restore()
    if 0<t-ta<0.5: q=(t-ta)/0.5; rr(ctx,bx-20*q,by-20*q,bw+40*q,bh+40*q,28+20*q); stroke(ctx,GRN,5,1-q)
    u=eio((t-tc-0.05)/max(0.25,ta-tc-0.08)); cursor(ctx,920+(bx+bw*0.7-920)*u,1300+(by+bh/2+24-1300)*u,a,2.6*(0.86 if 0<t-ta<0.12 else 1))
    q=fin(t,ta+0.2,0.25); text(ctx,F['foot'],('SemiBold',34),540,1190+(1-q)*14,MUT,q,'cm')
TKW=wd(CTAI,KW.lower()); TCLK=wd(CTAI,'send')+0.15
def d_cta(ctx,t,ds,de):
    p=pop(t,ds+0.05,0.45)
    if p<=0: return
    a=min(1,p*3); x,y,w,h=100,520,880,650; tk=TKW; tclk=TCLK
    ctx.save(); at(ctx,540,y+h/2,0.8+0.2*min(p,1.05)); scard(ctx,x,y,w,h,44,a,blur=44,al=0.26)
    circle(ctx,x+104,y+110,60); ctx.set_source(G(x+44,y+50,x+164,y+170,a)); ctx.fill(); circle(ctx,x+104,y+110,52); fill(ctx,WHITE,a); bot(ctx,x+104,y+110,6.2,M,a,int(t*3)%7==0)
    text(ctx,SP.CTA[0],('ExtraBold',56),x+190,y+88,INK,a,'lm'); text(ctx,SP.CTA[1],('Medium',29),x+190,y+146,MUT,a,'lm')
    fx,fy,fw,fh=x+50,y+226,w-100,116; rr(ctx,fx,fy,fw,fh,58); fill(ctx,'#F4F2F9',a); rr(ctx,fx,fy,fw,fh,58); stroke(ctx,LINE,3,a)
    k=int(clamp((t-tk+0.2)/0.08,0,len(KW))) if t>tk-0.2 else 0; s=KW[:k]
    if k==0: text(ctx,'Add a comment...',('Medium',38),fx+48,fy+fh/2,DIM,a,'lm')
    else: text(ctx,s,('ExtraBold',54),fx+48,fy+fh/2,INK,a,'lm')
    if int(t*4)%2==0 and t<tclk: ctx.rectangle(fx+48+(tw(s,('ExtraBold',54))+8 if k else 0),fy+fh/2-32,5,64); fill(ctx,O,a)
    ok=t>=tclk; bx,by,bw,bh=x+50,y+372,w-100,124; kk=1+0.06*math.exp(-7*(t-tclk))*math.cos(16*(t-tclk)) if ok else 1
    ctx.save(); at(ctx,bx+bw/2,by+bh/2,kk); rr(ctx,bx,by,bw,bh,62)
    if ok: fill(ctx,GRN,a); text(ctx,'Sent to your DMs',('ExtraBold',44),bx+bw/2-24,by+bh/2,WHITE,a,'cm'); tick(ctx,bx+bw/2+tw('Sent to your DMs',('ExtraBold',44))/2+16,by+bh/2,20,WHITE,a,clamp((t-tclk)/0.25))
    else: gfill(ctx,bx,bx+bw,a); text(ctx,'Comment '+KW,('ExtraBold',44),bx+bw/2,by+bh/2,WHITE,a,'cm')
    ctx.restore(); q=pop(t,tclk+0.25,0.4)
    if q>0:
        ly=y+526; rr(ctx,x+50,ly,w-100,90,28); fill(ctx,'#F3EEFF',min(1,q*3)); rr(ctx,x+50,ly,w-100,90,28); stroke(ctx,'#D9CCFF',2.5,min(1,q*3)); text(ctx,f'gopickstack.com/reels/{KW.lower()}',('JB',34),540,ly+45,V,min(1,q*3),'cm')
    else: text(ctx,'I reply with the link',('Medium',28),540,y+570,DIM,a,'cm')
    ctx.restore()
    if 0<t-tclk<0.5: qq=(t-tclk)/0.5; rr(ctx,bx-20*qq,by-20*qq,bw+40*qq,bh+40*qq,62+20*qq); stroke(ctx,GRN,5,1-qq)
    uu=eio((t-tk-0.4)/max(0.3,tclk-tk-0.42)); cursor(ctx,930+(bx+bw*0.72-930)*uu,1330+(by+bh/2+26-1330)*uu,a,2.6*(0.86 if 0<t-tclk<0.12 else 1))
def hud(ctx,t):
    if t<c(SK[0])+0.4 or t>=c(CTAI): return
    a=fin(t,c(SK[0])+0.4,0.3)*(1-fin(t,c(CTAI)-0.3,0.25)); w=148; g=14; x0=540-(NA*w+(NA-1)*g)/2
    for k,A in enumerate(AG):
        x=x0+k*(w+g); rr(ctx,x,150,w,12,6); fill(ctx,'#DDD9E8',a)
        if t>=SPAN[k][1]: rr(ctx,x,150,w,12,6); fill(ctx,A['col'],a)
        elif t>=SPAN[k][0]: rr(ctx,x,150,max(12,w*(t-SPAN[k][0])/max(0.1,SPAN[k][1]-SPAN[k][0])),12,6); fill(ctx,A['col'],a)
# ---------- timeline ----------
DM=[(mk_demo(k),TD[k],SPAN[k][1],k) for k in range(NA)]
for j,(kind,i0,i1) in enumerate(SP.FIN): DM.append((d_toolsF if kind=='tools' else d_final,c(i0)+(0.42 if j==0 else 0.0),c(i1+1),None))
CARD=[(SPAN[k][0],TD[k],k) for k in range(NA)]
def draw(ctx,t):
    build_map(); cov=0.0
    for fn,ds,de,k in DM:
        if ds<=t<de+0.16: cov=max(cov,ease((t-ds)/0.2)*((1-ease((t-de)/0.16)) if t>de else 1))
    if cov<0.995: mapview(ctx,t)
    if t<c(SK[0])+0.15:
        a=1-fin(t,c(SK[0])-0.05,0.2)
        if a>0:
            ctx.push_group()
            for (s,cx,cy,rot,word,sty) in SP.STICK: sticker(ctx,s,cx,cy,rot,t,wd(0,word),bg=V if sty=='v' else INK,grad=(sty=='grad'))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    for cs,ce,k in CARD:
        if cs+0.1<=t<ce+0.1: badge(ctx,k,fin(t,cs+0.1,0.2)*(1-fin(t,ce-0.05,0.15)))
    for fn,ds,de,k in DM:
        if ds<=t<de+0.16:
            ain=ease((t-ds)/0.2); a=ain*((1-ease((t-de)/0.16)) if t>de else 1)
            if a<=0.004: continue
            ctx.push_group(); ctx.set_source_surface(_S['dbg'],0,0); ctx.paint(); ctx.save(); at(ctx,540,960,0.93+0.07*ain); fn(ctx,t,ds,de)
            if k is not None: badge(ctx,k)
            ctx.restore(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if t>=c(CTAI): ctx.rectangle(0,0,W,H); fill(ctx,'#F7F6FB',0.9*ease((t-c(CTAI))/0.3)); d_cta(ctx,t,c(CTAI),DUR)
    hud(ctx,t); captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,INK,0.6,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.5,0.14))]+[(i*0.11,sfx_pop(620+i*70,480,0.06,0.12)) for i in range(NA)]
for (s_,cx_,cy_,rot_,word_,sty_) in SP.STICK: EV.append((wd(0,word_),sfx_thud(0.24)))
for cs,ce,k in CARD: EV+=[(cs,sfx_whoosh(0.42,0.15))]+[(SPAN[k][0]+0.25+max(0.3,SPAN[k][1]-SPAN[k][0]-0.9)*j/5+0.5,sfx_tick(0.07)) for j in range(5)]
for fn,ds,de,k in DM:
    EV+=[(ds-0.04,sfx_whoosh(0.3,0.12)),(ds+0.3,sfx_pop(760,560,0.07,0.12))]
    if k is not None: D_=de-ds-0.45; EV+=[(ds+0.1+D_*f_,sfx_pop(720+j*80,560,0.06,0.11)) for j,f_ in enumerate((0.3,0.5,0.7))]+[(ds+0.1+D_*0.88,sfx_ding(0.12))]
for k in range(NA): EV.append((SPAN[k][1],sfx_ding(0.09)))
EV+=[(T_APP,sfx_pop(1200,900,0.06,0.2)),(T_APP+0.12,sfx_ding(0.16))]
EV+=[(c(CTAI)+0.05,sfx_thud(0.22))]+[(TKW-0.2+i*0.08,sfx_tick(0.09)) for i in range(len(KW))]+[(TCLK,sfx_pop(1200,900,0.06,0.2)),(TCLK+0.15,sfx_ding(0.17))]
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[4]) if len(sys.argv)>4 else 0.3; ims=[still(draw,t,'/tmp/x_'+NAME+'.jpg',sc_) for t in ts]
        n=min(len(ims),int(sys.argv[5]) if len(sys.argv)>5 else 8); S2=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'black')
        for i,im in enumerate(ims): S2.paste(im,((i%n)*im.width,(i//n)*im.height))
        S2.save(sys.argv[3],quality=85)
    elif m=='audio': mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('audio',DUR)
    elif m=='dur': print(DUR, int(round(DUR*30)))
    elif m=='times':
        for i in range(len(SG)): print(i,round(P[i][0],2),round(P[i][1],2),SG[i]['text'])
        print('demo starts',[round(x,2) for x in TD])
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
