# 10 famous art movements, same subject: "a sailboat at sea". Frames 560x996.
import numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
W,H=560,996; N=72
rng=np.random.default_rng(11)
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def noise_rgb(base,amt=10,seed=1):
    r=np.random.default_rng(seed); a=np.array(base.convert('RGB')).astype(float)+r.normal(0,amt,(H,W,1))
    return Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
def vgrad(c1,c2,h=H,w=W):
    y=np.linspace(0,1,h)[:,None,None]; a=np.array(c1,float); b=np.array(c2,float)
    return Image.fromarray(np.repeat(a+(b-a)*y,w,axis=1).clip(0,255).astype(np.uint8)).convert('RGBA')
HZ=H*0.60
def boat_xy(i):
    t=i/30; return W*0.42+i*1.6, HZ+40+10*math.sin(t*3.2), 5*math.sin(t*2.6)
def rot(pts,cx,cy,a):
    a=math.radians(a); return [(cx+(x-cx)*math.cos(a)-(y-cy)*math.sin(a), cy+(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def boat_polys(cx,cy,a,s=1.0):
    hull=[(cx-110*s,cy),(cx+110*s,cy),(cx+80*s,cy+40*s),(cx-80*s,cy+40*s)]
    mast=[(cx-3*s,cy),(cx+3*s,cy),(cx+3*s,cy-230*s),(cx-3*s,cy-230*s)]
    sail=[(cx+8*s,cy-225*s),(cx+8*s,cy-12*s),(cx+120*s,cy-12*s)]
    jib=[(cx-8*s,cy-200*s),(cx-8*s,cy-12*s),(cx-95*s,cy-12*s)]
    return [rot(p,cx,cy,a) for p in (hull,mast,sail,jib)]
def wave_y(x,t,amp=14,k=0.028,ph=0):
    return HZ+amp*math.sin(x*k+t*2.4+ph)
# 1 Ukiyo-e
def ukiyoe(i):
    t=i/30; im=noise_rgb(Image.new('RGB',(W,H),(239,227,200)),6,3); d=ImageDraw.Draw(im)
    d.polygon([(W*0.62,HZ-20),(W*0.78,HZ-150),(W*0.94,HZ-20)],fill=(95,110,140)); d.polygon([(W*0.73,HZ-110),(W*0.78,HZ-150),(W*0.83,HZ-110),(W*0.80,HZ-100),(W*0.77,HZ-112),(W*0.75,HZ-102)],fill=(250,248,240))
    d.ellipse((60,120,150,210),fill=(200,60,50))
    # great wave: tall crest on the left curling over
    sw=14*math.sin(t*1.6); px,py=250+sw,HZ-330
    rise=[(10+(px-10)*q, HZ-30-(HZ-30-py)*math.sin(q*math.pi/2)**1.4) for q in np.linspace(0,1,24)]
    ccx,ccy,cr=px-40,py+70,70
    curl=[(ccx+cr*math.cos(math.radians(a)),ccy-cr*math.sin(math.radians(a))) for a in range(30,-200,-12)]
    fall=[(ccx+30,ccy+60),(px+60,HZ-150),(px+130,HZ-30),(W,HZ+20),(W,H),(0,H)]
    d.polygon([(0,H),(0,HZ-30)]+rise+curl+fall,fill=(31,58,95))
    d.line(rise[8:]+curl[:10],fill=(74,108,150),width=10)
    pts=rise[12:]+curl
    for k in range(5):
        y=HZ+40+k*70; d.line([(x,y+12*math.sin(x*0.03+t*2+k)) for x in range(0,W+8,8)],fill=(74,108,150),width=6)
    for k,(x,y) in enumerate(pts[::2]):
        rr=10+4*math.sin(t*4+k); d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=(248,244,232)); d.ellipse((x-rr*0.5,y+rr*0.6,x+rr*0.5,y+rr*1.4),fill=(248,244,232))
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx+60,by+30,a-8,0.75)
    d.polygon(hull,fill=(120,72,40)); d.polygon(mast,fill=(70,40,20)); d.polygon(sail,fill=(244,236,214),outline=(60,40,30)); d.polygon(jib,fill=(244,236,214),outline=(60,40,30))
    d.rectangle((W-80,40,W-36,170),outline=(60,40,30),width=3); d.rectangle((W-70,H-110,W-30,H-70),fill=(190,40,40))
    return im
# 2 Bauhaus
def bauhaus(i):
    t=i/30; im=Image.new('RGBA',(W,H),(241,234,218,255)); d=ImageDraw.Draw(im)
    r=150+8*math.sin(t*2); d.ellipse((W-80-r,110,W-80+r,110+2*r),fill=(214,48,39))
    d.rectangle((0,0,26,H),fill=(20,20,20)); d.rectangle((0,HZ-6,W,HZ+6),fill=(20,20,20))
    for k in range(7):
        x=(k*90+t*60)%(W+90)-90
        d.pieslice((x,HZ+20,x+90,HZ+110),180,360,fill=(30,74,160))
        d.pieslice((x+45,HZ+120,x+135,HZ+210),0,180,fill=(30,74,160))
    d.rectangle((0,HZ+230,W,H),fill=(30,74,160)); d.ellipse((60,HZ+300,180,HZ+420),fill=(245,196,30))
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-20,a*0.5,0.95)
    d.polygon(hull,fill=(20,20,20)); d.polygon(mast,fill=(20,20,20)); d.polygon(sail,fill=(245,196,30)); d.polygon(jib,fill=(214,48,39))
    d.line((40,60,40+180*eo(t/1.2),60),fill=(20,20,20),width=14)
    return im
# 3 De Stijl
def destijl(i):
    t=i/30; im=Image.new('RGBA',(W,H),(246,244,236,255)); d=ImageDraw.Draw(im)
    xs=[0,140+20*math.sin(t*1.3),330,W]; ys=[0,210,int(HZ-10+10*math.sin(t*2)),HZ+170,H]
    cols={(0,0):(214,40,40),(2,1):(245,200,20),(1,3):(25,60,160),(0,3):(25,60,160),(2,3):(25,60,160),(1,2):(25,60,160),(0,2):(25,60,160),(2,2):(25,60,160)}
    ph=int(t*2)%3
    for xi in range(3):
        for yi in range(4):
            c=cols.get((xi,yi))
            if c: d.rectangle((xs[xi],ys[yi],xs[xi+1],ys[yi+1]),fill=c)
    # boat from rectangles
    bx,by,a=boat_xy(i); bx=int(bx)
    d.rectangle((bx-100,HZ-14,bx+100,HZ+40),fill=(20,20,20)); d.rectangle((bx-4,HZ-230,bx+4,HZ-14),fill=(20,20,20))
    d.rectangle((bx+12,HZ-200,bx+110,HZ-30),fill=(245,200,20)); d.rectangle((bx-90,HZ-150,bx-12,HZ-30),fill=(214,40,40))
    for x in xs[1:-1]: d.rectangle((x-8,0,x+8,H),fill=(20,20,20))
    for y in ys[1:-1]: d.rectangle((0,y-8,W,y+8),fill=(20,20,20))
    d.rectangle((bx+12,HZ-200,bx+110,HZ-30),outline=(20,20,20),width=10); d.rectangle((bx-90,HZ-150,bx-12,HZ-30),outline=(20,20,20),width=10)
    return im
# 4 Art Deco
def deco(i):
    t=i/30; im=Image.new('RGBA',(W,H),(14,16,22,255)); d=ImageDraw.Draw(im); G=(212,175,55); G2=(150,120,40)
    cx,cy=W/2,HZ
    for k in range(36):
        a=math.radians(180+k*5+ (t*6)%5); d.line((cx,cy,cx+700*math.cos(a),cy+700*math.sin(a)),fill=G2 if k%2 else G,width=2)
    for r in (120,90,60): d.arc((cx-r,cy-r,cx+r,cy+r),180,360,fill=G,width=4)
    d.rectangle((0,HZ,W,H),fill=(14,16,22))
    for k in range(6):
        y=HZ+30+k*55; off=(t*40+k*20)%60
        for x in range(-60,W+60,60): d.arc((x+off-30,y-20,x+off+30,y+20),0,180,fill=G if k%2==0 else G2,width=4)
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-30,a*0.4,0.9)
    d.polygon(hull,fill=(14,16,22),outline=G); d.polygon(mast,fill=G)
    for poly in (sail,jib):
        d.polygon(poly,fill=(14,16,22),outline=G)
        (x0,y0),(x1,y1),(x2,y2)=poly
        for k in range(1,5): f=k/5; d.line(((x0+(x2-x0)*f*0.5+x1*0)*1, y0+(y1-y0)*f, x1+(x2-x1)*f, y1),fill=G2,width=2)
    for (x,y,sx,sy) in [(14,14,1,1),(W-14,14,-1,1),(14,H-14,1,-1),(W-14,H-14,-1,-1)]:
        for r in (30,50,70): d.arc((x-r if sx>0 else x-r, y-r, x+r, y+r),0,360,fill=G2,width=2)
    d.rectangle((10,10,W-10,H-10),outline=G,width=4); d.rectangle((22,22,W-22,H-22),outline=G2,width=2)
    return im
# 5 Pointillism
def _scene_base(i):
    im=vgrad((250,214,160),(120,170,215),int(HZ)); base=Image.new('RGBA',(W,H)); base.alpha_composite(im,(0,0))
    base.alpha_composite(vgrad((40,110,170),(20,60,110),H-int(HZ)),(0,int(HZ))); d=ImageDraw.Draw(base)
    d.ellipse((W-200,150,W-80,270),fill=(255,190,90))
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-20,a,0.9)
    d.polygon(hull,fill=(150,60,40)); d.polygon(mast,fill=(80,40,20)); d.polygon(sail,fill=(250,245,230)); d.polygon(jib,fill=(240,220,200))
    return base
def pointil(i):
    base=np.array(_scene_base(i).convert('RGB')).astype(int); im=Image.new('RGBA',(W,H),(250,248,240,255)); d=ImageDraw.Draw(im)
    r=np.random.default_rng(100+i//3)
    for _ in range(9000):
        x=r.integers(0,W); y=r.integers(0,H); c=base[y,x]+r.integers(-40,40,3); c=tuple(int(v) for v in np.clip(c,0,255)); s=r.integers(3,6)
        d.ellipse((x-s,y-s,x+s,y+s),fill=c)
    return im
# 6 Cubism
from scipy.spatial import Voronoi
_pts=rng.random((46,2))*[W,H]; _vor=Voronoi(np.vstack([_pts,[[-2000,-2000],[3000,-2000],[-2000,3000],[3000,3000]]]))
def cubism(i):
    t=i/30; base=_scene_base(i).convert('RGB')
    a=np.array(base).astype(float); g=a.mean(axis=2,keepdims=True); a=g*0.55+a*0.45; a=a*[1.0,0.9,0.75]+[20,10,0]
    base=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'); im=Image.new('RGBA',(W,H),(120,100,80,255))
    for k,reg in enumerate(_vor.point_region[:46]):
        verts=_vor.regions[reg]
        if -1 in verts or not verts: continue
        poly=[tuple(_vor.vertices[v]) for v in verts]
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255)
        dx=int(34*math.sin(k*1.7+t*1.2)); dy=int(24*math.cos(k*2.3+t))
        sh=ImageChops.offset(base,dx,dy); f=0.72+0.5*((k*37)%10)/10
        sh=Image.eval(sh.convert('RGB'),lambda v,f=f:int(min(255,v*f))).convert('RGBA')
        im.paste(sh,(0,0),m)
        ImageDraw.Draw(im).polygon(poly,outline=(40,30,25),width=3)
    return im
# 7 Constructivism
def constructiv(i):
    t=i/30; im=Image.new('RGBA',(W,H),(236,228,210,255)); d=ImageDraw.Draw(im); R=(200,30,30); K=(20,20,20)
    ang=-18+3*math.sin(t*1.4)
    big=rot([(-200,H*0.15),(W+200,H*0.15-40),(W+200,H*0.15+170),(-200,H*0.15+210)],W/2,H*0.25,ang); d.polygon(big,fill=R)
    d.ellipse((W-230,HZ-260,W-30,HZ-60),fill=K)
    for k in range(5): d.line(rot([(-50,HZ+60+k*60),(W+50,HZ+60+k*60)],W/2,HZ,ang*0.6),fill=K,width=10 if k%2==0 else 4)
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx-20,by-30,ang*0.3,1.0)
    d.polygon(hull,fill=K); d.polygon(mast,fill=K); d.polygon(sail,fill=K); d.polygon(jib,fill=R)
    fx,fy=mast[2]; d.polygon([(fx,fy),(fx+60+6*math.sin(t*8),fy+12),(fx,fy+28)],fill=R)
    d.rectangle((30,H-140,30+260*eo(t/1.4),H-110),fill=K)
    return im
# 8 Memphis
def memphis(i):
    t=i/30; im=Image.new('RGBA',(W,H),(255,214,224,255)); d=ImageDraw.Draw(im); K=(20,20,20)
    r=np.random.default_rng(5)
    for _ in range(26):
        x,y=r.random()*W,r.random()*HZ; s=10+r.random()*18; k=r.integers(0,3); yy=(y+t*20*(1+r.random()))%HZ; c=[(0,180,170),(255,200,0),(110,80,220)][k]
        if k==0: d.polygon(rot([(x-s,yy+s),(x,yy-s),(x+s,yy+s)],x,yy,t*90*(1+r.random())),fill=c,outline=K)
        elif k==1: d.ellipse((x-s/2,yy-s/2,x+s/2,yy+s/2),fill=c,outline=K,width=2)
        else: d.line([(x+j*4,yy+5*math.sin(j*0.9+t*4)) for j in range(10)],fill=c,width=4)
    for x in range(0,W,24):
        for y in range(40,180,24): d.ellipse((x+3,y+3,x+7,y+7),fill=K)
    d.rectangle((0,HZ,W,H),fill=(0,180,170))
    for k in range(6):
        y=HZ+40+k*55; off=(t*50*(1 if k%2 else -1))%40
        d.line([(x+off-40,y+(16 if (x//20)%2 else -16)) for x in range(0,W+80,20)],fill=K if k%2 else (255,255,255),width=5)
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-30,a,0.9)
    d.polygon(hull,fill=(110,80,220),outline=K,width=5); d.polygon(mast,fill=K); d.polygon(sail,fill=(255,200,0),outline=K,width=5); d.polygon(jib,fill=(255,255,255),outline=K,width=5)
    return im
# 9 Art Nouveau
def nouveau(i):
    t=i/30; im=noise_rgb(Image.new('RGB',(W,H),(236,226,196)),5,9); d=ImageDraw.Draw(im); GR=(70,100,80); GO=(184,140,70); TE=(60,120,120)
    d.ellipse((W/2-120,150,W/2+120,390),fill=(232,190,110),outline=GO,width=4)
    for k in range(14):
        a0=math.pi+k*math.pi/13; pts=[]
        for j in range(20):
            rr=130+j*9; aa=a0+0.25*math.sin(j*0.35+t*1.5)
            pts.append((W/2+rr*math.cos(aa),270+rr*math.sin(aa)))
        d.line(pts,fill=GO,width=3)
    d.rectangle((0,HZ,W,H),fill=(236,226,196))
    for k in range(7):
        y=HZ+20+k*55; pts=[(x,y+18*math.sin(x*0.022+t*1.8+k*0.7)) for x in range(-10,W+10,6)]
        d.line(pts,fill=TE,width=6)
        for x in range(40,W,160):
            yy=y+18*math.sin(x*0.022+t*1.8+k*0.7); d.arc((x-22,yy-30,x+22,yy+8),200,520,fill=TE,width=4)
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-40,a,0.85)
    d.polygon(hull,fill=(110,70,40),outline=(60,40,20)); d.polygon(mast,fill=(60,40,20)); d.polygon(sail,fill=(248,240,220),outline=GO,width=4); d.polygon(jib,fill=(248,240,220),outline=GO,width=4)
    # whiplash frame
    for side in (0,1):
        x0=18 if side==0 else W-18; sg=1 if side==0 else -1
        pts=[(x0+sg*(12+10*math.sin(y*0.02+t)),y) for y in range(20,H-20,6)]; d.line(pts,fill=GR,width=6)
        for y in range(80,H,180): d.arc((x0+sg*10-30,y-30,x0+sg*10+30,y+30),(-90 if side==0 else 90),(150 if side==0 else 330),fill=GR,width=5)
    d.rectangle((14,14,W-14,H-14),outline=GR,width=3)
    return im
# 10 Post-Impressionism swirls
def swirl(i):
    t=i/30; im=Image.new('RGBA',(W,H),(18,32,78,255)); d=ImageDraw.Draw(im)
    r=np.random.default_rng(21); mx,my=W*0.72,200
    for _ in range(2200):
        x=r.random()*W; y=r.random()*H
        if y<HZ:
            dx,dy=x-mx,y-my; dist=math.hypot(dx,dy)+1; ang=math.atan2(dy,dx)+math.pi/2+0.4*math.sin(y*0.01+t)
            col=(255,214,90) if dist<120 else ((90,140,220) if r.random()<0.6 else (40,70,160)) ; L=10+r.random()*10
            if dist<60: continue
        else:
            ang=0.2*math.sin(x*0.02+t*2); col=(30,60,140) if r.random()<0.6 else (70,120,190); L=14
        d.line((x,y,x+L*math.cos(ang),y+L*math.sin(ang)),fill=col,width=5)
    d.ellipse((mx-56,my-56,mx+56,my+56),fill=(255,220,110))
    for k in range(4): rr=70+k*16; d.arc((mx-rr,my-rr,mx+rr,my+rr),int(t*80+k*40),int(t*80+k*40+220),fill=(255,236,150),width=5)
    bx,by,a=boat_xy(i); hull,mast,sail,jib=boat_polys(bx,by-20,a,0.85)
    d.polygon(hull,fill=(30,24,30)); d.polygon(mast,fill=(30,24,30)); d.polygon(sail,fill=(230,210,150),outline=(30,24,30),width=4); d.polygon(jib,fill=(200,180,130),outline=(30,24,30),width=4)
    return im
STY=[('a_ukiyoe',ukiyoe),('a_bauhaus',bauhaus),('a_destijl',destijl),('a_deco',deco),('a_pointil',pointil),('a_cubism',cubism),('a_constructiv',constructiv),('a_memphis',memphis),('a_nouveau',nouveau),('a_swirl',swirl)]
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
