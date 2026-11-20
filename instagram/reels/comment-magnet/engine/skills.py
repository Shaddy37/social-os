# 6 real Claude skills (anthropics/skills): top = real SKILL.md frontmatter, bottom = demo of what it makes.
import numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=560,996; N=84
FD='/usr/share/fonts/opentype/urw-base35/'
def F(n,s): return ImageFont.truetype(FD+n,s)
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; MONOR='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SANS='NimbusSans-Bold.otf'; SANSR='NimbusSans-Regular.otf'
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def bounce(x):
    x=min(max(x,0),1); n1,d1=7.5625,2.75
    if x<1/d1: return n1*x*x
    if x<2/d1: x-=1.5/d1; return n1*x*x+.75
    if x<2.5/d1: x-=2.25/d1; return n1*x*x+.9375
    x-=2.625/d1; return n1*x*x+.984375
DESC={
 'frontend-design':"Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one.",
 'algorithmic-art':"Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration.",
 'canvas-design':"Create beautiful visual art in .png and .pdf documents using design philosophy.",
 'slack-gif-creator':"Knowledge and utilities for creating animated GIFs optimized for Slack.",
 'theme-factory':"Toolkit for styling artifacts with a theme. There are 10 pre-set themes with colors/fonts.",
 'skill-creator':"Create new skills, modify and improve existing skills, and measure skill performance.",
}
def wrap(d,txt,font,w):
    out=[];cur=''
    for wd in txt.split():
        tr=(cur+' '+wd).strip()
        if d.textlength(tr,font=font)>w: out.append(cur); cur=wd
        else: cur=tr
    out.append(cur); return out
TOPH=330
def top(name,i):
    im=Image.new('RGBA',(W,H),(250,250,252,255)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((16,16,W-16,TOPH-10),18,fill=(24,26,34))
    for k,c in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((36+k*24,34,50+k*24,48),fill=c)
    d.text((120,30),f'skills/{name}/SKILL.md',font=ImageFont.truetype(MONOR,17),fill=(150,156,175))
    fm=ImageFont.truetype(MONO,22); fr=ImageFont.truetype(MONOR,19)
    n_chars=int(eo(i/26)*400)
    y=76; d.text((36,y),'---',font=fm,fill=(110,116,135)); y+=34
    d.text((36,y),'name:',font=fm,fill=(197,134,255)); d.text((116,y),name,font=fm,fill=(255,255,255)); y+=34
    d.text((36,y),'description:',font=fm,fill=(197,134,255)); y+=32
    lines=wrap(d,DESC[name],fr,W-90); shown=0
    for ln in lines[:4]:
        take=max(0,min(len(ln),n_chars-shown)); d.text((52,y),ln[:take],font=fr,fill=(214,218,230)); shown+=len(ln); y+=27
    return im,d
def panel(): return Image.new('RGBA',(W,H-TOPH),(255,255,255,255))
def paste(im,p): im.alpha_composite(p,(0,TOPH)); return im
def frontend(i):
    t=i/30; im,_=top('frontend-design',i); P=panel(); d=ImageDraw.Draw(P); ph=eo((t-1.0)/0.5)
    # generic default page (the "AI tells" the skill names) morphing into a distinctive page
    if ph<1:
        a=int(255*(1-ph)); L=Image.new('RGBA',P.size,(244,241,234,a)); dl=ImageDraw.Draw(L)
        dl.text((40,40),'EYEBROW LABEL',font=ImageFont.truetype(MONOR,18),fill=(120,110,100,a))
        dl.text((40,70),'Your headline',font=F('NimbusRoman-Bold.otf',54),fill=(30,30,30,a))
        dl.rounded_rectangle((40,150,240,200),24,fill=(217,119,87,a)); dl.text((62,162),'Get started  ->',font=F(SANS,24),fill=(255,255,255,a))
        for k in range(3): dl.rounded_rectangle((40+k*165,240,190+k*165,420),18,fill=(255,255,255,a),outline=(225,220,210,a))
        P.alpha_composite(L)
        for k,(y,x0,x1) in enumerate([(60,40,250),(175,40,240),(330,40,520)]):
            q=eo((t-0.25-k*0.18)/0.25)
            if q>0: d.line((x0,y,x0+(x1-x0)*q,y),fill=(230,40,40),width=6)
    if ph>0:
        a=int(255*ph); L=Image.new('RGBA',P.size,(16,40,32,a)); dl=ImageDraw.Draw(L)
        dl.text((36,30),'Tide',font=F(SANS,150),fill=(214,255,120,a))
        dl.text((40,200),'tables for',font=F(SANSR,40),fill=(230,240,230,a)); dl.text((40,246),'night swimmers',font=F(SANS,40),fill=(230,240,230,a))
        for k in range(18):
            x=40+k*27; h=40+40*math.sin(k*0.6+t*3); dl.rectangle((x,560-h,x+16,560),fill=(214,255,120,a))
        dl.line((40,580,W-40,580),fill=(214,255,120,a),width=2)
        P.alpha_composite(L)
    return paste(im,P)
_r=np.random.default_rng(12345); _pp=_r.random((380,2))*[W,H-TOPH]
def algo(i):
    t=i/30; im,_=top('algorithmic-art',i); P=Image.new('RGBA',(W,H-TOPH),(250,247,240,255)); d=ImageDraw.Draw(P)
    for k,(x,y) in enumerate(_pp):
        pts=[(x,y)]
        for s in range(int(6+18*eo(t/2.2))):
            ang=math.sin(pts[-1][0]*0.008+k*0.0)*2.2+math.cos(pts[-1][1]*0.01)*1.8
            pts.append((pts[-1][0]+5*math.cos(ang),pts[-1][1]+5*math.sin(ang)))
        col=[(210,90,60),(40,90,140),(230,170,60),(30,30,40)][k%4]
        d.line(pts,fill=col+(170,),width=2)
    d.rounded_rectangle((20,H-TOPH-110,W-20,H-TOPH-20),14,fill=(255,255,255,235),outline=(220,215,205))
    f=ImageFont.truetype(MONO,18); d.text((40,H-TOPH-96),f'seed  {12345+int(t*3)%5}',font=f,fill=(40,40,50))
    for k,(lab,v) in enumerate([('noise',0.3+0.2*math.sin(t*2)),('flow',0.6+0.2*math.cos(t*1.5))]):
        y=H-TOPH-60+k*0; x0=220+k*170; d.text((x0,H-TOPH-96),lab,font=f,fill=(90,90,100)); d.line((x0,H-TOPH-52,x0+140,H-TOPH-52),fill=(200,200,205),width=4); d.ellipse((x0+140*v-9,H-TOPH-61,x0+140*v+9,H-TOPH-43),fill=(210,90,60))
    return paste(im,P)
def canvas(i):
    t=i/30; im,_=top('canvas-design',i); P=Image.new('RGBA',(W,H-TOPH),(238,234,226,255)); d=ImageDraw.Draw(P)
    d.rectangle((70,30,W-70,H-TOPH-30),fill=(250,248,242),outline=(200,195,185))
    n=int(eo(t/2.4)*64)
    for k in range(n):
        r_,c_=divmod(k,8); x=100+c_*46; y=70+r_*46; s=12+10*math.sin(k*0.7)
        d.ellipse((x+20-s,y+20-s,x+20+s,y+20+s),fill=[(30,30,40),(200,60,40),(30,30,40),(30,30,40)][k%4])
    f=ImageFont.truetype(MONOR,14); d.text((100,H-TOPH-90),'fig. 01   observed density',font=f,fill=(90,90,100)); d.line((100,H-TOPH-66,W-100,H-TOPH-66),fill=(90,90,100),width=1)
    return paste(im,P)
def gif(i):
    t=i/30; im,_=top('slack-gif-creator',i); P=panel(); d=ImageDraw.Draw(P)
    # emoji-size gif preview, scaled up 3x, with the real Slack limits the skill lists
    S=128; g=Image.new('RGBA',(S,S),(240,248,255,255)); dg=ImageDraw.Draw(g)
    ph=(t*1.2)%1; y=20+80*(1-abs(math.sin(ph*math.pi))) if False else 18+70*(1-bounce(ph*1.3 if ph<0.77 else 1))
    sq=1+0.25*max(0,1-abs(ph-0.77)*12)
    dg.ellipse((64-24*sq,y,64+24*sq,y+48/sq),fill=(255,190,40),outline=(40,40,40),width=3)
    dg.ellipse((52,y+16,58,y+22),fill=(40,40,40)); dg.ellipse((70,y+16,76,y+22),fill=(40,40,40))
    dg.line((20,118,108,118),fill=(40,40,40),width=3)
    big=g.resize((384,384),Image.NEAREST); d.rounded_rectangle((W/2-206,24,W/2+206,436),18,fill=(74,21,75)); P.alpha_composite(big,(int(W/2-192),38))
    f=ImageFont.truetype(MONO,22)
    for k,txt in enumerate(['128 x 128 emoji','10-30 fps','48-128 colors','under 3 s']):
        x=40+(k%2)*250; y=470+(k//2)*60; a=eo((t-0.3-k*0.2)/0.3)
        if a>0: d.rounded_rectangle((x,y,x+230,y+46),12,fill=(240,240,246),outline=(210,210,220)); d.text((x+14,y+10),txt,font=f,fill=(40,40,50))
    return paste(im,P)
THEMES=[('Ocean Depths',(18,52,86),(60,140,170),(230,240,245)),('Sunset Boulevard',(230,90,60),(250,180,80),(255,240,220)),('Forest Canopy',(40,70,45),(120,150,80),(235,240,225)),('Modern Minimalist',(30,30,30),(140,140,140),(245,245,245)),('Golden Hour',(160,90,30),(230,170,70),(250,240,220)),('Arctic Frost',(70,110,150),(170,210,230),(245,250,252)),('Desert Rose',(170,100,100),(220,170,160),(250,240,235)),('Tech Innovation',(20,30,60),(0,200,255),(240,245,255)),('Botanical Garden',(50,110,70),(240,140,140),(245,250,240)),('Midnight Galaxy',(30,20,60),(160,100,230),(235,230,250))]
def theme(i):
    t=i/30; im,_=top('theme-factory',i); P=panel(); d=ImageDraw.Draw(P)
    k=int(t*3.6)%10; nm,c1,c2,bg=THEMES[k]
    d.rounded_rectangle((30,24,W-30,360),16,fill=bg,outline=(220,220,228))
    d.rectangle((30,24,W-30,110),fill=c1); d.text((54,46),'Quarterly review',font=F(SANS,40),fill=bg)
    for j in range(5): h=40+30*((j*7+k)%5); d.rectangle((70+j*85,330-h,120+j*85,330),fill=c2 if j%2 else c1)
    d.text((54,130),nm,font=F(SANS,30),fill=c1)
    for j,(n2,a,b,cc) in enumerate(THEMES):
        x=34+(j%5)*100; y=392+(j//5)*86; on=j==k
        d.rounded_rectangle((x,y,x+88,y+70),12,fill=a,outline=(20,20,20) if on else (230,230,236),width=5 if on else 2); d.rectangle((x+10,y+46,x+78,y+58),fill=b)
    return paste(im,P)
def creator(i):
    t=i/30; im,_=top('skill-creator',i); P=panel(); d=ImageDraw.Draw(P); f=ImageFont.truetype(MONO,21); fr=ImageFont.truetype(MONOR,19)
    tree=['my-skill/','  SKILL.md','  scripts/','  references/','  evals/evals.json']
    for k,ln in enumerate(tree):
        a=eo((t-0.1-k*0.15)/0.25)
        if a>0: d.text((40,30+k*36),ln,font=f if k==0 else fr,fill=(30,30,40))
    d.line((40,230,W-40,230),fill=(225,225,232),width=2)
    d.text((40,250),'eval run',font=f,fill=(30,30,40))
    for k,(lab,v,c) in enumerate([('with_skill',0.86,(120,60,230)),('baseline',0.52,(170,170,180))]):
        y=300+k*80; q=eo((t-0.9-k*0.2)/0.9); d.text((40,y),lab,font=fr,fill=(70,70,80)); d.rounded_rectangle((40,y+30,W-40,y+58),12,fill=(240,240,246))
        if q>0: d.rounded_rectangle((40,y+30,40+(W-80)*v*q,y+58),12,fill=c)
    d.text((40,480),'iterate until the',font=fr,fill=(90,90,100)); d.text((40,508),'outputs look right',font=fr,fill=(90,90,100))
    return paste(im,P)
SK=[('s_frontend',frontend),('s_algo',algo),('s_canvas',canvas),('s_gif',gif),('s_theme',theme),('s_creator',creator)]
if __name__=='__main__':
    which=sys.argv[1]
    if which=='sheet':
        ims=[fn(60).convert('RGB').resize((280,498)) for _,fn in SK]
        s=Image.new('RGB',(280*6,498),'white')
        for j,im in enumerate(ims): s.paste(im,(j*280,0))
        s.save(sys.argv[2],quality=85)
    else:
        for name,fn in SK:
            if which!='all' and which!=name: continue
            os.makedirs(f'clips/{name}',exist_ok=True)
            for j in range(N): fn(j).convert('RGB').save(f'clips/{name}/{j+1:03d}.jpg',quality=90)
            print(name,'ok')
