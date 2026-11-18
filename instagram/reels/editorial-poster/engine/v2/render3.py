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
GPU=gpu_card(); CODE={}; BARS={}; GTX=gtx(); ALEX=alexnet(); DGX=dgx_note(); CHAT=chat_card(); CHIP=chip_tile(); STAMP=stamp('$5 TRILLION')
YEARS={}
# ---------- timeline (estimate: retime to the VO)
import json
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def wt(li,wi,n):  # n display words starting at VO word wi of line li
    w=VL[li]['wt']; return [w[min(wi+j,len(w)-1)] for j in range(n)]
def ln(st,txt,li,wi): return (st,txt,wt(li,wi,len(txt.split(' '))))
LEAD=0.12
SC=[0,1,2,3,4,5,8,10,11,12,13,14,15]
S=[0]+[VL[i]['start']-LEAD for i in SC[1:]]+[VT['dur']+2.2]
DUR=S[-1]
T_BARS=VL[6]['start']-0.1; T_ALEX=VL[8]['wt'][8]-0.1; T_STAMP=VL[13]['wt'][14]-0.05
LAB=['AGE 15','1993','1996','1997','1999','2007','2012','2016','2022','TODAY','OCT 29, 2025','','']
def B(lines,anchor,align='center',gap=0.16): return Block(lines,anchor,align,gap)
TX=[
 B([ln('s','At fifteen, he was washing',0,0),ln('B','dishes.',0,5)],(W/2,330)),
 B([ln('s','Then he planned',1,0),ln('s','a company in one',1,3),ln('g','of its',1,7),ln('g','booths.',1,9)],(560,600),'left'),
 B([ln('s','Three years in, they were',2,0),ln('b','thirty days',2,5),ln('g','from broke.',2,7)],(W/2,270)),
 B([ln('s','One last chip',3,0),ln('b','saved them.',3,3),ln('c','RIVA 128, 1997.',3,6)],(W/2,280)),
 B([ln('s','Then he gave the world',4,0),ln('b','a new word.',4,5)],(W/2,280)),
 B([ln('s','He put CUDA in every chip,',5,0),ln('s',"so gamers' cards could do",5,6),ln('g','more than games.',5,11)],(W/2,250)),
 B([ln('s','In 2012, two of his gaming cards',8,0),ln('b','trained AlexNet.',8,8),ln('g','Deep learning',9,0),ln('g','took off.',9,2)],(W/2,250)),
 B([ln('s','He hand-delivered the first DGX-1',10,3),ln('s','to a small lab called',10,8),ln('G','OpenAI.',10,13)],(W/2,250)),
 B([ln('s','Then ChatGPT launched, and',11,0),ln('b','every AI lab',11,4),ln('g','wanted his chips.',11,9)],(70,690),'left'),
 B([ln('s','They called him the man',12,0),ln('s','in the',12,5),ln('B','leather jacket.',12,7)],(W/2,1215)),
 B([ln('s','The first company ever worth',13,9),ln('G','five trillion dollars.',13,13)],(W/2,240)),
 B([ln('b','His name?',14,0),ln('G','Jensen Huang.',14,2)],(W/2,280)),
 B([ln('s','Send this to the friend',15,0),ln('s','who thinks their first job',15,5),ln('b','decides',15,10),ln('b','everything.',15,11)],(W/2,560)),
]
TX5b=B([ln('c','Almost no one used it at first.',6,0),ln('b','He kept it anyway.',7,0)],(W/2,1430))
def scene_alpha(i,t):
    a,b=S[i],S[i+1]; return env(t,a,b)
def frame(t):
    cv=R.BG.copy()
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        if k==0 or k==1:
            pass
        if k==2:
            R.arc(cv,t,a,b); ee=back((t-a-0.05)/0.5); n=int(round(lerp(99,30,ease_out((t-a-0.1)/0.9))))
            place(cv,R.CAL[max(30,min(99,n))],W/2,1010+lerp(260,0,min(ee,1.2)),0.92+0.08*ee+ds,al*min(1,ease_out((t-a)/0.25)),bl)
        if k==3:
            place(cv,R.RIVA,W/2,1000,lerp(0.85,1.0,e)+ds+0.01*(t-a),al*e,bl+lerp(12,0,e))
        if k==4:
            ee=back((t-a)/0.5); place(cv,GPU,W/2,1010,lerp(0.8,1.0,min(ee,1.1))+ds,al*min(1,(t-a)/0.2),bl+lerp(10,0,ease_out((t-a)/0.4)))
        if k==5:
            nch=int(CODE_TOTAL*ease_io((t-a-0.3)/3.8)); nch=min(CODE_TOTAL,(nch//6)*6)
            if nch not in CODE: CODE[nch]=code_card(nch)
            q=ease_io((t-T_BARS)/0.5)
            place(cv,CODE[nch],W/2,lerp(900,760,q),lerp(lerp(0.9,1.0,e),0.86,q)+ds,al*e,bl+lerp(10,0,e))
            if t>T_BARS-0.1:
                k1=ease_out((t-T_BARS-0.1)/0.8); k2=ease_out((t-T_BARS-0.6)/0.5); key=(round(k1,2),round(k2,2))
                if key not in BARS: BARS[key]=bars(*key)
                ee=ease_out((t-T_BARS+0.1)/0.4); place(cv,BARS[key],W/2,1230,lerp(0.9,1.0,ee)+ds,al*ee,bl)
                TX5b.draw(cv,t,al,blur=bl)
        if k==6:
            for j,(x,y,dl) in enumerate(((330,880,0.1),(750,880,0.35))):
                ee=back((t-a-dl)/0.5); place(cv,GTX,x,y+lerp(120,0,min(ee,1)),0.95+ds,al*min(1,ease_out((t-a-dl)/0.2)),bl)
            if t>T_ALEX:
                ee=ease_out((t-T_ALEX)/0.5); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
                for x in (330,750):
                    d.line((x,1020,x+(540-x)*ee,1020+120*ee),fill=(150,150,150,int(255*al*ee)),width=4)
                cv.alpha_composite(L)
                place(cv,ALEX,W/2,1290,lerp(0.85,1.0,ee)+ds,al*ee,bl+lerp(8,0,ee))
        if k==7:
            ee=back((t-a)/0.55); place(cv,DGX,W/2,1020+lerp(200,0,min(ee,1)),0.95+ds+0.01*(t-a),al*min(1,(t-a)/0.2),bl)
        if k==8:
            ee=ease_out((t-a-0.1)/0.5)
            place(cv,CHAT,W/2,430,lerp(0.9,1.0,ee)+ds,al*ee,bl)
            nchips=int(24*ease_out((t-a-0.9)/2.2))
            for c in range(nchips):
                cx=70+(c%4)*110; cy=1060+(c//4)*112; place(cv,CHIP,cx+60,cy,0.85+ds,al*min(1,(t-a-0.9-c*0.09)/0.15+1),bl)
            ee2=ease_out((t-a-0.2)/0.6); place_bottom(cv,R.FULL,lerp(1000,760,ee2),1900,0.92+ds+0.02*(t-a),al*ee2,bl+lerp(14,0,ee2))
        if k==9:
            place(cv,R.PORT,W/2,730+lerp(-40,0,e),lerp(1.12,1.0,e)+ds+0.015*(t-a),al*e,bl+lerp(16,0,e))
            for (x,y,s0,dl) in ((170,420,26,0.3),(930,980,20,0.6),(880,300,16,0.9),(200,1060,14,1.1)):
                sparkle(cv,x,y,s0*ease_out((t-a-dl)/0.4),al*ease_out((t-a-dl)/0.4))
        if k==10:
            ee=ease_out((t-a)/0.7); im=tilt(R.PAPER,lerp(1.0,0.35,ee))
            place(cv,im,W/2,lerp(1500,1000,ee),lerp(0.75,0.9,ee)+0.03*(t-a)/5+ds,al*min(1,(t-a)/0.2),bl+lerp(10,0,ee))
            if t>T_STAMP:
                s2=ease_out((t-T_STAMP)/0.22); place(cv,STAMP,W/2+40,1180,lerp(1.8,1.0,s2)+ds,al*s2,bl)
        if k==11:
            e2=ease_out((t-a)/0.5); place_bottom(cv,R.HERO,W/2+30,1980,lerp(1.08,1.0,e2)+0.02*(t-a)+ds,al*e2,bl+lerp(12,0,e2))
        if k==12:
            e2=ease_out((t-a)/0.5); place_bottom(cv,R.HERO,W/2+30,2050,0.8+0.02*(t-a),e2*0.95,lerp(12,0,e2))
        # hero beats 0-1
        if k in (0,1):
            pass
        TX[k].draw(cv,t,al,blur=bl,box='dishes.' if k==0 else None)
    # hero for S0-S1
    if t<S[2]+0.3:
        p=ease_io((t-S[1])/0.6); cx=lerp(W/2+30,250,p); sc=lerp(1.0+0.025*t/3,1.22,p); by=lerp(1980,2120,p)
        _,al,ds,bl=env(t,0,S[2]); e=ease_out(0.45+t/0.5)
        place_bottom(cv,R.HERO,cx,by,sc+ds,al*min(1,e+0.2),bl+lerp(5,0,e))
        # redraw texts on top of hero
        for k in (0,1):
            a,b=S[k],S[k+1]
            if a<=t<b+0.3:
                _,al2,_,bl2=env(t,a,b); TX[k].draw(cv,t,al2,blur=bl2,box='dishes.' if k==0 else None)
    # frame-0 hook
    if t<2.8:
        _,al,_,bl=env(t,0,2.5)
        HK1.draw(cv,t+0.5,al,blur=bl); HK2.draw(cv,t+0.5,al,blur=bl)
    # year chip (re-hook every beat)
    lab=LAB[min(i,len(LAB)-1)]
    if lab and t>2.5:
        if lab not in YEARS: YEARS[lab]=year_chip(lab)
        a=S[i]; pp=back((t-a)/0.35) if t-a<0.35 else 1
        place(cv,YEARS[lab],W/2,205,0.8+0.2*min(pp,1.05),min(1,(t-max(a,2.5))/0.15+0.3))
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),120))
    g=R.GRAIN[int(t*FPS)%4]; rgb=cv.convert('RGB'); return ImageChops.overlay(rgb,Image.merge('RGB',(g,g,g)))
HK1=Block([('k','Dishwasher to',-1)],(W/2,165),gap=0)
HK2=Block([('K','$5 trillion.',-1)],(W/2,232),gap=0)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(t).resize((300,533)) for t in ts]
        cols=min(8,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(300*cols,533*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*300,(j//cols)*533))
        sh.save(sys.argv[3],quality=85)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames3',exist_ok=True)
        for j in range(a,b): frame(j/FPS).save(f'frames3/f{j:04d}.jpg',quality=92)
