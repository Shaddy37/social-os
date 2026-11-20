# Comment Magnet: no-voice keyword reels. Two formats: A "Style Index" (numbered list + phone card cycling real clips), B "Toggle Flip" (plain vs pro switch per example).
import numpy as np, math, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H,FPS=1080,1920,30
FD='/usr/share/fonts/opentype/urw-base35/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SANS='NimbusSans-Bold.otf'; SANSR='NimbusSans-Regular.otf'; SER='NimbusRoman-Regular.otf'; SERB='NimbusRoman-Bold.otf'
INK=(18,18,22); GREY=(160,160,170)
G3=[(0x6D,0x28,0xD9),(0xC0,0x26,0xD3),(0xEA,0x58,0x0C)]
def grad(w,h):
    x=np.linspace(0,1,max(1,w))[None,:,None]; a,b,c=[np.array(v,float) for v in G3]
    col=np.where(x<0.5,a+(b-a)*(x/0.5),b+(c-b)*((x-0.5)/0.5)); return Image.fromarray(np.repeat(col,max(1,h),axis=0).clip(0,255).astype(np.uint8),'RGB').convert('RGBA')
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def eio(x): x=min(max(x,0),1); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
def back(x):
    x=min(max(x,0),1); c1=1.5; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def lerp(a,b,k): return a+(b-a)*k
def place(cv,im,cx,cy,sc=1.0,al=1.0,blur=0):
    if al<=0.01 or sc<=0.01: return
    if abs(sc-1)>0.003: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
    if blur>0.5: im=im.filter(ImageFilter.GaussianBlur(blur))
    if al<0.999: im=im.copy(); im.putalpha(im.split()[3].point(lambda v:int(v*al)))
    cv.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def text_img(txt,font,col=INK,gradient=False):
    d=ImageDraw.Draw(Image.new('L',(1,1))); tw=int(d.textlength(txt,font=font))+8; a,ds=font.getmetrics(); h=a+ds+8
    m=Image.new('L',(tw,h),0); ImageDraw.Draw(m).text((4,4),txt,font=font,fill=255)
    L=grad(tw,h) if gradient else Image.new('RGBA',(tw,h),col+(255,)); L.putalpha(m); return L
def rich(parts,font):
    ims=[text_img(t,font,gradient=g) for t,g in parts]; sp=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(' ',font=font))
    w=sum(i.width-8 for i in ims)+sp*(len(ims)-1)+8; h=max(i.height for i in ims); c=Image.new('RGBA',(w,h),(0,0,0,0)); x=0
    for i in ims: c.alpha_composite(i,(x,0)); x+=i.width-8+sp
    return c
# background: light grey, faint dot grid
bg=np.full((H,W,3),(242,242,245),float)
yy,xx=np.mgrid[0:H,0:W]; bg-=6*(((xx-W/2)/W)**2+((yy-H/2)/H)**2)[:,:,None]*4
for y in range(24,H,40):
    for x in range(24,W,40): bg[y-1:y+2,x-1:x+2]=(222,222,228)
BG=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
def phone(frame_img,cw=560,ch=996,r=34):
    c=Image.new('RGBA',(cw+120,ch+120),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((66,84,cw+66,ch+84),r,fill=(0,0,0,70)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),r,fill=255)
    fr=frame_img.convert('RGBA').resize((cw,ch),Image.BILINEAR); fr.putalpha(m); c.alpha_composite(fr,(60,60))
    ImageDraw.Draw(c).rounded_rectangle((60,60,60+cw-1,60+ch-1),r,outline=(210,210,218,255),width=2); return c
CL={}
def clip(name,i):
    fs=CL.get(name)
    if fs is None:
        fs=sorted(os.listdir(f'clips/{name}')); CL[name]=fs
    i=max(0,min(len(fs)-1,i)); return Image.open(f'clips/{name}/{fs[i]}')
def pill(txt_parts,font=F(SANS,40),pad=34,h=88,white=False):
    body=rich(txt_parts,font); w=body.width+2*pad; c=Image.new('RGBA',(w+40,h+40),(0,0,0,0))
    sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((22,30,w+18,h+28),h//2,fill=(0,0,0,55)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),h//2,fill=255)
    b=Image.new('RGBA',(w,h),(255,255,255,255)); b.putalpha(m); c.alpha_composite(b,(20,20))
    ImageDraw.Draw(c).rounded_rectangle((20,20,20+w-1,20+h-1),h//2,outline=(222,222,230,255),width=2)
    c.alpha_composite(body,(20+pad,20+(h-body.height)//2+2)); return c
def keyword_box(word,font=F(SANS,40)):
    t=text_img(word,font,(255,255,255)); w=t.width+28; h=t.height+6; g=grad(w,h); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),10,fill=255); g.putalpha(m); g.alpha_composite(t,(10,2)); return g
def cta_pill(word,rest):
    f=F(SANS,40); a=text_img('Follow + comment',f); k=keyword_box(word,f); b=text_img(rest,f,(90,90,100))
    pad=34; h=92; w=a.width+k.width+b.width-16+2*pad+20; c=Image.new('RGBA',(w+40,h+40),(0,0,0,0))
    sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((22,30,w+18,h+28),h//2,fill=(0,0,0,55)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),h//2,fill=255); bb=Image.new('RGBA',(w,h),(255,255,255,255)); bb.putalpha(m); c.alpha_composite(bb,(20,20))
    ImageDraw.Draw(c).rounded_rectangle((20,20,20+w-1,20+h-1),h//2,outline=(222,222,230,255),width=2)
    x=20+pad; y=20+(h-a.height)//2+2; c.alpha_composite(a,(x,y)); x+=a.width-8+10; c.alpha_composite(k,(x,20+(h-k.height)//2)); x+=k.width+10; c.alpha_composite(b,(x,y)); return c
def watermark(cv):
    t=text_img('@shadabdoai',F(SANS,30),(150,150,160)); cv.alpha_composite(t,(int(W/2-t.width/2),110))
def end_card(cv,t,t0,word,line2,strip_names):
    k=eo((t-t0)/0.5)
    # two scrolling strips of real frames
    for row,(y,dirn) in enumerate(((560,1),(1440,-1))):
        x=-((t-t0)*140*dirn)%(260*len(strip_names))-260*len(strip_names)
        while x<W+260:
            for j,n in enumerate(strip_names):
                fr=clip(n,int(((t-t0)*30+j*13)%100)); ph=phone(fr,230,409,18); place(cv,ph,x+j*260+130,y,1.0,k)
            x+=260*len(strip_names)
    b=rich([('Comment',False),(f'“{word}”',True)],F(SERB,104)); place(cv,b,W/2,940,lerp(0.9,1.0,back((t-t0-0.1)/0.5)),eo((t-t0-0.1)/0.3))
    for j,l in enumerate(line2):
        tl=text_img(l,F(SER,52),(60,60,70)); place(cv,tl,W/2,1070+j*66,1,eo((t-t0-0.35-0.1*j)/0.35))
# ======================= REEL A: Style Index
STYLES=[('ep','Editorial Poster','Jensen Huang story'),('fc','Fight Card','Gemini vs GPT, head to head'),('pt','Paper Trail','The Transformer paper'),('kl','Kinetic List','Claude Code subagents'),('ph','Paper Halftone','Hinton\'s $44M auction')]
SEG=3.3; T0=0.0; AEND=T0+SEG*len(STYLES); ADUR=AEND+4.4
TITLE_A=rich([('5',True),('AI reel styles',False)],F(SANS,104))
SUB_A=text_img('Same Social OS, five looks',F(SANSR,44),(110,110,120))
def frame_a(t):
    cv=BG.copy(); watermark(cv)
    if t<AEND+0.3:
        out=eio((t-AEND)/0.3) if t>AEND else 0; al=1-out
        place(cv,TITLE_A,W/2,250-30*out,1,al*max(0.85,eo(t/0.3))); place(cv,SUB_A,W/2,345,1,al)
        idx=min(len(STYLES)-1,max(0,int((t-T0)/SEG))) if t>=T0 else 0
        # list
        for j,(n,name,_) in enumerate(STYLES):
            on=(j==idx); seen=j<idx
            col=INK if on else ((120,120,130) if seen else (185,185,195))
            num=text_img(f'{j+1})',F(SANS,34),col) if not on else text_img(f'{j+1})',F(SANS,34),gradient=True)
            nm=text_img(name.replace(' ','\n') if False else name,F(SANS if on else SANSR,34),col)
            y=520+j*86; e=1.0 if j==0 else max(0.35,eo((t-0.05-j*0.06)/0.3))
            place(cv,num,70+num.width/2+lerp(-30,0,e),y,1,al*e); place(cv,nm,120+nm.width/2+lerp(-30,0,e)+(8 if on else 0),y,1.0,al*e)
            if on:
                bar=grad(6,56); place(cv,bar,58,y,1,al*e)
        # phone card with clip
        tl=t-T0-idx*SEG; fr=clip(STYLES[idx][0],int(max(0,tl)*30))
        ph=phone(fr,520,924)
        sw=eio(tl/0.35) if idx>0 else 1.0
        place(cv,ph,W-70-300,1030+lerp(60,0,sw)-(0 if idx else 18*math.sin(min(1,t/0.6)*math.pi)),lerp(0.92,1.0,sw)*(1+0.02*math.sin(t*2)),al,lerp(10,0,sw))
        # outgoing card ghost
        if idx>0 and tl<0.3:
            fr2=clip(STYLES[idx-1][0],100); place(cv,phone(fr2,520,924),W-70-300-lerp(0,420,eio(tl/0.3)),1030,lerp(1.0,0.85,eio(tl/0.3)),al*(1-eio(tl/0.3)))
        nm=text_img(STYLES[idx][1],F(SANS,52)); sb=text_img(STYLES[idx][2],F(SANSR,34),(120,120,130))
        place(cv,nm,W-70-300,1545,1,al*(eo(tl/0.3) if idx else 1)); place(cv,sb,W-70-300,1600,1,al*(eo((tl-0.08)/0.3) if idx else 1))
        cp=CTA_A; place(cv,cp,W/2,1690,(1+0.03*math.sin(t*5)),al)
    if t>AEND:
        end_card(cv,t,AEND,'STYLES',['Follow first, then comment.','I\'ll DM you all 5 style prompts.'],[s[0] for s in STYLES])
    return cv.convert('RGB')
CTA_A=cta_pill('STYLES','for all 5 prompts')
# ======================= REEL B: Toggle Flip
PAIRS=[('ep','Jensen Huang story','The Story of Jensen Huang','From dishwasher to NVIDIA CEO'),('pt','The Transformer paper','Attention Is All You Need Explained','The paper behind ChatGPT'),('fc','Gemini vs GPT','Gemini vs GPT Comparison','Which AI model is better?'),('ph','Hinton\'s auction','Geoffrey Hinton Facts','The godfather of AI')]
BSEG=3.6; BT0=0.0; BEND=BT0+BSEG*len(PAIRS); BDUR=BEND+4.0
def plain_card(title,sub,k):
    cw,ch=520,924; im=Image.new('RGB',(cw,ch),(34,52,110)); d=ImageDraw.Draw(im)
    f=F('NimbusSans-Regular.otf',44)
    # word-wrap title
    words=title.split(); lines=[]; cur=''
    for w_ in words:
        if d.textlength(cur+' '+w_,font=f)>cw-80 and cur: lines.append(cur); cur=w_
        else: cur=(cur+' '+w_).strip()
    lines.append(cur)
    y=220
    for l in lines: d.text(((cw-d.textlength(l,font=f))/2,y),l,font=f,fill=(255,255,255)); y+=56
    d.rectangle((60,y+40,cw-60,y+330),fill=(120,130,160)); d.line((60,y+40,cw-60,y+330),fill=(150,160,190),width=3); d.line((cw-60,y+40,60,y+330),fill=(150,160,190),width=3)
    f2=F('NimbusSans-Regular.otf',30); d.text(((cw-d.textlength(sub,font=f2))/2,y+370),sub,font=f2,fill=(220,225,240))
    for j in range(3): d.text((80,y+440+j*46),'•  '+['Early life','Career','Legacy'][j],font=f2,fill=(220,225,240))
    return im
PLAIN={p[0]:plain_card(p[2],p[3],1) for p in PAIRS}
def toggle(on_k):
    w,h=150,80; c=Image.new('RGBA',(w+20,h+20),(0,0,0,0))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),h//2,fill=255)
    off=Image.new('RGBA',(w,h),(214,214,222,255)); on=grad(w,h); bgc=Image.blend(off,on,on_k); bgc.putalpha(m); c.alpha_composite(bgc,(10,10))
    d=ImageDraw.Draw(c); x=10+8+lerp(0,w-h,eio(on_k)); d.ellipse((x,18,x+h-16,10+h-8),fill=(255,255,255,255)); return c
def frame_b(t):
    cv=BG.copy(); watermark(cv)
    if t<BEND+0.3:
        out=eio((t-BEND)/0.3) if t>BEND else 0; al=1-out
        idx=min(len(PAIRS)-1,max(0,int((t-BT0)/BSEG))) if t>=BT0 else 0
        tl=t-BT0-idx*BSEG if t>=BT0 else -1
        flip_t=1.25; ok=eio((tl-flip_t)/0.22) if tl>flip_t else 0
        # header: labels + toggle
        lf=F(SANS,40); l1=text_img('Plain prompt',lf,INK if ok<0.5 else (175,175,185)); l2=text_img('My reel system',lf,(175,175,185)) if ok<0.5 else text_img('My reel system',lf,gradient=True)
        tg=toggle(ok); cy=345
        place(cv,TITLE_B,W/2,215,1,al)
        place(cv,l1,W/2-130-l1.width/2,cy,1,al); place(cv,tg,W/2,cy,1,al); place(cv,l2,W/2+130+l2.width/2,cy,1,al)
        n,topic,_,_=PAIRS[idx]
        plain=phone(PLAIN[n].resize((500,889)),500,889)
        if ok<1:
            sw=eio(tl/0.35) if idx>0 else 1.0
            place(cv,plain,W/2,1000+lerp(60,0,sw),lerp(0.94,1,sw)*(1-0.06*ok),al*(1-ok),lerp(8,0,sw)+6*ok)
        if ok>0:
            fr=clip(n,int(max(0,tl-flip_t)*30)); place(cv,phone(fr,500,889),W/2,1000,lerp(1.08,1.0,back(min(1,(tl-flip_t)/0.4))) if ok<1 or tl-flip_t<0.4 else 1.0,al*ok)
        nm=text_img('Plain AI slideshow' if ok<0.5 else {'ep':'Editorial Poster','pt':'Paper Trail','fc':'Fight Card','ph':'Paper Halftone'}[n],F(SANS,52),INK if ok>=0.5 else (120,120,130))
        place(cv,nm,W/2,1500,1,al*(eo(max(tl,0)/0.3) if idx else 1)); sb=text_img(topic,F(SANSR,34),(120,120,130)); place(cv,sb,W/2,1556,1,al*(eo(max(tl,0)/0.3) if idx else 1))
        place(cv,CTA_B,W/2,1660,(1+0.03*math.sin(t*5)),al)
    if t>BEND:
        end_card(cv,t,BEND,'REEL',['Follow first, then comment.','I\'ll DM you my full reel system.'],[p[0] for p in PAIRS]+['kl','lin'])
    return cv.convert('RGB')
CTA_B=cta_pill('REEL','for the system')
TITLE_B=rich([('Plain AI reel vs',False),('mine',True)],F(SANS,84))
if __name__=='__main__':
    which=sys.argv[1]; mode=sys.argv[2]; fn=frame_a if which=='a' else frame_b; D=ADUR if which=='a' else BDUR
    if mode=='stills':
        ts=[float(x) for x in sys.argv[3].split(',')]; ims=[fn(t).resize((360,640)) for t in ts]
        cols=min(6,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(360*cols,640*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*360,(j//cols)*640))
        sh.save(sys.argv[4],quality=85)
    elif mode=='dur': print(D)
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); od=f'frames_{which}'; os.makedirs(od,exist_ok=True)
        for j in range(a,b): fn(j/FPS).save(f'{od}/f{j:04d}.jpg',quality=92)
