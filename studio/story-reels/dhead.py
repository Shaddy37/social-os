# Shared helpers for story reels (explainer / director). Needs WORK/<name>_segs.json with parts.
import os, sys, glob, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, ctakw
_S=common._S
def handle(ctx,a=0.85):
    text(ctx,'@shadabdoai',('SemiBold',26),W/2,1850,MUTED,a,'ct')
NAME=os.environ.get('REEL','director'); WORK=os.environ.get('REEL_WORK','/home/user/d1/work')
CLIPS=os.environ.get('CLIPS','/home/user/d1/clips'); THUMBS=os.environ.get('THUMBS','/home/user/d1/thumbs'); AVD=os.environ.get('AVD','/home/user/d1/gh')
KW=os.environ.get('KW','DIRECTOR')
SG=json.load(open(f'{WORK}/{NAME}_segs.json'))
S=[(g['t0'],g['t1']) for g in SG]; TXT=[g['text'] for g in SG]
DUR=round(S[-1][1]+3.4,2)
WT=[]
for si,g in enumerate(SG):
    for a,b,tx in g.get('parts',[[g['t0'],g['t1'],g['text']]]):
        WT+= [(x0,x1,w,si) for x0,x1,w,_ in word_times([(a,b,tx)])]
def wt(si,sub,k=0,end=False):
    c=0
    for a,b,w,s in WT:
        if s==si and sub.lower() in w.lower():
            if c==k: return b if end else a
            c+=1
    return S[si][1] if end else S[si][0]
def st(i): return S[i][0]-0.12
CAP=Captions([(0,1,'x')],y=1452,f=('ExtraBold',56))
CAP.words=[w for w in WT if w[3]<len(SG)-1]; CAP.lines=build_lines(CAP.words,CAP.f)
_FR={}
def frames(cid):
    if cid not in _FR: _FR[cid]=sorted(glob.glob(f'{CLIPS}/{cid}/*.jpg'))
    return _FR[cid]
_CF={}
def clipsurf(cid,u,w,h):
    fr=frames(cid); i=int(max(u,0)*30)%len(fr); k=(cid,i,w,h)
    if k in _CF: return _CF[k]
    if len(_CF)>80: _CF.clear()
    im=Image.open(fr[i]).convert('RGBA')
    r=max(w/im.width,h/im.height); im=im.resize((int(im.width*r+1),int(im.height*r+1)),Image.LANCZOS)
    x0=(im.width-w)//2; y0=(im.height-h)//2; im=im.crop((x0,y0,x0+w,y0+h))
    s=surf_from_pil(im); _CF[k]=s; return s
def card(ctx,cid,u,cx,cy,w,h,rot=0,sc=1.0,a=1.0,r=26):
    if a<=0.01 or sc<=0.01: return
    ctx.save(); ctx.translate(cx,cy); ctx.rotate(math.radians(rot)); ctx.scale(sc,sc)
    draw_shadow(ctx,-w/2,-h/2,w,h,r,26,0.20,a)
    rr(ctx,-w/2-6,-h/2-6,w+12,h+12,r+5); fill(ctx,'#FFFFFF',a)
    ctx.save(); rr(ctx,-w/2,-h/2,w,h,r); ctx.clip()
    s=clipsurf(cid,u,int(w),int(h)); blit(ctx,s,-w/2,-h/2,a); ctx.restore(); ctx.restore()
def bgdraw(ctx,t):
    if 'xbg' not in _S:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); c.paint()
        for y in range(18,H,40):
            for x in range(18,W,40): c.arc(x,y,1.7,0,2*math.pi); c.set_source_rgba(*hexc('#E6DEF0')); c.fill()
        _S['xbg']=s
    ctx.set_source_surface(_S['xbg'],0,0); ctx.paint()
    for (cx,cy,r,col,ph) in [(160,520,520,V,0),(960,980,560,M,2.1),(420,1560,520,O,4.0)]:
        x=cx+50*math.sin(t*0.45+ph); y=cy+40*math.cos(t*0.35+ph)
        ctx.set_source(rad(x,y,0,r,[(0,col,0.09),(0.6,col,0.03),(1,col,0.0)])); ctx.paint()
def gtext(ctx,s,f,x,y,a=1.0,anchor='lt',sc=1.0):
    sf=txt(s,f,'#FFFFFF'); w,h=sf.get_width()*sc,sf.get_height()*sc
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    ctx.save(); ctx.translate(x-4*sc,y-4*sc); ctx.scale(sc,sc)
    ctx.set_source(G(0,0,sf.get_width(),sf.get_height()*0.6,a)); ctx.mask_surface(sf,0,0); ctx.restore(); return w
MASC=["..XXXXX..",".XXXXXXX.","XXoXXXoXX","XXXXXXXXX","XmXXXXXmX",".XX...XX.",".X.....X."]
def mascot(ctx,x,y,t,a=1.0,px=9):
    if a<=0.01: return
    hop=abs(math.sin(t*5))*8
    for j,row in enumerate(MASC):
        for i,ch in enumerate(row):
            if ch=='.': continue
            col={'X':V,'o':'#FFFFFF','m':O}[ch]
            ctx.rectangle(x+i*px,y+j*px-hop,px,px); fill(ctx,col,a)
    for i in range(9):
        if MASC[3][i]=='X': ctx.rectangle(x+i*px,y+3*px-hop,px,px); fill(ctx,M,a*0.85)
def dpill(ctx,s,x,y,f=('MonoB',30),a=1.0,anchor='c',bg=INK,fg='#FFFFFF',sc=1.0):
    if a<=0.01: return
    w=tw(s,f)+48; h=f[1]+30
    ctx.save(); ctx.translate(x,y); ctx.scale(max(sc,0.01))
    x0=-w/2 if anchor=='c' else 0
    draw_shadow(ctx,x0,-h/2,w,h,h/2,16,0.16,a); rr(ctx,x0,-h/2,w,h,h/2); fill(ctx,bg,a)
    text(ctx,s,f,x0+24,0,fg,a,'lm'); ctx.restore(); return w
def gpill(ctx,s,x,y,f=('ExtraBold',34),a=1.0,sc=1.0):
    if a<=0.01: return
    w=tw(s,f)+56; h=f[1]+30
    ctx.save(); ctx.translate(x,y); ctx.scale(max(sc,0.01))
    draw_shadow(ctx,-w/2,-h/2,w,h,h/2,16,0.18,a); rr(ctx,-w/2,-h/2,w,h,h/2); ctx.set_source(G(-w/2,0,w/2,0,a)); ctx.fill()
    text(ctx,s,f,0,0,'#FFFFFF',a,'cm'); ctx.restore()
def appear(t,t0,d=0.35): return spring(clamp((t-t0)/d))
def fade(t,t0,d=0.25): return clamp((t-t0)/d)
