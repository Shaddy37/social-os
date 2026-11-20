# Editorial Poster v2 (r58 long cut, 50+ s, Shadab gradient). Reuses render.py helpers.
import numpy as np, math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import render as R
from render import W,H,FPS,F,SERIF,SANS,SERIFB,ease_out,ease_io,back,lerp,place,place_bottom,word_img,dash_box,sparkle,tilt
MONO='NimbusMonoPS-Bold.otf'
G3=[(0x6D,0x28,0xD9),(0xC0,0x26,0xD3),(0xEA,0x58,0x0C)]
def grad(w,h):
    x=np.linspace(0,1,w)[None,:,None]
    a=np.array(G3[0],float); b=np.array(G3[1],float); c=np.array(G3[2],float)
    col=np.where(x<0.5, a+(b-a)*(x/0.5), b+(c-b)*((x-0.5)/0.5))
    arr=np.repeat(col,h,axis=0).clip(0,255).astype(np.uint8)
    return Image.fromarray(arr,'RGB').convert('RGBA')
INK=(17,17,17); GHOST=(178,178,178)
STY=R.STY; STY.update({'g':(SANS,112,None),'G':(SANS,118,None),'K':(SANS,60,None),'k':(SANS,60,INK),'m':(MONO,34,(40,40,48)),'y':(SANS,30,(255,255,255))})
GRADSTY={'g','G','K'}
WC={}
def wimg(word,st):
    k=(word,st)
    if k in WC: return WC[k]
    fn,sz,col=STY[st]; f=F(fn,sz); asc,desc=f.getmetrics()
    w=int(f.getlength(word))+8; h=asc+desc+8
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((4,4),word,font=f,fill=255)
    WC[k]=(m,col,f.getlength(' ')); return WC[k]
class Block:
    def __init__(s,lines,anchor,align='center',gap=0.16,lead=1.08):
        s.items=[]; s.align=align; s.anchor=anchor; y=0
        for st,txt,t0 in lines:
            row=[]; x=0
            for i,wd in enumerate(txt.split(' ')):
                m,col,sp=wimg(wd,st); tw=(t0[min(i,len(t0)-1)] if isinstance(t0,list) else t0+i*gap); row.append([wd,st,x,tw,m,col]); x+=m.width-8+sp
            s.items.append((row,x-sp,y)); y+=int(STY[st][1]*lead)
        s.height=y
        # one gradient across each gradient line
    def draw(s,cv,t,alpha=1.0,blur=0,box=None):
        ax,ay=s.anchor
        for row,width,y in s.items:
            x0=ax-width/2 if s.align=='center' else (ax if s.align=='left' else ax-width)
            gl=None
            for wd,st,x,tw,m,col in row:
                p=(t-tw)/0.30
                if p<=0: continue
                pe=ease_out(p); q=ease_out((t-tw)/0.40)
                mm=m; bl=lerp(9,0,pe)+blur
                if bl>0.4: mm=m.filter(ImageFilter.GaussianBlur(bl))
                a=mm.point(lambda v:int(v*pe*alpha))
                if st in GRADSTY:
                    if gl is None: gl=grad(int(width)+20,m.height)
                    g=gl.crop((int(x),0,int(x)+m.width,m.height))
                    grey=Image.new('RGBA',m.size,(205,195,215,255))
                    layer=Image.blend(grey,g,q)
                else:
                    c=tuple(int(lerp(gg,cc,q)) for gg,cc in zip(GHOST,col)); layer=Image.new('RGBA',m.size,c+(255,))
                layer.putalpha(a)
                cv.alpha_composite(layer,(int(x0+x),int(ay+y+lerp(26,0,pe))))
                if box and wd==box and t>tw+0.25:
                    k=ease_out((t-tw-0.25)/0.35); bx0=x0+x-14; by0=ay+y+6
                    gbox(cv,(bx0,by0,bx0+(m.width+20)*k,by0+m.height+4),alpha*k)
def gbox(cv,b,al):
    x0,y0,x1,y1=[int(v) for v in b]
    if x1-x0<4: return
    L=Image.new('RGBA',(x1-x0+40,y1-y0+40),(0,0,0,0)); m=Image.new('L',L.size,0); d=ImageDraw.Draw(m)
    w,h=x1-x0,y1-y0; o=20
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
    white=Image.new('RGBA',L.size,(255,255,255,0)); white.putalpha(wh)
    cv.alpha_composite(white,(x0-o,y0-o)); cv.alpha_composite(g,(x0-o,y0-o))
def env(t,t0,t1,din=0.45,dout=0.26):
    e=ease_out((t-t0)/din); p=ease_io((t-t1)/dout) if t>=t1 else 0
    return e,1-p,0.10*p,18*p   # enter, alpha, scale add, blur
def shadow_card(w,h,r=26,fill=(252,252,250,255),pad=80,op=90):
    c=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
    sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad+8,pad+30,pad+w+8,pad+h+30),r,fill=(0,0,0,op)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((pad,pad,pad+w,pad+h),r,fill=fill,outline=(225,225,222,255),width=2)
    return c,d,pad
def ctext(d,cx,y,txt,f,fill):
    d.text((cx-d.textlength(txt,font=f)/2,y),txt,font=f,fill=fill)
# ---------- props
def gpu_card():
    c,d,p=shadow_card(760,560)
    f=F(SANS,250); txt='GPU'; tw=d.textlength(txt,font=f)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+(760-tw)/2,p+40),txt,font=f,fill=255)
    g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.line((p+60,p+330,p+700,p+330),fill=(225,225,222,255),width=3)
    d.text((p+60,p+360),'GPU',font=F(SERIFB,44),fill=(20,20,20,255)); d.text((p+60+d.textlength('GPU ',font=F(SERIFB,44)),p+366),'(noun)',font=F(SERIF,38),fill=(120,120,120,255))
    d.text((p+60,p+425),'graphics processing unit.',font=F(SERIF,40),fill=(50,50,50,255))
    d.text((p+60,p+478),'Named by NVIDIA in 1999, for the GeForce 256.',font=F(SERIF,32),fill=(120,120,120,255))
    return c
def code_card(n):
    lines=['// add two lists, a million at once','__global__ void add(float *a, float *b) {','  int i = threadIdx.x + blockIdx.x * blockDim.x;','  b[i] = a[i] + b[i];','}','add<<<4096, 256>>>(a, b);']
    c,d,p=shadow_card(900,520,fill=(250,250,252,255))
    d.rounded_rectangle((p,p,p+900,p+76),26,fill=(240,240,244,255)); d.rectangle((p,p+50,p+900,p+76),fill=(240,240,244,255))
    for i,cl in enumerate([(255,95,87),(254,188,46),(40,200,64)]): d.ellipse((p+32+i*34,p+28,p+52+i*34,p+48),fill=cl+(255,))
    d.text((p+150,p+22),'kernel.cu',font=F(MONO,28),fill=(130,130,140,255))
    shown=n; y=p+110
    for i,l in enumerate(lines):
        s=l[:max(0,min(len(l),shown))]; shown-=len(l)
        col=(140,140,150,255) if l.startswith('//') else (35,35,45,255)
        d.text((p+40,y),s,font=F(MONO,27),fill=col); y+=60
        if shown<=0: break
    return c
CODE_TOTAL=sum(len(l) for l in ['// add two lists, a million at once','__global__ void add(float *a, float *b) {','  int i = threadIdx.x + blockIdx.x * blockDim.x;','  b[i] = a[i] + b[i];','}','add<<<4096, 256>>>(a, b);'])
def bars(k1,k2):
    c,d,p=shadow_card(820,330)
    d.text((p+50,p+40),'Chips shipped with CUDA',font=F(SANS,36),fill=(30,30,30,255))
    d.rounded_rectangle((p+50,p+100,p+770,p+140),20,fill=(236,236,234,255))
    w=int(720*k1)
    if w>40:
        g=grad(w,40); mm=Image.new('L',(w,40),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,39),20,fill=255); g.putalpha(mm); c.alpha_composite(g,(p+50,p+100)); d=ImageDraw.Draw(c)
    d.text((p+50,p+180),'People who used it, at first',font=F(SANS,36),fill=(30,30,30,255))
    d.rounded_rectangle((p+50,p+240,p+770,p+280),20,fill=(236,236,234,255))
    d.rounded_rectangle((p+50,p+240,p+50+max(40,int(60*k2)),p+280),20,fill=(150,150,150,255))
    return c
def gtx(label='GTX 580'):
    c,d,p=shadow_card(400,240,r=20,fill=(30,30,34,255),pad=60)
    for i in range(2):
        cx=p+110+i*180; d.ellipse((cx-70,p+50,cx+70,p+190),outline=(90,90,96,255),width=6); d.ellipse((cx-18,p+102,cx+18,p+138),fill=(70,70,76,255))
        for a in range(0,360,40):
            r1,r2=24,62; d.line((cx+r1*math.cos(math.radians(a)),p+120+r1*math.sin(math.radians(a)),cx+r2*math.cos(math.radians(a+25)),p+120+r2*math.sin(math.radians(a+25))),fill=(80,80,86,255),width=5)
    d.rectangle((p+40,p+240,p+300,p+262),fill=(196,160,60,255))
    tl=F(SANS,30); d.text((p+20,p-46),label,font=tl,fill=(40,40,40,255))
    return c
def alexnet():
    c,d,p=shadow_card(560,250,pad=70)
    ctext(d,p+280,p+40,'AlexNet',F(SANS,78),(20,20,20,255))
    ctext(d,p+280,p+140,'1st at ImageNet, 2012',F(SERIF,40),(110,110,110,255))
    return c
def dgx_note():
    c,d,p=shadow_card(820,520,fill=(250,248,240,255))
    d.rectangle((p+40,p+40,p+780,p+250),fill=(46,46,50,255))
    for i in range(14): d.rectangle((p+70+i*50,p+80,p+100+i*50,p+210),fill=(118,118,124,255))
    d.text((p+50,p+262),'DGX-1, August 2016',font=F(SANS,40),fill=(20,20,20,255))
    f=F(SERIF,40)
    d.text((p+50,p+330),'"To Elon and the OpenAI Team!',font=f,fill=(40,40,40,255))
    d.text((p+50,p+380),'To the future of computing and humanity.',font=f,fill=(40,40,40,255))
    d.text((p+50,p+430),'I present you the world\'s first DGX-1!"',font=f,fill=(40,40,40,255))
    return c
def chat_card():
    c,d,p=shadow_card(780,300)
    d.text((p+46,p+38),'ChatGPT',font=F(SANS,54),fill=(20,20,20,255)); d.text((p+46,p+110),'launched November 30, 2022',font=F(SERIF,38),fill=(110,110,110,255))
    d.rounded_rectangle((p+46,p+182,p+734,p+252),35,fill=(240,240,240,255)); d.text((p+80,p+198),'Message ChatGPT',font=F(SANS,32),fill=(150,150,150,255))
    return c
def chip_tile():
    c=Image.new('RGBA',(120,120),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((8,8,112,112),14,fill=(34,34,38,255)); d.rounded_rectangle((32,32,88,88),8,fill=(70,70,76,255))
    for i in range(5):
        o=20+i*18; d.line((o,0,o,8),fill=(160,160,160,255),width=4); d.line((o,112,o,120),fill=(160,160,160,255),width=4); d.line((0,o,8,o),fill=(160,160,160,255),width=4); d.line((112,o,120,o),fill=(160,160,160,255),width=4)
    return c
def stamp(txt):
    f=F(SANS,92); w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+80; h=150
    m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); d.rounded_rectangle((4,4,w-5,h-5),24,outline=255,width=10); d.text((40,22),txt,font=f,fill=255)
    g=grad(w,h); g.putalpha(m); return g.rotate(-8,expand=True,resample=Image.BICUBIC)
def year_chip(txt):
    f=F(SANS,34); w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+64; h=62
    g=grad(w,h); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),31,fill=255); g.putalpha(m)
    d=ImageDraw.Draw(g); d.text((32,11),txt,font=f,fill=(255,255,255,255)); return g

YEARS={}
