# r63 "Room 731": Hinton's 2012 auction, Paper Halftone style (dossier paper + dark radar room + chalk). Shadab gradient on ONE word/number per scene.
import numpy as np, math, sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from base import *
import base as _b
A='assets/'; LG='logos/'
INKC=(22,20,18); PAPER=(233,229,220)
def MONO(sz): return F('NimbusMonoPS-Bold.otf',sz)
rng=np.random.default_rng(11)
# ---------- canvases
def paper_bg():
    n=rng.normal(0,5,(H//2,W//2)); f=rng.normal(0,1,(H//8,W//8))
    base=np.array(PAPER,float)[None,None,:]+n[:,:,None]+np.array(Image.fromarray(((f*8)+128).clip(0,255).astype(np.uint8)).resize((W//2,H//2),Image.BICUBIC),float)[:,:,None]*0.08-10
    im=Image.fromarray(base.clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC).convert('RGBA')
    d=ImageDraw.Draw(im)
    for x in (70,W-70): d.line((x,90,x,H-90),fill=(200,195,186,255),width=2)
    for y in (150,H-150): d.line((40,y,W-40,y),fill=(200,195,186,255),width=2)
    for (x,y) in ((70,150),(W-70,150),(70,H-150),(W-70,H-150)):
        d.ellipse((x-9,y-9,x+9,y+9),outline=(150,145,136,255),width=2); d.line((x-20,y,x+20,y),fill=(150,145,136,255),width=2); d.line((x,y-20,x,y+20),fill=(150,145,136,255),width=2)
    return im
def dark_bg():
    n=rng.normal(0,7,(H//2,W//2)); yy,xx=np.mgrid[0:H//2,0:W//2]
    sp=np.exp(-(((xx-W/4)/(W*0.45))**2+((yy-H/4.4)/(H*0.30))**2))*26
    v=(16+n+sp).clip(0,255).astype(np.uint8); im=Image.fromarray(v).resize((W,H),Image.BICUBIC)
    return Image.merge('RGB',(im,im,im.point(lambda p:min(255,p+2)))).convert('RGBA')
PBG=paper_bg(); DBG=dark_bg()
# ---------- halftone + octagon
def halftone(im,w,h,cell=9,ink=INKC,paper=(240,236,228),gamma=1.0,contrast=1.25):
    g=im.convert('L'); r=max(w/g.width,h/g.height); g=g.resize((int(g.width*r)+1,int(g.height*r)+1),Image.LANCZOS)
    x0=(g.width-w)//2; y0=(g.height-h)//2; g=g.crop((x0,y0,x0+w,y0+h))
    a=np.array(g,float)/255; a=np.clip((a-0.5)*contrast+0.5,0,1)**gamma
    out=Image.new('RGB',(w*2,h*2),paper); d=ImageDraw.Draw(out)
    c2=cell*2
    for yi,y in enumerate(range(0,h,cell)):
        off=(cell/2) if yi%2 else 0
        for x in np.arange(-off,w,cell):
            cx=int(min(w-1,max(0,x+cell/2))); cy=min(h-1,y+cell//2)
            v=1-a[cy,cx]; rr=v*cell*0.72
            if rr<0.5: continue
            X=(x+cell/2)*2; Y=(y+cell/2)*2; R=rr*2/1.0
            d.ellipse((X-R,Y-R,X+R,Y+R),fill=ink)
    return out.resize((w,h),Image.LANCZOS).convert('RGBA')
def octo_mask(w,h,k=0.2):
    m=Image.new('L',(w,h),0); c=int(min(w,h)*k)
    ImageDraw.Draw(m).polygon([(c,0),(w-c,0),(w,c),(w,h-c),(w-c,h),(c,h),(0,h-c),(0,c)],fill=255); return m
def octo_card(img,w,h,label=None,sub=None):
    pad=40; c=Image.new('RGBA',(w+2*pad,h+2*pad+(70 if label else 0)),(0,0,0,0))
    sh=Image.new('L',c.size,0); sh.paste(octo_mask(w,h),(pad+10,pad+24)); s=Image.new('RGBA',c.size,(0,0,0,0)); s.putalpha(sh.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*0.35))); c.alpha_composite(s)
    m=octo_mask(w,h); ph=img.copy(); ph.putalpha(m); c.alpha_composite(ph,(pad,pad))
    d=ImageDraw.Draw(c); cc=int(min(w,h)*0.2)
    def poly(o):
        return [(pad+cc,pad-o),(pad+w-cc,pad-o),(pad+w+o,pad+cc),(pad+w+o,pad+h-cc),(pad+w-cc,pad+h+o),(pad+cc,pad+h+o),(pad-o,pad+h-cc),(pad-o,pad+cc)]
    d.polygon(poly(0),outline=INKC+(255,),width=4); d.polygon(poly(14),outline=INKC+(255,),width=2)
    if label:
        d.text((pad+4,pad+h+30),label,font=MONO(30),fill=INKC+(255,))
        if sub: d.text((pad+w-d.textlength(sub,font=MONO(26))-4,pad+h+33),sub,font=MONO(26),fill=(110,104,96,255))
    return c
def load(n): return Image.open(A+n).convert('RGB')
HAR=octo_card(halftone(load('harrahs.jpg'),860,620,cell=7,contrast=1.0,gamma=0.9),860,620,"HARRAH'S, LAKE TAHOE","PHOTO 2022")
U=load('hinton_ubc.jpg').crop((40,0,760,860))
HIN=octo_card(halftone(U,600,700,cell=9),600,700,'GEOFFREY HINTON','UBC, 2013')
HINs=octo_card(halftone(U,440,520,cell=8),440,520,'HINTON','2013')
NOB=octo_card(halftone(load('hinton_nobel.jpg'),600,700,cell=9),600,700,'GEOFFREY HINTON','STOCKHOLM, 2024')
AXP=Image.open(A+'ax-1.png').convert('RGB')
def logo_tile(n,sz=150,pad=16,bg=(255,255,255,255),circle=True):
    im=Image.open(LG+f'l_{n}.png').convert('RGBA'); im.thumbnail((sz-2*pad,sz-2*pad),Image.LANCZOS)
    t=Image.new('RGBA',(sz,sz),(0,0,0,0)); m=Image.new('L',(sz,sz),0); (ImageDraw.Draw(m).ellipse if circle else ImageDraw.Draw(m).rectangle)((0,0,sz-1,sz-1),fill=255)
    b=Image.new('RGBA',(sz,sz),bg); b.putalpha(m); t.alpha_composite(b); t.alpha_composite(im,((sz-im.width)//2,(sz-im.height)//2)); return t
LOGO={k:logo_tile(k) for k in ['baidu','google','microsoft','deepmind','openai']}
def gray(im,a=0.25):
    g=ImageOps_gray(im); return g
def ImageOps_gray(im):
    r,g,b,a=im.split(); l=Image.merge('RGB',(r,g,b)).convert('L').point(lambda v:int(v*0.45+40)); o=Image.merge('RGBA',(l,l,l,a.point(lambda v:int(v*0.55)))); return o
LOGO_G={k:ImageOps_gray(v) for k,v in LOGO.items()}
def gmail_env():
    c=Image.new('RGBA',(150,110),(0,0,0,0)); d=ImageDraw.Draw(c); d.rounded_rectangle((0,0,149,109),12,fill=(255,255,255,255))
    m=Image.open(LG+'si_gmail.svg') if False else None
    import cairosvg, io
    png=cairosvg.svg2png(url=LG+'si_gmail.svg',output_width=86,output_height=86); g=Image.open(io.BytesIO(png)).convert('RGBA')
    col=Image.new('RGBA',g.size,(0xEA,0x43,0x35,255)); col.putalpha(g.split()[3]); c.alpha_composite(col,(32,12)); return c
ENV=gmail_env()
# ---------- paper props
def kicker(cv,t,txt,right,a0,al=1.0,dark=False):
    col=(235,230,220) if dark else INKC
    e=ease_out((t-a0)/0.4)*al
    if e<=0: return
    L=Image.new('RGBA',(W,60),(0,0,0,0)); d=ImageDraw.Draw(L); f=MONO(30)
    x=70
    n=int(len(txt)*min(1,(t-a0)/0.5))+1
    for ch in txt[:n]: d.text((x,10),ch,font=f,fill=col+(255,)); x+=d.textlength(ch,font=f)+5
    tw=sum(d.textlength(ch,font=f)+5 for ch in right); x=W-70-tw
    for ch in right: d.text((x,10),ch,font=f,fill=col+(255,)); x+=d.textlength(ch,font=f)+5
    L.putalpha(L.split()[3].point(lambda v:int(v*e))); cv.alpha_composite(L,(0,178))
def key_tag():
    w,h=320,460; c=Image.new('RGBA',(w+120,h+120),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((70,84,w+70,h+84),40,fill=(0,0,0,80)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((60,60,60+w,60+h),40,fill=(246,243,236,255),outline=INKC+(255,),width=4); d.rounded_rectangle((74,74,46+w,46+h),30,outline=INKC+(255,),width=2)
    d.ellipse((60+w/2-26,96,60+w/2+26,148),outline=INKC+(255,),width=5)
    ctext(d,60+w/2,180,'ROOM',MONO(40),INKC+(255,))
    m=Image.new('L',c.size,0); f=F(SANS,150); tw=ImageDraw.Draw(m).textlength('731',font=f); ImageDraw.Draw(m).text((60+w/2-tw/2,230),'731',font=f,fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g)
    d=ImageDraw.Draw(c); ctext(d,60+w/2,410,"HARRAH'S TOWER",MONO(26),(90,84,76,255)); ctext(d,60+w/2,446,'LAKE TAHOE',MONO(26),(90,84,76,255))
    return c.rotate(-7,expand=True,resample=Image.BICUBIC)
KEY=key_tag()
def dossier(n0,n1,k):
    c,d,p=shadow_card(760,360,r=4,fill=(246,243,236,255),pad=60,op=70)
    d.rectangle((p+16,p+16,p+744,p+344),outline=INKC+(255,),width=2)
    d.text((p+40,p+36),'DNNRESEARCH INC.',font=MONO(36),fill=INKC+(255,)); d.text((p+40,p+84),'TORONTO, 2012',font=MONO(26),fill=(110,104,96,255))
    rows=[('EMPLOYEES',3,n0),('PRODUCTS',0,n1)]
    for i,(lab,v,kk) in enumerate(rows):
        y=p+150+i*90; d.line((p+40,y+70,p+720,y+70),fill=(190,184,174,255),width=2); d.text((p+40,y+10),lab,font=MONO(38),fill=INKC+(255,))
        if kk>0:
            s=str(v); f=F(SANS,84); tw=d.textlength(s,font=f)
            m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+720-tw,y-14),s,font=f,fill=255)
            if i==1: g=grad(c.width,c.height)
            else: g=Image.new('RGBA',c.size,INKC+(255,))
            g.putalpha(m.point(lambda a:int(a*min(1,kk)))); c.alpha_composite(g); d=ImageDraw.Draw(c)
    return c
def slip(box,width,marks,mk,rot=0):
    cr=AXP.crop(box); sc=width/cr.width; cr=cr.resize((width,int(cr.height*sc)),Image.LANCZOS).convert('RGBA')
    base=Image.new('RGBA',cr.size,(255,255,255,255))
    for (a,b,c2,d2),k in zip(marks,mk):
        if k<=0: continue
        x0=(a-box[0])*sc-8; y0=(b-box[1])*sc-6; x1=x0+((c2-box[0])*sc+8-x0)*min(1,k); y1=(d2-box[1])*sc+6
        if x1-x0>6:
            g=grad(int(x1-x0),int(y1-y0)); g.putalpha(120); base.alpha_composite(g,(int(x0),int(y0)))
    pg=ImageChops.multiply(base.convert('RGB'),cr.convert('RGB')).convert('RGBA')
    pad=50; c=Image.new('RGBA',(pg.width+2*pad,pg.height+2*pad),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rectangle((pad+8,pad+20,pad+pg.width+8,pad+pg.height+20),fill=(0,0,0,70)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    c.alpha_composite(pg,(pad,pad)); d=ImageDraw.Draw(c); d.rectangle((pad,pad,pad+pg.width-1,pad+pg.height-1),outline=(205,200,190,255),width=2)
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    return c
NAMES={'alex':(380,515,585,552),'ilya':(743,515,922,550),'hinton':(1085,515,1322,550)}
TITLEBOX=(330,298,1370,402)
def chip(txt,dark=False,sz=34):
    f=MONO(sz); tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f); w=int(tw+56); h=sz+34
    c=Image.new('RGBA',(w,h),(0,0,0,0)); g=grad(w,h); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rectangle((0,0,w-1,h-1),fill=255); g.putalpha(m); c.alpha_composite(g)
    ImageDraw.Draw(c).text((28,15),txt,font=f,fill=(255,255,255,255)); return c
# ---------- radar room
def chalk(mask,seed=0):
    n=np.random.default_rng(int(abs(seed))).random((mask.height,mask.width))
    a=np.array(mask,float)*(0.55+0.45*(n>0.35)); return Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
RING_TXT='DNNRESEARCH  ·  3 EMPLOYEES  ·  0 PRODUCTS  ·  1 PAPER  ·  4 BIDDERS  ·  '
def ring_text(R=330,sz=28):
    S=2*R+120; m=Image.new('L',(S,S),0); f=MONO(sz); txt=RING_TXT*1
    tot=sum(ImageDraw.Draw(m).textlength(ch,font=f)+4 for ch in txt); scale=2*math.pi*R/tot
    ang=-math.pi/2
    for ch in txt:
        cw=ImageDraw.Draw(m).textlength(ch,font=f)+4
        g=Image.new('L',(60,60),0); ImageDraw.Draw(g).text((30-cw/2+2,14),ch,font=f,fill=255)
        a=ang+cw*scale/(2*R)
        g=g.rotate(-math.degrees(a)-90,resample=Image.BICUBIC)
        x=S/2+R*math.cos(a)-30; y=S/2+R*math.sin(a)-30; m.paste(Image.new('L',(60,60),255),(int(x),int(y)),g)
        ang+=cw*scale/R
    return m
RING=ring_text()
def disc(r=190):
    S=r*2+80; yy,xx=np.mgrid[0:S,0:S]; d=np.sqrt((xx-S/2)**2+(yy-S/2)**2)
    a=np.clip((r-d)/2,0,1)*255; glow=np.clip(1-(d-r)/40,0,1)*(d>r)*90
    im=Image.new('RGBA',(S,S),(250,244,232,0)); im.putalpha(Image.fromarray(np.maximum(a,glow).astype(np.uint8))); return im
DISC=disc()
def beam(angle,R=520,spread=40):
    S=2*R; m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m)
    for i in range(12):
        a0=angle-spread*(i/12); d.pieslice((0,0,S,S),a0-spread/12,a0,fill=int(60*(1-i/12)))
    return m.filter(ImageFilter.GaussianBlur(6))
BID_KF=None
def bid_value(t):
    for (a,va),(b,vb) in zip(BID_KF,BID_KF[1:]):
        if t<a: return va
        if t<b: return va+(vb-va)*ease_io((t-a)/(b-a))
    return BID_KF[-1][1]
def bid_disc(v,sold=0):
    c=DISC.copy(); d=ImageDraw.Draw(c); S=c.width
    ctext(d,S/2,S/2-120,'HIGH BID',MONO(30),(60,56,50,255))
    s=f'${int(round(v))}M'; f=F(SANS,130); tw=d.textlength(s,font=f)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((S/2-tw/2,S/2-70),s,font=f,fill=255)
    if v>=43.5: g=grad(c.width,c.height)
    else: g=Image.new('RGBA',c.size,INKC+(255,))
    g.putalpha(m); c.alpha_composite(g)
    d=ImageDraw.Draw(c); ctext(d,S/2,S/2+80,'+$1M EVERY HOUR',MONO(24),(90,84,76,255))
    return c
SEATS={'baidu':(195,'BAIDU'),'google':(-15,'GOOGLE'),'microsoft':(90,'MICROSOFT'),'deepmind':(270,'DEEPMIND')}
def chalk_text(cv,txt,x,y,sz=34,al=1.0,center=True):
    f=MONO(sz); m=Image.new('L',(W,sz+30),0); d=ImageDraw.Draw(m); tw=0
    for ch in txt: tw+=d.textlength(ch,font=f)+4
    xx=(x-tw/2) if center else x
    xs=xx
    for ch in txt: d.text((xs,6),ch,font=f,fill=255); xs+=d.textlength(ch,font=f)+4
    m=chalk(m,int(x+y)); L=Image.new('RGBA',m.size,(238,234,226,0)); L.putalpha(m.point(lambda v:int(v*al))); cv.alpha_composite(L,(0,int(y)))
def chalk_x(cv,cx,cy,r,k,al=1.0):
    m=Image.new('L',(2*r+20,2*r+20),0); d=ImageDraw.Draw(m)
    k1=min(1,k*2); k2=max(0,k*2-1)
    d.line((10,10,10+2*r*k1,10+2*r*k1),fill=255,width=9)
    if k2>0: d.line((10+2*r,10,10+2*r-2*r*k2,10+2*r*k2),fill=255,width=9)
    m=chalk(m,cx); L=Image.new('RGBA',m.size,(240,90,70,0)); L.putalpha(m.point(lambda v:int(v*al))); cv.alpha_composite(L,(int(cx-r-10),int(cy-r-10)))
def poly_partial(d,pts,k,width):
    segs=list(zip(pts,pts[1:])); L=[math.dist(a,b) for a,b in segs]; tot=sum(L); left=tot*k
    for (a,b),l in zip(segs,L):
        if left<=0: break
        f=min(1,left/l); d.line((a[0],a[1],a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f),fill=255,width=width); left-=l
def blueprint(cv,k,cx,cy,al=1.0):
    S=(760,560); m=Image.new('L',S,0); d=ImageDraw.Draw(m)
    # upside-down trash can (wide base, narrow top), laptop on top, dimension line
    can=[(250,520),(510,520),(470,300),(290,300),(250,520)]
    rib1=[(320,300),(305,520)]; rib2=[(380,300),(380,520)]; rib3=[(440,300),(455,520)]
    lap_base=[(230,300),(530,300),(510,282),(250,282),(230,300)]
    lap_screen=[(262,282),(300,120),(540,120),(500,282)]
    dim=[(640,520),(640,120)]
    parts=[can,rib1,rib2,rib3,lap_base,lap_screen,dim]
    n=len(parts)
    for i,p in enumerate(parts):
        kk=min(1,max(0,k*n-i)); 
        if kk>0: poly_partial(d,p,kk,6)
    if k>0.9:
        for y in (120,520): d.line((620,y,660,y),fill=255,width=5)
    m=chalk(m,5); L=Image.new('RGBA',S,(238,234,226,0)); L.putalpha(m.point(lambda v:int(v*al))); cv.alpha_composite(L,(int(cx-S[0]/2),int(cy-S[1]/2)))
    if k>0.95:
        chalk_text(cv,'STANDING',cx+170,cy-90,24,al*min(1,(k-0.95)/0.05),center=False); chalk_text(cv,'HEIGHT',cx+170,cy-58,24,al*min(1,(k-0.95)/0.05),center=False)
        chalk_text(cv,'TRASH CAN, UPSIDE DOWN',cx-20,cy+240,26,al)
def clock(cv,cx,cy,k,al=1.0):
    r=90; m=Image.new('L',(2*r+20,2*r+20),0); d=ImageDraw.Draw(m)
    poly_partial(d,[(10+r+r*math.cos(a),10+r+r*math.sin(a)) for a in np.linspace(-math.pi/2,1.5*math.pi,40)],k,6)
    if k>0.6:
        c=10+r; d.line((c,c,c,c-r*0.75),fill=255,width=7); a=-math.pi/2-0.12; d.line((c,c,c+r*0.55*math.cos(a),c+r*0.55*math.sin(a)),fill=255,width=7)
    m=chalk(m,7); L=Image.new('RGBA',m.size,(238,234,226,0)); L.putalpha(m.point(lambda v:int(v*al))); cv.alpha_composite(L,(int(cx-r-10),int(cy-r-10)))
# ---------- timeline
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def W_(li,wi): w=VL[li]['wt']; return w[min(wi,len(w)-1)]
def wt(li,wi,n): return [W_(li,wi+j) for j in range(n)]
def ln(s,txt,li,wi): return (s,txt,wt(li,wi,len(txt.split(' '))))
def st(i): return VL[i]['start']
STY.update({'a':(SANS,72,INKC),'q':(SANS,72,None),'d':(SANS,72,(240,236,228)),'h':(SANS,118,INKC),'H':(SANS,118,None)}); _b.GRADSTY.update({'q','H'})
BID_KF=[(st(6),12),(st(7)+0.4,12),(st(8),15),(st(9),18),(st(10),20),(st(11),22),(st(12)+0.1,40),(W_(12,1)+0.3,44)]
LEAD=0.08
S=[0,st(2)-LEAD,st(4)-LEAD,st(6)-0.12,st(14)-LEAD,st(16)-LEAD,st(17)-LEAD,VT['dur']+1.6]; DUR=S[-1]
DARK={3}
KICK=[("FILE 731","DEC 2012"),("LOT 1","3 PEOPLE"),("EXHIBIT A","NIPS 2012"),("THE AUCTION","BY GMAIL"),("AFTER","2015 + 2023"),("THE ENDING","DEC 2024"),("CASE CLOSED","")]
CY=330
def Bk(lines,y=CY): return Block(lines,(W/2,y),'center',lead=1.12)
HOOK=Block([('H','$44M',[0.0]),('h','for 3 people.',[0.15,0.27,0.39])],(W/2,CY-30),'center',lead=1.05)
CAP={
 1:[(Bk([ln('a','Three people put themselves',2,0),ln('q','up for auction.',2,4)]),st(3)-0.05),(Bk([ln('a','Geoffrey Hinton and',3,0),ln('a','his two students, Alex',3,3),ln('q','Krizhevsky and Ilya Sutskever.',3,7)]),None)],
 2:[(Bk([ln('a','Their company had',4,0),ln('q','no product.',4,3)]),st(5)-0.05),(Bk([ln('a','Just one nine-page paper',5,0),ln('q','that taught computers to see.',5,4)]),None)],
 3:[(Bk([ln('d','Baidu opened with',6,0),ln('q','$12 million.',6,3)]),st(7)-0.05),(Bk([ln('d','Then Google, Microsoft',7,0),ln('d','and DeepMind joined in.',7,3)]),st(8)-0.05),(Bk([ln('d','The bids came in',8,0),ln('q','by Gmail.',8,4)]),st(9)-0.05),
     (Bk([ln('d','Hinton read them on a laptop',9,0),ln('d','sitting on an upside-down',9,6),ln('q','trash can,',9,10),]),W_(9,12)-0.05),(Bk([ln('d','so he could type',9,12),ln('q','standing up.',9,16)]),st(10)-0.05),
     (Bk([ln('d','DeepMind',10,0),ln('q','dropped out.',10,1)]),st(11)-0.05),(Bk([ln('d','Then',11,0),ln('q','Microsoft.',11,1)]),st(12)-0.05),(Bk([ln('d','At $44 million,',12,0),ln('q','close to midnight,',12,4)]),st(13)-0.05),(Bk([ln('d','Hinton stopped the auction,',13,0),ln('q','and picked Google.',13,4)]),None)],
 4:[(Bk([ln('a','Three years later,',14,0),ln('q','Ilya co-founded OpenAI.',14,3)]),st(15)-0.05),(Bk([ln('a','In 2023, Hinton quit Google,',15,0),ln('a','so he could speak freely',15,6),ln('q','about the risks of AI.',15,11)]),None)],
 5:[(Bk([ln('a','And in 2024, he won',16,0),ln('q','the Nobel Prize in Physics.',16,6)]),None)],
 6:[(Bk([ln('a','Send this to the friend',17,0),ln('a','who says one paper',17,5),ln('q',"can't change anything.",17,9)]),None)],
}
STP={k:stamp(k) for k in ['LOT 1','SOLD','QUIT','9 PAGES']}
def rise(t,t0,d=0.5): return back((t-t0)/d)
def fin(t,t0,d=0.2): return min(1,max(0,(t-t0)/d))
def guide(cv,a,b,k,col=(120,114,106),dash=True,al=1.0,dots=None):
    if k<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); x0,y0=a; x1,y1=b; n=int(math.dist(a,b)//18)+1
    for i in range(n):
        f0=i/n; f1=min(1,(i+0.55)/n) if dash else (i+1)/n
        if f0>k: break
        f1=min(f1,k); d.line((lerp(x0,x1,f0),lerp(y0,y1,f0),lerp(x0,x1,f1),lerp(y0,y1,f1)),fill=col+(int(255*al),),width=3)
    if dots is not None and k>=1:
        for j in range(3):
            f=(dots+j/3)%1; x=lerp(x0,x1,f); y=lerp(y0,y1,f); d.ellipse((x-8,y-8,x+8,y+8),fill=MAG+(int(255*al),))
    cv.alpha_composite(L)
MAG=(0xC0,0x26,0xD3)
def flash(cv,t,t0,d=0.12):
    if t0<=t<t0+d:
        k=1-(t-t0)/d; L=Image.new('RGBA',(W,H),(255,250,240,int(230*k))); cv.alpha_composite(L)
def frame(t):
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    cv=(DBG if i in DARK else PBG).copy()
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        if (k in DARK)!=(i in DARK) and k!=i: continue   # hard cut between paper and dark
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        up=lerp(0,-120,1-al)
        if k==0:
            p=ease_out(t/0.6); push=1+0.02*t
            place(cv,HAR,W/2,1060+up+lerp(120,0,p),lerp(0.85,1.0,p)*push*1.05+ds,al*max(0.75,fin(t,0,0.15)),bl)
            tk=W_(1,1)-0.05
            if t>tk:
                s2=back((t-tk)/0.45); place(cv,KEY,W/2+260,1420+up,min(s2,1.08)*1.0+ds,al*fin(t,tk,0.12),bl)
                guide(cv,(160,770),(W/2+150,1300),fin(t,tk+0.2,0.5),al=al); guide(cv,(W-160,1360),(W/2+330,1290),fin(t,tk+0.3,0.5),al=al)
        if k==1:
            q=ease_io((t-st(3)+0.1)/0.5) if t>st(3)-0.1 else 0
            p=rise(t,a); place(cv,HIN,lerp(W/2,W/2,q),lerp(1080,880,q)+up+lerp(140,0,min(1,p)),lerp(1.0,0.72,q)*(1+0.015*(t-a))+ds,al*fin(t,a),bl)
            tl=W_(2,6)
            if t>tl and q<1:
                s2=ease_out((t-tl)/0.22); place(cv,STP['LOT 1'],W/2+220,1380+up,lerp(1.9,1.0,s2)+ds,al*s2*(1-q),bl)
            if t>st(3)-0.1:
                mk=[fin(t,W_(3,6),0.4),fin(t,W_(3,9),0.4),fin(t,W_(3,0),0.4)]
                sl=slip((330,505,1380,605),1000,[NAMES['alex'],NAMES['ilya'],NAMES['hinton']],mk)
                place(cv,sl,W/2,1430+up+lerp(160,0,min(1,rise(t,st(3)))),1.0+ds,al*fin(t,st(3)),bl)
        if k==2:
            n0=fin(t,a+0.2,0.3); n1=fin(t,W_(4,3),0.3)
            q=ease_io((t-st(5)+0.1)/0.5) if t>st(5)-0.1 else 0
            dc=dossier_k(n0,n1)
            place(cv,dc,W/2,lerp(900,700,q)+up+lerp(140,0,min(1,rise(t,a))),lerp(1.0,0.72,q)+ds,al*fin(t,a),bl)
            if t>st(5)-0.1:
                mk=[fin(t,W_(5,3),0.6)]; rot=lerp(-9,-2,ease_out((t-st(5))/0.6))
                sl=slip((300,280,1400,1080),900,[TITLEBOX],mk,rot=rot)
                place(cv,sl,W/2,lerp(1700,1240,ease_out((t-st(5)+0.1)/0.55))+up,1.0+ds,al*fin(t,st(5)-0.1),bl)
                if t>W_(5,2):
                    s2=ease_out((t-W_(5,2))/0.22); place(cv,STP['9 PAGES'],W/2-230,1580+up,lerp(1.8,0.9,s2)+ds,al*s2,bl)
        if k==3:
            radar(cv,t,a,b,al,bl)
        if k==4:
            # paper diagram: author slip, OpenAI octagon (Ilya), Hinton + Google quit
            mk=[0,fin(t,W_(14,3),0.4),fin(t,W_(15,3),0.4)]
            sl=slip((300,500,1400,615),960,[NAMES['alex'],NAMES['ilya'],NAMES['hinton']],[1,1,1] if False else mk)
            place(cv,sl,W/2,700+up+lerp(140,0,min(1,rise(t,a))),1.0+ds,al*fin(t,a),bl)
            if t>W_(14,4)-0.2:
                p=rise(t,W_(14,4)-0.2); oc=OAI_OCT
                place(cv,oc,300,1180+up+lerp(120,0,min(1,p)),min(p,1.05)*0.9+ds,al*fin(t,W_(14,4)-0.2),bl)
                guide(cv,(W/2-50,770),(300,1030),fin(t,W_(14,4),0.4),al=al,dots=(t*0.8)%1)
            if t>st(15)-0.1:
                p=rise(t,st(15)-0.1); place(cv,HINs,W-300,1250+up+lerp(120,0,min(1,p)),min(p,1.05)*0.9+ds,al*fin(t,st(15)-0.1),bl)
                guide(cv,(W/2+250,770),(W-300,990),fin(t,st(15),0.4),al=al,dots=(t*0.8+0.5)%1)
                place(cv,LOGO['google'],W-170,1430+up,0.8*min(1,rise(t,st(15)+0.2))+ds,al*fin(t,st(15)+0.2),bl)
                if t>W_(15,4):
                    s2=ease_out((t-W_(15,4))/0.22); place(cv,STP['QUIT'],W-290,1500+up,lerp(1.9,0.9,s2)+ds,al*s2,bl)
        if k==5:
            ft=W_(16,5)-0.15; p=(t-ft)/0.5; sx=abs(math.cos(math.pi*min(1,max(0,p))))
            im=HIN if p<0.5 else NOB; w2=max(2,int(im.width*sx)); im2=im.resize((w2,im.height),Image.BILINEAR)
            place(cv,im2,W/2,1060+up+lerp(140,0,min(1,rise(t,a))),1.08*(1+0.02*(t-a))+ds,al*fin(t,a),bl)
            if t>W_(16,7)-0.1:
                rb=RIBBON; s2=ease_out((t-W_(16,7)+0.1)/0.4); place(cv,rb,W/2,1580+up+lerp(60,0,s2),1.0+ds,al*s2,bl)
        if k==6:
            p=ease_out((t-a)/0.8)
            for (im,x,y,s) in ((HAR,300,900,0.42),(KEY,780,860,0.55),(NOB,330,1420,0.5),(STP['SOLD'],760,1380,0.8),(SLIP_SMALL,760,1150,0.55)):
                place(cv,im,lerp(W/2,x,p),lerp(1100,y,p),s*lerp(1.4,1.0,p),fin(t,a,0.25),0)
        for blk,until in CAP.get(k,[]):
            if until is None or t<until+0.25:
                a2=al*(1 if until is None or t<until else 1-ease_io((t-until)/0.25))
                blk.draw(cv,t,a2,blur=bl+(0 if until is None or t<until else 10*ease_io((t-until)/0.25)))
    if t<st(2)+0.25:
        a2=1 if t<st(2)-0.05 else 1-ease_io((t-st(2)+0.05)/0.3); HOOK.draw(cv,t+0.6,a2,blur=0 if a2>=1 else 10*(1-a2))
    kk=KICK[i]; kicker(cv,t,kk[0],kk[1],S[i] if i else 0.0,1.0,dark=(i in DARK))
    flash(cv,t,S[3]); flash(cv,t,S[4])
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,((200,196,188) if i in DARK else (120,114,106))+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),112))
    return cv.convert('RGB')
def dossier_k(n0,n1):
    key=(round(n0,2),round(n1,2))
    if key not in _DC: _DC[key]=dossier(n0,n1,1)
    return _DC[key]
_DC={}
def dossier(n0,n1,k):
    c,d,p=shadow_card(760,360,r=4,fill=(246,243,236,255),pad=60,op=70)
    d.rectangle((p+16,p+16,p+744,p+344),outline=INKC+(255,),width=2)
    d.text((p+40,p+36),'DNNRESEARCH INC.',font=MONO(36),fill=INKC+(255,)); d.text((p+40,p+84),'TORONTO, 2012',font=MONO(26),fill=(110,104,96,255))
    rows=[('EMPLOYEES','3',n0 or 0),('PRODUCTS','0',n1 or 0)]
    for i,(lab,v,kk) in enumerate(rows):
        y=p+150+i*90; d.line((p+40,y+70,p+720,y+70),fill=(190,184,174,255),width=2); d.text((p+40,y+14),lab,font=MONO(38),fill=INKC+(255,))
        if kk>0:
            f=F(SANS,84); tw=d.textlength(v,font=f); m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+720-tw,y-16+lerp(20,0,kk)),v,font=f,fill=255)
            g=grad(c.width,c.height) if i==1 else Image.new('RGBA',c.size,INKC+(255,))
            g.putalpha(m.point(lambda a:int(a*min(1,kk)))); c.alpha_composite(g); d=ImageDraw.Draw(c)
    return c
OAI_OCT=None
def mk_oai():
    im=Image.new('RGB',(440,520),(240,236,228)); lg=Image.open(LG+'l_openai.png').convert('RGBA'); lg.thumbnail((300,300),Image.LANCZOS)
    im.paste(lg,((440-lg.width)//2,(520-lg.height)//2),lg); return octo_card(im.convert('RGBA'),440,520,'OPENAI','DEC 2015')
OAI_OCT=mk_oai()
def ribbon():
    txt='NOBEL PRIZE IN PHYSICS  ·  2024'; f=MONO(40); tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f); w=int(tw+100); h=96
    g=grad(w,h); d=ImageDraw.Draw(g); d.text((50,26),txt,font=f,fill=(255,255,255,255)); return g
RIBBON=ribbon()
SLIP_SMALL=slip((300,280,1400,640),900,[NAMES['hinton']],[1])
def radar(cv,t,a,b,al,bl):
    cx,cy=W/2,1080
    sh=0
    q9=ease_io((t-st(9))/0.5) if st(9)<=t<st(10)-0.3 else (1-ease_io((t-st(10)+0.3)/0.4) if st(10)-0.3<=t<st(10)+0.1 else 0)
    cy=lerp(1080,880,q9); sc=lerp(1.0,0.66,q9)
    # ring text revealed by beam
    ang=(t-a)*220
    bm=beam(ang,R=int(520*sc)); L=Image.new('RGBA',bm.size,(255,214,170,0)); L.putalpha(bm.point(lambda v:int(v*al))); cv.alpha_composite(L,(int(cx-bm.width/2),int(cy-bm.height/2)))
    rg=RING.resize((int(RING.width*sc),int(RING.height*sc)),Image.BILINEAR); rev=fin(t,a,1.2)
    Lr=Image.new('RGBA',rg.size,(232,228,220,0)); Lr.putalpha(chalk(rg,3).point(lambda v:int(v*0.8*al*rev))); cv.alpha_composite(Lr,(int(cx-rg.width/2),int(cy-rg.height/2)))
    sold=fin(t,W_(13,5),0.3)
    dsk=bid_disc(bid_value(t)); place(cv,dsk,cx,cy,sc*(1+0.04*math.sin(max(0,t-a)*3))*min(1,back((t-a)/0.5)),al,bl)
    R=460*sc
    joins={'baidu':W_(6,0),'google':W_(7,1),'microsoft':W_(7,2),'deepmind':W_(7,4)}
    outs={'deepmind':W_(10,0),'microsoft':W_(11,1),'baidu':W_(13,5)}
    for n,(deg,lab) in SEATS.items():
        tj=joins[n]
        if t<tj-0.05: continue
        x=cx+R*math.cos(math.radians(deg)); y=cy+R*math.sin(math.radians(deg))
        out=n in outs and t>outs[n]
        im=LOGO_G[n] if out else LOGO[n]
        p=back((t-tj+0.05)/0.45); s=min(p,1.08)*sc*(1.25 if (n=='google' and sold>0) else 1.0)
        if n=='google' and sold>0:
            gg=grad(200,200); m=Image.new('L',(200,200),0); ImageDraw.Draw(m).ellipse((0,0,199,199),outline=255,width=12); gg.putalpha(m.point(lambda v:int(v*sold))); place(cv,gg,x,y,s,al,bl)
        place(cv,im,x,y,s,al*fin(t,tj-0.05,0.15),bl)
        chalk_text(cv,lab,x,y+105*sc,int(26*max(sc,0.8)),al*fin(t,tj+0.1,0.3)*(0.5 if out else 1))
        if n in outs and n!='baidu' and t>outs[n]: chalk_x(cv,x,y,int(80*sc),fin(t,outs[n],0.35),al)
    # gmail envelopes during L8
    if st(8)-0.1<t<st(9)+0.6:
        for j in range(6):
            tj=st(8)+j*0.22; pj=(t-tj)/0.6
            if 0<pj<1:
                n=list(SEATS)[j%4]; deg=SEATS[n][0]; x0=cx+R*math.cos(math.radians(deg)); y0=cy+R*math.sin(math.radians(deg))
                e=ease_io(pj); place(cv,ENV,lerp(x0,cx,e),lerp(y0,cy,e)-math.sin(e*math.pi)*80,lerp(0.9,0.4,e),al*(1-max(0,pj-0.8)/0.2),bl)
    if q9>0.02 and t<st(10)+0.1:
        blueprint(cv,fin(t,W_(9,4),2.6),W/2,1540,al*q9)
    if t>W_(12,4)-0.1:
        clock(cv,W-170,1450,fin(t,W_(12,4)-0.1,0.7),al); chalk_text(cv,'NEAR MIDNIGHT',W-170,1555,24,al*fin(t,W_(12,5),0.3))
    if sold>0:
        s2=ease_out((t-W_(13,5))/0.22); place(cv,STP['SOLD'],cx+30,cy+250*sc,lerp(1.9,1.0,s2),al*s2,bl)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(t).resize((360,640)) for t in ts]
        cols=min(6,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(360*cols,640*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*360,(j//cols)*640))
        sh.save(sys.argv[3],quality=85)
    elif mode=='one': frame(float(sys.argv[2])).save(sys.argv[3],quality=92)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for j in range(a,b): frame(j/FPS).save(f'frames/f{j:04d}.jpg',quality=92)
