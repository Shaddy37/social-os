import sys, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from common import *
import common; _S=common._S
ROOT=os.path.dirname(HERE)
REEL=os.environ.get('REEL','')
SPEC=json.load(open(os.path.join(ROOT,'specs',REEL+'.json'),encoding='utf-8')) if REEL else {}
WORK=os.environ.get('REEL_WORK', os.path.join(ROOT,'work'))
AV=os.path.join(WORK,'av')
SPEC_ROWS=[(g['label'],[(t['name'],t['repo'],int(t['stars']),t['note']) for t in g['tools']]) for g in SPEC.get('rows',[])]
NAME=SPEC.get('name',REEL); KW=SPEC.get('keyword',REEL.upper())
def TX(key,default):
    return SPEC.get('text',{}).get(key,default)
def EXTRA(key,default=None):
    return SPEC.get('extra',{}).get(key,default)
def avatar(o,size,gray=False,ring=None):
    k=('av',o,size,gray)
    if k in _S: return _S[k]
    p=f'{AV}/{o}.png'
    if os.path.exists(p): im=Image.open(p).convert('RGBA').resize((size*2,size*2),Image.LANCZOS)
    else:
        im=Image.new('RGBA',(size*2,size*2),'#E9E2F3'); d=ImageDraw.Draw(im)
    bg=Image.new('RGBA',im.size,'#FFFFFF'); bg.alpha_composite(im); im=bg
    if gray:
        g=im.convert('L').convert('RGBA'); im=Image.blend(g,Image.new('RGBA',g.size,'#FFFFFF'),0.55)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((0,0,im.width-1,im.height-1),fill=255); im.putalpha(m)
    s=surf_from_pil(im.resize((size,size),Image.LANCZOS)); _S[k]=s; return s
def flat(L):
    return [(r,i,n,repo,s,note) for r,(lab,items) in enumerate(L) for i,(n,repo,s,note) in enumerate(items)]
def load(name):
    segs=json.load(open(os.path.join(WORK,f'{name}_segs.json'))); SEG={g['tag']:g for g in segs}
    return segs,SEG
def item_times(SEG,L):
    out=[]
    for r,(lab,items) in enumerate(L):
        for i in range(len(items)): g=SEG[f'r{r}i{i}']; out.append((g['t0']-0.06,g['t1']))
    return out
def cur(IT,t):
    k=-1
    for j,(a,b) in enumerate(IT):
        if t>=a: k=j
    return k
def kstars(s):
    return f'{s/1000:.1f}K' if s<1_000_000 else f'{s/1e6:.2f}M'
class Pill(Captions):
    def draw(s,ctx,t,a=1.0,dark=False):
        L=None
        for ln in s.lines:
            if s.words[ln[0]][0]-0.05<=t<=s.words[ln[-1]][1]+0.2: L=ln
        if L is None: return
        f=s.f; ws=[tw(s.words[j][2],f) for j in L]; tot=sum(ws)+18*(len(L)-1)
        pw=tot+70; x0=W/2-pw/2; y0=s.y-12
        draw_shadow(ctx,x0,y0,pw,82,41,18,0.12); rr(ctx,x0,y0,pw,82,41); fill(ctx,'#FFFFFF')
        x=W/2-tot/2
        for j,wd in zip(L,ws):
            a0,b0,w,_=s.words[j]; said=t>=a0
            text(ctx,w,f,x,s.y,INK if said else '#C9C1D4')
            x+=wd+18
def mkcap(segs,y=1600,skip=('cta3',)):
    c=Pill([(g['t0'],g['t1'],g['text']) for g in segs if g['tag'] not in skip],y=y,f=('Bold',42))
    c.lines=build_lines(c.words,c.f,maxw=860); return c
def handle(ctx,a=0.85):
    text(ctx,'@shadabdoai',('SemiBold',26),W/2,1850,MUTED,a,'ct')
def lina(x0,y0,x1,y1,stops):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,c,a in stops: r,gg,b,_=hexc(c); g.add_color_stop_rgba(o,r,gg,b,a)
    return g
