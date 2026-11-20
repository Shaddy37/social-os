import numpy as np, math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS=1080,1920,30
DUR=19.0
A='assets/'
FD='/usr/share/fonts/opentype/urw-base35/'
GREEN=(118,185,0); INK=(17,17,17); GHOST=(178,178,178)
def F(name,size): return ImageFont.truetype(FD+name,size)
SERIF='NimbusRoman-Regular.otf'; SANS='NimbusSans-Bold.otf'; SERIFB='C059-Bold.otf'
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
def ease_io(x): x=min(max(x,0),1); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
def back(x):
    x=min(max(x,0),1); c1=1.4; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def lerp(a,b,p): return a+(b-a)*p
# ---------- background
yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None,:]
base=(244-14*yy)*np.ones((1,W))
light=18*np.exp(-(((xx-0.25)**2)/0.12+((yy-0.1)**2)/0.10))
vign=-16*(((xx-0.5)**2)*1.6+((yy-0.5)**2)*0.9)
bgv=np.clip(base+light+vign,0,255)
BG=Image.fromarray(np.dstack([bgv,bgv,bgv-2]).astype(np.uint8)).convert('RGBA')
rng=np.random.default_rng(3)
GRAIN=[Image.fromarray((rng.normal(0,6,(H//2,W//2))+128).clip(0,255).astype(np.uint8)).resize((W,H)) for _ in range(4)]
# ---------- assets
def load(n): return Image.open(A+n).convert('RGBA')
HERO=load('hero.png'); FULL=load('full.png'); RIVA=load('riva_card.png'); PORT=load('portrait_card.png'); PPHOTO=Image.open(A+'paper_photo.png').convert('RGB')
def fit_h(im,h): return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
HERO=fit_h(HERO,1300)
# hero shadow layer
def add_shadow(im,pad=80,blur=30,op=.30,off=(18,24)):
    c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0))
    a=im.split()[3].point(lambda v:int(v*op)); s=Image.new('RGBA',im.size,(15,15,15,0)); s.putalpha(a)
    c.alpha_composite(s,(pad+off[0],pad+off[1])); c=c.filter(ImageFilter.GaussianBlur(blur)); c.alpha_composite(im,(pad,pad)); return c
HERO=add_shadow(HERO)
FULL=fit_h(FULL,1040)
# ---------- calendar prop
def calendar(num):
    w,h=520,600; c=Image.new('RGBA',(w+160,h+160),(0,0,0,0)); d=ImageDraw.Draw(c)
    ox,oy=80,80
    sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((ox+10,oy+34,ox+w+10,oy+h+34),26,fill=(0,0,0,90)); sh=sh.filter(ImageFilter.GaussianBlur(26)); c.alpha_composite(sh)
    d=ImageDraw.Draw(c)
    d.rounded_rectangle((ox,oy,ox+w,oy+h),24,fill=(252,252,250,255))
    d.rounded_rectangle((ox,oy,ox+w,oy+120),24,fill=(28,28,28,255)); d.rectangle((ox,oy+90,ox+w,oy+120),fill=(28,28,28,255))
    for rx in (ox+130,ox+w-130):
        d.ellipse((rx-16,oy-26,rx+16,oy+6),outline=(90,90,90,255),width=8)
    t='DAYS LEFT'; f=F(SANS,44); tw=d.textlength(t,font=f); d.text((ox+(w-tw)/2,oy+38),t,font=f,fill=(240,240,240,255))
    f=F(SANS,300); s=str(num); tw=d.textlength(s,font=f); d.text((ox+(w-tw)/2,oy+165),s,font=f,fill=(17,17,17,255))
    f=F(SERIF,34); t='until we go out of business'; tw=d.textlength(t,font=f); d.text((ox+(w-tw)/2,oy+500),t,font=f,fill=(130,130,130,255))
    d.line((ox+30,oy+120+(h-120)//2+40,ox+w-30,oy+120+(h-120)//2+40),fill=(232,232,230,255),width=3)
    return c
CAL={n:calendar(n) for n in range(30,100)}
# ---------- newspaper
def newspaper():
    w,h=780,980; p=Image.new('RGBA',(w,h),(246,244,238,255)); d=ImageDraw.Draw(p)
    f=F(SERIFB,78); t='BREAKING NEWS'; tw=d.textlength(t,font=f); d.text(((w-tw)/2,26),t,font=f,fill=(20,20,20,255))
    d.line((30,140,w-30,140),fill=(20,20,20,255),width=4); d.line((30,150,w-30,150),fill=(20,20,20,255),width=1)
    f=F(SERIF,24); d.text((32,160),'WEDNESDAY, OCTOBER 29, 2025',font=f,fill=(60,60,60,255)); t='MARKETS EDITION'; d.text((w-32-d.textlength(t,font=f),160),t,font=f,fill=(60,60,60,255))
    d.line((30,196,w-30,196),fill=(20,20,20,255),width=1)
    f=F(SANS,64); d.text((32,214),'NVIDIA HITS',font=f,fill=(17,17,17,255)); d.text((32,284),'$5 TRILLION',font=f,fill=(17,17,17,255))
    f=F(SERIF,30); d.text((34,362),'The first company in history to get there.',font=f,fill=(70,70,70,255))
    ph=PPHOTO.copy(); ph=ph.resize((470,350),Image.LANCZOS); p.paste(ph,(32,414)); d.rectangle((32,414,502,764),outline=(30,30,30,255),width=2)
    f=F(SERIF,22); d.text((32,772),'Jensen Huang on stage. Photo: NVIDIA Taiwan, CC BY 2.0',font=f,fill=(90,90,90,255))
    # columns of lines
    r=np.random.default_rng(5)
    def col(x0,x1,y0,y1):
        y=y0
        while y<y1:
            L=x1-x0 if r.random()>0.15 else (x1-x0)*r.uniform(.4,.8); d.line((x0,y,x0+L,y),fill=(165,165,160,255),width=6); y+=17
    col(526,w-32,414,764); col(32,w//2-14,812,h-30); col(w//2+14,w-32,812,h-30)
    d.line((w//2,812,w//2,h-30),fill=(200,200,195,255),width=1)
    return p
PAPER=newspaper()
def tilt(im,amt):
    import cv2
    a=np.array(im); h,w=a.shape[:2]; pad=int(140)
    src=np.float32([[0,0],[w,0],[w,h],[0,h]])
    k=amt*w*0.10
    dst=np.float32([[k,amt*30],[w-k*0.6,0],[w,h],[0,h-amt*20]])+pad
    M=cv2.getPerspectiveTransform(src,dst)
    o=cv2.warpPerspective(a,M,(w+2*pad,h+2*pad),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    im2=Image.fromarray(o)
    sh=Image.new('RGBA',im2.size,(0,0,0,0)); al=im2.split()[3].point(lambda v:int(v*.32)); s=Image.new('RGBA',im2.size,(10,10,10,0)); s.putalpha(al)
    sh.alpha_composite(s,(14,36)); sh=sh.filter(ImageFilter.GaussianBlur(28)); sh.alpha_composite(im2); return sh
# ---------- text system
STY={'s':(SERIF,66,INK),'S':(SERIF,70,INK),'b':(SANS,112,INK),'B':(SANS,128,INK),'g':(SANS,118,GREEN),'G':(SANS,104,GREEN),'c':(SERIF,40,(95,95,95)),'w':(SANS,30,(150,150,150)),'k':(SANS,58,INK),'K':(SANS,58,GREEN),'p':(SANS,30,(70,70,70))}
WCACHE={}
def word_img(word,st):
    k=(word,st)
    if k in WCACHE: return WCACHE[k]
    fn,sz,col=STY[st]; f=F(fn,sz); bb=f.getbbox(word); asc,desc=f.getmetrics()
    w=int(f.getlength(word))+8; h=asc+desc+8
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((4,4),word,font=f,fill=255)
    WCACHE[k]=(m,col,f.getlength(' '),asc,desc); return WCACHE[k]
class Block:
    """lines: list of (style, text, start_time); words revealed sequentially at gap"""
    def __init__(s,lines,anchor,align='center',gap=0.16,lead=1.08):
        s.items=[]; s.align=align; s.anchor=anchor
        y=0
        for st,txt,t0 in lines:
            ws=txt.split(' '); row=[]; x=0
            for i,wd in enumerate(ws):
                m,col,sp,asc,desc=word_img(wd,st); row.append([wd,st,x,t0+i*gap,m,col]); x+=m.width-8+sp
            width=x-sp
            fn,sz,_=STY[st]; lh=int(sz*lead)
            s.items.append((row,width,y,lh)); y+=lh
        s.height=y
    def draw(s,canvas,t,alpha=1.0,dx=0,dy=0,blur=0,box=None):
        ax,ay=s.anchor
        for row,width,y,lh in s.items:
            if s.align=='center': x0=ax-width/2
            elif s.align=='left': x0=ax
            else: x0=ax-width
            for wd,st,x,tw,m,col in row:
                p=(t-tw)/0.30
                if p<=0: continue
                pe=ease_out(p)
                c=tuple(int(lerp(g,cc,ease_out((t-tw)/0.45))) for g,cc in zip(GHOST,col))
                if st=='g' or st=='G': c=tuple(int(lerp(g,cc,ease_out((t-tw)/0.35))) for g,cc in zip((200,225,150),col))
                mm=m
                bl=lerp(9,0,pe)+blur
                if bl>0.4: mm=m.filter(ImageFilter.GaussianBlur(bl))
                a=mm.point(lambda v:int(v*pe*alpha))
                layer=Image.new('RGBA',m.size,c+(0,)); layer.putalpha(a)
                canvas.alpha_composite(layer,(int(x0+x+dx),int(ay+y+dy+lerp(26,0,pe))))
                if box and wd==box[0] and t>tw+0.25:
                    q=ease_out((t-tw-0.25)/0.35)
                    bx0=x0+x+dx-14; by0=ay+y+dy+6; bx1=bx0+(m.width+20)*q; by1=by0+m.height+4
                    dash_box(canvas,(bx0,by0,bx1,by1),alpha*q)
def dash_box(cv,b,al):
    d=ImageDraw.Draw(cv); x0,y0,x1,y1=b; col=GREEN+(int(255*al),)
    def dl(p0,p1):
        L=math.dist(p0,p1); n=int(L//22)
        for i in range(n):
            a=i/ max(n,1); bb=min((i+0.55)/max(n,1),1)
            d.line((lerp(p0[0],p1[0],a),lerp(p0[1],p1[1],a),lerp(p0[0],p1[0],bb),lerp(p0[1],p1[1],bb)),fill=col,width=4)
    dl((x0,y0),(x1,y0)); dl((x1,y0),(x1,y1)); dl((x1,y1),(x0,y1)); dl((x0,y1),(x0,y0))
    for (hx,hy) in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)):
        d.rectangle((hx-9,hy-9,hx+9,hy+9),fill=(255,255,255,int(255*al)),outline=col,width=4)
def place(cv,im,cx,cy,sc=1.0,alpha=1.0,blur=0):
    if alpha<=0.01: return
    if abs(sc-1)>0.003: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
    if blur>0.5: im=im.filter(ImageFilter.GaussianBlur(blur))
    if alpha<0.999:
        a=im.split()[3].point(lambda v:int(v*alpha)); im=im.copy(); im.putalpha(a)
    cv.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def place_bottom(cv,im,cx,by,sc=1.0,alpha=1.0,blur=0):
    place(cv,im,cx,by-im.height*sc/2,sc,alpha,blur)
def exitp(t,t_out,d=0.26):
    """returns (alpha, scale add, blur) for an element leaving at t_out"""
    p=ease_io((t-t_out)/d); return 1-p, 0.10*p, 18*p
def arc(cv,t,t0,t1):
    a=ease_out((t-t0)/0.5)*(1-ease_io((t-t1)/0.3))
    if a<=0: return
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l)
    d.arc((-500,880,W+500,2400),198,342,fill=(205,205,203,int(200*a)),width=90)
    cv.alpha_composite(l.filter(ImageFilter.GaussianBlur(2)))
def pill(cv,t,sc,al):
    if al<=0.01: return
    m,col,_,_,_=word_img('WHO IS HE?  NAME AT THE END','p')
    w,h=m.width+90,m.height+26; L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=(228,228,226,255),outline=(200,200,198,255),width=2)
    pr=0.5+0.5*math.sin(t*6); r=9+3*pr
    d.ellipse((30-r,h/2-r,30+r,h/2+r),fill=GREEN+(int(160+95*pr),))
    tl=Image.new('RGBA',m.size,col+(0,)); tl.putalpha(m); L.alpha_composite(tl,(58,13))
    place(cv,L,W/2,205,sc,al)
def sparkle(cv,x,y,s,al):
    d=ImageDraw.Draw(cv); c=(150,150,150,int(255*al))
    d.line((x-s,y,x+s,y),fill=c,width=2); d.line((x,y-s,x,y+s),fill=c,width=2)
# ---------- timeline
T=[0,2.4,5.0,7.6,9.8,12.0,14.4,DUR]
b1=Block([('s','He started out washing',0.12),('B','dishes.',0.82)],(W/2,330))
HOOK1=Block([('k','Dishwasher to',-1)],(W/2,165),gap=0)
HOOK2=Block([('K','$5 trillion.',-1)],(W/2,232),gap=0)
PILL_T=None
b2=Block([('s','Then he planned',2.75),('s','a company in a',3.05),('g',"Denny's",3.45),('g','booth.',3.62)],(565,650),'left',lead=1.02)
b3=Block([('s','Thirty days from broke',5.2),('b','was his only',5.75),('g','motto.',6.25)],(W/2,270))
b4=Block([('s','A gaming chip',7.75),('b','saved the',8.15),('b','company.',8.47)],(W/2,280))
b5=Block([('s','Then it powered',10.0),('b','the AI',10.45),('b','boom.',10.75)],(70,700),'left')
b6=Block([('s','They called him the man',12.25),('s','in the',12.95),('B','leather jacket.',13.25)],(W/2,1215))
b7=Block([('s','History remembers',14.65),('s','the name',15.05),('G','Jensen Huang.',15.5)],(W/2,215))
b8=Block([('c','Send this to the friend who thinks',16.9),('c','their first job decides everything.',17.15)],(W/2,1470),gap=0.07)
def frame(t):
    cv=BG.copy()
    # S1-S2 hero
    if t<T[2]+0.3:
        p=ease_io((t-T[1])/0.6)
        cx=lerp(W/2+30,250,p); sc=lerp(1.0+0.025*t/2.4,1.22,p); by=lerp(1980,2120,p)
        al,ds,bl=exitp(t,T[2]) if t>=T[2] else (1,0,0)
        e=ease_out(0.45+t/0.5)
        place_bottom(cv,HERO,cx,by,sc+ds,al*min(1,e+0.2),bl+lerp(5,0,e))
    if t<T[1]+0.3:
        al,ds,bl=exitp(t,T[1]-0.05) if t>=T[1]-0.05 else (1,0,0)
        b1.draw(cv,t,al,blur=bl,box=('dishes.',))
    if T[1]<t<T[2]+0.3:
        al,ds,bl=exitp(t,T[2]) if t>=T[2] else (1,0,0); b2.draw(cv,t,al,blur=bl)
    # S3 calendar
    if T[2]<t<T[3]+0.3:
        arc(cv,t,T[2],T[3])
        e=back((t-T[2]-0.05)/0.5); al,ds,bl=exitp(t,T[3]) if t>=T[3] else (1,0,0)
        n=int(round(lerp(99,30,ease_out((t-T[2]-0.1)/0.9))))
        place(cv,CAL[max(30,min(99,n))],W/2,1010+lerp(260,0,min(e,1.2)),(0.92+0.08*e)+ds,al*min(1,ease_out((t-T[2])/0.25)),bl)
        b3.draw(cv,t,al,blur=bl)
    # S4/S5 riva card
    if T[3]<t<T[5]+0.3:
        e=ease_out((t-T[3]-0.05)/0.45)
        q=ease_io((t-T[4])/0.55)
        cx=lerp(W/2,285,q); cy=lerp(1000,450,q); sc=lerp(lerp(0.85,1.0,e),0.52,q)
        al,ds,bl=exitp(t,T[5]) if t>=T[5] else (1,0,0)
        place(cv,RIVA,cx,cy,sc+ds,al*e,bl+lerp(12,0,e))
        if t<T[4]+0.3:
            a2,d2,b2_=exitp(t,T[4]) if t>=T[4] else (1,0,0); b4.draw(cv,t,a2,blur=b2_)
            if t>T[3]+0.6:
                cap=Block([('c','RIVA 128, 1997.',7.95),('c','The chip that kept the lights on.',8.15)],(W/2,1340),gap=0.06)
                cap.draw(cv,t,a2,blur=b2_)
    if T[4]<t<T[5]+0.3:
        e=ease_out((t-T[4]-0.15)/0.55); al,ds,bl=exitp(t,T[5]) if t>=T[5] else (1,0,0)
        place_bottom(cv,FULL,lerp(940,700,e),1900,1.0+ds+0.02*(t-T[4]),al*e,bl+lerp(14,0,e))
        b5.draw(cv,t,al,blur=bl)
    # S6 portrait
    if T[5]<t<T[6]+0.3:
        e=ease_out((t-T[5]-0.05)/0.5); al,ds,bl=exitp(t,T[6]) if t>=T[6] else (1,0,0)
        place(cv,PORT,W/2,730+lerp(-40,0,e),lerp(1.12,1.0,e)+ds+0.015*(t-T[5]),al*e,bl+lerp(16,0,e))
        b6.draw(cv,t,al,blur=bl)
        for (x,y,s0,dl) in ((170,420,26,0.3),(930,980,20,0.6),(880,300,16,0.9),(200,1060,14,1.1)):
            sparkle(cv,x,y,s0*ease_out((t-T[5]-dl)/0.4),al*ease_out((t-T[5]-dl)/0.4))
    # S7 newspaper
    if t>T[6]:
        e=ease_out((t-T[6])/0.7); push=0.03*(t-T[6])/4
        im=tilt(PAPER,lerp(1.0,0.35,e))
        place(cv,im,W/2,lerp(1500,920,e),lerp(0.75,0.90,e)+push,min(1,(t-T[6])/0.2),lerp(10,0,e))
        b7.draw(cv,t)
        b8.draw(cv,t)
    # hook (frame 0) and open-loop pill
    if t<T[1]+0.3:
        al,ds,bl=exitp(t,T[1]-0.1) if t>=T[1]-0.1 else (1,0,0)
        HOOK1.draw(cv,t+0.5,al,blur=bl,dy=0); HOOK2.draw(cv,t+0.5,al,blur=bl)
    if T[1]<t<T[6]+0.3:
        e=back((t-T[1])/0.45); al,ds,bl=exitp(t,T[6]) if t>=T[6] else (1,0,0)
        pill(cv,t,min(e,1.05),al*min(1,(t-T[1])/0.2))
    # watermark
    m,col,_,_,_=word_img('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),120))
    # grain
    g=GRAIN[int(t*FPS)%4]
    rgb=cv.convert('RGB'); rgb=ImageChops.overlay(rgb,Image.merge('RGB',(g,g,g)))
    return rgb
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]
        ims=[frame(t).resize((360,640)) for t in ts]
        sheet=Image.new('RGB',(360*len(ims)//2 if len(ims)>6 else 360*len(ims), 640*(2 if len(ims)>6 else 1)),'white')
        cols=len(ims)//2 if len(ims)>6 else len(ims)
        for i,im in enumerate(ims): sheet.paste(im,((i%cols)*360,(i//cols)*640))
        sheet.save(sys.argv[3],quality=85)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for i in range(a,b): frame(i/FPS).save(f'frames/f{i:04d}.jpg',quality=92)
