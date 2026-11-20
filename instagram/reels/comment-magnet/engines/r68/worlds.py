# r68 "10 worlds, one paper plane": ten full-screen animation styles (1080x1920).
# world(k,t,lt) -> RGB frame. t = global time (plane path), lt = local time in the world (title anim).
import math, numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
W,H=1080,1920
FD='/usr/share/fonts/opentype/urw-base35/'
def F(sz,name='NimbusSans-Bold.otf'): return ImageFont.truetype(FD+name,sz)
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def FM(sz): return ImageFont.truetype(MONO,sz)
RNG=np.random.default_rng(7)
def noise(w,h,scale,seed=0,blur=0):
    r=np.random.default_rng(seed); a=r.random((max(2,h//scale),max(2,w//scale)))
    im=Image.fromarray((a*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def eo(x): x=max(0,min(1,x)); return 1-(1-x)**3

# ---------- plane path (continuous across worlds) ----------
def plane_state(t):
    x=W*0.5+W*0.13*math.sin(0.75*t); y=H*0.53+H*0.05*math.sin(1.35*t)
    dx=W*0.13*0.75*math.cos(0.75*t)+260; dy=H*0.05*1.35*math.cos(1.35*t)
    return x,y,math.atan2(dy,dx)
def plane_pts(x,y,a,s=150):
    P=[(s,0),(-s*0.85,-s*0.5),(-s*0.45,0),(-s*0.8,s*0.2)]
    ca,sa=math.cos(a),math.sin(a)
    Q=[(x+px*ca-py*sa,y+px*sa+py*ca) for px,py in P]
    return Q  # nose, tailTop, notch, tailBottom
def plane_faces(x,y,a,s=190):
    n,tt,no,tb=plane_pts(x,y,a,s); return [n,tt,no],[n,no,tb],(n,no)
SCROLL=230  # px/s

def title_mask(txt,sz,font=None):
    f=font or F(sz); d0=ImageDraw.Draw(Image.new('L',(1,1)))
    b=d0.textbbox((0,0),txt,font=f); w,h=b[2]-b[0]+40,b[3]-b[1]+40
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((20-b[0],20-b[1]),txt,font=f,fill=255); return m
def progress(im,k,col_on,col_off,y=None,dark=False):
    d=ImageDraw.Draw(im); y=y or 372
    f=FM(30); s=f'{k+1}/10'; tw=d.textlength(s,font=f)
    x0=W/2-170; d.rounded_rectangle((x0-20,y-28,W/2+190,y+28),radius=28,fill=(0,0,0,110) if dark else (255,255,255,150))
    d.text((x0,y-18),s,font=f,fill=col_on)
    for i in range(10):
        cx=x0+tw+30+i*24; c=col_on if i<=k else col_off; d.ellipse((cx-7,y-7,cx+7,y+7),fill=c)
def reveal(lt): return eo(lt/0.5)

# ---------- 1 Chalkboard ----------
_CB=None
def chalk(mask,seed=1,strength=0.55):
    n=noise(mask.width,mask.height,2,seed); n=n.point(lambda v:int(255*(1-strength)+v*strength))
    return ImageChops.multiply(mask.filter(ImageFilter.GaussianBlur(0.8)),n)
def chalkboard(t,lt,k):
    global _CB
    if _CB is None:
        b=Image.new('RGB',(W,H),(30,58,44)); sm=noise(W,H,90,3,30).point(lambda v:int(v*0.18))
        b=Image.composite(Image.new('RGB',(W,H),(70,98,82)),b,sm); g=noise(W,H,1,4).point(lambda v:int(v*0.06))
        b=Image.composite(Image.new('RGB',(W,H),(200,210,200)),b,g)
        d=ImageDraw.Draw(b); d.rectangle((0,H-90,W,H),fill=(122,84,50)); d.rectangle((0,H-90,W,H-80),fill=(95,62,36))
        _CB=b
    im=_CB.copy(); m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); off=(t*SCROLL)%600
    for i in range(-1,4):  # hills
        x=i*600-off; d.arc((x-80,1300,x+520,1900),200,340,fill=230,width=7)
    for i in range(-1,5):  # clouds
        x=i*420-(t*SCROLL*0.5)%420; y=640+60*math.sin(i*1.7)
        for dx,r in ((0,50),(55,66),(120,48)): d.arc((x+dx-r,y-r,x+dx+r,y+r),180,360,fill=230,width=6)
        d.line((x-50,y,x+168,y),fill=230,width=6)
    for i in range(14):
        sx=(i*157-(t*40))%W; sy=520+((i*97)%380); d.line((sx-10,sy,sx+10,sy),fill=200,width=4); d.line((sx,sy-10,sx,sy+10),fill=200,width=4)
    x,y,a=plane_state(t)
    # dashed chalk trail
    for j in range(1,14):
        tx,ty,_=plane_state(t-j*0.09); tx-=j*0.09*SCROLL*0.6
        if j%2: d.line((tx-10,ty,tx+10,ty),fill=210,width=6)
    up,lo,fold=plane_faces(x,y,a); d.polygon(up+[up[0]],outline=255); d.line(up+[up[0]],fill=255,width=8); d.line(lo+[lo[0]],fill=255,width=8); d.line(fold,fill=255,width=5)
    tm=title_mask('Chalkboard',120,F(120,'NimbusSans-Bold.otf'))
    m.paste(ImageChops.lighter(m.crop((int(W/2-tm.width/2),180,int(W/2-tm.width/2)+tm.width,180+tm.height)),tm.point(lambda v:int(v*reveal(lt)))),(int(W/2-tm.width/2),180))
    cm=chalk(m,int(t*30)%5+1)
    im.paste(Image.new('RGB',(W,H),(238,240,232)),(0,0),cm)
    progress(im,k,(238,240,232),(90,110,98),dark=True)
    return im

# ---------- 2 Neon sign ----------
_BR=None
def neon_layer(draw_fn,col,flick=1.0):
    m=Image.new('L',(W,H),0); draw_fn(ImageDraw.Draw(m))
    glow=m.filter(ImageFilter.GaussianBlur(18)); glow2=m.filter(ImageFilter.GaussianBlur(6))
    L=Image.new('RGB',(W,H),(0,0,0)); 
    c=tuple(int(v*flick) for v in col)
    L.paste(Image.new('RGB',(W,H),c),(0,0),ImageChops.lighter(glow.point(lambda v:min(255,v*2)),glow2))
    L.paste(Image.new('RGB',(W,H),(255,250,255)),(0,0),m.point(lambda v:int(v*0.9*flick)))
    return L
def neon(t,lt,k):
    global _BR
    if _BR is None:
        b=Image.new('RGB',(W,H),(26,18,30)); d=ImageDraw.Draw(b)
        for r in range(0,H,64):
            o=32 if (r//64)%2 else 0
            for c in range(-64,W+64,128): d.rectangle((c+o+3,r+3,c+o+125,r+61),fill=(40,26,40))
        _BR=b.filter(ImageFilter.GaussianBlur(1))
    im=_BR.copy(); x,y,a=plane_state(t)
    on=lambda s: 1.0 if lt>s+0.25 else (0.25 if int(lt*30)%3==0 else 1.0) if lt>s else 0.06
    def ground(d):
        off=(t*SCROLL)%160
        pts=[(i*80-off,1500+(40 if (i%2) else 0)) for i in range(0,17)]; d.line(pts,fill=255,width=9)
    def moon(d): d.arc((760,560,940,740),110,330,fill=255,width=10)
    def stars(d):
        for i in range(9):
            sx=(i*190-(t*50))%W; sy=520+(i*131)%560; d.line((sx-14,sy,sx+14,sy),fill=255,width=6); d.line((sx,sy-14,sx,sy+14),fill=255,width=6)
    def pl(d):
        up,lo,fold=plane_faces(x,y,a); d.line(up+[up[0]],fill=255,width=10,joint='curve'); d.line(lo+[lo[0]],fill=255,width=10,joint='curve'); d.line(fold,fill=255,width=7)
    for fn,col,s in ((ground,(0,220,255),0.0),(moon,(255,210,40),0.15),(stars,(120,255,200),0.3),(pl,(255,40,170),0.0)):
        im=ImageChops.lighter(im,neon_layer(fn,col,on(s)))
    tm=title_mask('Neon Sign',130,F(130,'NimbusSans-Bold.otf'))
    def tt(d): pass
    m=Image.new('L',(W,H),0); m.paste(tm,(int(W/2-tm.width/2),170))
    # outline-only neon letters
    edge=ImageChops.subtract(m.filter(ImageFilter.MaxFilter(9)),m)
    ttl=Image.new('RGB',(W,H),(0,0,0)); fl=1.0 if lt>0.5 else (0.2 if int(lt*20)%2 else 1.0)
    g=edge.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,v*2))
    ttl.paste(Image.new('RGB',(W,H),tuple(int(c*fl) for c in (255,60,180))),(0,0),g); ttl.paste(Image.new('RGB',(W,H),(255,235,250)),(0,0),edge.point(lambda v:int(v*fl)))
    im=ImageChops.lighter(im,ttl)
    progress(im,k,(255,120,210),(90,50,80),dark=True)
    return im

# ---------- 3 Stained glass ----------
_SG=None
def stained(t,lt,k):
    global _SG
    if _SG is None:
        from scipy.spatial import cKDTree
        WW=W*3; r=np.random.default_rng(11); pts=np.c_[r.random(900)*WW,r.random(900)*H]
        tree=cKDTree(pts); gy,gx=np.mgrid[0:H:2,0:WW:2]; _,idx=tree.query(np.c_[gx.ravel(),gy.ravel()])
        idx=idx.reshape(gy.shape)
        cols=np.zeros((len(pts),3))
        for i,(px,py) in enumerate(pts):
            yy=py/H; hill=1500+120*math.sin(px/300)
            if py>hill: base=np.array([40,140,70]) if (i%3) else np.array([30,110,60])
            elif math.hypot((px%WW)-0.8*W,py-700)<170 or math.hypot((px%WW)-1.8*W,py-700)<170 or math.hypot((px%WW)-2.8*W,py-700)<170: base=np.array([250,200,40])
            else: base=np.array([40,70,170]) if yy<0.45 else np.array([90,60,170])
            cols[i]=np.clip(base+r.normal(0,22,3),0,255)
        img=cols[idx].astype(np.uint8); im=Image.fromarray(img).resize((WW,H),Image.NEAREST)
        e=Image.fromarray(((np.abs(np.diff(idx,axis=0,prepend=idx[:1]))+np.abs(np.diff(idx,axis=1,prepend=idx[:,:1])))>0).astype(np.uint8)*255).resize((WW,H),Image.NEAREST).filter(ImageFilter.MaxFilter(5))
        im.paste(Image.new('RGB',(WW,H),(22,20,26)),(0,0),e)
        _SG=im
    off=int((t*SCROLL*0.5)%(W*2)); im=_SG.crop((off,0,off+W,H))
    # light shafts
    sh=Image.new('L',(W,H),0); d=ImageDraw.Draw(sh)
    for i in range(3):
        x0=((i*420+t*80)%(W+600))-300; d.polygon([(x0,0),(x0+160,0),(x0+560,H),(x0+400,H)],fill=60)
    sh=sh.filter(ImageFilter.GaussianBlur(40)); im=Image.composite(Image.new('RGB',(W,H),(255,250,220)),im,sh)
    x,y,a=plane_state(t); up,lo,fold=plane_faces(x,y,a,230); d=ImageDraw.Draw(im)
    d.polygon(up,fill=(250,245,225)); d.polygon(lo,fill=(225,205,150)); d.line(up+[up[0]],fill=(22,20,26),width=12); d.line(lo+[lo[0]],fill=(22,20,26),width=12); d.line(fold,fill=(22,20,26),width=8)
    # title plaque
    pw=760; d.rounded_rectangle((W/2-pw/2,150,W/2+pw/2,320),radius=20,fill=(240,228,190),outline=(22,20,26),width=12)
    tm=title_mask('Stained Glass',100,F(100,'NimbusRoman-Bold.otf')); im.paste(Image.new('RGB',tm.size,(110,30,40)),(int(W/2-tm.width/2),int(235-tm.height/2)),tm.point(lambda v:int(v*reveal(lt))))
    progress(im,k,(250,230,170),(90,80,90),y=372,dark=True)
    return im

# ---------- 4 Origami ----------
_OR=None
def origami(t,lt,k):
    global _OR
    if _OR is None:
        WW=W*3; b=Image.new('RGB',(WW,H),(250,232,214)); d=ImageDraw.Draw(b)
        for j in range(0,H,8):
            c=(250-int(j/H*30),232-int(j/H*20),214+int(j/H*10)); d.line((0,j,WW,j),fill=c,width=8)
        r=np.random.default_rng(5)
        for i in range(-1,13):  # mountains far
            cx=i*280+r.random()*80; top=1050+r.random()*120; w=260
            d.polygon([(cx,top),(cx-w,1560),(cx,1560)],fill=(170,150,200)); d.polygon([(cx,top),(cx+w,1560),(cx,1560)],fill=(130,110,170))
        for i in range(-1,10):  # hills near
            cx=i*360+r.random()*100; top=1300+r.random()*80; w=300
            d.polygon([(cx,top),(cx-w,H),(cx,H)],fill=(120,190,160)); d.polygon([(cx,top),(cx+w,H),(cx,H)],fill=(80,150,125))
        for i in range(8):  # clouds (folded hexes)
            cx=i*420+100; cy=560+(i%3)*140; s=70
            hexs=[(cx+s*math.cos(math.radians(60*q)),cy+s*0.6*math.sin(math.radians(60*q))) for q in range(6)]
            d.polygon(hexs,fill=(255,255,255)); d.polygon([hexs[0],hexs[1],hexs[2],hexs[3]],fill=(232,232,240))
        # crease texture
        _OR=b
    off=int((t*SCROLL*0.6)%(W*2)); im=_OR.crop((off,0,off+W,H)).convert('RGBA')
    x,y,a=plane_state(t); n,tt,no,tb=plane_pts(x,y,a,170)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); ds.polygon([(p[0]+18,p[1]+40) for p in (n,tt,no,tb)],fill=(90,60,60,70)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); mid=((tt[0]+no[0])/2,(tt[1]+no[1])/2)
    d.polygon([n,tt,mid],fill=(255,110,90)); d.polygon([n,mid,no],fill=(225,80,70)); d.polygon([n,no,tb],fill=(190,60,60))
    # paper banner title
    tm=title_mask('Origami',120); bw=tm.width+80; bx=int(W/2-bw/2)
    d.polygon([(bx,160),(bx+bw,160),(bx+bw,330),(bx,330)],fill=(255,255,255)); d.polygon([(bx,160),(bx+bw/2,160),(bx+bw/2,330),(bx,330)],fill=(245,245,250))
    d.polygon([(bx-60,200),(bx,200),(bx,330),(bx-60,330),(bx-30,265)],fill=(230,90,80)); d.polygon([(bx+bw,200),(bx+bw+60,200),(bx+bw+30,265),(bx+bw+60,330),(bx+bw,330)],fill=(230,90,80))
    im.paste(Image.new('RGBA',tm.size,(60,50,80,255)),(int(W/2-tm.width/2),int(245-tm.height/2)),tm.point(lambda v:int(v*reveal(lt))))
    im=im.convert('RGB'); progress(im,k,(60,50,80),(200,190,200),y=380)
    return im

# ---------- 5 Game Boy ----------
GB=[(15,56,15),(48,98,48),(139,172,15),(155,188,15)]
def gameboy(t,lt,k):
    w,h=180,320; im=Image.new('RGB',(w,h),GB[3]); d=ImageDraw.Draw(im); off=int(t*SCROLL/6)
    for i in range(-1,8):  # clouds
        cx=(i*40-off//2)%220-20; cy=90+(i*13)%40
        d.rectangle((cx,cy,cx+18,cy+5),fill=GB[2]); d.rectangle((cx+4,cy-4,cx+13,cy),fill=GB[2])
    for i in range(-1,25):  # ground tiles
        gx=i*8-(off%8)
        d.rectangle((gx,270,gx+7,277),fill=GB[1]); d.rectangle((gx,278,gx+7,h),fill=GB[0]); d.point((gx+2,272),fill=GB[2])
    for i in range(6):  # pipes / blocks
        bx=(i*70-off)%(w+60)-30; bh=20+(i*7)%25; d.rectangle((bx,270-bh,bx+14,270),fill=GB[1]); d.rectangle((bx-2,270-bh,bx+16,270-bh+5),fill=GB[0])
    x,y,a=plane_state(t); x/=6; y/=6
    up,lo,fold=plane_faces(x,y,a,26); d.polygon(up,fill=GB[0]); d.polygon(lo,fill=GB[1])
    # pixel title
    f=ImageFont.truetype(MONO,18); s='GAME BOY'; tw=d.textlength(s,font=f)
    vis=int(len(s)*min(1,lt/0.6)); d.text((w/2-tw/2,30),s[:vis],font=f,fill=GB[0])
    d.text((w/2-24,56),f'{k+1}/10',font=ImageFont.truetype(MONO,10),fill=GB[1])
    big=im.resize((w*6,h*6),Image.NEAREST).crop((0,0,W,H))
    g=Image.new('L',(W,H),0); dg=ImageDraw.Draw(g)
    for xx in range(0,W,6): dg.line((xx,0,xx,H),fill=40)
    for yy in range(0,H,6): dg.line((0,yy,W,yy),fill=40)
    big.paste(Image.new('RGB',(W,H),GB[1]),(0,0),g)
    return big

# ---------- 6 Risograph ----------
_RG=None
PINK=(255,72,176); BLUE=(0,120,191); PAPER=(246,240,226)
def riso_layer(mask,col,dx,dy,seed):
    n=noise(W,H,1,seed).point(lambda v:0 if v<45 else 255)  # speckle
    m=ImageChops.multiply(ImageChops.offset(mask,dx,dy),n)
    L=Image.new('RGB',(W,H),(255,255,255)); L.paste(Image.new('RGB',(W,H),col),(0,0),m); return L
def riso(t,lt,k):
    global _RG
    if _RG is None:
        _RG=Image.new('RGB',(W,H),PAPER); g=noise(W,H,1,9).point(lambda v:int(v*0.08)); _RG=Image.composite(Image.new('RGB',(W,H),(200,190,170)),_RG,g)
    mp=Image.new('L',(W,H),0); mb=Image.new('L',(W,H),0); dp=ImageDraw.Draw(mp); db=ImageDraw.Draw(mb); off=(t*SCROLL)%700
    dp.ellipse((620,520,960,860),fill=235)  # sun
    for i in range(-1,4): db.ellipse((i*700-off-200,1350,i*700-off+600,2300),fill=220)
    for i in range(-1,4): dp.ellipse((i*700-off+150,1480,i*700-off+900,2400),fill=200)
    for i in range(5):
        cx=(i*300-(t*60))%(W+300)-150; db.rounded_rectangle((cx,700+i%2*160,cx+220,760+i%2*160),radius=30,fill=180)
    x,y,a=plane_state(t); up,lo,fold=plane_faces(x,y,a,160); db.polygon(up,fill=255); db.polygon(lo,fill=200); dp.polygon(lo,fill=120)
    tm=title_mask('RISOGRAPH',140); tx=int(W/2-tm.width/2); r=reveal(lt)
    mb.paste(ImageChops.lighter(mb.crop((tx,160,tx+tm.width,160+tm.height)),tm.point(lambda v:int(v*r))),(tx,160))
    mp.paste(ImageChops.lighter(mp.crop((tx+8,166,tx+8+tm.width,166+tm.height)),tm.point(lambda v:int(v*r*0.9))),(tx+8,166))
    mis=int(3*math.sin(t*9))
    im=ImageChops.multiply(_RG,riso_layer(mb,BLUE,0,0,int(t*12)%4+20))
    im=ImageChops.multiply(im,riso_layer(mp,PINK,6+mis,4,int(t*12)%4+30))
    progress(im,k,BLUE,(220,200,210),y=388)
    return im

# ---------- 7 Toy bricks ----------
_TB=None
def stud(d,x,y,col,dk,s=12):
    d.ellipse((x-s,y-s+3,x+s,y+s+3),fill=dk); d.ellipse((x-s,y-s,x+s,y+s),fill=col)
def brick(d,x,y,w,h,col,s=40):
    dk=tuple(max(0,c-50) for c in col); lt=tuple(min(255,c+40) for c in col)
    d.rectangle((x,y,x+w,y+h),fill=col); d.rectangle((x,y+h-8,x+w,y+h),fill=dk); d.line((x,y,x+w,y),fill=lt,width=3)
def toybricks(t,lt,k):
    global _TB
    if _TB is None:
        WW=W*3; b=Image.new('RGB',(WW,H),(120,190,240)); d=ImageDraw.Draw(b)
        cols=[(220,40,40),(250,200,20),(30,100,200),(240,240,240),(40,160,70)]; r=np.random.default_rng(3)
        for i in range(0,WW,40):  # baseplate
            d.rectangle((i,1640,i+40,H),fill=(60,150,60))
        for i in range(0,WW,40): stud(d,i+20,1640,(80,175,80),(40,110,40))
        for bi in range(12):  # towers
            bx=bi*260+r.integers(0,80); nb=r.integers(3,9); col=cols[bi%5]
            for j in range(nb):
                brick(d,bx,1640-(j+1)*48,160,48,col)
            for q in range(4): stud(d,bx+20+q*40,1640-nb*48,col,tuple(max(0,c-50) for c in col))
        for ci in range(8):  # brick clouds
            cx=ci*400+60; cy=520+(ci%3)*110
            for q in range(3): brick(d,cx+q*80,cy,80,40,(250,250,250))
            brick(d,cx+40,cy-40,160,40,(250,250,250))
        _TB=b
    off=int((t*SCROLL*0.7)%(W*2)); im=_TB.crop((off,0,off+W,H)); d=ImageDraw.Draw(im)
    x,y,a=plane_state(t)
    # plane from bricks: rasterize polygon into 30px cells
    up,lo,fold=plane_faces(x,y,a,240); m=Image.new('L',(W,H),0); dm=ImageDraw.Draw(m); dm.polygon(up,fill=255); dm.polygon(lo,fill=160)
    sm=m.resize((W//30,H//30),Image.BILINEAR); arr=np.array(sm)
    for (yy,xx) in zip(*np.nonzero(arr>60)):
        col=(250,200,20) if arr[yy,xx]>200 else (220,140,20); brick(d,xx*30,yy*30,30,30,col)
        stud(d,xx*30+15,yy*30+4,col,tuple(max(0,c-60) for c in col),s=7)
    # brick title
    tm=title_mask('TOY BRICKS',120); sm=tm.resize((tm.width//12,tm.height//12),Image.BILINEAR); arr=np.array(sm)
    ox=int(W/2-tm.width/2); r=reveal(lt); cols=[(220,40,40),(30,100,200),(250,200,20),(40,160,70)]
    for (yy,xx) in zip(*np.nonzero(arr>90)):
        if xx/arr.shape[1]>r: continue
        c=cols[(xx//4)%4]; brick(d,ox+xx*12,170+yy*12,12,12,c,12)
    progress(im,k,(30,60,120),(200,220,240),y=400)
    return im

# ---------- 8 Thermal camera ----------
def inferno(v):
    stops=[(0,(0,0,4)),(0.25,(87,16,110)),(0.5,(188,55,84)),(0.72,(249,142,9)),(0.9,(252,255,164)),(1,(255,255,255))]
    v=np.clip(v,0,1); out=np.zeros(v.shape+(3,))
    for (a,ca),(b,cb) in zip(stops,stops[1:]):
        m=(v>=a)&(v<=b); f=((v-a)/(b-a))[m][:,None]; out[m]=np.array(ca)*(1-f)+np.array(cb)*f
    return out.astype(np.uint8)
def thermal(t,lt,k):
    w,h=216,384; gy,gx=np.mgrid[0:h,0:w]; off=t*SCROLL/5
    f=0.12+0.10*(gy/h)
    for i in range(-1,6):  # buildings (warm windows)
        bx=(i*60-off)%(w+60)-30; bw=34; bh=60+(i*23)%60
        m=(gx>bx)&(gx<bx+bw)&(gy>h-40-bh)&(gy<h-40); f=np.where(m,0.38+0.05*np.sin(gx*0.9)*np.sin(gy*0.9),f)
    f=np.where(gy>h-40,0.30,f)
    x,y,a=plane_state(t); px,py=x/5,y/5
    f=f+0.75*np.exp(-(((gx-px)**2+(gy-py)**2)/(2*9**2)))
    for j in range(1,12):  # heat trail
        tx,ty,_=plane_state(t-j*0.06); tx=tx/5-j*0.06*SCROLL/5*0.5; ty/=5
        f=f+0.35*(1-j/12)*np.exp(-(((gx-tx)**2+(gy-ty)**2)/(2*5**2)))
    f=f+0.03*np.random.default_rng(int(t*30)).random((h,w))
    im=Image.fromarray(inferno(f)).resize((W,H),Image.BICUBIC)
    d=ImageDraw.Draw(im)
    up,lo,fold=plane_faces(x,y,a,140); d.line(up+[up[0]],fill=(255,255,230),width=4); d.line(lo+[lo[0]],fill=(255,240,200),width=4)
    # HUD
    c=(235,235,235); d.line((x-60,y-90,x-60,y-60),fill=c,width=3); d.line((x-60,y-90,x-30,y-90),fill=c,width=3)
    d.line((x+60,y+90,x+60,y+60),fill=c,width=3); d.line((x+60,y+90,x+30,y+90),fill=c,width=3)
    d.text((x+70,y-100),f'{36.2+0.4*math.sin(t*3):.1f} C',font=FM(34),fill=c)
    for i in range(30): d.rectangle((W-70,620+i*24,W-40,644+i*24),fill=tuple(int(v) for v in inferno(np.array([1-i/29]))[0]))
    d.text((W-130,580),'MAX',font=FM(26),fill=c); d.text((W-130,1360),'MIN',font=FM(26),fill=c)
    d.text((60,520),'REC',font=FM(30),fill=(255,80,80)); d.ellipse((140,526,162,548),fill=(255,60,60) if int(t*2)%2 else (120,20,20))
    s='THERMAL CAMERA'; f2=FM(80); vis=int(len(s)*min(1,lt/0.5)); tw=d.textlength(s,font=f2); d.text((W/2-tw/2,190),s[:vis],font=f2,fill=(255,255,255))
    progress(im,k,(255,200,80),(110,60,90),dark=True)
    return im

# ---------- 9 Cross-stitch ----------
_XS=None
def crossstitch(t,lt,k):
    global _XS
    C=24; cw,ch=W//C,H//C
    if _XS is None:
        b=Image.new('RGB',(W,H),(236,228,210)); d=ImageDraw.Draw(b)
        for i in range(0,W,C//2): d.line((i,0,i,H),fill=(222,212,192))
        for j in range(0,H,C//2): d.line((0,j,W,j),fill=(222,212,192))
        for i in range(0,W,C//2):
            for j in range(0,H,C//2): d.point((i,j),fill=(190,180,160))
        _XS=b
    # scene at cell res
    sc=Image.new('RGB',(cw,ch),(0,0,0)); d=ImageDraw.Draw(sc); off=t*SCROLL/C
    d.rectangle((0,0,cw,ch),fill=(255,0,255))  # magenta = empty
    for i in range(-1,4):
        cx=i*24-(off%24); d.ellipse((cx-6,62,cx+22,100),fill=(70,140,80))
    d.rectangle((0,70,cw,ch),fill=(70,140,80)); 
    for i in range(-1,5): cx=i*16-(off*0.5%16); d.ellipse((cx,26+i%2*5,cx+9,31+i%2*5),fill=(250,250,250))
    d.ellipse((32,19,40,27),fill=(240,180,30))
    x,y,a=plane_state(t); up,lo,fold=plane_faces(x/C,y/C,a,10); d.polygon(up,fill=(200,40,60)); d.polygon(lo,fill=(140,30,50))
    tm=title_mask('Cross-Stitch',128); sm=tm.resize((max(1,tm.width//10),max(1,tm.height//10)),Image.BILINEAR)
    arr_t=np.array(sm)
    im=_XS.copy(); dd=ImageDraw.Draw(im); arr=np.array(sc)
    r=reveal(lt); tox=(cw*2-arr_t.shape[1])//2
    for yy in range(ch):
        for xx in range(cw):
            c=tuple(int(v) for v in arr[yy,xx])
            if c==(255,0,255): continue
            x0,y0=xx*C+3,yy*C+3; x1,y1=x0+C-6,y0+C-6; dk=tuple(max(0,v-40) for v in c)
            dd.line((x0,y0,x1,y1),fill=dk,width=6); dd.line((x0,y1,x1,y0),fill=c,width=6)
    S=10
    for yy in range(arr_t.shape[0]):
        for xx in range(arr_t.shape[1]):
            if arr_t[yy,xx]>100 and xx/arr_t.shape[1]<=r:
                x0,y0=(tox+xx)*S+2,160+yy*S+2; dd.line((x0,y0,x0+S-4,y0+S-4),fill=(150,30,50),width=4); dd.line((x0,y0+S-4,x0+S-4,y0),fill=(200,50,70),width=4)
    progress(im,k,(150,30,50),(210,195,170),y=400)
    return im

# ---------- 10 Pencil sketch ----------
_PS=None
def hatch(d,poly_mask,spacing,ang,col,width=2,seed=0):
    pass
def pencil(t,lt,k):
    global _PS
    if _PS is None:
        b=Image.new('RGB',(W,H),(250,248,242)); g=noise(W,H,1,21).point(lambda v:int(v*0.07)); _PS=Image.composite(Image.new('RGB',(W,H),(180,175,165)),b,g)
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); off=(t*SCROLL)%640; r=np.random.default_rng(int(t*8))
    jit=lambda: r.normal(0,1.5)
    for i in range(-1,4):  # hills with hatching
        x=i*640-off; d.arc((x-100,1380,x+600,2100),190,350,fill=200,width=4)
        for q in range(0,520,22): d.line((x+q,1560+abs(q-260)*0.35,x+q+40,1500+abs(q-260)*0.35+80),fill=120,width=2)
    for i in range(-1,5):
        cx=i*360-(t*SCROLL*0.4)%360; cy=640+(i%3)*100
        for q in range(3): d.arc((cx+q*50-50+jit(),cy-50+jit(),cx+q*50+50,cy+40),180,360,fill=170,width=3)
    x,y,a=plane_state(t); up,lo,fold=plane_faces(x,y,a,210)
    for rep in range(2):
        jj=lambda p:(p[0]+jit(),p[1]+jit())
        d.line([jj(p) for p in up+[up[0]]],fill=250,width=5); d.line([jj(p) for p in lo+[lo[0]]],fill=250,width=5)
    # hatch the lower face
    lm=Image.new('L',(W,H),0); ImageDraw.Draw(lm).polygon(lo,fill=255); hl=Image.new('L',(W,H),0); dh=ImageDraw.Draw(hl)
    for q in range(-H,W,14): dh.line((q,0,q+H,H),fill=150,width=2)
    m=ImageChops.lighter(m,ImageChops.multiply(hl,lm))
    # speed lines
    for j in range(3): d.line((x-260-j*40,y-30+j*30,x-180-j*40,y-30+j*30),fill=140,width=3)
    tm=title_mask('Pencil Sketch',110,F(110,'NimbusSans-Regular.otf')); tx=int(W/2-tm.width/2)
    cut=int(tm.width*reveal(lt)); tm2=tm.copy(); ImageDraw.Draw(tm2).rectangle((cut,0,tm.width,tm.height),fill=0)
    m.paste(ImageChops.lighter(m.crop((tx,170,tx+tm.width,170+tm.height)),tm2),(tx,170))
    grain=noise(W,H,1,int(t*10)%3+40).point(lambda v:int(110+v*0.57))
    m=ImageChops.multiply(m,grain)
    im=_PS.copy(); im.paste(Image.new('RGB',(W,H),(60,60,66)),(0,0),m)
    progress(im,k,(60,60,66),(200,200,200),y=380)
    return im

WORLDS=[('Chalkboard',chalkboard),('Neon Sign',neon),('Stained Glass',stained),('Origami',origami),('Game Boy',gameboy),
        ('Risograph',riso),('Toy Bricks',toybricks),('Thermal Camera',thermal),('Cross-Stitch',crossstitch),('Pencil Sketch',pencil)]

if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ims=[fn(3.0,1.0,k).resize((216,384)) for k,(nm,fn) in enumerate(WORLDS)]
        s=Image.new('RGB',(216*5,384*2),'white')
        for j,im in enumerate(ims): s.paste(im,((j%5)*216,(j//5)*384))
        s.save(sys.argv[2],quality=85)
