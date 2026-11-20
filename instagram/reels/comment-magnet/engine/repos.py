# 6 GitHub repos for animation: phone-card clips = real OG card on top + a mini demo in that tool's signature look.
import numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=560,996; N=84
FD='/usr/share/fonts/opentype/urw-base35/'
def F(n,s): return ImageFont.truetype(FD+n,s)
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; MONOR='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def eio(x): x=min(max(x,0),1); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
def bounce(x):
    x=min(max(x,0),1); n1,d1=7.5625,2.75
    if x<1/d1: return n1*x*x
    if x<2/d1: x-=1.5/d1; return n1*x*x+.75
    if x<2.5/d1: x-=2.25/d1; return n1*x*x+.9375
    x-=2.625/d1; return n1*x*x+.984375
DH=H-330  # demo area height
def card(og,demo,i):
    im=Image.new('RGBA',(W,H),(255,255,255,255))
    o=Image.open(f'og/og_{og}.png').convert('RGBA').resize((W-30,(W-30)//2),Image.LANCZOS)
    im.alpha_composite(o,(15,26)); d=ImageDraw.Draw(im); d.line((0,320,W,320),fill=(225,225,232),width=2)
    im.alpha_composite(demo,(0,330)); return im
def remotion(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(14,17,26,255)); d=ImageDraw.Draw(D)
    # preview player
    d.rounded_rectangle((40,30,W-40,350),16,fill=(28,32,46,255)); cx,cy=W/2,190
    for k in range(3):
        a=t*1.6+k*math.pi/3; pts=[]
        for j in range(60):
            u=j/59*2*math.pi; x=110*math.cos(u); y=40*math.sin(u); xr=x*math.cos(a)-y*math.sin(a); yr=x*math.sin(a)+y*math.cos(a); pts.append((cx+xr,cy+yr))
        d.line(pts+[pts[0]],fill=(97,218,251,255),width=5)
    d.ellipse((cx-16,cy-16,cx+16,cy+16),fill=(97,218,251,255))
    f=ImageFont.truetype(MONO,22); fr=int(i*150/N)
    d.text((56,312),f'frame {fr:03d} / 150',font=f,fill=(200,210,230,255))
    # timeline
    d.rounded_rectangle((40,390,W-40,560),12,fill=(24,28,40,255))
    for k,(y,c,x0,x1) in enumerate(((410,(11,132,243),60,380),(450,(255,170,60),140,500),(490,(140,90,255),60,260),(530,(60,200,140),220,470))):
        d.rounded_rectangle((x0,y,x1,y+28),8,fill=c+(255,))
    px=60+(W-120)*(i/(N-1)); d.line((px,396,px,556),fill=(255,80,80,255),width=4); d.polygon([(px-10,390),(px+10,390),(px,404)],fill=(255,80,80,255))
    d.text((48,590),'<Composition durationInFrames={150} />',font=ImageFont.truetype(MONOR,17),fill=(150,170,200,255))
    return card('remotion',D,i)
def three(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(10,10,14,255)); d=ImageDraw.Draw(D)
    phi=(1+5**.5)/2; V=np.array([[-1,phi,0],[1,phi,0],[-1,-phi,0],[1,-phi,0],[0,-1,phi],[0,1,phi],[0,-1,-phi],[0,1,-phi],[phi,0,-1],[phi,0,1],[-phi,0,-1],[-phi,0,1]],float)
    E=[(a,b) for a in range(12) for b in range(a+1,12) if abs(np.linalg.norm(V[a]-V[b])-2)<1e-6]
    ay,ax=t*1.1,0.5+t*0.4
    Ry=np.array([[math.cos(ay),0,math.sin(ay)],[0,1,0],[-math.sin(ay),0,math.cos(ay)]]); Rx=np.array([[1,0,0],[0,math.cos(ax),-math.sin(ax)],[0,math.sin(ax),math.cos(ax)]])
    P=V@Ry.T@Rx.T; z=P[:,2]+5; sc=900/z; X=W/2+P[:,0]*sc*0.36; Y=DH/2-60+P[:,1]*sc*0.36
    for a,b in E:
        dz=(z[a]+z[b])/2; c=int(255-(dz-3)*40); d.line((X[a],Y[a],X[b],Y[b]),fill=(80,min(255,c),255,255),width=3)
    for k in range(12): d.ellipse((X[k]-6,Y[k]-6,X[k]+6,Y[k]+6),fill=(255,255,255,255))
    for k in range(0,W,40): d.line((W/2+(k-W/2)*0.3,DH-150,k,DH),fill=(40,40,60,255),width=1)
    d.text((40,DH-60),'new THREE.IcosahedronGeometry()',font=ImageFont.truetype(MONOR,18),fill=(140,150,180,255))
    return card('three',D,i)
def gsap(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(14,16,14,255)); d=ImageDraw.Draw(D); G=(136,206,2,255)
    for k in range(6):
        lt=((t*0.9-k*0.08)%1.6)/1.0; y=420-300*(1-bounce(min(lt,1))) if lt<1 else 420
        x=70+k*76; d.rounded_rectangle((x,y-40,x+56,y+16),10,fill=G if k%2==0 else (14,16,14,255),outline=G,width=4)
    d.line((40,440,W-40,440),fill=(70,80,70,255),width=2)
    # ease curve plot
    d.rectangle((40,480,260,640),outline=(70,80,70,255),width=2); pts=[(40+220*(j/40),640-160*bounce(j/40)) for j in range(41)]; d.line(pts,fill=G,width=3)
    k=(t*0.9%1.6); k=min(k,1); d.ellipse((40+220*k-7,640-160*bounce(k)-7,40+220*k+7,640-160*bounce(k)+7),fill=(255,255,255,255))
    f=ImageFont.truetype(MONOR,18); d.text((280,500),'gsap.to(".box", {',font=f,fill=(200,210,200,255)); d.text((300,530),'y: 300,',font=f,fill=G); d.text((300,560),'stagger: 0.08,',font=f,fill=G); d.text((300,590),'ease: "bounce"',font=f,fill=G); d.text((280,620),'})',font=f,fill=(200,210,200,255))
    return card('gsap',D,i)
def motioncanvas(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(20,20,24,255)); d=ImageDraw.Draw(D)
    code=['yield* all(','  circle().scale(2, 1),','  circle().fill("#e6a700", 1),','  rect().rotation(90, 1),',')']
    f=ImageFont.truetype(MONOR,19); shown=int(t*42)
    y=420; c=0
    for ln in code:
        s=ln[:max(0,shown-c)]; d.text((40,y),s,font=f,fill=(230,230,240,255) if '(' not in s[:5] else (240,170,90,255)); c+=len(ln); y+=34
    k=eio((t%2.8)/1.4) if (t%2.8)<1.4 else 1-eio(((t%2.8)-1.4)/1.4)
    r=60+60*k; cx,cy=W/2-70,200; col=(int(80+(230-80)*k),int(160+(167-160)*k),int(255-(255-0)*k),255)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
    a=k*math.pi/2; rx,ry=W/2+150,200; s=50
    pts=[(rx+s*math.cos(a+q*math.pi/2+math.pi/4)*1.41,ry+s*math.sin(a+q*math.pi/2+math.pi/4)*1.41) for q in range(4)]; d.polygon(pts,fill=(255,108,108,255))
    d.line((40,380,W-40,380),fill=(50,50,60,255),width=2); px=40+(W-80)*((t%2.8)/2.8); d.ellipse((px-8,372,px+8,388),fill=(255,255,255,255))
    return card('motioncanvas',D,i)
def skills(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(250,249,245,255)); d=ImageDraw.Draw(D)
    f=ImageFont.truetype(MONOR,20); fb=ImageFont.truetype(MONO,20)
    items=['skills/','  algorithmic-art/','  canvas-design/','  slack-gif-creator/','  theme-factory/','  skill-creator/']
    for k,it in enumerate(items):
        a=eo((t-k*0.12)/0.3); 
        if a<=0: continue
        on=(k==1)
        if on: d.rounded_rectangle((30,22+k*40,320,56+k*40),8,fill=(217,119,87,40))
        d.text((40,26+k*40),it,font=fb if on else f,fill=(217,119,87,255) if on else (60,60,70,int(255*a)))
    d.text((40,270),'SKILL.md',font=fb,fill=(40,40,50,255))
    # flow field generative art (algorithmic-art)
    box=(30,310,W-30,DH-30); d.rounded_rectangle(box,14,fill=(255,255,255,255),outline=(225,222,215,255),width=2)
    rng=np.random.default_rng(4); n=int(min(1,t/2.4)*220)+10
    for k in range(n):
        x=rng.uniform(box[0]+10,box[2]-10); y=rng.uniform(box[1]+10,box[3]-10); pts=[(x,y)]
        for s in range(14):
            ang=math.sin(x/60)+math.cos(y/50)*1.4+t*0.3; x+=4*math.cos(ang); y+=4*math.sin(ang)
            if not(box[0]+6<x<box[2]-6 and box[1]+6<y<box[3]-6): break
            pts.append((x,y))
        if len(pts)>1: c=[(217,119,87,150),(110,90,200,130),(40,40,50,90)][k%3]; d.line(pts,fill=c,width=2)
    return card('skills',D,i)
def lottie(i):
    t=i/30; D=Image.new('RGBA',(W,DH),(255,255,255,255)); d=ImageDraw.Draw(D); R=(255,90,95,255)
    d.rounded_rectangle((40,30,250,90),12,fill=(245,245,250,255)); d.text((58,44),'data.json',font=ImageFont.truetype(MONO,22),fill=(80,80,95,255))
    d.line((260,60,330,60),fill=(190,190,200,255),width=4); d.polygon([(330,50),(346,60),(330,70)],fill=(190,190,200,255))
    cx,cy=W/2,300
    for k in range(5):
        ph=t*3-k*0.35; s=0.5+0.5*math.sin(ph); r=18+16*s; x=cx-160+k*80; y=cy-40*abs(math.sin(ph))
        d.ellipse((x-r,y-r,x+r,y+r),fill=R if k%2==0 else (255,180,60,255))
    a=t*3; pts=[]
    for j in range(80):
        u=j/79*2*math.pi; rr=90+18*math.sin(5*u+a); pts.append((cx+rr*math.cos(u),cy+190+rr*math.sin(u)))
    d.line(pts+[pts[0]],fill=(120,90,255,255),width=6)
    d.arc((cx-40,cy+150,cx+40,cy+230),int(a*120)%360,int(a*120)%360+250,fill=R,width=8)
    d.text((40,DH-70),'lottie.loadAnimation({ path })',font=ImageFont.truetype(MONOR,18),fill=(120,120,135,255))
    return card('lottie',D,i)
REPOS=[('remotion',remotion),('three',three),('gsap',gsap),('motioncanvas',motioncanvas),('skills',skills),('lottie',lottie)]
if __name__=='__main__':
    which=sys.argv[1]
    if which=='sheet':
        ims=[fn(45).convert('RGB').resize((280,498)) for _,fn in REPOS]; s=Image.new('RGB',(280*6,498),'white')
        for j,im in enumerate(ims): s.paste(im,(j*280,0))
        s.save(sys.argv[2],quality=85)
    else:
        for name,fn in REPOS:
            if which not in ('all',name): continue
            os.makedirs(f'clips/r_{name}',exist_ok=True)
            for j in range(N): fn(j).convert('RGB').save(f'clips/r_{name}/{j+1:03d}.jpg',quality=90)
            print(name,'ok')
