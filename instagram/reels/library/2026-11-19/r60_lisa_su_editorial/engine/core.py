# Editorial Poster core (from social-os editorial-poster engine render.py + v2/render3.py)
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS=1080,1920,30
FD='/usr/share/fonts/opentype/urw-base35/'
INK=(17,17,17); GHOST=(178,178,178)
def F(name,size): return ImageFont.truetype(FD+name,size)
SERIF='NimbusRoman-Regular.otf'; SANS='NimbusSans-Bold.otf'; SERIFB='C059-Bold.otf'; MONO='NimbusMonoPS-Bold.otf'
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
def ease_io(x): x=min(max(x,0),1); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
def back(x):
    x=min(max(x,0),1); c1=1.4; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def lerp(a,b,p): return a+(b-a)*p
yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None,:]
base=(244-14*yy)*np.ones((1,W)); light=18*np.exp(-(((xx-0.25)**2)/0.12+((yy-0.1)**2)/0.10)); vign=-16*(((xx-0.5)**2)*1.6+((yy-0.5)**2)*0.9)
bgv=np.clip(base+light+vign,0,255)
BG=Image.fromarray(np.dstack([bgv,bgv,bgv-2]).astype(np.uint8)).convert('RGBA')
rng=np.random.default_rng(3)
GRAIN=[Image.fromarray((rng.normal(0,6,(H//2,W//2))+128).clip(0,255).astype(np.uint8)).resize((W,H)) for _ in range(4)]
G3=[(0x6D,0x28,0xD9),(0xC0,0x26,0xD3),(0xEA,0x58,0x0C)]
def grad(w,h):
    x=np.linspace(0,1,max(1,w))[None,:,None]; a=np.array(G3[0],float); b=np.array(G3[1],float); c=np.array(G3[2],float)
    col=np.where(x<0.5, a+(b-a)*(x/0.5), b+(c-b)*((x-0.5)/0.5)); arr=np.repeat(col,max(1,h),axis=0).clip(0,255).astype(np.uint8)
    return Image.fromarray(arr,'RGB').convert('RGBA')
STY={'s':(SERIF,66,INK),'b':(SANS,112,INK),'B':(SANS,128,INK),'c':(SERIF,40,(95,95,95)),'w':(SANS,30,(150,150,150)),'k':(SANS,60,INK),'p':(SANS,30,(70,70,70)),
     'g':(SANS,112,None),'G':(SANS,118,None),'K':(SANS,60,None),'m':(MONO,34,(40,40,48))}
GRADSTY={'g','G','K'}
WC={}
def wimg(word,st):
    k=(word,st)
    if k in WC: return WC[k]
    fn,sz,col=STY[st]; f=F(fn,sz); asc,desc=f.getmetrics(); w=int(f.getlength(word))+8; h=asc+desc+8
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((4,4),word,font=f,fill=255); WC[k]=(m,col,f.getlength(' ')); return WC[k]
class Block:
    def __init__(s,lines,anchor,align='center',gap=0.16,lead=1.08):
        s.items=[]; s.align=align; s.anchor=anchor; y=0
        for st,txt,t0 in lines:
            row=[]; x=0
            for i,wd in enumerate(txt.split(' ')):
                m,col,sp=wimg(wd,st); tw=(t0[min(i,len(t0)-1)] if isinstance(t0,list) else t0+i*gap); row.append([wd,st,x,tw,m,col]); x+=m.width-8+sp
            s.items.append((row,x-sp,y)); y+=int(STY[st][1]*lead)
        s.height=y
    def draw(s,cv,t,alpha=1.0,blur=0,box=None):
        ax,ay=s.anchor
        for row,width,y in s.items:
            x0=ax-width/2 if s.align=='center' else (ax if s.align=='left' else ax-width); gl=None
            for wd,st,x,tw,m,col in row:
                p=(t-tw)/0.30
                if p<=0: continue
                pe=ease_out(p); q=ease_out((t-tw)/0.40); mm=m; bl=lerp(9,0,pe)+blur
                if bl>0.4: mm=m.filter(ImageFilter.GaussianBlur(bl))
                a=mm.point(lambda v:int(v*pe*alpha))
                if st in GRADSTY:
                    if gl is None: gl=grad(int(width)+20,m.height)
                    g=gl.crop((int(x),0,int(x)+m.width,m.height)); grey=Image.new('RGBA',m.size,(205,195,215,255)); layer=Image.blend(grey,g,q)
                else:
                    c=tuple(int(lerp(gg,cc,q)) for gg,cc in zip(GHOST,col)); layer=Image.new('RGBA',m.size,c+(255,))
                layer.putalpha(a); cv.alpha_composite(layer,(int(x0+x),int(ay+y+lerp(26,0,pe))))
                if box and wd==box and t>tw+0.25:
                    k=ease_out((t-tw-0.25)/0.35); bx0=x0+x-14; by0=ay+y+6; gbox(cv,(bx0,by0,bx0+(m.width+20)*k,by0+m.height+4),alpha*k)
def gbox(cv,b,al):
    x0,y0,x1,y1=[int(v) for v in b]
    if x1-x0<4: return
    L=Image.new('RGBA',(x1-x0+40,y1-y0+40),(0,0,0,0)); m=Image.new('L',L.size,0); d=ImageDraw.Draw(m); w,h=x1-x0,y1-y0; o=20
    def dl(p0,p1):
        n=max(1,int(math.dist(p0,p1)//22))
        for i in range(n):
            a=i/n; bb=min((i+0.55)/n,1); d.line((lerp(p0[0],p1[0],a),lerp(p0[1],p1[1],a),lerp(p0[0],p1[0],bb),lerp(p0[1],p1[1],bb)),fill=255,width=4)
    P=[(o,o),(o+w,o),(o+w,o+h),(o,o+h)]
    for i in range(4): dl(P[i],P[(i+1)%4])
    for hx,hy in P: d.rectangle((hx-9,hy-9,hx+9,hy+9),outline=255,width=4)
    g=grad(L.width,L.height); g.putalpha(m.point(lambda v:int(v*al)))
    wh=Image.new('L',L.size,0); dw=ImageDraw.Draw(wh)
    for hx,hy in P: dw.rectangle((hx-7,hy-7,hx+7,hy+7),fill=int(255*al))
    white=Image.new('RGBA',L.size,(255,255,255,0)); white.putalpha(wh); cv.alpha_composite(white,(x0-o,y0-o)); cv.alpha_composite(g,(x0-o,y0-o))
def env(t,t0,t1,din=0.45,dout=0.26):
    e=ease_out((t-t0)/din); p=ease_io((t-t1)/dout) if t>=t1 else 0
    return e,1-p,0.10*p,18*p
def place(cv,im,cx,cy,sc=1.0,alpha=1.0,blur=0):
    if alpha<=0.01: return
    if abs(sc-1)>0.003: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
    if blur>0.5: im=im.filter(ImageFilter.GaussianBlur(blur))
    if alpha<0.999: a=im.split()[3].point(lambda v:int(v*alpha)); im=im.copy(); im.putalpha(a)
    cv.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def place_bottom(cv,im,cx,by,sc=1.0,alpha=1.0,blur=0): place(cv,im,cx,by-im.height*sc/2,sc,alpha,blur)
def shadow_card(w,h,r=26,fill=(252,252,250,255),pad=80,op=90):
    c=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad+8,pad+30,pad+w+8,pad+h+30),r,fill=(0,0,0,op)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((pad,pad,pad+w,pad+h),r,fill=fill,outline=(225,225,222,255),width=2); return c,d,pad
def ctext(d,cx,y,txt,f,fill): d.text((cx-d.textlength(txt,font=f)/2,y),txt,font=f,fill=fill)
def sparkle(cv,x,y,s,al):
    d=ImageDraw.Draw(cv); c=(150,150,150,int(255*al)); d.line((x-s,y,x+s,y),fill=c,width=2); d.line((x,y-s,x,y+s),fill=c,width=2)
def arc(cv,t,t0,t1):
    a=ease_out((t-t0)/0.5)*(1-ease_io((t-t1)/0.3))
    if a<=0: return
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); d.arc((-500,880,W+500,2400),198,342,fill=(205,205,203,int(200*a)),width=90); cv.alpha_composite(l.filter(ImageFilter.GaussianBlur(2)))
def tilt(im,amt):
    import cv2
    a=np.array(im); h,w=a.shape[:2]; pad=140; src=np.float32([[0,0],[w,0],[w,h],[0,h]]); k=amt*w*0.10
    dst=np.float32([[k,amt*30],[w-k*0.6,0],[w,h],[0,h-amt*20]])+pad; M=cv2.getPerspectiveTransform(src,dst)
    o=cv2.warpPerspective(a,M,(w+2*pad,h+2*pad),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); im2=Image.fromarray(o)
    sh=Image.new('RGBA',im2.size,(0,0,0,0)); al=im2.split()[3].point(lambda v:int(v*.32)); s=Image.new('RGBA',im2.size,(10,10,10,0)); s.putalpha(al); sh.alpha_composite(s,(14,36)); sh=sh.filter(ImageFilter.GaussianBlur(28)); sh.alpha_composite(im2); return sh
def year_chip(txt):
    f=F(SANS,34); w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+64; h=62
    g=grad(w,h); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),31,fill=255); g.putalpha(m); d=ImageDraw.Draw(g); d.text((32,11),txt,font=f,fill=(255,255,255,255)); return g
def stamp(txt,size=92):
    f=F(SANS,size); w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+80; h=int(size*1.6)
    m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); d.rounded_rectangle((4,4,w-5,h-5),24,outline=255,width=10); d.text((40,int(size*0.24)),txt,font=f,fill=255)
    g=grad(w,h); g.putalpha(m); return g.rotate(-8,expand=True,resample=Image.BICUBIC)
def finish(cv,t):
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),120))
    g=GRAIN[int(t*FPS)%4]; rgb=cv.convert('RGB'); return ImageChops.overlay(rgb,Image.merge('RGB',(g,g,g)))
