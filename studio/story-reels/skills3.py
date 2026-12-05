# Skills world (story reel): "If you are X, use these 3 Claude skills". Dark UI, top captions with gradient highlight boxes + handles,
# a SKILL.md folder that opens into the real GitHub repo card, then a mini demo for every claim. First used on reel 174 (keyword TRAFFIC).
# Needs WORK/<name>_segs.json (one {t0,t1} per phrase in PH, same order), WORK/<name>_vo.wav, ASSETS (logo/, gh/, fonts/).
import os, sys, json, math, random, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, gfx
_S=common._S
NAME=os.environ.get('REEL','traffic'); WORK=os.environ.get('REEL_WORK','/home/user/sh3/work'); AS=os.environ.get('ASSETS','/home/user/sh3/assets'); KW=os.environ.get('KW','TRAFFIC')
BG0='#08070D'; CARD='#13111B'; CARD2='#1C1927'; LINE='#2E293B'; TXT='#F5F2FA'; MUT='#958EA7'; DIM='#5E5870'; TERRA='#D97757'; GRN='#34D399'; RD='#F87171'; AMB='#FBBF24'; BLU='#60A5FA'
_of=gfx.font
_FM={'Serif2':('InstrumentSerif-Regular.ttf',None),'JB':('JetBrainsMono-wght.ttf',700),'JBR':('JetBrainsMono-wght.ttf',450)}
def _font(w,s):
    k=(w,s)
    if k in gfx._F: return gfx._F[k]
    if w in _FM:
        fn,wg=_FM[w]; fo=ImageFont.truetype(f'{AS}/fonts/{fn}',s)
        if wg:
            try: fo.set_variation_by_axes([wg])
            except Exception: pass
        gfx._F[k]=fo; return fo
    return _of(w,s)
gfx.font=_font
# ---------- script: one entry per spoken phrase. " | " splits caption chunks, [..] = highlight box, word{spoken_form} fixes timing ----------
PH=["If you have a [website]",
 "use these [three] | [Claude skills]",
 "They turn Claude | into a full | [marketing team]",
 "and they're | [completely free]",
 "Number [one]",
 "[Marketing Skills] | by [Corey Haines]",
 "with over | [64,000{sixty-four_thousand} stars]",
 "it packs more than | [50{fifty} skills]",
 "Ask it to | fix a [landing page]",
 "write your [homepage]",
 "or build a | [5{five} email] | welcome [sequence]",
 "And every skill | reads [your product] first",
 "Number [two]",
 "is [Claude SEO] | by [Agrici Daniel]",
 "Give it [any website]",
 "and up to [18{eighteen} agents] | audit it [at once]",
 "[15{fifteen} minutes] later",
 "you get a [fix list] | sorted by | [what matters most]",
 "Number [three]",
 "is [GEO SEO] | by [Zubair Trabzada]",
 "It checks if | [AI crawlers] | like [GPTBot] | can even [read your site]",
 "It scores how | [quotable] | your pages are",
 "and writes [the file] | that tells AI | what your site [is about]",
 "So [AI search] | has a reason | to [cite you]",
 "Comment [TRAFFIC]",
 "and I'll send you | [all three links] | with the | [install commands]"]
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
    c=0
    for w,t in WORDS[i]:
        if w.startswith(key.lower()):
            if c==k: return t
            c+=1
    raise KeyError((i,key))
def c(i): return P[i][0]-0.10
T_CTA=c(24); DUR=round(P[25][1]+2.6,2)
# ---------- helpers ----------
def pop(t,t0,d=0.4): return spring((t-t0)/d) if t>t0 else 0.0
def fin(t,t0,d=0.2): return clamp((t-t0)/d)
def at(ctx,cx,cy,sc): ctx.translate(cx,cy); ctx.scale(sc,sc); ctx.translate(-cx,-cy)
def dsh(ctx,x,y,w,h,r,a=1.0,blur=40,al=0.6):
    k=('dsh',int(w),int(h),int(r),blur,al)
    if k not in _S:
        p=blur*2; im=Image.new('RGBA',(int(w)+2*p,int(h)+2*p),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((p,p+blur//2,p+int(w),p+int(h)+blur//2),int(r),fill=(0,0,0,int(255*al)))
        s=surf_from_pil(im.filter(ImageFilter.GaussianBlur(blur))); s._pad=p; _S[k]=s
    s=_S[k]; blit(ctx,s,x-s._pad,y-s._pad,a)
def card(ctx,x,y,w,h,r=30,a=1.0,fc=CARD,lc=LINE,sh=True):
    if sh: dsh(ctx,x,y,w,h,r,a)
    rr(ctx,x,y,w,h,r); fill(ctx,fc,a); rr(ctx,x,y,w,h,r); stroke(ctx,lc,2.5,a)
def gtext(ctx,s,f,x,y,a=1.0,anchor='lt',sc=1.0):
    sf=txt(s,f,'#FFFFFF'); w,h=sf.get_width()*sc,sf.get_height()*sc
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc); ctx.set_source(G(0,0,sf.get_width(),sf.get_height()*0.7,a)); ctx.mask_surface(sf,0,0); ctx.restore(); return w
def handles(ctx,bx,by,bw,bh,a=1.0,s=7):
    for (hx,hy) in [(bx,by),(bx+bw,by),(bx,by+bh),(bx+bw,by+bh)]:
        ctx.rectangle(hx-s,hy-s,2*s,2*s); fill(ctx,'#FFFFFF',a); ctx.rectangle(hx-s,hy-s,2*s,2*s); stroke(ctx,M,3,a)
def gbox(ctx,x,y,w,h,r=12,a=1.0,hd=True):
    rr(ctx,x,y,w,h,r); ctx.set_source(G(x,y,x+w,y+h,a)); ctx.fill()
    if hd: handles(ctx,x,y,w,h,a)
def goutline(ctx,x,y,w,h,r,a=1.0,lw=4,hd=True):
    rr(ctx,x,y,w,h,r); ctx.set_source(G(x,y,x+w,y+h,a)); ctx.set_line_width(lw); ctx.stroke()
    if hd: handles(ctx,x,y,w,h,a)
def bar(ctx,x,y,w,h,col=LINE,a=1.0): rr(ctx,x,y,max(w,1),h,h/2); fill(ctx,col,a)
def chip(ctx,s,cx,cy,a=1.0,f=('JB',26),fg=TXT,bg=CARD2,lc=LINE,h=56,grad=False,anchor='c',sc=1.0):
    w=tw(s,f)+40; x=cx-w/2 if anchor=='c' else cx
    ctx.save(); at(ctx,x+w/2,cy,sc)
    rr(ctx,x,cy-h/2,w,h,h/2)
    if grad: ctx.set_source(G(x,0,x+w,0,a)); ctx.fill()
    else: fill(ctx,bg,a); rr(ctx,x,cy-h/2,w,h,h/2); stroke(ctx,lc,2,a)
    text(ctx,s,f,x+w/2,cy,'#FFFFFF' if grad else fg,a,'cm'); ctx.restore(); return w
def window(ctx,x,y,w,h,title,a=1.0):
    card(ctx,x,y,w,h,30,a)
    for i,cc in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+42+i*30,y+42,9); fill(ctx,cc,a)
    f=('JBR',24); t_=tw(title,f); rr(ctx,x+w/2-t_/2-24,y+20,t_+48,44,22); fill(ctx,'#0B0910',a); text(ctx,title,f,x+w/2,y+42,MUT,a,'cm')
    ctx.move_to(x,y+84); ctx.line_to(x+w,y+84); stroke(ctx,LINE,2,a)
def wrap(s,f,maxw):
    out=[]; cur=''
    for w in s.split():
        if cur and tw(cur+' '+w,f)>maxw: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    if cur: out.append(cur)
    return out
def icon(key,file,size,color):
    import cairosvg
    svg=open(f'{AS}/logo/{file}').read().replace('<path ',f'<path fill="{color}" ')
    _S[key]=surf_from_pil(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=size,output_height=size))).convert('RGBA'))
def isurf(ctx,key,cx,cy,size,a=1.0,sc=1.0):
    sf=_S[key]; s=size/sf.get_width()*sc
    ctx.save(); ctx.translate(cx,cy); ctx.scale(s,s); ctx.set_source_surface(sf,-sf.get_width()/2,-sf.get_height()/2); ctx.paint_with_alpha(clamp(a)); ctx.restore()
def tick(ctx,cx,cy,r,col=GRN,a=1.0,p=1.0):
    circle(ctx,cx,cy,r); fill(ctx,col,a*0.18); circle(ctx,cx,cy,r); stroke(ctx,col,3,a)
    if p>0:
        pts=[(cx-r*0.42,cy+r*0.02),(cx-r*0.1,cy+r*0.34),(cx+r*0.46,cy-r*0.3)]; ctx.new_path(); ctx.move_to(*pts[0])
        if p<0.5: q=p/0.5; ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*q,pts[0][1]+(pts[1][1]-pts[0][1])*q)
        else: ctx.line_to(*pts[1]); q=(p-0.5)/0.5; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q,pts[1][1]+(pts[2][1]-pts[1][1])*q)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke(ctx,col,r*0.24,a)
def typed(s,t,t0,t1): return s[:int(clamp((t-t0)/max(0.05,t1-t0))*len(s)+0.5)]
def init():
    if 'bg' in _S: return
    rng=np.random.default_rng(4); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    base=np.zeros((H,W,3),np.float32)+np.array([8,7,13],np.float32)
    g1=np.exp(-(((xx-540)/620)**2+((yy-1040)/820)**2)); base+=g1[...,None]*np.array([20,12,34],np.float32)
    g2=np.exp(-(((xx-540)/900)**2+((yy-360)/300)**2)); base+=g2[...,None]*np.array([8,5,14],np.float32)
    base+=rng.normal(0,1.6,(H,W,1)).astype(np.float32)
    im=Image.fromarray(base.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); cx=cairo.Context(s); cx.set_source_surface(surf_from_pil(im),0,0); cx.paint()
    for k in range(5):
        cx.save(); cx.translate(540,1040); cx.scale(1,1.45); circle(cx,0,0,230+k*150); cx.restore(); cx.set_source_rgba(1,1,1,0.035-0.005*k); cx.set_line_width(2); cx.stroke()
    _S['bg']=s
    icon('gh','github.svg',256,'#FFFFFF'); icon('cl','claude.svg',512,TERRA); icon('clw','claude.svg',256,'#FFFFFF')
    for o in ('coreyhaines31','AgriciDaniel','zubair-trabzada'):
        im=Image.open(f'{AS}/gh/{o}.png').convert('RGB').resize((240,240),Image.LANCZOS); m=Image.new('L',(240,240),0); ImageDraw.Draw(m).ellipse((0,0,239,239),fill=255); im.putalpha(m); _S['av_'+o]=surf_from_pil(im)
def background(ctx,t):
    ctx.set_source_surface(_S['bg'],0,0); ctx.paint()
    for (cx,cy,r,col,ph) in [(260,820,560,V,0),(840,1300,600,M,2.1)]:
        x=cx+70*math.sin(t*0.45+ph); y=cy+60*math.cos(t*0.36+ph); ctx.set_source(rad(x,y,0,r,[(0,col,0.10),(0.6,col,0.035),(1,col,0.0)])); ctx.paint()
# ---------- captions (top) ----------
CF=('Bold',64); CH=('ExtraBold',64); CY=372
def captions(ctx,t):
    cur=None
    for i in range(len(PH)):
        if t>=P[i][0]-0.06: cur=i
    if cur is None: return
    end=P[cur][1]+0.45
    if t>end+0.15: return
    aout=1-clamp((t-end)/0.15)
    chs=CAP[cur]; k=0
    for j,ch in enumerate(chs):
        if t>=ch[0]['t']-0.05: k=j
    ch=chs[k]; gap=20; pad=18
    ws=[(tw(it['txt'],CH)+2*pad) if it['hl'] else tw(it['txt'],CF) for it in ch]; tot=sum(ws)+gap*(len(ch)-1); sc=min(1.0,960/tot)
    ctx.save(); ctx.translate(W/2,CY); ctx.scale(sc,sc); x=-tot/2
    for it,w_ in zip(ch,ws):
        p=(t-it['t']+0.05)/0.14
        if p>0:
            a=aout*min(1,p); dy=(1-ease(p))*18
            if it['hl']:
                k2=0.86+0.14*spring(clamp(p*0.5)); ctx.save(); at(ctx,x+w_/2,0,k2)
                gbox(ctx,x,-52,w_,104,14,a); text(ctx,it['txt'],CH,x+pad,0,'#FFFFFF',a,'lm'); ctx.restore()
            else: text(ctx,it['txt'],CF,x,dy,TXT,a,'lm')
        x+=w_+gap
    ctx.restore()
# ---------- folder + repo card ----------
def folder(ctx,cx,cy,sc,peek=0.3,a=1.0):
    if a<=0.003: return
    ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc); w,h=440,330
    ctx.set_source(rad(0,30,0,470,[(0,TERRA,0.34*a),(1,TERRA,0.0)])); ctx.paint()
    rr(ctx,-w/2,-h/2-46,190,100,28); fill(ctx,'#A4523B',a); rr(ctx,-w/2,-h/2,w,h,36); fill(ctx,'#A4523B',a)
    cw,ch=350,250; y0=-h/2+46-peek*200
    ctx.save(); ctx.rotate(-0.045); rr(ctx,-cw/2+8,y0,cw,ch,18); fill(ctx,'#15131D',a); rr(ctx,-cw/2+8,y0,cw,ch,18); stroke(ctx,'#3B3549',2.5,a)
    isurf(ctx,'gh',-cw/2+44,y0+38,34,a); bar(ctx,-cw/2+72,y0+30,130,14,'#4A4458',a); bar(ctx,-cw/2+28,y0+76,cw-40,10,'#2E293B',a); bar(ctx,-cw/2+28,y0+100,cw-110,10,'#2E293B',a)
    rr(ctx,-cw/2+28,y0+130,96,34,10); ctx.set_source(G(-cw/2+28,0,-cw/2+124,0,a)); ctx.fill(); bar(ctx,-cw/2+136,y0+140,70,14,'#2E293B',a); ctx.restore()
    fy=-h/2+78; ctx.new_path(); ctx.move_to(-w/2-16,fy+34); ctx.curve_to(-w/2-16,fy+8,-w/2-6,fy,-w/2+22,fy); ctx.line_to(w/2-22,fy); ctx.curve_to(w/2+6,fy,w/2+16,fy+8,w/2+16,fy+34)
    ctx.line_to(w/2+2,h/2-20); ctx.curve_to(w/2,h/2+8,w/2-14,h/2+14,w/2-36,h/2+14); ctx.line_to(-w/2+36,h/2+14); ctx.curve_to(-w/2+14,h/2+14,-w/2,h/2+8,-w/2-2,h/2-20); ctx.close_path()
    ctx.set_source(lin(0,fy,0,h/2+14,[(0,'#F5AC90'),(0.5,'#E58A6C'),(1,'#CF6D4F')],a)); ctx.fill()
    ctx.move_to(-w/2+20,fy+3); ctx.line_to(w/2-20,fy+3); stroke(ctx,'#FFD2BF',3,0.7*a)
    w1=tw('SKILL',('ExtraBold',76)); w2=tw('.md',('Medium',60)); x0=-(w1+w2+6)/2; my=fy+(h/2+14-fy)/2+2
    text(ctx,'SKILL',('ExtraBold',76),x0,my,'#FFFFFF',a,'lm'); text(ctx,'.md',('Medium',60),x0+w1+6,my+8,'#FFE9DF',a,'lm')
    ctx.restore()
REPOS=[dict(owner='coreyhaines31',repo='marketingskills',title='Marketing Skills',by='by Corey Haines',stars=64528,forks=9539,desc='Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering.',files=['skills','tools']),
       dict(owner='AgriciDaniel',repo='claude-seo',title='Claude SEO',by='by Agrici Daniel',stars=34777,forks=4391,desc='Free, open-source SEO audits inside Claude Code. 29 sub-skills and 20 specialist agents.',files=['skills','agents']),
       dict(owner='zubair-trabzada',repo='geo-seo-claude',title='GEO SEO',by='by Zubair Trabzada',stars=12137,forks=1806,desc='GEO-first SEO skill for Claude Code. Citability scoring, AI crawler analysis, schema markup and llms.txt.',files=['skills','agents'])]
def kfmt(v): return f'{v/1000:.1f}k'
def repo_card(ctx,cx,cy,R,t,ts,a=1.0,sc=1.0):
    w,h=880,640; x=cx-w/2; y=cy-h/2
    ctx.save(); at(ctx,cx,cy,sc); card(ctx,x,y,w,h,34,a,fc='#0F0D16')
    isurf(ctx,'gh',x+64,y+58,50,a); f=('Regular',32); xx=x+108; xx+=text(ctx,R['owner'],f,xx,y+58,MUT,a,'lm'); xx+=text(ctx,' / ',f,xx,y+58,DIM,a,'lm'); xx+=text(ctx,R['repo'],('Bold',32),xx,y+58,TXT,a,'lm')
    chip(ctx,'Public',x+w-90,y+58,a,('Medium',22),MUT,'#0F0D16',LINE,40)
    ctx.move_to(x,y+112); ctx.line_to(x+w,y+112); stroke(ctx,LINE,2,a)
    sf=_S['av_'+R['owner']]; ctx.save(); ctx.translate(x+40,y+142); ctx.scale(96/240,96/240); ctx.set_source_surface(sf,0,0); ctx.paint_with_alpha(a); ctx.restore()
    circle(ctx,x+88,y+190,48); ctx.set_source(G(x+40,y+142,x+136,y+238,a)); ctx.set_line_width(4); ctx.stroke()
    text(ctx,R['repo'],('ExtraBold',48),x+160,y+166,TXT,a,'lm'); text(ctx,'MIT license  ·  free',('JBR',24),x+162,y+218,GRN,a,'lm')
    fd=('Regular',30)
    for i,ln in enumerate(wrap(R['desc'],fd,w-84)[:3]): text(ctx,ln,fd,x+42,y+268+i*44,'#B9B3C7',a)
    # buttons
    by=y+424; p=clamp((t-ts)/0.9); on=t>=ts; v=R['stars']*(0.9+0.1*ease(p)) if on else R['stars']*0.9
    k=1+0.10*math.exp(-6*max(0,t-ts))*math.cos(14*max(0,t-ts)) if on else 1
    ctx.save(); at(ctx,x+42+150,by+42,k)
    rr(ctx,x+42,by,300,84,20); fill(ctx,CARD2,a)
    if on: goutline(ctx,x+42,by,300,84,20,a,4,True)
    else: rr(ctx,x+42,by,300,84,20); stroke(ctx,LINE,2.5,a)
    star(ctx,x+86,by+42,20,AMB if on else MUT,a); text(ctx,'Star',('SemiBold',30),x+118,by+42,TXT,a,'lm')
    if on: gtext(ctx,kfmt(v),('ExtraBold',38),x+326,by+42,a,'rm')
    else: text(ctx,kfmt(v),('ExtraBold',38),x+326,by+42,MUT,a,'rm')
    ctx.restore()
    rr(ctx,x+366,by,250,84,20); fill(ctx,CARD2,a); rr(ctx,x+366,by,250,84,20); stroke(ctx,LINE,2.5,a)
    text(ctx,'Fork',('SemiBold',30),x+396,by+42,TXT,a,'lm'); text(ctx,kfmt(R['forks']),('Bold',34),x+596,by+42,MUT,a,'rm')
    rr(ctx,x+640,by,198,84,20); fill(ctx,'#12261F',a); rr(ctx,x+640,by,198,84,20); stroke(ctx,'#1F5C47',2.5,a); text(ctx,'<> Code',('SemiBold',30),x+739,by+42,GRN,a,'cm')
    for i,fn in enumerate(R['files']):
        yy=y+544+i*46; rr(ctx,x+44,yy-13,34,26,6); fill(ctx,BLU,a*0.85); text(ctx,fn,('JBR',26),x+96,yy,TXT,a,'lm'); bar(ctx,x+300,yy-6,330-i*70,12,LINE,a); bar(ctx,x+w-150,yy-6,106,12,LINE,a)
    ctx.restore()
def s_repo(k,iNum,iName,star_t=None):
    R=REPOS[k]
    def f(ctx,t,t0,t1):
        tn=P[iName][0]-0.10; q=ease((t-tn)/0.5); ts=star_t() if star_t else tn+0.75
        if q<0.999:
            p=pop(t,t0+0.02,0.5); pk=0.28+0.55*eio((t-t0-0.3)/0.6)+q*0.7
            folder(ctx,540,1060+q*330,(0.5+0.5*min(p,1.06))*(1-0.4*q),pk,min(1,p*3)*(1-q))
        if q>0.001:
            repo_card(ctx,540,950+(1-q)*90,R,t,ts,q,0.5+0.5*q)
            p2=fin(t,tn+0.25,0.3)
            if p2>0:
                text(ctx,R['title'],('Serif2',108),540,1296+(1-ease(p2))*24,TXT,p2,'ct'); text(ctx,R['by'],('Serif2',52),540,1424+(1-ease(p2))*24,MUT,p2*fin(t,tn+0.4,0.3),'ct')
    return f
# ---------- hook scenes ----------
def s_site(ctx,t,t0,t1):
    x,y,w,h=110,600,860,880; p=1.0; a=1.0
    ctx.save(); at(ctx,540,y+h/2,0.9+0.1*min(p,1.05)); window(ctx,x,y,w,h,'your-site.com',a)
    circle(ctx,x+70,y+140,18); ctx.set_source(G(x+52,0,x+88,0,a)); ctx.fill(); bar(ctx,x+104,y+132,120,16,'#3A3448',a)
    for i in range(3): bar(ctx,x+w-330+i*100,y+134,70,12,LINE,a)
    bar(ctx,x+60,y+220,520,40,'#3A3448',a); bar(ctx,x+60,y+280,380,40,'#3A3448',a); bar(ctx,x+60,y+356,460,14,LINE,a); bar(ctx,x+60,y+386,360,14,LINE,a)
    rr(ctx,x+60,y+430,200,64,32); fill(ctx,'#3A3448',a); rr(ctx,x+620,y+200,180,300,24); fill(ctx,CARD2,a)
    cx_,cy_,cw,ch=x+40,y+540,w-80,300; q=pop(t,t0-0.4,0.45)
    if q>0:
        ctx.save(); at(ctx,cx_+cw/2,cy_+ch/2,0.85+0.15*min(q,1.05)); aa=a*min(1,q*3); card(ctx,cx_,cy_,cw,ch,26,aa,CARD2)
        text(ctx,'Visitors today',('Medium',30),cx_+36,cy_+30,MUT,aa); n=3; text(ctx,str(n),('ExtraBold',128),cx_+36,cy_+70,TXT,aa)
        chip(ctx,'flat',cx_+cw-80,cy_+56,aa,('JB',24),RD,'#2A1418','#5A2228',46)
        pts=[(cx_+250+i*(cw-300)/40,cy_+226+6*math.sin(i*0.9)+3*math.sin(i*2.3)) for i in range(41)]; m=max(2,int(len(pts)*(0.35+0.65*ease((t-t0)/0.9))))
        line(ctx,pts[:m]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,RD,14,aa*0.14); line(ctx,pts[:m]); stroke(ctx,RD,5,aa)
        ex,ey=pts[m-1]; circle(ctx,ex,ey,9+3*math.sin(t*8)); fill(ctx,RD,aa)
        ctx.move_to(cx_+250,cy_+250); ctx.line_to(cx_+cw-36,cy_+250); stroke(ctx,LINE,2,aa); ctx.restore()
    ctx.restore()
def s_three(ctx,t,t0,t1):
    tt=t0+0.05; tc=wd(1,'claude')
    for k in range(3):
        p=pop(t,tt+k*0.10,0.45)
        if p>0: folder(ctx,230+k*310,1330,0.60*(0.6+0.4*min(p,1.08)),0.3,min(1,p*3))
    p=pop(t,tc,0.5)
    if p>0:
        a=min(1,p*3); ctx.set_source(rad(540,800,0,520,[(0,TERRA,0.30*a),(1,TERRA,0.0)])); ctx.paint()
        ctx.save(); ctx.translate(540,800); ctx.rotate(0.25*(1-min(p,1))+0.05*math.sin(t*1.3)); ctx.translate(-540,-800); isurf(ctx,'cl',540,800,330,a,0.5+0.5*min(p,1.08)); ctx.restore()
        f=('ExtraBold',84); w1=tw('Claude ',f); w2=tw('Skills',f); x=540-(w1+w2)/2; text(ctx,'Claude ',f,x,1066,TXT,a,'lm'); text(ctx,'Skills',f,x+w1,1066,TERRA,a,'lm')
ROLES=[('Copywriter','/copywriting',V),('SEO lead','/seo-audit',M),('CRO','/cro',O),('Email','/emails',GRN),('Ads','/ads',BLU),('Analyst','/analytics',AMB)]
def ring(n,rx,ry,cx=540,cy=1060,a0=-90): return [(cx+rx*math.cos(math.radians(a0+i*360/n)),cy+ry*math.sin(math.radians(a0+i*360/n))) for i in range(n)]
def s_team(ctx,t,t0,t1):
    ti=wd(2,'into'); pos=ring(6,330,410); step=min(0.2,(t1-ti-0.3)/6)
    for i,(px,py) in enumerate(pos):
        p=fin(t,ti+i*step,0.25)
        if p>0: ctx.move_to(540,1060); ctx.line_to(540+(px-540)*ease(p),1060+(py-1060)*ease(p)); ctx.set_source(G(540,1060,px,py,0.55)); ctx.set_line_width(3); ctx.stroke()
    ctx.set_source(rad(540,1060,0,330,[(0,TERRA,0.26),(1,TERRA,0.0)])); ctx.paint()
    circle(ctx,540,1060,112); fill(ctx,'#17131C'); circle(ctx,540,1060,112); stroke(ctx,'#3A3046',3); isurf(ctx,'cl',540,1060,150,1,1+0.04*math.sin(t*5))
    for i,((px,py),(nm,sk,col)) in enumerate(zip(pos,ROLES)):
        p=pop(t,ti+i*step+0.1,0.42)
        if p<=0: continue
        a=min(1,p*3); w,h=300,116; ctx.save(); at(ctx,px,py,0.6+0.4*min(p,1.08)); card(ctx,px-w/2,py-h/2,w,h,28,a,CARD2)
        circle(ctx,px-w/2+52,py,26); fill(ctx,col,a*0.20); circle(ctx,px-w/2+52,py,26); stroke(ctx,col,3,a); circle(ctx,px-w/2+52,py,9); fill(ctx,col,a)
        text(ctx,nm,('ExtraBold',34),px-w/2+94,py-20,TXT,a,'lm'); text(ctx,sk,('JBR',22),px-w/2+94,py+24,MUT,a,'lm'); ctx.restore()
def s_free(ctx,t,t0,t1):
    tf=wd(3,'completely'); p=pop(t,tf,0.5)
    if p>0:
        a=min(1,p*3); ctx.save(); at(ctx,540,900,0.55+0.45*min(p,1.08)); f=('Black',470); w_=tw('$0',f)
        ctx.set_source(rad(540,900,0,620,[(0,M,0.20*a),(1,M,0.0)])); ctx.paint(); gtext(ctx,'$0',f,540,900,a,'cm'); goutline(ctx,540-w_/2-40,900-250,w_+80,500,8,a*fin(t,tf+0.15,0.2),4); ctx.restore()
    for i,R in enumerate(REPOS):
        q=pop(t,tf+0.3+i*0.12,0.4)
        if q>0:
            a=min(1,q*3); y=1280+i*92; ctx.save(); at(ctx,540,y,0.7+0.3*min(q,1.06)); card(ctx,170,y-38,740,76,38,a,CARD2,sh=False)
            text(ctx,R['repo'],('JB',30),214,y,TXT,a,'lm'); text(ctx,'MIT',('JB',26),716,y,GRN,a,'rm'); text(ctx,'$0',('ExtraBold',34),866,y,TXT,a,'rm'); tick(ctx,760,y,17,GRN,a,1); ctx.restore()
# ---------- skill 1 demos ----------
SK=['ab-testing','ad-creative','ads','ai-seo','analytics','aso','attribution','churn-prevention','co-marketing','cold-email','community-marketing','competitor-profiling','competitors','content-strategy','conversion-tracking','copy-editing','copywriting','cro','customer-research','directory-submissions','emails','events','free-tools','image','influencer-marketing','launch','lead-magnets','link-building','marketing-council','marketing-ideas','marketing-loops','marketing-plan','marketing-psychology','offers','onboarding','paywalls','popups','pricing','product-marketing','programmatic-seo','prospecting','public-relations','referrals','reverse-engineer-marketing','revops','sales-enablement','schema','seo-audit','signup','site-architecture','sms','social','video']
HOT={'cro','copywriting','emails','seo-audit','ads','pricing','launch','social'}
def chip_layout():
    if 'chips' in _S: return _S['chips']
    f=('JBR',25); rows=[]; cur=[]; cw=0
    for s in SK:
        w=tw(s,f)+34
        if cur and cw+w+10>950: rows.append((cur,cw)); cur=[]; cw=0
        cur.append((s,w)); cw+=w+(10 if len(cur)>1 else 0)
    rows.append((cur,cw)); out=[]; y=668
    for r,cw in rows:
        x=540-cw/2
        for s,w in r: out.append((s,x,y,w)); x+=w+10
        y+=62
    _S['chips']=out; return out
def s_wall(ctx,t,t0,t1):
    L=chip_layout(); n=len(L); span=max(0.5,min(1.3,t1-t0-0.5)); f=('JBR',25); shown=0
    for i,(s,x,y,w) in enumerate(L):
        ti=t0+0.05+span*i/n; p=pop(t,ti,0.3)
        if p<=0: continue
        shown+=1; a=min(1,p*3); ctx.save(); at(ctx,x+w/2,y,0.6+0.4*min(p,1.1)); rr(ctx,x,y-25,w,50,25)
        if s in HOT: ctx.set_source(G(x,0,x+w,0,a)); ctx.fill()
        else: fill(ctx,CARD2,a); rr(ctx,x,y-25,w,50,25); stroke(ctx,LINE,2,a)
        text(ctx,s,f,x+w/2,y,'#FFFFFF' if s in HOT else '#C9C3D6',a,'cm'); ctx.restore()
    f2=('ExtraBold',72); s1=str(shown); w1=tw(s1,f2); w2=tw(' skills',('Bold',56)); x=540-(w1+w2)/2
    gtext(ctx,s1,f2,x,566,1,'lm'); text(ctx,' skills',('Bold',56),x+w1,570,TXT,1,'lm')
FIXES=['Clear headline','One button, up top','Proof next to it']
def s_page(ctx,t,t0,t1):
    x,y,w,h=110,560,860,960; tb=c(9); tf=wd(8,'fix'); tl=wd(8,'landing'); copy=t>=tb
    window(ctx,x,y,w,h,'your-site.com')
    chip(ctx,'/copywriting' if copy else '/cro',x+w-34,y+42,1,('JB',24),'#FFFFFF',h=46,grad=True,anchor='r' if False else 'c') if False else None
    cw_=tw('/copywriting' if copy else '/cro',('JB',24))+40; chip(ctx,'/copywriting' if copy else '/cro',x+w-30-cw_/2,y+42,1,('JB',24),h=46,grad=True)
    circle(ctx,x+66,y+136,16); ctx.set_source(G(x+50,0,x+82,0)); ctx.fill(); bar(ctx,x+96,y+128,110,16,'#3A3448')
    for i in range(3): bar(ctx,x+w-320+i*96,y+130,66,12,LINE)
    hx=x+56; hy=y+210
    if not copy:
        bar(ctx,hx,hy,470,44,'#3A3448'); bar(ctx,hx,hy+62,330,44,'#3A3448'); bar(ctx,hx,hy+140,420,14,LINE); bar(ctx,hx,hy+170,300,14,LINE)
        pf=ease((t-tf)/0.35)
        if pf>0: goutline(ctx,hx-14,hy-14,500,134,10,pf,4)
    else:
        f=('ExtraBold',46); s1=typed('Invoices that',t,tb+0.05,tb+0.3); s2=typed('send themselves.',t,tb+0.3,tb+0.62)
        text(ctx,s1,f,hx,hy-8,TXT); gtext(ctx,s2,f,hx,hy+48,1) if s2 else None
        if t<tb+0.7 and int(t*7)%2==0: ww=tw(s2,f) if s2 else tw(s1,f); ctx.rectangle(hx+ww+8,(hy+48 if s2 else hy-8)+8,5,48); fill(ctx,O)
        s3=typed('Set it up once. Get paid on time.',t,tb+0.62,tb+0.92); text(ctx,s3,('Medium',26),hx,hy+128,MUT)
    # CTA button travels from below the fold to the hero
    fold=y+640; pm=eio((t-tl)/0.5); bx=hx; by=(fold+110)+(hy+204-(fold+110))*pm; on=pm>0.5
    rr(ctx,bx,by,250,76,38)
    if on: ctx.set_source(G(bx,0,bx+250,0)); ctx.fill(); text(ctx,'Start free',('Bold',30),bx+125,by+38,'#FFFFFF',1,'cm')
    else: fill(ctx,'#3A3448')
    if 0<t-tl-0.45<0.5: q=(t-tl-0.45)/0.5; rr(ctx,bx-20*q,by-20*q,250+40*q,76+40*q,38+20*q); stroke(ctx,M,4,1-q)
    # proof row next to the button
    pp=pop(t,tl+0.5,0.4)
    if pp>0:
        for i in range(4): circle(ctx,hx+300+i*34,hy+242,20); fill(ctx,[V,M,O,BLU][i],min(1,pp*3)); circle(ctx,hx+300+i*34,hy+242,20); stroke(ctx,CARD,4,min(1,pp*3))
        for i in range(5): star(ctx,hx+306+i*26,hy+292,11,AMB,min(1,pp*3))
    ctx.set_dash([14,12]); ctx.move_to(x+30,fold); ctx.line_to(x+w-30,fold); stroke(ctx,DIM,3); ctx.set_dash([]); text(ctx,'the fold',('JBR',22),x+w-44,fold-26,DIM,1,'rm')
    for i in range(3): rr(ctx,x+56+i*256,fold+250,232,150,20); fill(ctx,CARD2)
    # checklist
    cx_,cy_=x+w-330,y+190
    for i,s in enumerate(FIXES):
        p=pop(t,tf+0.2+i*0.26,0.4)
        if p<=0: continue
        a=min(1,p*3); yy=cy_+i*100; ctx.save(); at(ctx,cx_+150,yy+40,0.7+0.3*min(p,1.06)); card(ctx,cx_,yy,300,80,22,a,CARD2); tick(ctx,cx_+42,yy+40,19,GRN,a,clamp((t-tf-0.3-i*0.26)/0.25)); text(ctx,s,('SemiBold',23),cx_+74,yy+40,TXT,a,'lm'); ctx.restore()
MAILS=[('Day 0','Welcome aboard'),('Day 1','Your first quick win'),('Day 3','How others use it'),('Day 5','The feature you missed'),('Day 7','Ready to upgrade?')]
def s_mail(ctx,t,t0,t1):
    tb=t0+0.03; step=min(0.42,(wd(10,'sequence')+0.1-tb)/4.6); x0=120; y0=610
    pl=ease((t-tb)/(step*5+0.2)); ctx.move_to(x0+56,y0+70); ctx.line_to(x0+56,y0+70+pl*4*168); ctx.set_source(G(0,y0,0,y0+800)); ctx.set_line_width(5); ctx.stroke()
    for i,(d,s) in enumerate(MAILS):
        p=pop(t,tb+i*step,0.42)
        if p<=0: continue
        a=min(1,p*3); y=y0+i*168; circle(ctx,x0+56,y+70,30); fill(ctx,BG0,a); circle(ctx,x0+56,y+70,30); ctx.set_source(G(x0+26,y+40,x0+86,y+100,a)); ctx.set_line_width(5); ctx.stroke(); text(ctx,str(i+1),('ExtraBold',30),x0+56,y+70,TXT,a,'cm')
        ctx.save(); ctx.translate((1-ease(min(p,1)))*120,0); card(ctx,x0+130,y,720,140,28,a,CARD2)
        ex,ey=x0+166,y+42; rr(ctx,ex,ey,78,56,10); fill(ctx,'#262133',a); rr(ctx,ex,ey,78,56,10); stroke(ctx,'#4A4458',2.5,a); line(ctx,[(ex+4,ey+6),(ex+39,ey+32),(ex+74,ey+6)]); stroke(ctx,'#8F88A0',3,a)
        text(ctx,s,('Bold',36),x0+272,y+48,TXT,a,'lm'); bar(ctx,x0+272,y+88,330-i*30,12,'#3A3448',a); chip(ctx,d,x0+130+720-82,y+48,a,('JB',22),MUT,'#15121C',LINE,42); ctx.restore()
NODES=['cro','copywriting','emails','seo-audit','ads','pricing']
def s_ctx(ctx,t,t0,t1):
    tr=wd(11,'reads'); pos=ring(6,350,430); cx,cy=540,1060
    for i,(px,py) in enumerate(pos):
        ctx.move_to(cx,cy); ctx.line_to(px,py); stroke(ctx,LINE,3)
        for k in range(3):
            u=((t-tr)*0.9-k*0.33-i*0.05)%1.0
            if t>tr: circle(ctx,cx+(px-cx)*u,cy+(py-cy)*u,7); ctx.set_source(G(cx,cy,px,py,1-u*0.5)); ctx.fill()
    for i,((px,py),s) in enumerate(zip(pos,NODES)):
        p=pop(t,t0+0.1+i*0.07,0.4)
        if p>0: chip(ctx,s,px,py,min(1,p*3),('JB',28),h=64,grad=t>tr+0.45+i*0.06,sc=0.7+0.3*min(p,1.06))
    p=pop(t,t0,0.45); a=min(1,p*3); w,h=330,400; x=cx-w/2; y=cy-h/2
    ctx.save(); at(ctx,cx,cy,0.7+0.3*min(p,1.06)); card(ctx,x,y,w,h,26,a,'#17141F')
    hot=fin(t,wd(11,'your'),0.2)
    if hot>0: goutline(ctx,x,y,w,h,26,hot,5,True)
    text(ctx,'product-',('JB',27),x+30,y+30,TXT,a); text(ctx,'marketing.md',('JB',27),x+30,y+66,TXT,a)
    for j,lb in enumerate(['Product','Audience','Positioning']):
        yy=y+134+j*84; text(ctx,lb,('Medium',23),x+30,yy,MUT,a); bar(ctx,x+30,yy+38,w-60-j*40,14,'#3A3448',a)
    ctx.restore()
# ---------- skill 2 demos ----------
AG=['technical','content','schema','sitemap','performance','visual','geo','agentic','local','maps','google','backlinks','cluster','sxo','drift','ecommerce','flow','image-gen']
def s_term(ctx,t,t0,t1):
    x,y,w,h=110,700,860,470; p=pop(t,t0,0.45); a=min(1,p*3)
    ctx.save(); at(ctx,540,y+h/2,0.88+0.12*min(p,1.05)); window(ctx,x,y,w,h,'claude code',a)
    f=('JB',40); s=typed('/seo audit',t,t0+0.15,t0+0.6); text(ctx,'>',f,x+44,y+150,TERRA,a,'lm'); gtext(ctx,s,f,x+92,y+150,a,'lm') if s else None
    s2=typed('https://your-site.com',t,t0+0.6,max(t0+1.0,t1-0.25)); text(ctx,s2,('JB',40),x+92,y+218,TXT,a,'lm')
    if int(t*5)%2==0: ww=tw(s2,f) if s2 else tw(s,f) if s else 0; ctx.rectangle(x+100+ww,(y+218 if s2 else y+150)-26,20,52); fill(ctx,O,a)
    q=fin(t,t1-0.3,0.2); text(ctx,'reading your site...',('JBR',28),x+92,y+310,MUT,a*q,'lm')
    for i,sx in enumerate(['29 sub-skills','20 agents']): chip(ctx,sx,x+190+i*300,y+396,a,('JB',26),h=54)
    ctx.restore()
def s_agents(ctx,t,t0,t1):
    ta=t0+0.03; sp=max(0.045,(wd(15,'audit')-ta)/18); x0=100; y0=610; tw_,th,g=280,118,20; n=0
    for i,nm in enumerate(AG):
        r,cc=divmod(i,3); x=x0+cc*(tw_+g); y=y0+r*(th+g); ti=ta+i*sp; p=pop(t,ti,0.35)
        if p<=0:
            rr(ctx,x,y,tw_,th,24); stroke(ctx,'#1E1A28',2.5); continue
        n+=1; a=min(1,p*3); ctx.save(); at(ctx,x+tw_/2,y+th/2,0.75+0.25*min(p,1.06)); card(ctx,x,y,tw_,th,24,a,CARD2,sh=False)
        pr=clamp((t-ti-0.2)/(0.55+0.3*((i*7)%5)/4)); cx,cy=x+56,y+th/2; circle(ctx,cx,cy,26); stroke(ctx,'#3A3448',6,a)
        if pr>=1: tick(ctx,cx,cy,26,GRN,a,1)
        else:
            ctx.new_path(); ctx.arc(cx,cy,26,-math.pi/2+t*3,-math.pi/2+t*3+2*math.pi*max(0.08,pr)); ctx.set_source(G(cx-26,cy-26,cx+26,cy+26,a)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        f=('JB',25) if len(nm)<=10 else ('JB',22); text(ctx,nm,f,x+98,y+th/2-14,TXT,a,'lm'); text(ctx,'done' if pr>=1 else 'auditing',('JBR',20),x+98,y+th/2+20,GRN if pr>=1 else MUT,a,'lm'); ctx.restore()
    f2=('ExtraBold',64); s1=str(n); w1=tw(s1,f2); w2=tw(' agents, in parallel',('Bold',44)); x=540-(w1+w2)/2
    if n: gtext(ctx,s1,f2,x,546,1,'lm'); text(ctx,' agents, in parallel',('Bold',44),x+w1,550,TXT,1,'lm')
def s_timer(ctx,t,t0,t1):
    p=ease((t-t0-0.05)/0.8); cx,cy,r=540,1010,300; a=fin(t,t0,0.15)
    ctx.set_source(rad(cx,cy,0,560,[(0,V,0.20*a),(1,V,0.0)])); ctx.paint()
    circle(ctx,cx,cy,r); stroke(ctx,'#1E1A28',26,a); ctx.new_path(); ctx.arc(cx,cy,r,-math.pi/2,-math.pi/2+2*math.pi*max(0.002,p)); ctx.set_source(G(cx-r,cy-r,cx+r,cy+r,a)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for k in range(60):
        an=-math.pi/2+k*math.pi/30; r0=r-52; r1=r-(74 if k%5==0 else 62); ctx.move_to(cx+r0*math.cos(an),cy+r0*math.sin(an)); ctx.line_to(cx+r1*math.cos(an),cy+r1*math.sin(an)); stroke(ctx,MUT if k/60<=p else '#2E293B',3 if k%5 else 5,a)
    sec=int(900*p); s=f'{sec//60:02d}:{sec%60:02d}'; gtext(ctx,s,('JB',150),cx,cy-10,a,'cm'); text(ctx,'minutes',('Medium',34),cx,cy+92,MUT,a,'cm')
    q=pop(t,t0+0.3,0.4)
    if q>0: chip(ctx,'a full site audit: 10 to 15 min',540,1420,min(1,q*3),('JB',28),h=64,sc=0.7+0.3*min(q,1.06))
ROWS=[('Site blocked in robots.txt','Google cannot read 14 pages','Critical',RD),('Slow on mobile','Main content loads in 4.8 s','High',O),('No Product schema','Rich results are not eligible','High',O),('Thin About page','Weak trust signals','Medium',AMB),('Images missing alt text','23 images','Low',MUT)]
START=[3,0,4,1,2]
def s_fix(ctx,t,t0,t1):
    x,y,w,h=100,560,880,960; ts=wd(17,'sorted'); tm=wd(17,'what'); card(ctx,x,y,w,h,34)
    text(ctx,'SEO audit',('ExtraBold',44),x+44,y+38,TXT); text(ctx,'your-site.com',('JBR',26),x+44,y+100,MUT); chip(ctx,'action plan',x+w-130,y+70,1,('JB',24),h=48,grad=True)
    ctx.move_to(x,y+152); ctx.line_to(x+w,y+152); stroke(ctx,LINE,2); q=eio((t-ts)/0.55); rh=148
    order=sorted(range(5),key=lambda i:(START.index(i)*(1-q)+i*q)*-1)   # draw lower rows first
    for i in order:
        title,sub,pr,col=ROWS[i]; p=pop(t,t0+0.08+START.index(i)*0.07,0.4)
        if p<=0: continue
        a=min(1,p*3); slot=START.index(i)*(1-q)+i*q; yy=y+176+slot*rh; lift=math.sin(math.pi*q)*(12 if i%2 else -12)
        ctx.save(); ctx.translate(lift,0); card(ctx,x+28,yy,w-56,rh-18,24,a,CARD2,sh=(0<q<1))
        if i==0 and t>tm: goutline(ctx,x+28,yy,w-56,rh-18,24,fin(t,tm,0.2),5,True)
        num=str(i+1) if q>0.5 else str(START.index(i)+1); circle(ctx,x+84,yy+65,28); fill(ctx,'#262133',a); text(ctx,num,('ExtraBold',28),x+84,yy+65,TXT if q>0.5 else MUT,a,'cm')
        text(ctx,title,('Bold',32),x+132,yy+44,TXT,a,'lm'); text(ctx,sub,('Regular',24),x+132,yy+88,MUT,a,'lm')
        pw=tw(pr,('JB',22))+36; rr(ctx,x+w-56-pw,yy+43,pw,44,22); fill(ctx,col,a*0.18); rr(ctx,x+w-56-pw,yy+43,pw,44,22); stroke(ctx,col,2,a); text(ctx,pr,('JB',22),x+w-56-pw/2,yy+65,col,a,'cm'); ctx.restore()
# ---------- skill 3 demos ----------
BOTS=[('GPTBot','Blocked'),('ClaudeBot','Allowed'),('PerplexityBot','Allowed'),('Google-Extended','Blocked'),('CCBot','Allowed'),('Applebot-Extended','Allowed'),('Bytespider','Blocked')]
def s_bots(ctx,t,t0,t1):
    x,y,w,h=110,560,860,960; window(ctx,x,y,w,h,'robots.txt'); tg=wd(20,'gptbot'); tr=wd(20,'can')
    text(ctx,'# who can read your site',('JBR',26),x+44,y+112,DIM)
    times=[tg]+[tg+0.35+i*max(0.12,(t1-tg-0.6)/6) for i in range(6)]
    for i,((nm,stt),ti) in enumerate(zip(BOTS,times)):
        yy=y+170+i*100; p=fin(t,t0+0.05+i*0.05,0.2); done=t>=ti; col=(GRN if stt=='Allowed' else RD)
        if 0<=t-ti<0.3: rr(ctx,x+24,yy,w-48,84,18); ctx.set_source(G(x,0,x+w,0,0.22*(1-(t-ti)/0.3))); ctx.fill()
        sh=8*math.sin((t-ti)*60)*max(0,1-(t-ti)/0.3) if (done and stt=='Blocked' and i==0) else 0
        text(ctx,'User-agent:',('JBR',28),x+44,yy+42,DIM,p,'lm'); text(ctx,nm,('JB',34),x+250+sh,yy+42,TXT if done else MUT,p,'lm')
        if done:
            q=pop(t,ti,0.3); pw=tw(stt,('JB',24))+40; ctx.save(); at(ctx,x+w-44-pw/2,yy+42,0.6+0.4*min(q,1.1)); rr(ctx,x+w-44-pw,yy+17,pw,50,25); fill(ctx,col,0.18); rr(ctx,x+w-44-pw,yy+17,pw,50,25); stroke(ctx,col,2.5); text(ctx,stt,('JB',24),x+w-44-pw/2,yy+42,col,1,'cm'); ctx.restore()
        else: bar(ctx,x+w-164,yy+34,120,16,LINE,p)
    q=pop(t,tr,0.4)
    if q>0: chip(ctx,'14+ AI crawlers checked',540,y+h-64,min(1,q*3),('JB',28),h=64,grad=True,sc=0.7+0.3*min(q,1.06))
def s_quote(ctx,t,t0,t1):
    tq=wd(21,'quotable'); x,y,w,h=80,580,560,900; card(ctx,x,y,w,h,30); bar(ctx,x+40,y+44,330,30,'#4A4458'); bar(ctx,x+40,y+92,210,14,LINE)
    for i in range(3): bar(ctx,x+40,y+150+i*34,w-80-(60 if i==2 else 0),14,'#2E293B')
    py=y+270; ph=250; hot=fin(t,tq,0.2)
    for i in range(6): bar(ctx,x+56,py+26+i*34,w-112-(90 if i==5 else 0),14,'#6B6480' if hot>0 else '#2E293B')
    if hot>0: rr(ctx,x+36,py,w-72,ph,10); ctx.set_source(G(x,py,x+w,py+ph,0.14*hot)); ctx.fill(); goutline(ctx,x+36,py,w-72,ph,10,hot,4); chip(ctx,'148 words',x+w-150,py,hot,('JB',22),h=42,grad=True)
    for i in range(8): bar(ctx,x+40,y+560+i*34,w-80-(140 if i in (3,7) else 0),14,'#2E293B')
    gx,gy,gw,gh=670,640,330,520; p=pop(t,t0+0.1,0.42); a=min(1,p*3)
    ctx.save(); at(ctx,gx+gw/2,gy+gh/2,0.8+0.2*min(p,1.05)); card(ctx,gx,gy,gw,gh,30,a,CARD2)
    text(ctx,'Citability',('Bold',34),gx+gw/2,gy+36,TXT,a,'ct'); v=82*ease((t-tq)/0.8) if t>tq else 0; cx,cy,r=gx+gw/2,gy+270,112
    ctx.new_path(); ctx.arc(cx,cy,r,math.pi*0.75,math.pi*2.25); stroke(ctx,'#2E293B',22,a)
    if v>0: ctx.new_path(); ctx.arc(cx,cy,r,math.pi*0.75,math.pi*(0.75+1.5*v/100)); ctx.set_source(G(cx-r,cy,cx+r,cy,a)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    gtext(ctx,str(int(round(v))),('ExtraBold',100),cx,cy-6,a,'cm'); text(ctx,'/ 100',('Medium',26),cx,cy+62,MUT,a,'cm')
    text(ctx,'sweet spot',('Medium',24),gx+gw/2,gy+410,MUT,a,'ct'); text(ctx,'134 to 167 words',('JB',26),gx+gw/2,gy+446,TXT,a,'ct'); ctx.restore()
    for i,s in enumerate(['answers one question','stands on its own','has a real number']):
        q=pop(t,tq+0.35+i*0.18,0.4)
        if q>0: yy=1210+i*84; tick(ctx,700,yy,18,GRN,min(1,q*3),1); text(ctx,s,('SemiBold',25),732,yy,TXT,min(1,q*3),'lm')
LL=[('# Your Site',TXT,'JB'),('> What you sell, in one line.',MUT,'JBR'),('',TXT,'JBR'),('## Pages',TERRA,'JB'),('- [Pricing](/pricing)','#C4B5FD','JBR'),('- [Docs](/docs)','#C4B5FD','JBR'),('- [Blog](/blog)','#C4B5FD','JBR'),('',TXT,'JBR'),('## About',TERRA,'JB'),('- [Who we are](/about)','#C4B5FD','JBR')]
def s_llms(ctx,t,t0,t1):
    x,y,w,h=110,600,860,860; p=pop(t,t0,0.45); a=min(1,p*3); ctx.save(); at(ctx,540,y+h/2,0.9+0.1*min(p,1.05)); window(ctx,x,y,w,h,'llms.txt',a)
    tot=sum(len(s) for s,_,_ in LL); n=int(clamp((t-t0-0.2)/max(0.6,t1-t0-0.5))*tot); k=0; cur=None
    for i,(s,col,fw) in enumerate(LL):
        yy=y+150+i*66; text(ctx,f'{i+1:>2}',('JBR',26),x+40,yy,DIM,a,'lm')
        if k>=n: continue
        m=min(len(s),n-k); f=(fw,36); text(ctx,s[:m],f,x+110,yy,col,a,'lm'); cur=(x+116+tw(s[:m],f) if m else x+110,yy); k+=len(s)
    if cur and int(t*5)%2==0: ctx.rectangle(cur[0],cur[1]-24,18,48); fill(ctx,O,a)
    ctx.restore()
def s_cite(ctx,t,t0,t1):
    tc=wd(23,'cite'); p=pop(t,t0,0.4); a=min(1,p*3); f=('SemiBold',32); qs='Best tool to send invoices?'; qw=tw(qs,f)+64
    rr(ctx,980-qw,610+(1-min(p,1))*30,qw,88,44); ctx.set_source(G(980-qw,0,980,0,a)); ctx.fill(); text(ctx,qs,f,980-qw/2,654+(1-min(p,1))*30,'#FFFFFF',a,'cm')
    q=pop(t,t0+0.3,0.45)
    if q<=0: return
    a=min(1,q*3); x,y,w,h=100,760,860,700; ctx.save(); ctx.translate(0,(1-min(q,1))*40); card(ctx,x,y,w,h,34,a)
    for i in range(4): an=i*math.pi/4; ctx.move_to(x+70+18*math.cos(an),y+66+18*math.sin(an)); ctx.line_to(x+70-18*math.cos(an),y+66-18*math.sin(an)); ctx.set_source(G(x+50,y+46,x+90,y+86,a)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx,'AI answer',('Bold',32),x+110,y+66,TXT,a,'lm')
    ln=clamp((t-t0-0.45)/0.7); f2=('Medium',34); s1=typed('A solid pick for small teams is',t,t0+0.45,t0+1.0); text(ctx,s1,f2,x+44,y+150,'#D8D3E3',a,'lm')
    hot=pop(t,tc-0.25,0.4)
    if hot>0:
        s='your-site.com'; fw_=('ExtraBold',52); w2=tw(s,fw_)+56; ctx.save(); at(ctx,x+44+w2/2,y+240,0.7+0.3*min(hot,1.08)); gbox(ctx,x+44,y+196,w2,92,14,min(1,hot*3)); text(ctx,s,fw_,x+72,y+242,'#FFFFFF',min(1,hot*3),'lm'); ctx.restore()
        circle(ctx,x+44+w2+50,y+242,24); fill(ctx,'#262133',min(1,hot*3)); text(ctx,'1',('Bold',26),x+44+w2+50,y+242,TXT,min(1,hot*3),'cm')
    for i in range(3): bar(ctx,x+44,y+336+i*40,(w-88-(220 if i==2 else 0))*clamp((t-t0-1.0-i*0.12)/0.3),16,'#2E293B',a)
    ctx.move_to(x+44,y+490); ctx.line_to(x+w-44,y+490); stroke(ctx,LINE,2,a); text(ctx,'Sources',('Medium',26),x+44,y+530,MUT,a,'lm')
    sp=pop(t,tc,0.4)
    if sp>0:
        aa=min(1,sp*3); ctx.save(); at(ctx,x+44+230,y+612,0.7+0.3*min(sp,1.08)); rr(ctx,x+44,y+574,460,76,22); fill(ctx,CARD2,aa); goutline(ctx,x+44,y+574,460,76,22,aa,4)
        circle(ctx,x+86,y+612,20); ctx.set_source(G(x+66,0,x+106,0,aa)); ctx.fill(); text(ctx,'1',('Bold',24),x+86,y+612,'#FFFFFF',aa,'cm'); text(ctx,'your-site.com',('JB',30),x+124,y+612,TXT,aa,'lm'); ctx.restore()
    for i in range(2): rr(ctx,x+530+i*150,y+574,130,76,22); fill(ctx,'#17141F',a); bar(ctx,x+552+i*150,y+606,86,12,LINE,a)
    ctx.restore()
# ---------- CTA ----------
def s_cta(ctx,t,t0,t1):
    u=t-t0; x,y,w,h=110,600,860,160; p=pop(t,t0+0.1,0.45); a=min(1,p*3); T0=0.35; DT=0.075; tp=T0+DT*len(KW)+0.3
    ctx.save(); ctx.translate(0,(1-min(p,1))*50); card(ctx,x,y,w,h,40,a)
    circle(ctx,x+80,y+h/2,40); ctx.set_source(G(x+40,0,x+120,0,a)); ctx.fill(); text(ctx,'you',('Bold',26),x+80,y+h/2,'#FFFFFF',a,'cm')
    if u<tp:
        k=int(clamp((u-T0)/DT,0,len(KW))); s=KW[:k]
        if k==0: text(ctx,'Add a comment...',('Medium',38),x+150,y+h/2,DIM,a,'lm')
        else: text(ctx,s,('ExtraBold',48),x+150,y+h/2,TXT,a,'lm')
        if int(u*4)%2==0: ctx.rectangle(x+150+(tw(s,('ExtraBold',48))+8 if k else 0),y+h/2-30,5,60); fill(ctx,O,a)
        text(ctx,'Post',('ExtraBold',38),x+w-50,y+h/2,'#C4B5FD' if k==len(KW) else DIM,a,'rm')
    else:
        text(ctx,'you',('ExtraBold',30),x+150,y+52,TXT,a,'lm'); text(ctx,'just now',('Medium',24),x+150+tw('you',('ExtraBold',30))+16,y+54,DIM,a,'lm'); text(ctx,KW,('ExtraBold',46),x+150,y+108,TXT,a,'lm')
        hp=pop(u,tp,0.4); r=24*max(hp,0.01); hx,hy=x+w-76,y+h/2; ctx.move_to(hx,hy+r*0.9); ctx.curve_to(hx-r*1.6,hy-r*0.2,hx-r*0.6,hy-r*1.4,hx,hy-r*0.5); ctx.curve_to(hx+r*0.6,hy-r*1.4,hx+r*1.6,hy-r*0.2,hx,hy+r*0.9); ctx.close_path(); fill(ctx,M,a)
    ctx.restore()
    td=P[25][0]-t0+0.15; q=pop(u,td,0.5)
    if q>0:
        a=min(1,q*3); x,y,w,h=110,820,860,400; ctx.save(); ctx.translate(0,(1-min(q,1))*90); card(ctx,x,y,w,h,44,a)
        circle(ctx,x+78,y+78,40); ctx.set_source(lin(x+38,y+118,x+118,y+38,[(0,'#F58529'),(0.5,'#DD2A7B'),(1,'#8134AF')],a)); ctx.set_line_width(5); ctx.stroke(); circle(ctx,x+78,y+78,31); ctx.set_source(G(x+47,0,x+109,0,a)); ctx.fill(); text(ctx,'S',('Black',34),x+78,y+78,'#FFFFFF',a,'cm')
        text(ctx,'shadabdoai',('ExtraBold',36),x+138,y+58,TXT,a,'lm'); text(ctx,'sent you a message',('Medium',26),x+138,y+100,MUT,a,'lm')
        bt='All 3 links + install commands'; bw=tw(bt,('Bold',34))+64; rr(ctx,x+44,y+156,bw,80,40); ctx.set_source(G(x+44,0,x+44+bw,0,a)); ctx.fill(); text(ctx,bt,('Bold',34),x+76,y+196,'#FFFFFF',a,'lm')
        ly=y+268; rr(ctx,x+44,ly,w-88,86,26); fill(ctx,'#0E0C14',a); rr(ctx,x+44,ly,w-88,86,26); stroke(ctx,LINE,2.5,a)
        for dx in (0,16): rr(ctx,x+74+dx,ly+33,26,20,10); stroke(ctx,'#C4B5FD',4,a)
        text(ctx,f'gopickstack.com/reels/{KW.lower()}',('JB',32),x+138,ly+43,'#C4B5FD',a,'lm'); ctx.restore()
    for i,R in enumerate(REPOS):
        q=pop(u,td+0.45+i*0.14,0.42)
        if q>0:
            a=min(1,q*3); cx=250+i*290; cy=1370; sf=_S['av_'+R['owner']]; s=(0.6+0.4*min(q,1.08))*116/240
            ctx.save(); ctx.translate(cx,cy); ctx.scale(s,s); ctx.set_source_surface(sf,-120,-120); ctx.paint_with_alpha(a); ctx.restore(); circle(ctx,cx,cy,60); ctx.set_source(G(cx-60,cy-60,cx+60,cy+60,a)); ctx.set_line_width(5); ctx.stroke()
            text(ctx,R['title'],('Bold',28),cx,cy+92,TXT,a,'cm'); text(ctx,kfmt(R['stars'])+' stars',('JBR',22),cx,cy+130,MUT,a,'cm')
TF=wd(3,'completely')-0.12
SC=[(s_site,0.0,c(1)),(s_three,c(1),c(2)),(s_team,c(2),TF),(s_free,TF,c(4)),
    (s_repo(0,4,5,lambda: wd(6,'64000')),c(4),c(7)),(s_wall,c(7),c(8)),(s_page,c(8),c(10)),(s_mail,c(10),c(11)),(s_ctx,c(11),c(12)),
    (s_repo(1,12,13),c(12),c(14)),(s_term,c(14),c(15)),(s_agents,c(15),c(16)),(s_timer,c(16),c(17)),(s_fix,c(17),c(18)),
    (s_repo(2,18,19),c(18),c(20)),(s_bots,c(20),c(21)),(s_quote,c(21),c(22)),(s_llms,c(22),c(23)),(s_cite,c(23),T_CTA),(s_cta,T_CTA,DUR+1)]
def draw(ctx,t):
    init(); background(ctx,t)
    for fn,t0,t1 in SC:
        if t0<=t<t1+0.13:
            ain=ease((t-t0)/0.22) if t0>0 else 1; a=ain*((1-ease((t-t1)/0.13)) if t>t1 else 1)
            if a<=0.004: continue
            ctx.save(); ctx.translate(0,(1-ain)*44-(ease((t-t1)/0.13)*30 if t>t1 else 0))
            if a<0.995: ctx.push_group(); fn(ctx,t,t0,t1); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
            else: fn(ctx,t,t0,t1)
            ctx.restore()
    captions(ctx,t)
    text(ctx,'@shadabdoai',('SemiBold',28),W/2,1846,'#FFFFFF',0.75,'ct')
# ---------- sound ----------
EV=[(0.0,sfx_whoosh(0.4,0.14)),(0.35,sfx_pop(700,500,0.08,0.14))]
for fn,t0,t1 in SC[1:]: EV.append((t0-0.08,sfx_whoosh(0.3,0.13)))
EV+=[(c(1)+0.05+k*0.10,sfx_pop(700+k*120,560,0.07,0.15)) for k in range(3)]+[(wd(1,'claude'),sfx_thud(0.24)),(wd(1,'claude')+0.1,sfx_ding(0.10))]
EV+=[(wd(2,'into')+i*0.15+0.1,sfx_pop(640+i*70,520,0.06,0.12)) for i in range(6)]
EV+=[(wd(3,'completely'),sfx_thud(0.30)),(wd(3,'completely')+0.2,sfx_ding(0.13))]
for i0,i1 in ((4,5),(12,13),(18,19)): EV+=[(c(i0)+0.05,sfx_pop(520,380,0.10,0.16)),(P[i1][0]-0.1,sfx_whoosh(0.45,0.15)),(P[i1][0]+0.25,sfx_thud(0.16))]
EV+=[(wd(6,'64000')+i*0.07,sfx_tick(0.09)) for i in range(10)]+[(wd(6,'64000')+0.8,sfx_ding(0.12))]
EV+=[(c(7)+0.15+i*0.05,sfx_tick(0.05)) for i in range(22)]
EV+=[(wd(8,'fix')+0.2+i*0.26,sfx_pop(900+i*80,700,0.06,0.12)) for i in range(3)]+[(wd(8,'landing')+0.4,sfx_ding(0.10)),(c(9)+0.05,sfx_type(14,0.065,0.08))]
EV+=[(c(10)+0.03+i*min(0.42,(wd(10,'sequence')+0.1-c(10)-0.03)/4.6),sfx_pop(620+i*80,500,0.07,0.13)) for i in range(5)]
EV+=[(wd(11,'reads')+0.45+i*0.06,sfx_tick(0.09)) for i in range(6)]+[(wd(11,'your'),sfx_thud(0.18))]
EV+=[(c(14)+0.2,sfx_type(16,0.06,0.09))]
EV+=[(c(15)+0.03+i*max(0.045,(wd(15,'audit')-c(15)-0.03)/18),sfx_tick(0.06)) for i in range(18)]+[(wd(15,'at'),sfx_thud(0.2))]
EV+=[(c(16)+0.1+i*0.05,sfx_tick(0.05)) for i in range(15)]+[(c(16)+0.88,sfx_ding(0.14))]
EV+=[(wd(17,'sorted'),sfx_whoosh(0.5,0.16)),(wd(17,'what'),sfx_ding(0.12))]
EV+=[(wd(20,'gptbot'),sfx_pop(300,170,0.18,0.24)),(wd(20,'can'),sfx_ding(0.10))]
EV+=[(wd(21,'quotable'),sfx_thud(0.2)),(wd(21,'quotable')+0.8,sfx_ding(0.12))]
EV+=[(c(22)+0.25,sfx_type(26,0.07,0.08))]
EV+=[(wd(23,'cite')-0.25,sfx_thud(0.22)),(wd(23,'cite'),sfx_ding(0.14))]
EV+=[(T_CTA+0.45+i*0.075,sfx_tick(0.09)) for i in range(len(KW))]+[(T_CTA+0.35+0.075*len(KW)+0.3,sfx_pop(1200,900,0.06,0.16)),(P[25][0]+0.15,sfx_ding(0.16))]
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
        for i,(fn,t0,t1) in enumerate(SC): print(i,getattr(fn,'__name__','repo'),round(t0,2),round(t1,2))
    else:
        a=int(sys.argv[2]); b=int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
