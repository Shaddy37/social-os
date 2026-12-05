# Agent map world (story reel): "Build these N agents once". Light grid system map, a camera that flies into each agent card,
# then a mini demo for what that agent does, bottom captions with outline. First used on reel 175 (keyword CREW).
# Needs WORK/<name>_segs.json (one {t0,t1,marks} per phrase in PH, same order), WORK/<name>_vo.wav, ASSETS (logo/, gh/, fonts/).
import os, sys, json, math, random, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, gfx
_S=common._S
NAME=os.environ.get('REEL','crew'); WORK=os.environ.get('REEL_WORK','/home/user/sh4/work'); AS=os.environ.get('ASSETS','/home/user/sh4/assets'); KW=os.environ.get('KW','CREW')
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
# ---------- the six agents ----------
AG=[dict(name='Researcher',short='Researcher',col='#3B82F6',tool='last30days',owner='mvanhorn',stars=81000,jobs=['Reddit scan','YouTube scan','X scan','Topic scorer','Topic ranker']),
    dict(name='Competitor Watcher',short='Watcher',col='#F97316',tool='yt-dlp',owner='yt-dlp',stars=213109,jobs=['Channel list','Video puller','View counter','Viral picker','Format notes']),
    dict(name='Script Writer',short='Writer',col='#7C3AED',tool='avoid-ai-writing',owner='conorbronsdon',stars=6538,jobs=['Voice learner','Script draft','Hook options','Hook ranker','AI-line remover']),
    dict(name='Video Maker',short='Maker',col='#DB2777',tool='HyperFrames',owner='heygen-com',stars=96158,jobs=['Scene planner','HTML scenes','Voiceover','Render MP4','Thumbnail']),
    dict(name='Editor',short='Editor',col='#0D9488',tool='Whisper',owner='openai',stars=114234,jobs=['Transcribe','Captions','Cut silence','Music bed','Loudness']),
    dict(name='Publisher',short='Publisher',col='#16A34A',tool='Postiz',owner='gitroomhq',stars=43112,jobs=['Approval desk','Caption writer','Scheduler','Cross-poster','Results log'])]
PLAT=['instagram','youtube','tiktok','linkedin','facebook','x']
# ---------- script: one entry per spoken phrase. " | " splits caption chunks, [..] = highlight, word{spoken_form} fixes timing ----------
PH=["Build these [six agents] | once | in [Claude Code]",
 "and your whole | [content pipeline] | runs on | [one approval]",
 "First | the [Researcher]",
 "It scans [Reddit] | [YouTube] and [X]",
 "for what your niche | talked about | in the last | [30{thirty} days]",
 "and [ranks] | the topics",
 "Then the | [Competitor Watcher]",
 "It pulls [every video] | your competitors | posted [this week]",
 "and picks the one | that [blew up]",
 "Next | the [Script Writer]",
 "It learns [your voice] | from your [old posts]",
 "writes [the script]",
 "and strips out | every line that | [sounds like AI{A_I}]",
 "The [Video Maker] | turns that script | into [a video]",
 "straight from [HTML{H_T_M_L}]",
 "And the [Editor] | adds [captions]",
 "and [cuts the silence]",
 "Finally | you [approve it] once",
 "and the [Publisher] | schedules it | across [your platforms]",
 "All six run on | [free tools] | from [GitHub]",
 "Comment [CREW]",
 "and I'll send you | the [full setup]"]
SG=json.load(open(f'{WORK}/{NAME}_segs.json')); assert len(SG)==len(PH),(len(SG),len(PH))
P=[(g['t0'],g['t1']) for g in SG]
CAP=[]; WORDS=[]
for i,spec in enumerate(PH):
    chunks=[]; flat=[]
    for ch in spec.split(' | '):
        items=[]
        for m in re.finditer(r'\[([^\]]+)\]|(\S+)',ch):
            raw=m.group(1) or m.group(2); disp=[]; wts=[]
            for w in raw.split(' '):
                mm=re.match(r'^(.*?)\{(.*)\}$',w); d,s=(mm.group(1),mm.group(2)) if mm else (w,w)
                disp.append(d); wts.append(len(s)+2.5)
            it=dict(txt=' '.join(disp),hl=m.group(1) is not None,words=disp,wts=wts); items.append(it); flat.append(it)
        chunks.append(items)
    tot=sum(sum(it['wts']) for it in flat); u=0.0; raw=[]
    for it in flat:
        it['k']=len(raw)
        for d,w in zip(it['words'],it['wts']): raw.append((re.sub(r'[^a-z0-9]','',d.lower()),u)); u+=w/tot
    anc=[(0.0,P[i][0])]
    for key,tm in sorted(SG[i].get('marks',{}).items(),key=lambda kv:kv[1]):
        uu=[x for w_,x in raw if w_.startswith(key)]; assert uu,(i,key)
        if uu[0]>anc[-1][0]: anc.append((uu[0],tm))
    anc.append((1.0,P[i][1]))
    def warp(x):
        for (u0,ta),(u1,tb) in zip(anc,anc[1:]):
            if x<=u1: return ta+(tb-ta)*(x-u0)/max(1e-6,u1-u0)
        return P[i][1]
    ws=[(w_,warp(x)) for w_,x in raw]
    for it in flat: it['t']=ws[it['k']][1]
    CAP.append(chunks); WORDS.append(ws)
def wd(i,key,k=0):
    n=0
    for w,t in WORDS[i]:
        if w.startswith(key.lower()):
            if n==k: return t
            n+=1
    raise KeyError((i,key))
def c(i): return P[i][0]-0.10
DUR=round(P[21][1]+1.9,2)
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
    mtext(c,'LIVE SIGNALS · LAST 30 DAYS',('JB',11),60,54,MUT)
    for i,n in enumerate(['reddit','youtube','x','tiktok','instagram','linkedin','github','ycombinator']): ptile(c,n,80+i*52,104,40)
    rr(c,770,84,250,40,20); fill(c,WHITE); rr(c,770,84,250,40,20); stroke(c,LINE,1.5)
    scard(c,60,150,960,236,20,lw=1.5); mtext(c,'AGENT POOL',('JB',11),80,164,MUT)
    for i,A in enumerate(AG):
        mtext(c,A['short'],('Bold',15),poolx(i),306,INK,1,'cm'); mtext(c,A['tool'],('JBR',10),poolx(i),326,MUT,1,'cm')
        dline(c,[(poolx(i),386),(poolx(i),410)])
    dline(c,[(140,410),(940,410)]); dline(c,[(540,410),(540,440)])
    scard(c,60,440,220,92,18,lw=1.5); mtext(c,'YOUR VOICE',('JB',10),76,452,MUT); mtext(c,'voice.md',('Bold',19),76,470,INK); mtext(c,'learned from old posts',('Regular',11.5),76,500,MUT)
    scard(c,800,440,220,92,18,lw=1.5); mtext(c,'BRAND KIT',('JB',10),816,452,MUT)
    for i,col in enumerate((V,M,O)): circle(c,830+i*28,492,11); fill(c,col)
    mtext(c,'colors · fonts',('Regular',11.5),908,484,MUT)
    dline(c,[(280,486),(300,486)]); dline(c,[(780,486),(800,486)])
    draw_shadow(c,300,440,480,92,24,30,0.22); rr(c,300,440,480,92,24); fill(c,INK)
    ptile(c,'claude',352,486,54); mtext(c,'Content Manager',('Bold',25),394,458,WHITE); mtext(c,'main agent · Claude Code',('JBR',12.5),394,496,'#B9B3C7')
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
        mtext(c,A['name'],('Bold',20 if len(A['name'])<14 else 18),x+76,y+16,INK); mtext(c,'5 jobs · runs on '+A['tool'],('JBR',10.5),x+76,y+46,MUT)
        c.new_path(); c.move_to(x+16,y+78); c.line_to(x+CW-16,y+78); stroke(c,LINE,1.5)
        for j,jn in enumerate(A['jobs']):
            ry=y+92+j*42; rr(c,x+14,ry,CW-28,34,10); fill(c,A['col'],0.05)
            rr(c,x+24,ry+10,14,14,4); fill(c,A['col'],0.85); mtext(c,jn,('SemiBold',14.5),x+50,ry+17,INK,1,'lm'); bar(c,x+218,ry+13,58,8,LINE)
    scard(c,60,1330,465,200,20,lw=1.5); mtext(c,'APPROVAL · YOU TAP ONCE',('JB',11),80,1346,MUT)
    rr(c,80,1374,74,132,12); c.set_source(G(80,1374,154,1506)); c.fill()
    c.new_path(); c.move_to(108,1426); c.line_to(132,1440); c.line_to(108,1454); c.close_path(); fill(c,WHITE,0.9)
    mtext(c,'Reel #12 is ready',('Bold',21),174,1374,INK); mtext(c,'captioned · silence cut · 0:41',('Regular',12.5),174,1404,MUT)
    rr(c,316,1444,96,46,12); fill(c,'#EFEDF5'); mtext(c,'Edit',('SemiBold',15),364,1467,MUT,1,'cm')
    scard(c,555,1330,465,200,20,lw=1.5); mtext(c,'AUTO-SCHEDULE · YOUR PLATFORMS',('JB',11),575,1346,MUT)
    for i,n in enumerate(PLAT): ptile(c,n,607+i*72,1408,50)
    bar(c,579,1458,417,10,LINE)
    rr(c,60,1570,300,220,20); fill(c,INK)
    for i,cc_ in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(c,82+i*16,1590,5); fill(c,cc_)
    for i,(s,col) in enumerate([('$ crew status --today','#B9B3C7'),('topics ranked     done','#4ADE80'),('script written    done','#4ADE80'),('video rendered    done','#4ADE80'),('captions added    done','#4ADE80'),('waiting on you    1','#FDBA74')]): mtext(c,s,('JBR',12.5),80,1612+i*27,col)
    scard(c,390,1570,300,220,20,lw=1.5); mtext(c,'POSTING CALENDAR',('JB',11),410,1586,MUT); rng=random.Random(7)
    for r in range(4):
        for q in range(7): rr(c,412+q*38,1616+r*40,30,30,7); fill(c,M,[0.10,0.28,0.5,0.8][rng.randrange(4)])
    scard(c,720,1570,300,220,20,lw=1.5); mtext(c,'OUTPUT PER WEEK',('JB',11),740,1586,MUT)
    for i in range(8):
        hh=26+i*17+rng.randrange(0,14); rr(c,744+i*32,1770-hh,22,hh,6); c.set_source(G(744,1770-hh,744,1770)); c.fill()
    mtext(c,'BUILD ONCE  ·  RUNS DAILY  ·  YOU APPROVE',('JB',12),540,1838,DIM,1,'cm')
def build_map():
    if 'map' in _S: return
    S=3; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080*S,1920*S); c=cairo.Context(s); c.scale(S,S); ZQ[0]=3; draw_map(c); s.flush()
    arr=np.frombuffer(s.get_data(),np.uint8).reshape(1920*S,1080*S,4)[...,[2,1,0,3]].copy(); im=Image.fromarray(arr,'RGBA')
    _S['map']={3:s,2:surf_from_pil(im.resize((2160,3840),Image.LANCZOS)),1:surf_from_pil(im.resize((1080,1920),Image.LANCZOS))}
    d=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(d); c.rectangle(0,0,W,H); fill(c,'#F7F6FB')
    for k in range(-30,60):
        c.new_path(); c.move_to(0,k*96); c.line_to(W,k*96+W*0.5); c.move_to(0,k*96); c.line_to(W,k*96-W*0.5)
    stroke(c,'#EAE7F2',2); c.set_source(rad(540,800,0,900,[(0,'#FFFFFF',0.9),(1,'#FFFFFF',0.0)])); c.paint(); _S['dbg']=d
SPAN=[(c(2),c(6)),(c(6),c(9)),(c(9),c(13)),(c(13),c(15)),(c(15),c(17)),(c(17),c(19))]
def jobp(k,j,t): cs,de=SPAN[k]; t0=cs+0.25+max(0.3,de-cs-0.9)*j/5; return clamp((t-t0)/0.5)
T_APP=wd(17,'approve'); T_PL=wd(18,'your')
def nsched(t): return int(clamp((t-T_PL)/0.13,0,6)) if t>T_PL else 0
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
            if p>0:
                ry=y+92+j*42; bar(ctx,x+218,ry+13,58*p,8,A['col'])
                if p>=1: tick(ctx,x+CW-34,ry+17,0.01,A['col'],0)
        if t>=de:
            q=pop(t,de,0.4); ctx.save(); ctx.translate(x+CW-52,y+2); ctx.rotate(0.10); ctx.scale(0.6+0.4*min(q,1.1),0.6+0.4*min(q,1.1))
            rr(ctx,-48,-17,96,34,17); fill(ctx,GRN); mtext(ctx,'DONE',('ExtraBold',14),-12,0,WHITE,1,'cm'); tick(ctx,28,0,9,WHITE,1,1,solid=False); ctx.restore()
    if t>=T_APP: rr(ctx,174,1444,130,46,12); fill(ctx,GRN); mtext(ctx,'Approved',('Bold',15),239,1467,WHITE,1,'cm')
    else: rr(ctx,174,1444,130,46,12); fill(ctx,WHITE); rr(ctx,174,1444,130,46,12); stroke(ctx,GRN,2); mtext(ctx,'Approve',('Bold',15),239,1467,GRN,1,'cm')
    ns=nsched(t); bar(ctx,579,1458,417*ns/6,10,GRN) if ns else None
    for i in range(ns): tick(ctx,607+i*72+20,1408-20,9,GRN,1,1,solid=True)
    mtext(ctx,f'Scheduled {ns} / 6',('JB',12.5),579,1490,INK if ns else MUT,1,'lm')
KEYS=[(0.30,540,960,1.0,1.1),(c(2),*cc(0),2.9,0.5),(c(6),*cc(1),2.9,0.5),(c(9),*cc(2),2.9,0.5),(c(13),*cc(3),2.9,0.5),(c(15),*cc(4),2.9,0.5),(c(17),292,1430,2.2,0.45),(c(18),*cc(5),2.9,0.45),(c(19),540,960,1.0,0.7)]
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
# ---------- demo 1: researcher ----------
TOP=[('Claude Code subagents',94),('Free AI video tools',81),('MCP servers',67)]; TST=[1,2,0]
def d_research(ctx,t,ds,de):
    col=AG[0]['col']; t30=wd(4,'30'); tk=wd(5,'ranks'); src=[('reddit',260,wd(3,'reddit')),('youtube',540,wd(3,'youtube')),('x',820,wd(3,'x'))]
    for n,x,ts in src:
        p=pop(t,ts,0.4); rr(ctx,x-52,366,104,104,26); stroke(ctx,LINE,3)
        if p>0: ptile(ctx,n,x,418,104*(0.55+0.45*min(p,1.1)),min(1,p*3))
        dline(ctx,[(x,476),(x,548)],'#C9C5D6',3)
        if t>ts:
            for j in range(3): u=((t-ts)*1.5+j/3)%1.0; circle(ctx,x,480+u*64,6); fill(ctx,col,1-u*0.6)
        cyl(ctx,x,560,156,96,col,clamp((t-ts)/1.5) if t>ts else 0); text(ctx,n+'.db',('JBR',22),x,712,MUT,1,'cm')
    text(ctx,'last 30 days',('SemiBold',26),120,762,MUT,1,'lm'); nd=int(30*clamp((t-t30+0.5)/1.0)) if t>t30-0.5 else 0; text(ctx,f'day {nd} / 30',('JB',24),960,762,INK if nd else DIM,1,'rm')
    for i in range(30):
        x=120+i*28; rr(ctx,x,786,24,24,6)
        if i<nd: gfill(ctx,120,960)
        else: fill(ctx,'#E7E4F0')
    dline(ctx,[(540,816),(540,852)],'#C9C5D6',3)
    circle(ctx,540,908,56); fill(ctx,WHITE); circle(ctx,540,908,56); stroke(ctx,col,4); bot(ctx,540,908+2*math.sin(t*5),7,col,1,int(t*3)%7==0)
    q=eio((t-tk)/0.5); order=sorted(range(3),key=lambda i:-(TST.index(i)*(1-q)+i*q))
    for i in order:
        nm,scv=TOP[i]; p=pop(t,t30+0.25+TST.index(i)*0.12,0.4)
        if p<=0: continue
        a=min(1,p*3); slot=TST.index(i)*(1-q)+i*q; y=990+slot*84; ctx.save(); ctx.translate(math.sin(math.pi*q)*(14 if i%2 else -14),0)
        scard(ctx,110,y,860,72,22,a,sh=(0<q<1) or i==0)
        if i==0 and q>=1: rr(ctx,110,y,860,72,22); ctx.set_source(G(110,y,970,y+72,fin(t,tk+0.5,0.2))); ctx.set_line_width(5); ctx.stroke()
        circle(ctx,156,y+36,24); fill(ctx,col if (i==0 and q>0.5) else '#EFEDF5',a); text(ctx,str(i+1) if q>0.5 else str(TST.index(i)+1),('ExtraBold',26),156,y+36,WHITE if (i==0 and q>0.5) else MUT,a,'cm')
        text(ctx,nm,('Bold',32),200,y+36,INK,a,'lm'); bar(ctx,640,y+29,220,14,'#E7E4F0',a); bar(ctx,640,y+29,220*scv/100*ease((t-t30-0.3)/0.6),14,col,a); text(ctx,str(scv),('JB',26),940,y+36,INK,a,'rm'); ctx.restore()
    toolchip(ctx,0,t,ds+0.25)
# ---------- demo 2: competitor watcher ----------
VW=[48e3,1.2e6,310e3,92e3,15e3,640e3]; PCOL=['#3B82F6','#DB2777','#0D9488','#7C3AED','#F59E0B','#16A34A']; DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def vfmt(v): return f'{v/1e6:.1f}M' if v>=1e6 else f'{int(v/1000)}K' if v>=1000 else str(int(v))
def d_watch(ctx,t,ds,de):
    col=AG[1]['col']; cx,cy=540,800; sq=0.72; tp=wd(7,'every'); tw_=wd(7,'this'); tpk=wd(8,'picks'); tb=wd(8,'blew')
    nd=int(clamp((t-tp)/max(0.4,tw_+0.5-tp))*7+0.001) if t>tp else 0
    for i,dn in enumerate(DAYS):
        x=130+i*120; on=i<nd; rr(ctx,x,356,104,54,27)
        if on: fill(ctx,col)
        else: fill(ctx,WHITE); rr(ctx,x,356,104,54,27); stroke(ctx,LINE,2)
        text(ctx,dn,('JB',24),x+52,383,WHITE if on else MUT,1,'cm')
    for r in (175,300):
        ctx.set_dash([8,8]); ctx.new_path(); ell(ctx,cx,cy,r,r*sq); stroke(ctx,'#CFCBDB',2.5); ctx.set_dash([])
    if t<tpk+0.2:
        an=(t-ds)*2.6; ctx.save(); ctx.translate(cx,cy); ctx.scale(1,sq); ctx.new_path(); ctx.move_to(0,0); ctx.arc(0,0,350,an-0.7,an); ctx.close_path(); fill(ctx,col,0.16*(1-fin(t,tpk,0.2))); ctx.restore()
    pos=[(cx+350*math.cos(math.radians(-90+i*60)),cy+350*sq*math.sin(math.radians(-90+i*60))) for i in range(6)]
    for (px,py) in pos: dline(ctx,[(cx,cy),(px,py)],'#D5D1E0',2)
    # block + bot
    bw=120; ctx.new_path(); ctx.move_to(cx,cy-36); ctx.line_to(cx+bw,cy+16); ctx.line_to(cx,cy+68); ctx.line_to(cx-bw,cy+16); ctx.close_path(); fill(ctx,'#2A2536')
    ctx.new_path(); ctx.move_to(cx-bw,cy+16); ctx.line_to(cx,cy+68); ctx.line_to(cx,cy+128); ctx.line_to(cx-bw,cy+76); ctx.close_path(); fill(ctx,'#16131F')
    ctx.new_path(); ctx.move_to(cx+bw,cy+16); ctx.line_to(cx,cy+68); ctx.line_to(cx,cy+128); ctx.line_to(cx+bw,cy+76); ctx.close_path(); fill(ctx,'#0E0C14')
    bot(ctx,cx,cy-30+3*math.sin(t*5),9,col,1,int(t*3)%8==0)
    pk=ease((t-tpk)/0.35); order=[0,2,3,4,5,1]
    for i in order:
        px,py=pos[i]; p=pop(t,ds+0.05+i*0.06,0.4)
        if p<=0: continue
        win=(i==1); a=min(1,p*3)*(1 if win else 1-0.6*pk); k=(0.6+0.4*min(p,1.08))*(1+0.28*pk if win else 1)
        ctx.save(); at(ctx,px,py,k); scard(ctx,px-78,py-84,156,168,26,a)
        if win and pk>0: rr(ctx,px-78,py-84,156,168,26); stroke(ctx,col,5,pk)
        person(ctx,px,py-36,32,PCOL[i],a); text(ctx,f'@rival_0{i+1}',('JBR',19),px,py+14,MUT,a,'cm')
        v=VW[i]*ease((t-tp-i*0.08)/1.3) if t>tp else 0; text(ctx,vfmt(v),('ExtraBold',30),px,py+50,INK,a,'cm'); ctx.restore()
    if t>tb:
        px,py=pos[1]; q=pop(t,tb,0.4); flame(ctx,px+86,py-104,34*min(q,1.15),min(1,q*3))
        ctx.save(); at(ctx,px,py+136,0.6+0.4*min(q,1.1)); rr(ctx,px-92,py+108,184,56,28); fill(ctx,GRN,min(1,q*3)); text(ctx,'PICKED',('ExtraBold',26),px-14,py+136,WHITE,min(1,q*3),'cm'); tick(ctx,px+58,py+136,13,WHITE,min(1,q*3),1); ctx.restore()
    toolchip(ctx,1,t,ds+0.25)
# ---------- demo 3: script writer ----------
SL=['Stop editing reels by hand.',"In today's fast-paced world,",'Let six agents do it.']
def d_write(ctx,t,ds,de):
    col=AG[2]['col']; tv=wd(10,'your'); to=wd(10,'old'); tr=wd(11,'writes'); tai=wd(12,'sounds')
    for i in range(4):
        x=118+i*216; p=pop(t,ds+i*0.07,0.4)
        if p<=0: continue
        a=min(1,p*3); ctx.save(); ctx.translate(x+98,440); ctx.rotate([-0.06,0.03,-0.03,0.06][i]); ctx.scale(0.7+0.3*min(p,1.06),0.7+0.3*min(p,1.06)); scard(ctx,-98,-90,196,180,20,a)
        if t>to: rr(ctx,-98,-90,196,180,20); stroke(ctx,col,4,fin(t,to+i*0.06,0.2))
        circle(ctx,-66,-58,14); fill(ctx,col,a*0.8); bar(ctx,-44,-66,90,14,'#D9D5E4',a)
        for j in range(4): bar(ctx,-78,-26+j*24,156-(50 if j==3 else 0),11,'#E7E4F0',a)
        ctx.restore()
    for i,(lb,lv) in enumerate([('tone',0.8),('pace',0.6),('words',0.9)]):
        x=110+i*300; dline(ctx,[(x+130,548),(x+130,600)],'#C9C5D6',3)
        if t>tv:
            for j in range(2): u=((t-tv)*1.6+j/2)%1.0; circle(ctx,x+130,552+u*44,6); fill(ctx,col,1-u*0.6)
        scard(ctx,x,606,260,96,26); text(ctx,lb,('Bold',32),x+28,638,INK,1,'lm'); bar(ctx,x+28,668,204,12,'#E7E4F0'); bar(ctx,x+28,668,204*lv*ease((t-tv)/0.9),12,col) if t>tv else None
        text(ctx,f'{int(100*lv*ease((t-tv)/0.9)) if t>tv else 0}%',('JB',22),x+232,638,MUT,1,'rm')
    p=pop(t,tr-0.15,0.42)
    if p>0:
        a=min(1,p*3); x,y,w,h=90,760,900,440; ctx.save(); ctx.translate(0,(1-min(p,1))*40); scard(ctx,x,y,w,h,32,a)
        text(ctx,'SCRIPT · draft 1',('JB',24),x+44,y+50,MUT,a,'lm'); chip(ctx,'in your voice',x+w-150,y+50,a,('JB',22),col,'#F3EEFF',None,46)
        span=max(0.8,min(1.8,tai-0.3-tr)); cut=ease((t-tai-0.55)/0.35); f=('Bold',46)
        for i,s in enumerate(SL):
            s_=typed(s,t,tr+span*i/3,tr+span*(i+1)/3); yy=y+140+i*86
            if i==1:
                if cut>=1: continue
                wv=text(ctx,s_,f,x+44,yy,INK,a*(1-cut),'lm')
                if t>tai:
                    strike(ctx,x+40,yy+4,x+52+tw(s,f),clamp((t-tai)/0.25),RD,6,a*(1-cut)); q=pop(t,tai+0.1,0.35)
                    chip(ctx,'sounds like AI',x+w-170,yy+62,min(1,q*3)*(1-cut),('JB',22),RD,'#FEECEC',None,46,sc=0.7+0.3*min(q,1.1))
            else: text(ctx,s_,f,x+44,yy-(86*cut if i==2 else 0),INK,a,'lm')
        if cut>0.5:
            q=pop(t,tai+0.8,0.4); tick(ctx,x+70,y+h-66,22,GRN,min(1,q*3),clamp((t-tai-0.85)/0.25)); text(ctx,'reads like you wrote it',('SemiBold',30),x+108,y+h-66,INK,min(1,q*3),'lm')
        ctx.restore()
    toolchip(ctx,2,t,max(ds+0.25,tr-0.6))
# ---------- demo 4: video maker ----------
CODE=[('<section class="scene">',V),('  <h1>Stop editing',INK),('  reels by hand.</h1>',INK),('  <p class="pop">',V),('    6 agents',INK),('  </p>',V),('</section>',V)]
def phone(ctx,x,y,w,a,t,prog=True):
    h=w*16/9; draw_shadow(ctx,x,y,w,h,w*0.14,30,0.22,a); rr(ctx,x,y,w,h,w*0.14); fill(ctx,INK,a); m=w*0.035; rr(ctx,x+m,y+m,w-2*m,h-2*m,w*0.11); ctx.set_source(G(x,y,x+w,y+h,a)); ctx.fill()
    text(ctx,'Stop editing',('ExtraBold',int(w*0.115)),x+w/2,y+h*0.30,WHITE,a,'cm'); text(ctx,'reels by hand.',('ExtraBold',int(w*0.115)),x+w/2,y+h*0.38,WHITE,a,'cm')
    circle(ctx,x+w/2,y+h*0.58,w*0.13); fill(ctx,WHITE,a*0.95); ctx.new_path(); ctx.move_to(x+w/2-w*0.04,y+h*0.58-w*0.06); ctx.line_to(x+w/2+w*0.07,y+h*0.58); ctx.line_to(x+w/2-w*0.04,y+h*0.58+w*0.06); ctx.close_path(); fill(ctx,M,a)
    if prog: bar(ctx,x+w*0.12,y+h*0.9,w*0.76,8,'#FFFFFF',a*0.35); bar(ctx,x+w*0.12,y+h*0.9,w*0.76*((t*0.35)%1.0),8,'#FFFFFF',a)
def d_make(ctx,t,ds,de):
    col=AG[3]['col']; tvid=wd(13,'video'); th=wd(14,'html')
    scard(ctx,90,356,430,150,26); text(ctx,'script.md',('JB',24),120,392,MUT,1,'lm'); tick(ctx,476,392,16,GRN,1,1)
    for j in range(3): bar(ctx,120,424+j*24,330-(110 if j==2 else 0),12,'#E7E4F0')
    arrow(ctx,305,512,305,560,col,5,1,14)
    x,y,w,h=90,572,560,600; scard(ctx,x,y,w,h,30)
    for i,cc_ in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+40+i*28,y+40,9); fill(ctx,cc_)
    text(ctx,'scene.html',('JBR',24),x+w/2,y+40,MUT,1,'cm'); ctx.new_path(); ctx.move_to(x,y+78); ctx.line_to(x+w,y+78); stroke(ctx,LINE,2)
    tot=sum(len(s) for s,_ in CODE); n=int(clamp((t-ds-0.05)/max(0.6,tvid-ds-0.1))*tot); k=0; cur=None
    for i,(s,cl) in enumerate(CODE):
        yy=y+128+i*58; text(ctx,str(i+1),('JBR',22),x+30,yy,DIM,1,'lm')
        if k<n: mm=min(len(s),n-k); text(ctx,s[:mm],('JB',27),x+74,yy,cl,1,'lm'); cur=(x+80+tw(s[:mm],('JB',27)),yy); k+=len(s)
    if cur and int(t*5)%2==0 and n<tot: ctx.rectangle(cur[0],cur[1]-18,14,36); fill(ctx,O)
    if t>th:
        q=fin(t,th,0.2); rr(ctx,x,y,w,h,30); ctx.set_source(G(x,y,x+w,y+h,q)); ctx.set_line_width(6); ctx.stroke(); pq=pop(t,th,0.4); chip(ctx,'HTML in, MP4 out',x+w/2,y+h-52,min(1,pq*3),('JB',26),h=60,grad=True,sc=0.7+0.3*min(pq,1.08))
    rp=clamp((t-ds-0.3)/max(0.5,tvid-ds-0.3)); text(ctx,'render',('JB',22),700,372,MUT,1,'lm'); bar(ctx,700,396,290,12,'#E7E4F0'); rr(ctx,700,396,max(290*rp,1),12,6); gfill(ctx,700,990); text(ctx,f'{int(rp*100)}%',('JB',22),990,372,INK,1,'rm')
    p=pop(t,tvid-0.1,0.45)
    if p>0:
        a=min(1,p*3); ctx.save(); at(ctx,845,720,0.6+0.4*min(p,1.06)); phone(ctx,700,440,290,a,t); ctx.restore()
        q=pop(t,tvid+0.2,0.4); chip(ctx,'reel.mp4',820,1010,min(1,q*3),('JB',26),h=60,sc=0.7+0.3*min(q,1.08),sh=True); tick(ctx,950,1010,20,GRN,min(1,q*3),clamp((t-tvid-0.3)/0.25))
    else:
        ctx.set_dash([12,10]); rr(ctx,700,440,290,516,40); stroke(ctx,'#CFCBDB',3); ctx.set_dash([])
    toolchip(ctx,3,t,ds+0.25)
# ---------- demo 5: editor ----------
PIECES=[('s',170),('q',70),('s',200),('q',90),('s',180),('q',60),('s',60)]; CAPW=['Stop','editing','reels','by hand.']
def d_edit(ctx,t,ds,de):
    col=AG[4]['col']; tc=wd(15,'captions'); tcut=wd(16,'cuts'); ts=wd(16,'silence'); pc=eio((t-ts)/0.6)
    x,y,w,h=90,350,900,330; draw_shadow(ctx,x,y,w,h,30,34,0.2); rr(ctx,x,y,w,h,30); ctx.set_source(lin(x,y,x+w,y+h,[(0,'#241B3D'),(1,'#3B1D4F')])); ctx.fill()
    circle(ctx,x+w/2,y+130,54); fill(ctx,WHITE,0.14); ctx.new_path(); ctx.move_to(x+w/2-16,y+104); ctx.line_to(x+w/2+28,y+130); ctx.line_to(x+w/2-16,y+156); ctx.close_path(); fill(ctx,WHITE,0.9)
    secs=52-11*pc; text(ctx,f'0:{int(round(secs)):02d}',('JB',26),x+w-36,y+44,WHITE,0.9,'rm'); text(ctx,'reel.mp4',('JBR',24),x+36,y+44,WHITE,0.7,'lm')
    f=('ExtraBold',48); ws=[tw(s,f) for s in CAPW]; tot=sum(ws)+18*3; xx=x+w/2-tot/2
    for i,(s,w_) in enumerate(zip(CAPW,ws)):
        p=pop(t,tc+i*0.13,0.3)
        if p>0:
            ctx.save(); at(ctx,xx+w_/2,y+258,0.7+0.3*min(p,1.1))
            if i==3: rr(ctx,xx-10,y+226,w_+20,64,12); gfill(ctx,xx-10,xx+w_+10,min(1,p*3))
            text(ctx,s,f,xx,y+258,WHITE,min(1,p*3),'lm'); ctx.restore()
        xx+=w_+18
    x,y,w,h=70,730,940,500; scard(ctx,x,y,w,h,30)
    for i,(lb,yy) in enumerate([('V',y+76),('A',y+196),('C',y+312)]): circle(ctx,x+46,yy,24); fill(ctx,'#EFEDF5'); text(ctx,lb,('JB',22),x+46,yy,MUT,1,'cm')
    px=x+90; rng=random.Random(3); si=0
    for kind,pw in PIECES:
        w_=pw*(1-pc) if kind=='q' else pw
        if w_>1.5:
            if kind=='s':
                rr(ctx,px+2,y+40,w_-4,72,12); fill(ctx,col,0.22); rr(ctx,px+2,y+40,w_-4,72,12); stroke(ctx,col,2.5)
                nb=int(pw/9)
                for b in range(nb): hh=14+rng.random()*74; rr(ctx,px+5+b*9,y+196-hh/2,5,hh,2.5); fill(ctx,col)
                p=pop(t,tc+si*0.14,0.35)
                if p>0: ctx.save(); at(ctx,px+w_/2,y+312,0.6+0.4*min(p,1.1)); rr(ctx,px+2,y+286,w_-4,52,12); fill(ctx,V,0.14*min(1,p*3)); rr(ctx,px+2,y+286,w_-4,52,12); stroke(ctx,V,2.5,min(1,p*3)); bar(ctx,px+14,y+306,max(8,min(w_-32,90)),12,V,min(1,p*3)); ctx.restore()
                si+=1
            else:
                hot=fin(t,tcut,0.2)*(1-pc); rr(ctx,px+2,y+40,w_-4,72,12); fill(ctx,'#EFEDF5'); nb=int(pw/9)
                for b in range(nb):
                    rng.random()
                    if 5+b*9<w_-6: rr(ctx,px+5+b*9,y+194,5,4,2); fill(ctx,DIM)
                if hot>0: rr(ctx,px+1,y+34,w_-2,312,10); fill(ctx,RD,0.14*hot); ctx.set_dash([8,6]); rr(ctx,px+1,y+34,w_-2,312,10); stroke(ctx,RD,3,hot); ctx.set_dash([])
        else:
            for b in range(int(pw/9)): rng.random()
        px+=w_
    if pc>0.02:
        ctx.set_dash([10,8]); rr(ctx,px+8,y+40,x+90+830-px-8,298,12); stroke(ctx,'#CFCBDB',2.5,pc); ctx.set_dash([]); text(ctx,'0:11 saved',('JB',24),(px+x+920)/2+4,y+190,GRN,pc,'cm')
    hx=x+90+((t-ds)*120)%max(60,px-x-90); ctx.new_path(); ctx.move_to(hx,y+28); ctx.line_to(hx,y+350); stroke(ctx,M,3); circle(ctx,hx,y+28,8); fill(ctx,M)
    ctx.new_path(); ctx.move_to(x+30,y+376); ctx.line_to(x+w-30,y+376); stroke(ctx,LINE,2)
    for i,(s,tt) in enumerate([('captions',tc+0.5),('silence cut',ts+0.6)]):
        q=pop(t,tt,0.4); xx=x+60+i*330; tick(ctx,xx,y+436,22,GRN if q>0 else DIM,1,clamp((t-tt)/0.25) if q>0 else 0); text(ctx,s,('SemiBold',32),xx+38,y+436,INK if q>0 else DIM,1,'lm')
    toolchip(ctx,4,t,ds+0.25)
# ---------- demo 6: approve, then publish ----------
def d_approve(ctx,t,ds,de):
    x,y,w,h=100,520,880,540; p=pop(t,ds,0.42); a=min(1,p*3); ta=T_APP
    ctx.save(); at(ctx,540,y+h/2,0.85+0.15*min(p,1.05)); scard(ctx,x,y,w,h,36,a); text(ctx,'APPROVAL · YOU TAP ONCE',('JB',26),x+48,y+56,MUT,a,'lm')
    phone(ctx,x+48,y+110,200,a,t,False); text(ctx,'Reel #12',('ExtraBold',64),x+300,y+170,INK,a,'lm'); text(ctx,'is ready',('ExtraBold',64),x+300,y+246,INK,a,'lm'); text(ctx,'captioned · silence cut · 0:41',('Regular',28),x+300,y+312,MUT,a,'lm')
    ok=t>=ta; k=1+0.08*math.exp(-7*(t-ta))*math.cos(16*(t-ta)) if ok else 1; bx,by,bw,bh=x+300,y+372,320,104
    ctx.save(); at(ctx,bx+bw/2,by+bh/2,k); rr(ctx,bx,by,bw,bh,26)
    if ok: fill(ctx,GRN,a); text(ctx,'Approved',('ExtraBold',40),bx+bw/2-22,by+bh/2,WHITE,a,'cm'); tick(ctx,bx+bw-52,by+bh/2,18,WHITE,a,clamp((t-ta)/0.25))
    else: fill(ctx,WHITE,a); rr(ctx,bx,by,bw,bh,26); stroke(ctx,GRN,4,a); text(ctx,'Approve',('ExtraBold',40),bx+bw/2,by+bh/2,GRN,a,'cm')
    ctx.restore(); rr(ctx,bx+bw+24,by,190,bh,26); fill(ctx,'#EFEDF5',a); text(ctx,'Edit',('Bold',36),bx+bw+24+95,by+bh/2,MUT,a,'cm'); ctx.restore()
    if 0<t-ta<0.5: q=(t-ta)/0.5; circle(ctx,bx+bw/2,by+bh/2,30+90*q); stroke(ctx,GRN,5,1-q)
    u=eio((t-ds-0.1)/max(0.3,ta-ds-0.12)); cursor(ctx,900+(bx+bw/2+30-900)*u,1260+(by+bh/2+24-1260)*u,1,2.6*(0.86 if 0<t-ta<0.12 else 1))
    q=fin(t,ta+0.2,0.25); text(ctx,'One tap. The agents do the rest.',('SemiBold',34),540,1140+(1-q)*14,MUT,q,'cm')
    badge(ctx,5)
def d_publish(ctx,t,ds,de):
    col=AG[5]['col']; tp=T_PL; ns=nsched(t)
    x,y,w,h=80,350,920,340; scard(ctx,x,y,w,h,32); text(ctx,'AUTO-SCHEDULE',('JB',26),x+44,y+52,MUT,1,'lm')
    for i,n in enumerate(PLAT):
        cx=x+100+i*144; p=pop(t,ds+i*0.05,0.35); ptile(ctx,n,cx,y+160,112*(0.6+0.4*min(p,1.08)),min(1,p*3)) if p>0 else None
        if i<ns: q=pop(t,tp+i*0.13,0.3); tick(ctx,cx+44,y+116,20*min(q,1.15),GRN,1,1,solid=True)
    bar(ctx,x+44,y+256,w-88,14,'#E7E4F0'); bar(ctx,x+44,y+256,(w-88)*ns/6,14,GRN) if ns else None
    text(ctx,f'Scheduled {ns} / 6',('JB',28),x+44,y+300,INK if ns else MUT,1,'lm')
    x,y,w,h=80,730,920,490; scard(ctx,x,y,w,h,32); text(ctx,'THIS WEEK',('JB',26),x+44,y+52,MUT,1,'lm')
    for i,dn in enumerate(DAYS):
        cx=x+44+i*120+56; text(ctx,dn,('JB',24),cx,y+118,MUT,1,'cm')
        for r in range(2):
            sy=y+150+r*150; rr(ctx,cx-52,sy,104,130,20); p=pop(t,ds+0.2+(i+r*7)*0.07,0.35)
            if r==0 and p>0:
                ctx.set_source(G(cx-52,sy,cx+52,sy+130,min(1,p*3))); ctx.fill(); ctx.new_path(); ctx.move_to(cx-12,sy+44); ctx.line_to(cx+18,sy+65); ctx.line_to(cx-12,sy+86); ctx.close_path(); fill(ctx,WHITE,min(1,p*3)*0.95)
            else: fill(ctx,'#F1EFF7'); ctx.set_dash([8,7]); rr(ctx,cx-52,sy,104,130,20); stroke(ctx,'#D5D1E0',2.5); ctx.set_dash([])
    toolchip(ctx,5,t,ds+0.25)
# ---------- end: tools, then CTA ----------
def d_tools(ctx,t,ds,de):
    tc=c(20); dim=1-0.75*ease((t-tc)/0.3); ctx.rectangle(0,0,W,H); fill(ctx,'#F7F6FB',0.86*ease((t-ds-0.35)/0.35))
    for i,A in enumerate(AG):
        r,q=divmod(i,2); x=80+q*470; y=420+r*236; p=pop(t,ds+0.55+i*0.09,0.42)
        if p<=0: continue
        a=min(1,p*3)*dim; ctx.save(); at(ctx,x+225,y+105,0.7+0.3*min(p,1.06)); scard(ctx,x,y,450,210,30,a,lc=A['col'],lw=3)
        av(ctx,A['owner'],x+74,y+80,100,a,A['col']); text(ctx,A['name'].upper(),('JB',19),x+144,y+44,A['col'],a,'lm')
        f=('ExtraBold',38) if len(A['tool'])<12 else ('ExtraBold',30); text(ctx,A['tool'],f,x+144,y+92,INK,a,'lm')
        star(ctx,x+50,y+166,15,AMB,a); v=A['stars']*(0.9+0.1*ease((t-ds-0.6-i*0.09)/0.8)); text(ctx,kfmt(v)+' stars',('JB',28),x+76,y+166,INK,a,'lm'); chip(ctx,'free',x+388,y+166,a,('JB',22),GRN,'#E9F8EE',None,44); ctx.restore()
def d_cta(ctx,t,ds,de):
    u=t-ds; p=pop(t,ds+0.05,0.45)
    if p<=0: return
    a=min(1,p*3); x,y,w,h=100,520,880,650; tk=wd(20,'crew'); tclk=P[21][0]+0.35
    ctx.save(); at(ctx,540,y+h/2,0.8+0.2*min(p,1.05)); scard(ctx,x,y,w,h,44,a,blur=44,al=0.26)
    circle(ctx,x+104,y+110,60); ctx.set_source(G(x+44,y+50,x+164,y+170,a)); ctx.fill(); circle(ctx,x+104,y+110,52); fill(ctx,WHITE,a); bot(ctx,x+104,y+110,6.2,M,a,int(t*3)%7==0)
    text(ctx,'Get the full setup',('ExtraBold',56),x+190,y+88,INK,a,'lm'); text(ctx,'6 agents · 6 free tools · 1 approval',('Medium',29),x+190,y+146,MUT,a,'lm')
    fx,fy,fw,fh=x+50,y+226,w-100,116; rr(ctx,fx,fy,fw,fh,58); fill(ctx,'#F4F2F9',a); rr(ctx,fx,fy,fw,fh,58); stroke(ctx,LINE,3,a)
    k=int(clamp((t-tk+0.2)/0.08,0,len(KW))) if t>tk-0.2 else 0; s=KW[:k]
    if k==0: text(ctx,'Add a comment...',('Medium',38),fx+48,fy+fh/2,DIM,a,'lm')
    else: text(ctx,s,('ExtraBold',54),fx+48,fy+fh/2,INK,a,'lm')
    if int(t*4)%2==0 and t<tclk: ctx.rectangle(fx+48+(tw(s,('ExtraBold',54))+8 if k else 0),fy+fh/2-32,5,64); fill(ctx,O,a)
    ok=t>=tclk; bx,by,bw,bh=x+50,y+372,w-100,124; kk=1+0.06*math.exp(-7*(t-tclk))*math.cos(16*(t-tclk)) if ok else 1
    ctx.save(); at(ctx,bx+bw/2,by+bh/2,kk); rr(ctx,bx,by,bw,bh,62)
    if ok: fill(ctx,GRN,a); text(ctx,'Sent to your DMs',('ExtraBold',44),bx+bw/2-24,by+bh/2,WHITE,a,'cm'); tick(ctx,bx+bw/2+tw('Sent to your DMs',('ExtraBold',44))/2+16,by+bh/2,20,WHITE,a,clamp((t-tclk)/0.25))
    else: gfill(ctx,bx,bx+bw,a); text(ctx,'Comment '+KW,('ExtraBold',44),bx+bw/2,by+bh/2,WHITE,a,'cm')
    ctx.restore()
    q=pop(t,tclk+0.25,0.4)
    if q>0:
        ly=y+526; rr(ctx,x+50,ly,w-100,90,28); fill(ctx,'#F3EEFF',min(1,q*3)); rr(ctx,x+50,ly,w-100,90,28); stroke(ctx,'#D9CCFF',2.5,min(1,q*3)); text(ctx,f'gopickstack.com/reels/{KW.lower()}',('JB',34),540,ly+45,V,min(1,q*3),'cm')
    else: text(ctx,'I reply with the link',('Medium',28),540,y+570,DIM,a,'cm')
    ctx.restore()
    if 0<t-tclk<0.5: qq=(t-tclk)/0.5; rr(ctx,bx-20*qq,by-20*qq,bw+40*qq,bh+40*qq,62+20*qq); stroke(ctx,GRN,5,1-qq)
    uu=eio((t-tk-0.5)/max(0.3,tclk-tk-0.52)); cursor(ctx,930+(bx+bw*0.72-930)*uu,1330+(by+bh/2+26-1330)*uu,a,2.6*(0.86 if 0<t-tclk<0.12 else 1))
# ---------- timeline ----------
DM=[(d_research,c(3),c(6),0),(d_watch,c(7),c(9),1),(d_write,c(10),c(13),2),(d_make,wd(13,'turns')-0.1,c(15),3),(d_edit,wd(15,'adds')-0.1,c(17),4),(d_approve,c(17)+0.42,c(18),None),(d_publish,wd(18,'across')-0.1,c(19),5)]
CARD=[(c(2),c(3),0),(c(6),c(7),1),(c(9),c(10),2),(c(13),wd(13,'turns')-0.1,3),(c(15),wd(15,'adds')-0.1,4),(c(18),wd(18,'across')-0.1,5)]
def draw(ctx,t):
    build_map(); cov=0.0
    for fn,ds,de,k in DM:
        if ds<=t<de+0.16: cov=max(cov,ease((t-ds)/0.2)*((1-ease((t-de)/0.16)) if t>de else 1))
    if cov<0.995: mapview(ctx,t)
    if t<c(2)+0.15:
        a=1-fin(t,c(2)-0.05,0.2)
        if a>0:
            ctx.push_group(); sticker(ctx,'6 AGENTS',330,1010,-0.07,t,wd(0,'six')); sticker(ctx,'BUILD ONCE',720,1126,0.06,t,wd(0,'once'),bg=V); sticker(ctx,'1 APPROVAL',540,1250,-0.04,t,wd(1,'one'),grad=True); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    for cs,ce,k in CARD:
        if cs+0.1<=t<ce+0.1: badge(ctx,k,fin(t,cs+0.1,0.2)*(1-fin(t,ce-0.05,0.15)) if k!=5 else fin(t,cs+0.1,0.2))
    for fn,ds,de,k in DM:
        if ds<=t<de+0.16:
            ain=ease((t-ds)/0.2); a=ain*((1-ease((t-de)/0.16)) if t>de else 1)
            if a<=0.004: continue
            ctx.push_group(); ctx.set_source_surface(_S['dbg'],0,0); ctx.paint(); ctx.save(); at(ctx,540,960,0.93+0.07*ain); fn(ctx,t,ds,de)
            if k is not None: badge(ctx,k)
            ctx.restore(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if t>=c(19): d_tools(ctx,t,c(19),c(20))
    if t>=c(20): d_cta(ctx,t,c(20),DUR)
    captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,INK,0.6,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.5,0.14))]+[(i*0.11,sfx_pop(620+i*70,480,0.06,0.12)) for i in range(6)]
EV+=[(wd(0,'six'),sfx_thud(0.24)),(wd(0,'once'),sfx_thud(0.22)),(wd(1,'one'),sfx_thud(0.26)),(wd(1,'one')+0.12,sfx_ding(0.12))]
for cs,ce,k in CARD: EV+=[(cs,sfx_whoosh(0.42,0.15))]+[(SPAN[k][0]+0.25+max(0.3,SPAN[k][1]-SPAN[k][0]-0.9)*j/5+0.5,sfx_tick(0.07)) for j in range(5)]
for fn,ds,de,k in DM: EV+=[(ds-0.04,sfx_whoosh(0.3,0.12)),(ds+0.3,sfx_pop(760,560,0.07,0.12))]
for k in range(6): EV.append((SPAN[k][1],sfx_ding(0.09)))
EV+=[(wd(3,'reddit'),sfx_pop(700,520,0.07,0.15)),(wd(3,'youtube'),sfx_pop(800,580,0.07,0.15)),(wd(3,'x'),sfx_pop(900,640,0.07,0.15))]+[(wd(4,'30')-0.5+i*0.07,sfx_tick(0.05)) for i in range(14)]+[(wd(5,'ranks'),sfx_whoosh(0.45,0.15)),(wd(5,'ranks')+0.5,sfx_ding(0.13))]
EV+=[(wd(7,'every')+i*0.12,sfx_tick(0.07)) for i in range(8)]+[(wd(8,'picks'),sfx_whoosh(0.35,0.14)),(wd(8,'blew'),sfx_thud(0.26)),(wd(8,'blew')+0.1,sfx_ding(0.15))]
EV+=[(wd(10,'your'),sfx_pop(640,480,0.08,0.13)),(wd(11,'writes'),sfx_type(18,0.065,0.08)),(wd(12,'sounds'),sfx_pop(300,170,0.18,0.24)),(wd(12,'sounds')+0.85,sfx_ding(0.13))]
EV+=[(c(13)+0.6,sfx_type(14,0.07,0.07)),(wd(13,'video')-0.1,sfx_thud(0.24)),(wd(13,'video')+0.25,sfx_ding(0.12)),(wd(14,'html'),sfx_pop(900,700,0.07,0.15))]
EV+=[(wd(15,'captions')+i*0.13,sfx_pop(820+i*60,640,0.05,0.12)) for i in range(4)]+[(wd(16,'cuts'),sfx_pop(300,180,0.14,0.2)),(wd(16,'silence'),sfx_whoosh(0.5,0.16)),(wd(16,'silence')+0.6,sfx_ding(0.13))]
EV+=[(T_APP,sfx_pop(1200,900,0.06,0.2)),(T_APP+0.12,sfx_ding(0.16))]+[(T_PL+i*0.13,sfx_pop(760+i*70,600,0.05,0.13)) for i in range(6)]
EV+=[(c(19),sfx_whoosh(0.6,0.16))]+[(c(19)+0.55+i*0.09,sfx_pop(640+i*60,500,0.06,0.13)) for i in range(6)]
EV+=[(c(20)+0.05,sfx_thud(0.22))]+[(wd(20,'crew')-0.2+i*0.08,sfx_tick(0.09)) for i in range(len(KW))]+[(P[21][0]+0.35,sfx_pop(1200,900,0.06,0.2)),(P[21][0]+0.5,sfx_ding(0.17))]
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; sc_=float(sys.argv[4]) if len(sys.argv)>4 else 0.3; ims=[still(draw,t,'/tmp/x.jpg',sc_) for t in ts]
        n=min(len(ims),int(sys.argv[5]) if len(sys.argv)>5 else 8); S2=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'black')
        for i,im in enumerate(ims): S2.paste(im,((i%n)*im.width,(i//n)*im.height))
        S2.save(sys.argv[3],quality=85)
    elif m=='audio': mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('audio',DUR)
    elif m=='dur': print(DUR, int(round(DUR*30)))
    elif m=='times':
        for i in range(len(PH)): print(i,round(P[i][0],2),round(P[i][1],2),PH[i])
    elif m=='none': pass
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
