# 10 universal animation styles, same subject: "a rocket lifts off". Each style renders frames 560x996.
import numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
W,H=560,996; N=72
FD='/usr/share/fonts/opentype/urw-base35/'
def F(n,s): return ImageFont.truetype(FD+n,s)
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
rng=np.random.default_rng(7)
def ein(x): x=min(max(x,0),1); return x*x*x
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def by_of(p): return H*0.80-ein(p)*H*0.46
def rocket_polys(cx,by,s=1.0):
    bw=0.075*W*s; bh=0.20*H*s
    body=[(cx-bw,by-bh),(cx+bw,by-bh),(cx+bw,by),(cx-bw,by)]
    nose=[(cx-bw,by-bh),(cx,by-bh-0.09*H*s),(cx+bw,by-bh)]
    finl=[(cx-bw,by-0.07*H*s),(cx-bw-0.06*W*s,by+0.02*H*s),(cx-bw,by)]
    finr=[(cx+bw,by-0.07*H*s),(cx+bw+0.06*W*s,by+0.02*H*s),(cx+bw,by)]
    win=(cx,by-0.13*H*s,0.035*W*s)
    return body,nose,finl,finr,win
def flame_poly(cx,by,s,t,k=1.0):
    fl=(0.09+0.03*math.sin(t*40)+0.02*math.sin(t*23))*H*s*k; bw=0.05*W*s
    return [(cx-bw,by),(cx-bw*0.4,by+fl*0.7),(cx,by+fl),(cx+bw*0.4,by+fl*0.7),(cx+bw,by)]
def paper_noise(base,amt=10,seed=1):
    r=np.random.default_rng(seed); n=r.normal(0,amt,(H,W,1)); a=np.array(base.convert('RGB')).astype(float)+n
    return Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
def vgrad(c1,c2,h=H,w=W):
    y=np.linspace(0,1,h)[:,None,None]; a=np.array(c1,float); b=np.array(c2,float); g=a+(b-a)*y
    return Image.fromarray(np.repeat(g,w,axis=1).clip(0,255).astype(np.uint8)).convert('RGBA')
# ---------------- 1 Blueprint
def blueprint(i):
    p=i/(N-1); t=i/30
    im=Image.new('RGBA',(W,H),(24,74,140,255)); d=ImageDraw.Draw(im)
    for x in range(0,W,28): d.line((x,0,x,H),fill=(48,100,168,255),width=1)
    for y in range(0,H,28): d.line((0,y,W,y),fill=(48,100,168,255),width=1)
    for x in range(0,W,140): d.line((x,0,x,H),fill=(70,124,190,255),width=2)
    for y in range(0,H,140): d.line((0,y,W,y),fill=(70,124,190,255),width=2)
    L=(232,242,255,255); f=ImageFont.truetype(MONO,18); f2=ImageFont.truetype(MONO,14)
    by=by_of(p); cx=W/2
    # trajectory dashed arc
    for k in range(0,40):
        y0=H*0.80-k*22; 
        if k%2==0: d.line((cx+3*math.sin(k/6),y0,cx+3*math.sin(k/6),y0-12),fill=(140,180,230,255),width=2)
    # pad
    d.line((cx-150,H*0.80+30,cx+150,H*0.80+30),fill=L,width=3)
    for x in range(-150,151,30): d.line((cx+x,H*0.80+30,cx+x-14,H*0.80+44),fill=L,width=2)
    body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    for pl in (body,nose,fl,fr): d.line(pl+[pl[0]],fill=L,width=3)
    d.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),outline=L,width=3); d.line((cx,by-0.2*H,cx,by),fill=(160,195,240,255),width=1)
    fp=flame_poly(cx,by,1,t,1.0 if p>0.05 else 0.4)
    for k in range(len(fp)-1):
        if k%1==0: d.line((fp[k],fp[k+1]),fill=(255,214,120,255),width=2)
    # dimension line
    x0=cx+110; top=by-0.29*H
    d.line((x0,top,x0,by),fill=L,width=2); d.line((x0-10,top,x0+10,top),fill=L,width=2); d.line((x0-10,by,x0+10,by),fill=L,width=2)
    d.text((x0+14,(top+by)/2-10),'H 42.0 m',font=f,fill=L)
    d.text((30,40),'ROCKET  /  LIFT-OFF',font=f,fill=L); d.text((30,66),f'ALT {max(0,(H*0.80-by)/H*12):05.2f} km',font=f,fill=(255,214,120,255))
    d.rectangle((W-230,H-120,W-24,H-30),outline=L,width=2); d.line((W-230,H-90,W-24,H-90),fill=L,width=1)
    d.text((W-220,H-114),'SHEET 01',font=f2,fill=L); d.text((W-220,H-82),'SCALE 1:200  REV A',font=f2,fill=L)
    return im
# ---------------- 2 Synthwave
SY_BG=None
def synth(i):
    global SY_BG
    p=i/(N-1); t=i/30
    if SY_BG is None:
        bg=vgrad((14,2,40),(255,46,136),int(H*0.62)); full=Image.new('RGBA',(W,H),(14,2,40,255)); full.alpha_composite(bg,(0,0))
        s=Image.new('L',(W,H),0); ds=ImageDraw.Draw(s); r=150; sx,sy=W/2,H*0.50
        ds.ellipse((sx-r,sy-r,sx+r,sy+r),fill=255)
        for k in range(7): yy=sy+10+k*20; ds.rectangle((0,yy,W,yy+3+k*1.6),fill=0)
        sun=vgrad((255,230,90),(255,60,140),2*r,2*r); sl=Image.new('RGBA',(W,H),(0,0,0,0)); sl.alpha_composite(sun,(int(sx-r),int(sy-r))); sl.putalpha(ImageChops.multiply(s,sl.split()[3]))
        full.alpha_composite(sl.filter(ImageFilter.GaussianBlur(1)))
        mt=Image.new('RGBA',(W,H),(0,0,0,0)); dm=ImageDraw.Draw(mt); hz=H*0.62
        dm.polygon([(0,hz),(80,hz-90),(160,hz-30),(250,hz-140),(330,hz-50),(420,hz-110),(W,hz-20),(W,hz)],fill=(40,0,70,255))
        full.alpha_composite(mt); SY_BG=full
    im=SY_BG.copy(); d=ImageDraw.Draw(im); hz=H*0.62
    d.rectangle((0,hz,W,H),fill=(20,0,40,255))
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(gl)
    for k in range(-12,13): dg.line((W/2+k*18,hz,W/2+k*120,H),fill=(255,60,200,255),width=2)
    off=(t*1.4)%1
    for k in range(12):
        z=(k+off)/12; y=hz+(H-hz)*z*z; dg.line((0,y,W,y),fill=(255,60,200,255),width=2)
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(4))); im.alpha_composite(gl)
    by=by_of(p); cx=W/2; ro=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(ro)
    body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    for pl in (body,nose,fl,fr): dr.polygon(pl,fill=(20,0,40,255)); dr.line(pl+[pl[0]],fill=(80,240,255,255),width=4)
    dr.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),outline=(255,80,220,255),width=4)
    fp=flame_poly(cx,by,1,t,1.3 if p>0.05 else 0.5); dr.polygon(fp,fill=(255,120,220,200))
    trail=Image.new('RGBA',(W,H),(0,0,0,0)); dt=ImageDraw.Draw(trail); dt.rectangle((cx-14,min(by+60,H*0.82),cx+14,H*0.82),fill=(255,80,220,140))
    im.alpha_composite(trail.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(ro.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(ro)
    return im
# ---------------- 3 Pixel art
PX=8; PW,PH=W//PX,H//PX+1
STARS=[(int(rng.integers(0,PW)),int(rng.integers(0,PH*0.6))) for _ in range(40)]
def pixel(i):
    p=i/(N-1); t=i/30
    im=Image.new('RGB',(PW,PH),(18,22,60)); d=ImageDraw.Draw(im)
    for k,(x,y) in enumerate(STARS):
        if (i//4+k)%5: d.point((x,y),fill=(240,240,200) if k%3 else (150,170,255))
    d.ellipse((50,9,59,18),fill=(250,240,180)); d.ellipse((53,8,61,16),fill=(18,22,60))
    gy=int(PH*0.82); d.rectangle((0,gy,PW,PH),fill=(40,120,60)); d.rectangle((0,gy,PW,gy),fill=(80,180,80))
    d.rectangle((PW//2-12,gy-2,PW//2+12,gy),fill=(120,120,130))
    by=int(by_of(p)/PX); cx=PW//2
    for k in range(4):
        sx=cx-6+k*4+int((i%6)/3); sy=gy-3-int(p*8)-k
        if p<0.5: d.rectangle((sx-2-k,sy-2,sx+2+k,sy+1),fill=(200,200,210))
    d.rectangle((cx-4,by-25,cx+4,by),fill=(235,235,240)); d.rectangle((cx-4,by-25,cx-3,by),fill=(190,190,205))
    for k in range(6): d.line((cx-3+k//2,by-26-k,cx+3-k//2,by-26-k),fill=(220,50,60))
    d.rectangle((cx-2,by-18,cx+1,by-15),fill=(80,180,255)); d.rectangle((cx-7,by-6,cx-5,by+2),fill=(220,50,60)); d.rectangle((cx+5,by-6,cx+7,by+2),fill=(220,50,60))
    fl=6+(i%3)*2
    d.rectangle((cx-3,by+1,cx+3,by+fl),fill=(255,150,40)); d.rectangle((cx-1,by+1,cx+1,by+fl+2),fill=(255,230,90))
    return im.resize((PW*PX,PH*PX),Image.NEAREST).crop((0,0,W,H)).convert('RGBA')
# ---------------- 4 Paper cutout
PC=None
def shadowed(layer,off=(6,8),blur=6,alpha=90):
    a=layer.split()[3]; sh=Image.new('RGBA',layer.size,(40,20,10,0)); sh.putalpha(a.point(lambda v:v*alpha//255)); sh=sh.filter(ImageFilter.GaussianBlur(blur))
    out=Image.new('RGBA',layer.size,(0,0,0,0)); out.alpha_composite(sh,off); out.alpha_composite(layer); return out
def paper(i):
    global PC
    p=i/(N-1); t=i/30
    if PC is None:
        bg=vgrad((255,226,190),(250,170,150)); d=ImageDraw.Draw(bg); d.ellipse((W-200,120,W-60,260),fill=(255,240,200,255))
        layers=[]
        for k,(col,yb,amp) in enumerate([((214,120,110),0.68,60),((170,80,100),0.76,40),((70,120,110),0.86,30)]):
            L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L); pts=[(0,H)]
            for x in range(0,W+40,40): pts.append((x,H*yb-amp*math.sin(x/90+k*2)-amp*0.5*math.sin(x/37+k)))
            pts.append((W,H)); dl.polygon(pts,fill=col+(255,)); layers.append(shadowed(L))
        PC=(paper_noise(bg,5,3),layers)
    bg,layers=PC; im=bg.copy()
    for k in range(2):
        cl=Image.new('RGBA',(W,H),(0,0,0,0)); dc=ImageDraw.Draw(cl); x=(80+k*260+t*30*(k+1))%(W+200)-100; y=200+k*140
        for dx,dy,r in ((0,0,34),(30,-14,42),(66,0,32)): dc.ellipse((x+dx-r,y+dy-r,x+dx+r,y+dy+r),fill=(255,250,244,255))
        dc.rectangle((x-30,y,x+96,y+30),fill=(255,250,244,255)); im.alpha_composite(shadowed(cl,(4,6),5,70))
    im.alpha_composite(layers[0]); im.alpha_composite(layers[1])
    by=by_of(p); cx=W/2
    sm=Image.new('RGBA',(W,H),(0,0,0,0)); dsm=ImageDraw.Draw(sm)
    for k in range(6):
        r=30+k*8+p*30; x=cx+(-1)**k*(20+k*18)*(0.5+p); y=H*0.83-k*4
        dsm.ellipse((x-r,y-r,x+r,y+r),fill=(255,252,248,255))
    ro=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(ro); body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    dr.polygon(flame_poly(cx,by,1,t,1.1),fill=(255,170,60,255)); dr.polygon(flame_poly(cx,by,0.6,t*1.3,1.0),fill=(255,230,120,255))
    dr.polygon(fl,fill=(220,70,70,255)); dr.polygon(fr,fill=(220,70,70,255)); dr.polygon(body,fill=(250,248,240,255)); dr.polygon(nose,fill=(220,70,70,255))
    dr.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),fill=(90,160,200,255))
    im.alpha_composite(shadowed(ro,(8,10),6,100)); im.alpha_composite(layers[2]); im.alpha_composite(shadowed(sm,(4,6),5,60))
    return im
# ---------------- 5 Isometric
def iso_pt(x,y,z,ox,oy,s=1):
    return (ox+(x-y)*0.866*s, oy+(x+y)*0.5*s-z*s)
def iso_box(d,x,y,z,a,b,h,ox,oy,cols,s=1):
    top=[iso_pt(x,y,z+h,ox,oy,s),iso_pt(x+a,y,z+h,ox,oy,s),iso_pt(x+a,y+b,z+h,ox,oy,s),iso_pt(x,y+b,z+h,ox,oy,s)]
    left=[iso_pt(x,y+b,z,ox,oy,s),iso_pt(x+a,y+b,z,ox,oy,s),iso_pt(x+a,y+b,z+h,ox,oy,s),iso_pt(x,y+b,z+h,ox,oy,s)]
    right=[iso_pt(x+a,y,z,ox,oy,s),iso_pt(x+a,y+b,z,ox,oy,s),iso_pt(x+a,y+b,z+h,ox,oy,s),iso_pt(x+a,y,z+h,ox,oy,s)]
    d.polygon(left,fill=cols[1]); d.polygon(right,fill=cols[2]); d.polygon(top,fill=cols[0])
def isometric(i):
    p=i/(N-1); t=i/30
    im=vgrad((250,214,165),(120,90,170)); d=ImageDraw.Draw(im); ox,oy=W/2,H*0.62+6*math.sin(t*2)
    iso_box(d,-150,-150,-60,300,300,60,ox,oy,[(120,200,120,255),(90,150,90,255),(70,120,80,255)])
    iso_box(d,-150,-150,-120,300,300,60,ox,oy,[(150,110,80,255),(130,90,60,255),(110,75,50,255)])
    iso_box(d,-50,-50,0,100,100,14,ox,oy,[(200,200,210,255),(160,160,175,255),(140,140,155,255)])
    for (tx,ty) in ((-120,60),(70,-120),(90,80),(-110,-100)):
        iso_box(d,tx,ty,0,26,26,22,ox,oy,[(90,170,100,255),(60,130,80,255),(50,110,70,255)])
    iso_box(d,60,-30,0,18,18,170,ox,oy,[(230,90,80,255),(200,70,60,255),(170,60,50,255)])
    lift=ein(p)*520; cx,cy=iso_pt(0,0,14+lift,ox,oy)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); r=60*(1-p*0.7); bx,byy=iso_pt(0,0,14,ox,oy); ds.ellipse((bx-r,byy-r*0.5,bx+r,byy+r*0.5),fill=(0,0,0,int(90*(1-p)))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,cy,0.85); d=ImageDraw.Draw(im)
    d.polygon(flame_poly(cx,cy,0.85,t,1.2),fill=(255,180,60,255))
    d.polygon(fl,fill=(230,90,80,255)); d.polygon(fr,fill=(200,70,60,255))
    d.polygon(body,fill=(245,245,250,255)); d.polygon([body[1],body[2],((body[1][0]+body[0][0])/2+0,body[2][1]),((body[1][0]+body[0][0])/2,body[1][1])],fill=(210,210,225,255))
    d.polygon(nose,fill=(230,90,80,255)); d.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),fill=(90,170,230,255))
    return im
# ---------------- 6 Ink wash
IW=None
def inkwash(i):
    global IW
    p=i/(N-1); t=i/30
    if IW is None:
        bg=paper_noise(Image.new('RGBA',(W,H),(241,235,221,255)),6,5)
        for k,(g,yb,amp,bl) in enumerate([(200,0.62,90,10),(160,0.72,70,6),(110,0.84,50,3)]):
            L=Image.new('L',(W,H),0); dl=ImageDraw.Draw(L); pts=[(0,H)]
            for x in range(0,W+20,20): pts.append((x,H*yb-amp*abs(math.sin(x/120+k*1.7))-25*math.sin(x/33+k)))
            pts.append((W,H)); dl.polygon(pts,fill=255); L=L.filter(ImageFilter.GaussianBlur(bl))
            fade=Image.fromarray((np.linspace(1,0.35,H)[:,None]*np.ones((1,W))*255).astype(np.uint8)); L=ImageChops.multiply(L,fade)
            ink=Image.new('RGBA',(W,H),(g-60,g-60,g-55,255)); ink.putalpha(L); bg.alpha_composite(ink)
        d=ImageDraw.Draw(bg); d.ellipse((W-180,140,W-90,230),fill=(200,50,40,255))
        d.rectangle((W-90,H-150,W-40,H-90),fill=(190,40,35,255)); d.line((W-80,H-138,W-50,H-138),fill=(245,230,220,255),width=4); d.line((W-65,H-138,W-65,H-100),fill=(245,230,220,255),width=4); d.line((W-80,H-102,W-50,H-102),fill=(245,230,220,255),width=4)
        IW=bg
    im=IW.copy(); by=by_of(p); cx=W/2
    sm=Image.new('L',(W,H),0); dsm=ImageDraw.Draw(sm)
    for k in range(8):
        r=20+k*10*(0.4+p); x=cx+(-1)**k*k*14*(0.3+p); y=H*0.84-k*3
        dsm.ellipse((x-r,y-r*0.6,x+r,y+r*0.6),fill=120+k*10)
    sm=sm.filter(ImageFilter.GaussianBlur(10)); ink=Image.new('RGBA',(W,H),(60,60,65,255)); ink.putalpha(sm.point(lambda v:int(v*0.8))); im.alpha_composite(ink)
    st=Image.new('L',(W,H),0); ds=ImageDraw.Draw(st); body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    ds.line([nose[0],nose[1],nose[2]],fill=255,width=9); ds.line([body[0],body[3]],fill=255,width=11); ds.line([body[1],body[2]],fill=255,width=7)
    ds.line(fl,fill=255,width=8); ds.line(fr,fill=255,width=8); ds.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),outline=255,width=5)
    st=st.filter(ImageFilter.GaussianBlur(1.4)); ink2=Image.new('RGBA',(W,H),(25,25,28,255)); ink2.putalpha(st); im.alpha_composite(ink2)
    fl_=Image.new('L',(W,H),0); ImageDraw.Draw(fl_).polygon(flame_poly(cx,by,1,t,1.2),fill=230); fl_=fl_.filter(ImageFilter.GaussianBlur(5)); red=Image.new('RGBA',(W,H),(200,50,40,255)); red.putalpha(fl_); im.alpha_composite(red)
    return im
# ---------------- 7 Watercolor
WC=None
def wash(color,mask,seed,edge=True):
    r=np.random.default_rng(seed); n=Image.fromarray((r.random((H//60+2,W//60+2))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(8))
    m=ImageChops.multiply(mask.filter(ImageFilter.GaussianBlur(1.5)),n.point(lambda v:120+v*135//255))
    L=Image.new('RGBA',(W,H),color+(255,)); L.putalpha(m.point(lambda v:int(v*0.85)))
    if edge:
        e=ImageChops.subtract(mask.filter(ImageFilter.GaussianBlur(2)),mask.filter(ImageFilter.GaussianBlur(7)).point(lambda v:v)).point(lambda v:min(255,v*3))
        dk=Image.new('RGBA',(W,H),tuple(int(c*0.7) for c in color)+(255,)); dk.putalpha(e.point(lambda v:v//2)); L.alpha_composite(dk)
    return L
def watercolor(i):
    global WC
    p=i/(N-1); t=i/30
    if WC is None:
        bg=paper_noise(Image.new('RGBA',(W,H),(250,247,240,255)),5,9)
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle((20,20,W-20,int(H*0.75)),fill=200); bg.alpha_composite(wash((120,170,220),m,1,False))
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((W-210,120,W-80,250),fill=255); bg.alpha_composite(wash((250,190,90),m,2))
        m=Image.new('L',(W,H),0); dm=ImageDraw.Draw(m); pts=[(0,H)]+[(x,H*0.74-50*math.sin(x/80)-30*math.sin(x/31)) for x in range(0,W+20,20)]+[(W,H)]; dm.polygon(pts,fill=255); bg.alpha_composite(wash((110,160,120),m,3))
        sp=Image.new('RGBA',(W,H),(0,0,0,0)); dsp=ImageDraw.Draw(sp)
        for k in range(30):
            x,y=rng.integers(0,W),rng.integers(0,H); r=rng.integers(2,6); dsp.ellipse((x-r,y-r,x+r,y+r),fill=(120,150,210,90))
        bg.alpha_composite(sp); WC=bg
    im=WC.copy(); by=by_of(p); cx=W/2; body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(flame_poly(cx,by,1.1,t,1.3),fill=255); im.alpha_composite(wash((245,150,60),m,int(i%4)+20,False))
    m=Image.new('L',(W,H),0); dm=ImageDraw.Draw(m); dm.polygon(body,fill=255); im.alpha_composite(wash((235,232,225),m,11))
    m=Image.new('L',(W,H),0); dm=ImageDraw.Draw(m); dm.polygon(nose,fill=255); dm.polygon(fl,fill=255); dm.polygon(fr,fill=255); im.alpha_composite(wash((210,80,90),m,12))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((wx-wr,wy-wr,wx+wr,wy+wr),fill=255); im.alpha_composite(wash((70,120,190),m,13))
    return im
# ---------------- 8 Pop art
POP=None
def pop(i):
    global POP
    p=i/(N-1); t=i/30
    if POP is None:
        bg=Image.new('RGBA',(W,H),(255,222,40,255)); d=ImageDraw.Draw(bg)
        for y in range(0,H,18):
            for x in range(0 if (y//18)%2 else 9,W,18): d.ellipse((x-4,y-4,x+4,y+4),fill=(240,90,60,255))
        POP=bg
    im=POP.copy(); d=ImageDraw.Draw(im); by=by_of(p); cx=W/2
    for k in range(14):
        a=k/14*2*math.pi+0.2; r0=60; r1=W
        d.line((cx+r0*math.cos(a),by-60+r0*math.sin(a),cx+r1*math.cos(a),by-60+r1*math.sin(a)),fill=(255,255,255,255),width=6)
    body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by); K=(15,15,20,255)
    d.polygon(flame_poly(cx,by,1.1,t,1.3),fill=(255,120,30,255),outline=K,width=6)
    for pl,c in ((fl,(40,90,200,255)),(fr,(40,90,200,255)),(body,(250,250,250,255)),(nose,(230,40,50,255))): d.polygon(pl,fill=c,outline=K,width=7)
    d.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),fill=(120,200,255,255),outline=K,width=6)
    k=eo((p-0.15)/0.25)
    if k>0:
        bx,byy=W*0.28,H*0.22; pts=[]
        for j in range(24):
            a=j/24*2*math.pi; rr=(150 if j%2==0 else 100)*k; pts.append((bx+rr*math.cos(a),byy+rr*0.62*math.sin(a)))
        d.polygon(pts,fill=(255,255,255,255),outline=K,width=6)
        f=F('NimbusSans-Bold.otf',int(54*k)+1); tw=d.textlength('WHOOSH!',font=f); d.text((bx-tw/2,byy-30*k),'WHOOSH!',font=f,fill=(230,40,50,255),stroke_width=3,stroke_fill=K)
    return im
# ---------------- 9 Low poly
from scipy.spatial import Delaunay
LP=None
def lowpoly(i):
    global LP
    p=i/(N-1); t=i/30
    if LP is None:
        pts=np.vstack([rng.random((260,2))*[W,H],[[0,0],[W,0],[0,H],[W,H]],np.c_[np.linspace(0,W,8),np.zeros(8)],np.c_[np.linspace(0,W,8),np.full(8,H)]])
        tri=Delaunay(pts); im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
        for s in tri.simplices:
            c=pts[s].mean(0); y=c[1]/H; hz=0.7*H-90*math.sin(c[0]/90)-40*math.sin(c[0]/37)
            if c[1]>hz: base=np.array([60,110,90])+(c[1]-hz)/H*np.array([-30,-40,-30])
            else: base=np.array([40,30,90])*(1-y)+np.array([240,120,110])*y
            base=base+rng.normal(0,5,3); d.polygon([tuple(pts[k]) for k in s],fill=tuple(int(v) for v in base.clip(0,255))+(255,))
        LP=im
    im=LP.copy(); d=ImageDraw.Draw(im); by=by_of(p); cx=W/2; body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    fp=flame_poly(cx,by,1.1,t,1.3); d.polygon([fp[0],fp[2],(cx,by)],fill=(255,170,60,255)); d.polygon([(cx,by),fp[2],fp[4]],fill=(255,120,40,255))
    bx0,bx1=body[0][0],body[1][0]; top=body[0][1]
    d.polygon([body[0],(cx,top),(cx,by),body[3]],fill=(230,230,240,255)); d.polygon([(cx,top),body[1],body[2],(cx,by)],fill=(180,180,200,255))
    d.polygon([nose[0],nose[1],(cx,top)],fill=(230,80,80,255)); d.polygon([(cx,top),nose[1],nose[2]],fill=(180,50,60,255))
    d.polygon(fl,fill=(200,60,70,255)); d.polygon(fr,fill=(150,40,55,255)); d.polygon([(wx,wy-wr),(wx+wr,wy),(wx,wy+wr),(wx-wr,wy)],fill=(90,170,230,255))
    return im
# ---------------- 10 ASCII
AF=ImageFont.truetype(MONO,16); CW,CH=10,18; COLS,ROWS=W//CW,H//CH
RAMP=' .:-=+*#%@'
def ascii_(i):
    p=i/(N-1); t=i/30
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); by=by_of(p); cx=W/2; body,nose,fl,fr,(wx,wy,wr)=rocket_polys(cx,by)
    for pl in (body,nose,fl,fr): d.polygon(pl,fill=200)
    d.ellipse((wx-wr,wy-wr,wx+wr,wy+wr),fill=90); fp=flame_poly(cx,by,1.1,t,1.4); d.polygon(fp,fill=255)
    for k in range(10):
        r=18+k*6; x=cx+(-1)**k*k*12; y=H*0.85-k*2; d.ellipse((x-r,y-r*0.5,x+r,y+r*0.5),fill=int(110*(1-p*0.6)))
    d.rectangle((0,H*0.86,W,H),fill=60)
    small=np.array(m.resize((COLS,ROWS),Image.BILINEAR))
    im=Image.new('RGBA',(W,H),(4,10,6,255)); dd=ImageDraw.Draw(im)
    r2=np.random.default_rng(i//2)
    for r in range(ROWS):
        line=''
        for c in range(COLS):
            v=small[r,c]
            if v<12: ch='.' if r2.random()<0.012 else ' '
            else: ch=RAMP[min(9,int(v/256*10))] if r2.random()>0.06 else RAMP[r2.integers(3,10)]
            line+=ch
        fl_zone=(r*CH>by and r*CH<by+0.16*H)
        dd.text((0,r*CH),line,font=AF,fill=(255,190,60,255) if fl_zone else (90,255,140,255))
    for y in range(0,H,4): dd.line((0,y,W,y),fill=(0,0,0,70))
    return im
STY=[('blueprint',blueprint),('synthwave',synth),('pixel',pixel),('paper',paper),('isometric',isometric),('inkwash',inkwash),('watercolor',watercolor),('popart',pop),('lowpoly',lowpoly),('ascii',ascii_)]
if __name__=='__main__':
    which=sys.argv[1]
    if which=='sheet':
        ims=[fn(40).convert('RGB').resize((280,498)) for _,fn in STY]
        s=Image.new('RGB',(280*5,498*2),'white')
        for j,im in enumerate(ims): s.paste(im,((j%5)*280,(j//5)*498))
        s.save(sys.argv[2],quality=85)
    else:
        for name,fn in STY:
            if which!='all' and which!=name: continue
            os.makedirs(f'clips/{name}',exist_ok=True)
            for j in range(N): fn(j).convert('RGB').save(f'clips/{name}/{j+1:03d}.jpg',quality=90)
            print(name,'ok')
