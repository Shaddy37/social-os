# r68 "10 worlds, one paper plane" (Comment Magnet VO). Intro list + live phone -> zoom into 10 full-screen worlds
# with iris transitions from the plane -> prompt/code outro -> follow+comment+DM flow -> live grid.
import sys, json, math, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
import worlds as WD
from worlds import W,H,F,FM,eo,plane_state
VT=json.load(open('vo_timing.json')); VL=VT['lines']; VDUR=VT['dur']; DUR=VDUR+1.8
def st(i): return VL[i]['start']
def W_(li,wi): w=VL[li]['wt']; return w[min(wi,len(w)-1)]
INK=(17,17,24); G0,G1,G2=(124,58,237),(219,39,119),(249,115,22)
def gcol(f):
    if f<0.5: a,b,q=G0,G1,f*2
    else: a,b,q=G1,G2,(f-0.5)*2
    return tuple(int(a[i]+(b[i]-a[i])*q) for i in range(3))
def grad(w,h):
    a=np.zeros((h,w,4),np.uint8)
    for x in range(w): a[:,x,:3]=gcol(x/max(1,w-1))
    a[:,:,3]=255; return Image.fromarray(a)
def timg(txt,sz,col=INK,font='NimbusSans-Bold.otf'):
    f=F(sz,font); d0=ImageDraw.Draw(Image.new('L',(1,1))); b=d0.textbbox((0,0),txt,font=f)
    w,h=b[2]-b[0]+8,b[3]-b[1]+12; m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((4-b[0],4-b[1]),txt,font=f,fill=255)
    L=grad(w,h) if col=='grad' else Image.new('RGBA',(w,h),col+(255,)); L.putalpha(m); return L
def place(cv,im,cx,cy,sc=1.0,al=1.0):
    if al<=0.01 or sc<=0.01: return
    if abs(sc-1)>0.003: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
    if al<0.999: a=im.split()[3].point(lambda v:int(v*al)); im=im.copy(); im.putalpha(a)
    cv.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def placel(cv,im,x,cy,al=1.0):
    place(cv,im,x+im.width/2,cy,1,al)
_BG=None
def bg():
    global _BG
    if _BG is None:
        b=Image.new('RGBA',(W,H),(248,247,250,255)); d=ImageDraw.Draw(b)
        for x in range(20,W,40):
            for y in range(20,H,40): d.ellipse((x-2,y-2,x+2,y+2),fill=(222,220,230,255))
        _BG=b
    return _BG.copy()
def phone(img,w,radius=46):
    h=int(w*16/9); im=img.convert('RGBA').resize((w,h),Image.BILINEAR)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=radius,fill=255); im.putalpha(m)
    pad=60; cv=Image.new('RGBA',(w+pad*2,h+pad*2),(0,0,0,0))
    sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).rounded_rectangle((pad,pad+18,pad+w,pad+h+18),radius=radius,fill=95)
    cv.putalpha(sh.filter(ImageFilter.GaussianBlur(24))); cv=Image.composite(Image.new('RGBA',cv.size,(20,10,40,255)),Image.new('RGBA',cv.size,(0,0,0,0)),cv.split()[3])
    cv.alpha_composite(im,(pad,pad)); d=ImageDraw.Draw(cv); d.rounded_rectangle((pad,pad,pad+w-1,pad+h-1),radius=radius,outline=(255,255,255,255),width=6)
    return cv
def pill(txt_parts,sz=44,fill=(255,255,255,255),outline='grad',padx=40,pady=22):
    ims=[timg(t,sz,c) for t,c in txt_parts]; gap=14
    w=sum(i.width for i in ims)+gap*(len(ims)-1)+padx*2; h=max(i.height for i in ims)+pady*2
    cv=Image.new('RGBA',(w+12,h+12),(0,0,0,0)); g=grad(w+12,h+12); m=Image.new('L',(w+12,h+12),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w+11,h+11),radius=(h+12)//2,fill=255)
    if outline=='grad': g.putalpha(m); cv.alpha_composite(g)
    ImageDraw.Draw(cv).rounded_rectangle((6,6,w+5,h+5),radius=h//2,fill=fill)
    x=6+padx
    for i in ims: cv.alpha_composite(i,(x,6+(h-i.height)//2)); x+=i.width+gap
    return cv
NAMES=[n for n,_ in WD.WORLDS]
def world(k,t,lt):
    return WD.WORLDS[k][1](t,lt,k).convert('RGBA')
DESC=["Dusty lines, drawn live.","It buzzes on, one tube at a time.","Light pours through every piece.","Every fold catches the light.","Four shades of green, pure nostalgia.","Two inks, a little off, on purpose.","Click, snap, and fly.","All you see is heat.","Every pixel is a thread.","Where every idea starts."]
NAMEW=[1,2,2,1,2,1,2,2,1,3]  # words in the name part of each world line (line 11 has "And")
def TW(k): return st(2) if k==0 else st(2+k)

# ---------- intro ----------
LISTI=[(timg(f'{j+1}',38,INK),timg(f'{j+1}',38,'grad'),timg(NAMES[j],38,INK),timg(NAMES[j],38,(150,148,160))) for j in range(10)]
T10=timg('10',200,'grad'); TA=timg('animation',84); TS_=timg('styles',84)
HOOK=pill([('Wait for number 8.',INK)],46)
CTA=pill([('Follow + comment',INK),('WORLDS','grad')],44)
def intro(t):
    cv=bg(); z0=st(2)-0.6; zp=eo((t-z0)/0.6) if t>z0 else 0
    al=1-zp
    place(cv,T10,70+T10.width/2,250,1,al); placel(cv,TA,300,215,al); placel(cv,TS_,300,300,al)
    place(cv,HOOK,W/2,440,1+0.03*math.sin(t*6),al)
    cur=int(t/0.34)%10 if t<z0 else 0
    for j in range(10):
        a=eo((t-0.15-j*0.12)/0.3)*al; y=600+j*78; n_on,n_g,nm,nm_g=LISTI[j]
        on=(j==cur)
        placel(cv,n_g if on else n_on,70,y,a); placel(cv,nm if on else nm_g,130+(10 if on else 0),y,a)
    # phone with live world teaser -> zoom
    k=cur; wf=world(k,t,1.0); pw=470
    cx=lerp(760,W/2,zp); cy=lerp(1050,H/2,zp); sc=lerp(1.0,W/pw+0.02,zp)
    if zp<0.999:
        ph=phone(wf.convert('RGB').resize((pw,int(pw*16/9))),pw); place(cv,ph,cx,cy,sc,1)
    else: cv=wf
    place(cv,CTA,W/2,1660,1,al)
    return cv
def lerp(a,b,p): return a+(b-a)*p

# ---------- worlds ----------
_DESC={}
def desc_pill(k):
    if k not in _DESC: _DESC[k]=pill([(DESC[k],INK)],42,outline=None,padx=34,pady=18)
    return _DESC[k]
def worlds_part(t):
    k=max(j for j in range(10) if TW(j)<=t+0.15)
    lt=t-TW(k); cur=world(k,t,lt)
    if k>0 and t<TW(k)+0.35:
        p=eo((t-(TW(k)-0.15))/0.5); prev=world(k-1,t,9.0)
        x,y,_=plane_state(t); r=p*2300
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((x-r,y-r,x+r,y+r),fill=255)
        ring=Image.new('L',(W,H),0); ImageDraw.Draw(ring).ellipse((x-r,y-r,x+r,y+r),outline=255,width=int(14*(1-p))+2)
        cur=Image.composite(cur,prev,m); g=grad(W,H); g.putalpha(ring); cur.alpha_composite(g)
    li=2+k; ta=W_(li,NAMEW[k]); a=eo((t-ta)/0.25)
    if a>0: place(cur,desc_pill(k),W/2,1580+20*(1-a),1,a)
    return cur

# ---------- outro A: prompt + code ----------
PROMPT=["Make a 10-second HTML canvas animation.","Style: Pencil Sketch.","Subject: a paper plane.","Loop it, 1080 x 1920."]
CODE=["const c = canvas.getContext('2d');","let t = 0;","function frame(){","  t += 1/30;","  drawPaper(c);","  drawHills(c, t);","  drawPlane(c, t);","  requestAnimationFrame(frame);","}","frame();"]
def editor(lines,shown_chars,w,title,dark=True,hl=None,strike=None,swap=None,fs=None):
    lh=58 if not fs else int(fs*1.6); h=110+lh*len(lines)+30
    cv=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(cv)
    bgc=(24,22,34,255) if dark else (255,255,255,255); d.rounded_rectangle((0,0,w-1,h-1),radius=28,fill=bgc,outline=(70,66,90,255) if dark else (225,222,235,255),width=3)
    for i,c in enumerate(((255,95,86),(255,189,46),(39,201,63))): d.ellipse((30+i*34,30,52+i*34,52),fill=c)
    d.text((150,26),title,font=FM(28),fill=(160,156,180) if dark else (120,118,130))
    f=FM(fs or (32 if dark else 34)); left=shown_chars; y=96
    for i,ln in enumerate(lines):
        n=max(0,min(len(ln),left)); left-=len(ln)
        col=(230,228,240) if dark else INK
        if dark and ln.strip().startswith(('function','const','let')): col=(199,146,234)
        txt=ln[:n]
        d.text((34,y),txt,font=f,fill=col)
        if strike and i==strike[0] and strike[1]>0:
            x0=34+d.textlength(ln[:ln.index('a paper plane')],font=f); x1=x0+d.textlength('a paper plane',font=f)*strike[1]
            d.line((x0,y+22,x1,y+22),fill=(219,39,119),width=5)
        if swap and i==swap[0] and swap[1]>0:
            x0=34+d.textlength(ln,font=f)+18; s='your subject.'[:int(13*swap[1])]
            gm=timg(s,34,'grad',) if s else None
            if gm: cv.alpha_composite(gm,(int(x0),y-4))
        if 0<n<len(ln) or (n==len(ln) and left<=0 and n>0 and i==len(lines)-1):
            cx=34+d.textlength(txt,font=f)+4; d.rectangle((cx,y+2,cx+16,y+40),fill=(249,115,22))
        y+=lh
        if n<len(ln): break
    return cv
T1P=timg('One prompt.',96); T1A=timg('Any subject.',96,'grad')
def outroA(t):
    cv=bg(); t0=st(12); p=eo((t-t0)/0.55)
    # pencil world shrinks into the phone at bottom right
    wf=world(9,t,9.0); pw=380
    if p<1:
        cx=lerp(W/2,860,p); cy=lerp(H/2,1330,p); sc=lerp(W/pw+0.02,1.0,p)
        ph=phone(wf.convert('RGB').resize((pw,int(pw*16/9))),pw); place(cv,ph,cx,cy,sc,1)
    else:
        ph=phone(wf.convert('RGB').resize((pw,int(pw*16/9))),pw); place(cv,ph,860,1330,1,1)
    a=eo((t-t0-0.3)/0.3); place(cv,T1P,W/2,200,1,a); place(cv,T1A,W/2,310,1,eo((t-t0-0.5)/0.3))
    # prompt card types during line 12
    chars=int((t-t0-0.4)*55); tot=sum(len(l) for l in PROMPT)
    s1=min(1,max(0,(t-W_(13,2))/0.35)); s2=min(1,max(0,(t-W_(13,3)-0.2)/0.4))
    pc=editor(PROMPT,chars if t<st(13) else tot,940,'prompt.txt',dark=False,strike=(2,s1),swap=(2,s2))
    place(cv,pc,W/2,400+pc.height/2+60,1,eo((t-t0-0.35)/0.3))
    # code card writes during "builds the whole animation in code"
    tc=W_(13,8)-0.3
    if t>tc:
        cc=editor(CODE,int((t-tc)*70),570,'animation.js',dark=True,fs=26); place(cv,cc,70+cc.width/2,1000+cc.height/2,1,eo((t-tc)/0.3))
    return cv

# ---------- outro B: follow + comment + DM ----------
AV=None
def avatar(sz,col=None):
    m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).ellipse((0,0,sz-1,sz-1),fill=255); g=grad(sz,sz) if col is None else Image.new('RGBA',(sz,sz),col+(255,)); g.putalpha(m); return g
def card(w,h):
    cv=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).rounded_rectangle((30,44,30+w,44+h),radius=34,fill=60)
    s=Image.new('RGBA',cv.size,(30,20,60,255)); s.putalpha(sh.filter(ImageFilter.GaussianBlur(18))); cv.alpha_composite(s)
    ImageDraw.Draw(cv).rounded_rectangle((30,30,30+w,30+h),radius=34,fill=(255,255,255,255)); return cv
def outroB(t):
    cv=bg(); t0=st(14)
    place(cv,timg('Get all 10 prompts',90),W/2,220,1,eo((t-t0)/0.3))
    # follow card
    a=eo((t-t0-0.1)/0.3); c=card(900,170); d=ImageDraw.Draw(c); c.alpha_composite(avatar(110),(60,60))
    c.alpha_composite(timg('shadabdoai',46),(195,70)); c.alpha_composite(timg('10 animation worlds',34,(130,128,140)),(195,130))
    fol=t>W_(14,1)+0.1; bw=230
    if fol: d.rounded_rectangle((900+30-bw-30,85,900+30-30,165),radius=22,fill=(236,234,242)); c.alpha_composite(timg('Following',34,INK),(900-bw+18,104))
    else:
        g=grad(bw,80); m=Image.new('L',(bw,80),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,79),radius=22,fill=255); g.putalpha(m); c.alpha_composite(g,(900-bw,85)); c.alpha_composite(timg('Follow',36,(255,255,255)),(900-bw+50,102))
    pop=1+0.08*math.exp(-((t-W_(14,1)-0.1)*8)**2)
    place(cv,c,W/2,520,pop,a)
    # comment
    tc=W_(14,3); a2=eo((t-tc)/0.3)
    if a2>0:
        c=card(900,200); d=ImageDraw.Draw(c); c.alpha_composite(avatar(90,(180,180,195)),(60,70))
        c.alpha_composite(timg('you',38),(175,66)); c.alpha_composite(timg('just now',30,(150,148,160)),(255,72))
        w_=timg('WORLDS',72,'grad'); c.alpha_composite(w_,(175,120))
        hp=eo((t-tc-0.5)/0.25); 
        if hp>0:
            hs=int(60*(1+0.3*math.exp(-((t-tc-0.6)*6)**2))); hm=Image.new('L',(hs,hs),0); dh=ImageDraw.Draw(hm)
            dh.ellipse((0,0,hs//2+4,hs//2+4),fill=255); dh.ellipse((hs//2-4,0,hs,hs//2+4),fill=255); dh.polygon([(2,hs//3),(hs-2,hs//3),(hs//2,hs)],fill=255)
            hh=Image.new('RGBA',(hs,hs),(237,73,86,255)); hh.putalpha(hm); c.alpha_composite(hh,(820-hs//2,110))
        place(cv,c,W/2,800+30*(1-a2),1,a2)
    # DM
    td=W_(14,6); a3=eo((t-td)/0.3)
    if a3>0:
        c=card(900,420); d=ImageDraw.Draw(c); c.alpha_composite(avatar(80),(60,60))
        c.alpha_composite(timg('shadabdoai',36),(160,58)); c.alpha_composite(timg('Sent! All 10 prompts are in here.',34,(60,58,70)),(160,104))
        d.rounded_rectangle((160,170,870,420),radius=24,fill=(246,244,250),outline=(225,222,235),width=3)
        c.alpha_composite(timg('10-worlds-prompts',34),(190,190))
        for j in range(10):
            if t>td+0.25+j*0.06:
                col=j%2; row=j//2; c.alpha_composite(timg(f'{j+1:02d} {NAMES[j]}',26,(100,98,112),'NimbusSans-Regular.otf'),(190+col*340,245+row*34))
        place(cv,c,W/2,1180+30*(1-a3),1,a3)
    return cv

# ---------- outro C: live grid ----------
TQ=timg('Which world first?',96)
def outroC(t):
    cv=bg(); t0=st(15)
    place(cv,TQ,W/2,220,1,eo((t-t0)/0.3))
    tw,th=186,331; gx=(W-(5*tw+4*12))/2
    for j in range(10):
        a=eo((t-t0-0.05*j)/0.3)
        if a<=0: continue
        wf=world(j,t,9.0).convert('RGB').resize((tw,th),Image.BILINEAR).convert('RGBA')
        m=Image.new('L',(tw,th),0); ImageDraw.Draw(m).rounded_rectangle((0,0,tw-1,th-1),radius=22,fill=255); wf.putalpha(m)
        x=gx+(j%5)*(tw+12); y=430+(j//5)*(th+60)
        cv.alpha_composite(wf,(int(x),int(y+20*(1-a))))
        b=timg(f'{j+1}',30,(255,255,255)); bc=Image.new('RGBA',(52,52),(0,0,0,0)); g=grad(52,52); mm=Image.new('L',(52,52),0); ImageDraw.Draw(mm).ellipse((0,0,51,51),fill=255); g.putalpha(mm); bc.alpha_composite(g); bc.alpha_composite(b,(26-b.width//2,26-b.height//2))
        cv.alpha_composite(bc,(int(x)-10,int(y)-12))
        nm=timg(NAMES[j],24,(90,88,100),'NimbusSans-Regular.otf'); place(cv,nm,x+tw/2,y+th+24,1,a)
    place(cv,CTA,W/2,1340,1+0.03*math.sin(t*6),eo((t-t0-0.4)/0.3))
    place(cv,timg("I'll DM you all 10 prompts.",44,(90,88,100),'NimbusSans-Regular.otf'),W/2,1440,1,eo((t-t0-0.6)/0.3))
    return cv

def frame(t):
    if t<st(2): cv=intro(t)
    elif t<st(12): cv=worlds_part(t)
    elif t<st(14): cv=outroA(t)
    elif t<st(15): cv=outroB(t)
    else: cv=outroC(t)
    cv=cv.convert('RGBA')
    wm=timg('@shadabdoai',30,(255,255,255)) 
    if st(2)<=t<st(12):
        sh=timg('@shadabdoai',30,(0,0,0)); place(cv,sh,W/2+2,118,1,0.35); place(cv,wm,W/2,116,1,0.85)
    else: place(cv,timg('@shadabdoai',30,(150,148,160)),W/2,116,1,1)
    return cv.convert('RGB')

if __name__=='__main__':
    m=sys.argv[1]
    if m=='dur': print(DUR, int(DUR*30))
    elif m=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(x).resize((270,480)) for x in ts]
        cols=min(6,len(ims)); rows=(len(ims)+cols-1)//cols; s=Image.new('RGB',(270*cols,480*rows),'white')
        for j,im in enumerate(ims): s.paste(im,((j%cols)*270,(j//cols)*480))
        s.save(sys.argv[3],quality=85)
    elif m=='frames':
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for i in range(a,b):
            frame(i/30).save(f'frames/f{i:04d}.jpg',quality=90)
