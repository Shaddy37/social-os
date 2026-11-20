# r59 Gemini 4 Neon vs GPT-6.2 Astra. "Fight Card" style: white, two big logos, live scoreboard, round cards. Shadab gradient.
import numpy as np, math, sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from base import *
import render as R
# white canvas with a faint dot grid
bg=Image.new('RGBA',(W,H),(250,250,251,255)); d=ImageDraw.Draw(bg)
for y in range(40,H,56):
    for x in range(28,W,56): d.ellipse((x-2,y-2,x+2,y+2),fill=(226,226,232,255))
BG=bg
def mklogo_gem(sz):
    m=Image.open('gem_mask.png').split()[3].resize((sz,sz),Image.LANCZOS)
    x=np.linspace(0,1,sz)[None,:,None]; y=np.linspace(0,1,sz)[:,None,None]; t=(x*0.6+y*0.4)
    a=np.array([0x47,0x96,0xE3],float); b=np.array([0x91,0x77,0xC7],float); c=np.array([0xCA,0x66,0x73],float)
    col=np.where(t<0.5,a+(b-a)*(t/0.5),b+(c-b)*((t-0.5)/0.5)); im=Image.fromarray(col.clip(0,255).astype(np.uint8),'RGB').convert('RGBA'); im.putalpha(m); return im
def mklogo_oai(sz):
    g=Image.open('oai_av.png').convert('L'); m=g.point(lambda v:255 if v<128 else 0).filter(ImageFilter.GaussianBlur(0.6))
    bb=m.getbbox(); m=m.crop(bb).resize((sz,sz),Image.LANCZOS); im=Image.new('RGBA',(sz,sz),(12,12,12,255)); im.putalpha(m); return im
GEM={s:mklogo_gem(s) for s in (60,96,300)}; OAI={s:mklogo_oai(s) for s in (60,96,300)}
STY.update({'n':(SANS,58,(40,40,46)),'N':(SANS,92,INK),'h':(SANS,64,INK)})
NAME={'neon':'Gemini 4 Neon','astra':'GPT-6.2 Astra'}; LOGO={'neon':GEM,'astra':OAI}
def gtext(c,xy,txt,f):
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text(xy,txt,font=f,fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g)
def rows_card(title,rows,src):
    # rows: (who, value_text, frac 0..1, win bool)
    h=150+len(rows)*130; c,d,p=shadow_card(940,h)
    d.text((p+44,p+36),title,font=F(SANS,40),fill=(30,30,34,255))
    y=p+120
    for who,val,fr,win in rows:
        c.alpha_composite(LOGO[who][60],(p+44,y)); d=ImageDraw.Draw(c)
        d.text((p+122,y+10),NAME[who],font=F(SANS,34),fill=(60,60,66,255))
        d.rounded_rectangle((p+44,y+76,p+700,y+106),15,fill=(238,238,241,255))
        w=int(656*max(0,min(1,fr)))
        if w>30:
            if win: g=grad(w,30)
            else: g=Image.new('RGBA',(w,30),(150,150,158,255))
            mm=Image.new('L',(w,30),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,29),15,fill=255); g.putalpha(mm); c.alpha_composite(g,(p+44,y+76)); d=ImageDraw.Draw(c)
        if fr>0.02:
            f=F(SANS,58)
            if win: gtext(c,(p+724,y+44),val,f); d=ImageDraw.Draw(c)
            else: d.text((p+724,y+44),val,font=f,fill=(120,120,128,255))
        y+=130
    d.text((p+44,p+h-44),src,font=F(SERIF,26),fill=(150,150,156,255))
    return c
def price_tag(who,val,sub,k,win):
    c,d,p=shadow_card(420,420,fill=(255,255,255,255),pad=70)
    c.alpha_composite(LOGO[who][96],(p+162,p+34)); d=ImageDraw.Draw(c)
    ctext(d,p+210,p+140,NAME[who],F(SANS,34),(60,60,66,255))
    if k>0:
        f=F(SANS,150); tw=d.textlength(val,font=f)
        if win: gtext(c,(p+210-tw/2,p+190),val,f); d=ImageDraw.Draw(c)
        else: d.text((p+210-tw/2,p+190),val,font=f,fill=(30,30,34,255))
    ctext(d,p+210,p+360,sub,F(SERIF,30),(130,130,136,255))
    return c
def tower(who,val,frac,win):
    Hh=760; c,d,p=shadow_card(360,Hh,pad=60)
    bh=int(560*frac); x0=p+90; x1=p+270; yb=p+Hh-150
    if bh>8:
        if win: g=grad(x1-x0,bh)
        else: g=Image.new('RGBA',(x1-x0,bh),(160,160,168,255))
        mm=Image.new('L',(x1-x0,bh),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,x1-x0-1,bh-1),16,fill=255); g.putalpha(mm); c.alpha_composite(g,(x0,yb-bh)); d=ImageDraw.Draw(c)
        ctext(d,p+180,yb-bh-70,val,F(SANS,56),(20,20,24,255))
    c.alpha_composite(LOGO[who][60],(p+150,yb+22)); d=ImageDraw.Draw(c); ctext(d,p+180,yb+92,NAME[who],F(SANS,28),(80,80,86,255))
    return c
def verdict(task,who):
    c,d,p=shadow_card(940,230)
    d.text((p+44,p+44),task,font=F(SANS,46),fill=(25,25,30,255))
    d.text((p+44,p+120),'use',font=F(SERIF,40),fill=(130,130,136,255))
    c.alpha_composite(LOGO[who][60],(p+130,p+116)); d=ImageDraw.Draw(c); gtext(c,(p+206,p+112),NAME[who],F(SANS,56))
    return c
def rule_card():
    c,d,p=shadow_card(940,420)
    ctext(d,p+470,p+44,'Before you switch models,',F(SERIF,48),(60,60,66,255))
    f=F(SANS,96); t1='check the cost'; t2='per task.'
    for i,tt in enumerate((t1,t2)):
        tw=d.textlength(tt,font=f); gtext(c,(p+470-tw/2,p+120+i*110),tt,f); d=ImageDraw.Draw(c)
    return c
def score_card(a,n):
    c,d,p=shadow_card(940,180)
    c.alpha_composite(OAI[60],(p+60,p+60)); d=ImageDraw.Draw(c); d.text((p+140,p+62),f'Astra {a}',font=F(SANS,56),fill=(20,20,24,255))
    c.alpha_composite(GEM[60],(p+520,p+60)); d=ImageDraw.Draw(c); d.text((p+600,p+62),f'Neon {n}',font=F(SANS,56),fill=(20,20,24,255))
    return c
CACHE={}
def cached(key,fn):
    if key not in CACHE: CACHE[key]=fn()
    return CACHE[key]
# ---------- timeline
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def wt(li,wi,n): w=VL[li]['wt']; return [w[min(wi+j,len(w)-1)] for j in range(n)]
def W_(li,wi): return VL[li]['wt'][min(wi,len(VL[li]['wt'])-1)]
def ln(st,txt,li,wi): return (st,txt,wt(li,wi,len(txt.split(' '))))
def st(i): return VL[i]['start']
LEAD=0.12
SC=[0,3,7,11,15,17,21,24,27,28]
S=[0]+[st(i)-LEAD for i in SC[1:]]+[VT['dur']+1.5]; DUR=S[-1]
LAB=['','ROUND 1 · BRAINS','ROUND 2 · PRICE','THE TWIST','THE REAL BILL','ROUND 3 · SPEED','ROUND 4 · SPECIALIST','MY PICK','THE RULE','']
def B(lines,anchor,align='center'): return Block(lines,anchor,align)
CAP={  # scene: [(block, until_time or None)]
 0:[(B([ln('n','Google and OpenAI just dropped',0,0),ln('n','new AI models,',0,5),ln('g','one day apart.',0,8)],(W/2,1240)),st(2)-0.05),
    (B([ln('N','So which one',2,0),ln('N','should you use?',2,3)],(W/2,1260)),None)],
 1:[(B([ln('n','Artificial Analysis',4,2),ln('n','Intelligence Index',4,4)],(W/2,520)),st(6)-0.05),(B([ln('N','Basically a tie.',6,0)],(W/2,560)),None)],
 2:[(B([ln('n','Price per million',8,4),ln('n','input tokens',8,6)],(W/2,520)),st(10)-0.05),(B([ln('n','So Neon looks',10,0),ln('g','3x cheaper.',10,3)],(W/2,520)),None)],
 3:[(B([ln('G',"But here's the twist.",11,0)],(W/2,560)),st(12)-0.05),(B([ln('N','Neon thinks',12,0),ln('N','a lot more.',12,2)],(W/2,500)),None)],
 4:[(B([ln('n','So the real bill',15,0),ln('g','per task?',15,4)],(W/2,520)),None)],
 5:[(B([ln('N','Neon types 2x faster.',18,0)],(W/2,560)),st(19)-0.05),(B([ln('n','But Astra',19,0),ln('g','finishes first.',19,4)],(W/2,520)),None)],
 6:[(B([ln('n','On legal work,',22,0),ln('g','Neon wins.',22,3)],(W/2,520)),None)],
 7:[(B([ln('N','My pick.',24,2)],(W/2,560)),None)],
 8:[],
 9:[(B([ln('n','Send this to the friend',28,0),ln('n','who picks AI models',28,5),ln('N','by price per token.',28,9)],(W/2,820)),None)],
}
HK=Block([('h','The cheaper AI',-1),('K','costs more.',-1)],(W/2,300),gap=0)
# score timeline
EV=[(W_(10,1),'neon',+1),(W_(16,0),'neon',-1),(W_(16,0),'astra',+1),(st(19),'astra',+1),(W_(22,3),'neon',+1)]
def score(t):
    s={'neon':0,'astra':0}; last={'neon':-9,'astra':-9}
    for tt,w,dv in EV:
        if t>=tt: s[w]+=dv; last[w]=tt
    return s,last
def header(cv,t):
    # intro (big) -> bar (top) at S[1]
    q=ease_io((t-S[1]+0.2)/0.6)
    for who,side in (('astra',-1),('neon',1)):
        bx=W/2+side*270; by=860; tx=W/2+side*270; ty=None
        sz_big=300; sz_bar=96
        cx=lerp(bx,W/2+side*330,q); cy=lerp(by,330,q); sc=lerp(1.0,96/300,q)
        if t<S[1]+0.4:
            e=back((t-(0.15 if who=='astra' else 0.35))/0.5); off=lerp(side*700,0,min(1,e))
            if e<=0: continue
            place(cv,LOGO[who][300],cx+off*(1-q),cy,sc*min(1.05,max(0.01,e)),1)
        else: place(cv,LOGO[who][96],cx,cy,1,1)
        # name
        f=F(SANS,int(lerp(48,30,q))); nm=NAME[who]
        if t>W_(1,0 if who=='neon' else 4)-0.05 or q>0:
            a2=min(1,max(q,(t-W_(1,0 if who=='neon' else 4))/0.3))
            m,col,_=wimg(nm,'n'); L=Image.new('RGBA',m.size,(30,30,34,0)); L.putalpha(m.point(lambda v:int(v*a2)))
            ny=lerp(by+200,330+62,q); s2=lerp(0.85,0.52,q); place(cv,L,cx,ny,s2,1)
        if q>0.5:
            s,last=score(t); val=str(s[who]); pop=back((t-last[who])/0.4) if t-last[who]<0.4 else 1
            m,col,_=wimg(val,'N'); g=grad(m.width,m.height); g.putalpha(m); place(cv,g,W/2+side*130,330,0.8*min(1.1,max(0.6,pop)),min(1,(q-0.5)*2))
    # VS
    if t<S[1]+0.5:
        e=back((t-0.55)/0.4)
        if e>0:
            m,col,_=wimg('VS','N'); g=grad(m.width,m.height); g.putalpha(m); place(cv,g,W/2,lerp(860,330,q),min(1.1,e)*lerp(1.0,0.5,q),1)
    else:
        m,col,_=wimg('VS','n'); L=Image.new('RGBA',m.size,(160,160,168,0)); L.putalpha(m); place(cv,L,W/2,330,0.6,1)
    if t<S[1]+0.4:
        for who,side,lab in (('astra',-1,'Nov 17'),('neon',1,'Nov 18')):
            a2=min(1,max(0,(t-1.0)/0.3))*(1-q)
            if a2>0:
                m,col,_=wimg(lab,'c'); L=Image.new('RGBA',m.size,(120,120,126,0)); L.putalpha(m.point(lambda v:int(v*a2))); place(cv,L,W/2+side*270,1120,1,1)
def frame(t):
    cv=BG.copy()
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        if k==1:
            fa=ease_out((t-W_(4,8)+0.1)/0.6); fn=ease_out((t-W_(5,2)+0.1)/0.6)
            key=('r1',round(fa,2),round(fn,2))
            cc=cached(key,lambda:rows_card('Intelligence Index (higher is smarter)',[('astra','62',0.62/0.7*fa,True),('neon','61',0.61/0.7*fn,False)],'Artificial Analysis, Nov 2026'))
            place(cv,cc,W/2,1060,lerp(0.9,1.0,e)+ds,al*e,bl+lerp(10,0,e))
            if t>st(6):
                s2=ease_out((t-st(6))/0.22); cv2=cached('tie',lambda:stamp('TIE')); place(cv,cv2,W/2+250,1290,lerp(1.8,1.0,s2)+ds,al*s2,bl)
        if k==2:
            for who,val,sub,tt,x in (('neon','$3','per 1M input tokens',W_(8,2),290),('astra','$8','per 1M input tokens',W_(9,2),790)):
                kk=1 if t>tt else 0; win=(who=='neon' and t>st(10))
                cc=cached(('pt',who,kk,win),lambda:price_tag(who,val,sub,kk,win))
                ee=back((t-a-(0 if who=='neon' else 0.15))/0.5); place(cv,cc,x,1050+lerp(200,0,min(ee,1)),0.95+ds+(0.05*ease_out((t-st(10))/0.3) if win else 0),al*min(1,max(0,(t-a)/0.2)),bl)
            if t>st(8)+0.6:
                m,col,_=wimg('output: $15 vs $40','c'); L=Image.new('RGBA',m.size,(130,130,136,0)); L.putalpha(m.point(lambda v:int(v*al))); place(cv,L,W/2,1360,1,1)
        if k==3:
            fN=ease_out((t-W_(13,6))/0.9); fA=ease_out((t-W_(14,2))/0.6)
            for who,val,fr,x,ff in (('neon','283M',1.0,330,fN),('astra','66M',66/283,750,fA)):
                cc=cached(('tw',who,round(ff,2)),lambda:tower(who,val,fr*ff,who=='neon'))
                ee=ease_out((t-W_(13,0))/0.5)
                if t>W_(13,0)-0.2: place(cv,cc,x,1200,lerp(0.9,1.0,ee)+ds,al*ee,bl)
            if t>W_(13,0)+0.2:
                m,col,_=wimg('tokens used to run the full test','c'); L=Image.new('RGBA',m.size,(120,120,126,0)); L.putalpha(m.point(lambda v:int(v*al))); place(cv,L,W/2,1660,1,1)
        if k==4:
            for who,val,tt,x,win in (('astra','$4.00',W_(16,1),290,True),('neon','$6.44',W_(16,3),790,False)):
                kk=1 if t>tt else 0; cc=cached(('bill',who,kk),lambda:price_tag(who,val,'per task',kk,win))
                ee=back((t-a-(0 if who=='astra' else 0.15))/0.5); place(cv,cc,x,1050+lerp(200,0,min(ee,1)),0.95+ds,al*min(1,max(0,(t-a)/0.2)),bl)
            m,col,_=wimg('Artificial Analysis, cost to run its full test','c'); L=Image.new('RGBA',m.size,(130,130,136,0)); L.putalpha(m.point(lambda v:int(v*al*e))); place(cv,L,W/2,1360,1,1)
        if k==5:
            f1=ease_out((t-W_(18,2))/0.6); f2=ease_out((t-W_(20,1))/0.6)
            c1=cached(('sp',round(f1,2)),lambda:rows_card('Output speed (tokens per second)',[('neon','110',f1*110/120,True),('astra','50',f1*50/120,False)],'Artificial Analysis'))
            place(cv,c1,W/2,880,lerp(0.9,1.0,e)*0.92+ds,al*e,bl)
            if t>st(19)-0.1:
                ee=ease_out((t-st(19)+0.1)/0.5)
                c2=cached(('tm',round(f2,2)),lambda:rows_card('Time to finish a task (minutes, lower wins)',[('astra','13.8',f2*13.8/24,True),('neon','21.5',f2*21.5/24,False)],'Artificial Analysis'))
                place(cv,c2,W/2,1390,lerp(0.9,1.0,ee)*0.92+ds,al*ee,bl)
        if k==6:
            f1=ease_out((t-W_(22,5))/0.6); f2=ease_out((t-st(23))/0.6)
            c1=cached(('lg',round(f1,2)),lambda:rows_card('Legal (Artificial Analysis)',[('neon','64',f1*0.64/0.7,True),('astra','59',f1*0.59/0.7,False)],'higher is better'))
            place(cv,c1,W/2,900,lerp(0.9,1.0,e)*0.92+ds,al*e,bl)
            if t>st(23)-0.1:
                ee=ease_out((t-st(23)+0.1)/0.4)
                c2=cached(('fn',round(f2,2)),lambda:rows_card('Finance & Accounting',[('neon','65',f2*0.65/0.7,True),('astra','61',f2*0.61/0.7,False)],'higher is better'))
                place(cv,c2,W/2,1400,lerp(0.9,1.0,ee)*0.92+ds,al*ee,bl)
        if k==7:
            for j,(tt,task,who,y) in enumerate(((st(25),'Coding and everyday agent work','astra',900),(st(26),'Contracts and spreadsheets','neon',1200))):
                if t>tt-0.1:
                    ee=back((t-tt+0.1)/0.45); cc=cached(('vd',j),lambda:verdict(task,who)); place(cv,cc,W/2+lerp(400,0,min(ee,1)),y,0.95+ds,al*min(1,(t-tt+0.1)/0.2),bl)
        if k==8:
            ee=back((t-a)/0.5); cc=cached('rule',rule_card); place(cv,cc,W/2,900,lerp(0.8,1.0,min(ee,1.05))+ds,al*min(1,(t-a)/0.2),bl)
            e2=ease_out((t-a-0.6)/0.4); s,_=score(t); sc_=cached(('sc',s['astra'],s['neon']),lambda:score_card(s['astra'],s['neon'])); place(cv,sc_,W/2,1300,lerp(0.9,1.0,e2)+ds,al*e2,bl)
        if k==9:
            s,_=score(t); sc_=cached(('sc',s['astra'],s['neon']),lambda:score_card(s['astra'],s['neon'])); place(cv,sc_,W/2,1250,1.0,e*1,0)
        for blk,until in CAP.get(k,[]):
            if until is None or t<until+0.25:
                a2=al*(1 if until is None or t<until else 1-ease_io((t-until)/0.25))
                blk.draw(cv,t,a2,blur=bl+(0 if until is None or t<until else 10*ease_io((t-until)/0.25)))
    header(cv,t)
    if t<2.9:
        _,al,_,bl=env(t,0,2.6); HK.draw(cv,t+0.5,al,blur=bl)
    lab=LAB[min(i,len(LAB)-1)]
    if lab:
        if lab not in YEARS: YEARS[lab]=year_chip(lab)
        a=S[i]; pp=back((t-a)/0.35) if t-a<0.35 else 1
        place(cv,YEARS[lab],W/2,215,0.8+0.2*min(pp,1.05),min(1,(t-a)/0.15+0.3))
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),120))
    return cv.convert('RGB')
YEARS={}
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(t).resize((300,533)) for t in ts]
        cols=min(8,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(300*cols,533*rows),'white')
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*300,(j//cols)*533))
        sh.save(sys.argv[3],quality=85)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for j in range(a,b): frame(j/FPS).save(f'frames/f{j:04d}.jpg',quality=92)
