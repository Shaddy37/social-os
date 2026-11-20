# r60 Linus Torvalds, Editorial Poster (Shadab gradient), synced to vo_timing.json
import numpy as np, math, sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from base import *
import render as R
A='assets/'
def load(n): return Image.open(A+n).convert('RGBA')
ISS=load('iss_card.png'); I386=R.RIVA; TUX=load('tux.png'); GITL=load('git.png')
def usenet(nch,hi):
    c,d,p=shadow_card(920,600,fill=(250,250,252,255))
    f=F(MONO,27); fb=F(MONO,31)
    hdr=['From: torvalds@klaava.Helsinki.FI','Newsgroups: comp.os.minix','Date: 25 Aug 91 20:57:08 GMT']
    y=p+36
    for h in hdr: d.text((p+40,y),h,font=f,fill=(140,140,150,255)); y+=40
    d.line((p+40,y+8,p+880,y+8),fill=(225,225,230,255),width=2); y+=34
    body=["Hello everybody out there using minix -","","I'm doing a (free) operating system","(just a hobby, won't be big and","professional like gnu) for 386(486)","AT clones."]
    shown=nch
    for i,l in enumerate(body):
        s=l[:max(0,min(len(l),shown))]; shown-=max(1,len(l))
        if hi and i in (3,4):
            seg = 'just a hobby, won\'t be big and' if i==3 else 'professional'
            j=l.find(seg); x0=p+40+d.textlength(l[:j],font=fb); x1=x0+d.textlength(seg,font=fb)
            g=grad(int(x1-x0)+16,44); g.putalpha(int(60*hi)); c.alpha_composite(g,(int(x0)-8,int(y)-4)); d=ImageDraw.Draw(c)
        d.text((p+40,y),s,font=fb,fill=(30,30,38,255)); y+=56
        if shown<=0: break
    return c
UTOT=sum(max(1,len(l)) for l in ["Hello everybody out there using minix -","","I'm doing a (free) operating system","(just a hobby, won't be big and","professional like gnu) for 386(486)","AT clones."])
def ftp(state):
    c,d,p=shadow_card(820,400,fill=(250,250,252,255))
    d.text((p+40,p+34),'ftp.funet.fi   /pub/OS/',font=F(MONO,30),fill=(120,120,130,255))
    d.line((p+40,p+92,p+780,p+92),fill=(225,225,230,255),width=2)
    fb=F(MONO,46)
    d.text((p+60,p+130),'freax/',font=fb,fill=(60,60,66,255) if state<1 else (170,170,176,255))
    if state>=1:
        w=d.textlength('freax/',font=fb); d.line((p+55,p+160,p+65+w*min(1,state),p+160),fill=(30,30,30,255),width=6)
    if state>=2:
        m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+60,p+230),'linux/',font=fb,fill=int(255*min(1,state-2+0.01) if state<3 else 255))
        g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
        d.text((p+330,p+244),'named by the server admin',font=F(SERIF,32),fill=(120,120,120,255))
    return c
def stat500(k):
    c,d,p=shadow_card(820,470)
    n=int(round(500*k)); txt=f'{n}'
    f=F(SANS,230); tw=d.textlength(txt+' / 500',font=F(SANS,230)) if False else d.textlength(txt,font=f)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+(820-tw)/2,p+30),txt,font=f,fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    ctext(d,p+410,p+300,'of the TOP500 supercomputers',F(SANS,44),(25,25,25,255))
    ctext(d,p+410,p+365,'run Linux. Every list since 2017.',F(SERIF,38),(110,110,110,255))
    return c
def phone():
    c,d,p=shadow_card(360,620,r=54,fill=(28,28,32,255),pad=70)
    d.rounded_rectangle((p+18,p+18,p+342,p+602),40,fill=(246,246,244,255))
    ctext(d,p+180,p+210,'Android',F(SANS,58),(20,20,20,255))
    ctext(d,p+180,p+290,'kernel:',F(MONO,30),(120,120,130,255))
    m=Image.new('L',c.size,0); dm=ImageDraw.Draw(m); f=F(SANS,64); tw=dm.textlength('Linux',font=f); dm.text((p+180-tw/2,p+330),'Linux',font=f,fill=255)
    g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g)
    return c
def notice():
    c,d,p=shadow_card(820,420)
    d.text((p+50,p+44),'BitKeeper',font=F(SANS,80),fill=(20,20,20,255))
    d.text((p+50,p+150),'Free license for Linux: withdrawn',font=F(SERIF,42),fill=(70,70,70,255))
    d.text((p+50,p+210),'April 2005',font=F(SERIF,42),fill=(130,130,130,255))
    d.rounded_rectangle((p+50,p+300,p+770,p+360),30,fill=(238,238,236,255)); d.text((p+80,p+310),'version control  >  none',font=F(MONO,32),fill=(120,120,128,255))
    return c
def days(n):
    c,d,p=shadow_card(820,420)
    ctext(d,p+410,p+40,'writing Git',F(SERIF,40),(120,120,120,255))
    f=F(SANS,190); txt=f'DAY {n}'; tw=d.textlength(txt,font=f)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+(820-tw)/2,p+92),txt,font=f,fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.rounded_rectangle((p+60,p+330,p+760,p+364),17,fill=(236,236,234,255))
    w=int(700*n/10)
    if w>34:
        g=grad(w,34); mm=Image.new('L',(w,34),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,33),17,fill=255); g.putalpha(mm); c.alpha_composite(g,(p+60,p+330))
    return c
def gitcard():
    c,d,p=shadow_card(700,330); lg=GITL.resize((560,int(560*GITL.height/GITL.width))); c.alpha_composite(lg,(p+70,p+(330-lg.height)//2)); return c
def quote():
    c,d,p=shadow_card(860,380,fill=(250,248,240,255))
    f=F(SERIF,50)
    d.text((p+50,p+46),'"I name all my projects',font=f,fill=(30,30,30,255))
    d.text((p+50,p+110),'after myself. First Linux,',font=f,fill=(30,30,30,255))
    d.text((p+50,p+174),'now git."',font=f,fill=(30,30,30,255))
    d.text((p+50,p+270),'Linus Torvalds, 2005',font=F(SANS,34),fill=(120,120,120,255))
    return c
def dictcard():
    c,d,p=shadow_card(820,330)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+50,p+30),'git',font=F(SANS,130),fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.text((p+260,p+80),'(noun, British slang)',font=F(SERIF,40),fill=(120,120,120,255))
    d.text((p+50,p+200),'an annoying, silly person.',font=F(SERIF,50),fill=(40,40,40,255))
    return c
def pct(k):
    c,d,p=shadow_card(820,330)
    d.text((p+50,p+40),'Developers who use Git',font=F(SANS,42),fill=(25,25,25,255))
    d.rounded_rectangle((p+50,p+120,p+770,p+170),25,fill=(236,236,234,255))
    w=int(720*0.93*k)
    if w>50:
        g=grad(w,50); mm=Image.new('L',(w,50),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,49),25,fill=255); g.putalpha(mm); c.alpha_composite(g,(p+50,p+120)); d=ImageDraw.Draw(c)
    d.text((p+50,p+200),'90%+',font=F(SANS,64),fill=(20,20,20,255)); d.text((p+260,p+222),'Stack Overflow Developer Survey',font=F(SERIF,34),fill=(120,120,120,255))
    return c
def signoff():
    c,d,p=shadow_card(900,110,r=20,fill=(250,250,252,255),pad=60)
    d.text((p+30,p+34),'Signed-off-by: Linus Torvalds',font=F(MONO,34),fill=(40,40,48,255)); return c
UNET={}; FTPC={}; S500={}; DAYS={}; PCT={}
PH=phone(); NOTE=notice(); GITC=gitcard(); QUO=quote(); DIC=dictcard(); SIGN=signoff(); NOSTAMP=stamp('NO TOOL')
# ---------- timeline from the VO
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def wt(li,wi,n): w=VL[li]['wt']; return [w[min(wi+j,len(w)-1)] for j in range(n)]
def ln(st,txt,li,wi): return (st,txt,wt(li,wi,len(txt.split(' '))))
def st(i): return VL[i]['start']
LEAD=0.12
SC=[0,1,3,4,7,8,10,11,13,15,16,17,18]
S=[0]+[st(i)-LEAD for i in SC[1:]]+[VT['dur']+1.6]; DUR=S[-1]
LAB=['1991','AUG 25, 1991','HELSINKI','THE NAME','TODAY','IN ORBIT','APRIL 2005','10 DAYS','THE JOKE','TODAY','2026','','']
def B(lines,anchor,align='center'): return Block(lines,anchor,align)
TX=[
 B([ln('s','In 1991, a 21-year-old student',0,0),ln('B','named Linus',0,6),ln('s','posted a message online.',0,8)],(W/2,320)),
 B([ln('s','He said he was making',1,0),ln('s','a free operating system.',1,5),ln('G','Just a hobby.',2,0),ln('c',"Won't be big and professional.",2,3)],(W/2,250)),
 B([ln('s','He built it on his own',3,0),ln('g','386 PC,',3,6),ln('c','at the University of Helsinki.',3,8)],(W/2,280)),
 B([ln('s','He wanted to call it',4,0),ln('b','Freax.',4,5)],(W/2,260)),
 B([ln('s','Today, every single one',7,0),ln('s',"of the world's top 500",7,4),ln('s','supercomputers',7,10),ln('g','runs Linux.',7,11)],(W/2,250)),
 B([ln('s','So does the',8,0),ln('b','International',8,3),ln('b','Space Station.',8,4)],(W/2,250)),
 B([ln('s','Then in 2005, the Linux team',10,0),ln('b','lost the tool',10,8),ln('s','they used to manage their code.',10,11)],(W/2,260)),
 B([ln('s','So Linus wrote his own,',11,0),ln('g','in about 10 days.',11,5)],(W/2,270)),
 B([ln('s','He joked that he names',13,0),ln('s','all his projects',13,5),ln('g','after himself.',13,8)],(W/2,250)),
 B([ln('s','Today, more than',15,0),ln('G','90%',15,3),ln('s','of developers use it.',15,5)],(W/2,300)),
 B([ln('s','35 years later, he still',16,0),ln('b','signs off every',16,5),ln('g','Linux release.',16,8)],(W/2,1190)),
 B([ln('s','Not bad',17,0),ln('G','for a hobby.',17,2)],(70,420),'left'),
 B([ln('s','Send this to the friend',18,0),ln('s','who says their side project',18,5),ln('b','will never',18,10),ln('b','be big.',18,12)],(W/2,520)),
]
TX3b=B([ln('s','The server admin hated that name,',5,0),ln('g','so: Linux.',5,10),ln('B','It stuck.',6,0)],(W/2,1150))
TX5b=B([ln('s','And the Android phone',9,0),ln('g','in your pocket.',9,4)],(W/2,1480))
TX7b=B([ln('s','He called it',12,0),ln('B','Git.',12,3)],(W/2,1330))
HK1=Block([('k','A hobby that',-1)],(W/2,165),gap=0); HK2=Block([('K','runs the world.',-1)],(W/2,232),gap=0)
def frame(t):
    cv=R.BG.copy()
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        if k==0:
            place_bottom(cv,R.HERO,W/2+20,1990,1.0+0.02*t+ds,al*min(1,0.6+t/0.3),bl+lerp(4,0,min(1,t/0.3)))
        if k==1:
            n=int(UTOT*ease_io((t-a-0.15)/2.0)); n=(n//4)*4; hi=ease_out((t-st(2))/0.4) if t>st(2) else 0; key=(n,round(hi,1))
            if key not in UNET: UNET[key]=usenet(*key)
            place(cv,UNET[key],W/2,1180,1.0*lerp(0.9,1.0,e)+ds,al*e,bl+lerp(10,0,e))
        if k==2:
            ee=back((t-a)/0.5); place(cv,I386,W/2,1060,1.15*lerp(0.8,1.0,min(ee,1.1))+ds+0.01*(t-a),al*min(1,(t-a)/0.2),bl)
        if k==3:
            s5=st(5); sv=0
            if t>s5+0.2: sv=min(1,(t-s5-0.2)/0.4)
            if t>VL[5]['wt'][10]: sv=2+min(1,(t-VL[5]['wt'][10])/0.3)
            key=round(sv,1)
            if key not in FTPC: FTPC[key]=ftp(key)
            place(cv,FTPC[key],W/2,820,1.15*lerp(0.9,1.0,e)+ds,al*e,bl+lerp(10,0,e))
            TX3b.draw(cv,t,al,blur=bl)
            if t>st(6):
                ee=back((t-st(6))/0.45); place(cv,TUX,880,1520,0.42*min(ee,1.1)+ds,al*min(1,(t-st(6))/0.15),bl)
        if k==4:
            kk=ease_out((t-a-0.3)/1.6); key=round(kk,2)
            if key not in S500: S500[key]=stat500(key)
            ee=back((t-a)/0.5); place(cv,S500[key],W/2,1230,1.15*lerp(0.85,1.0,min(ee,1.05))+ds,al*min(1,(t-a)/0.2),bl)
        if k==5:
            q=ease_io((t-st(9))/0.5) if t>st(9) else 0
            place(cv,ISS,lerp(W/2,300,q),lerp(950,960,q),lerp(1.12*lerp(0.9,1.0,e),0.66,q)+ds,al*e,bl+lerp(10,0,e))
            if t>st(9):
                ee=back((t-st(9))/0.5); place(cv,PH,820,1000+lerp(200,0,min(ee,1)),0.8+ds,al*min(1,(t-st(9))/0.2),bl)
                TX5b.draw(cv,t,al,blur=bl)
        if k==6:
            ee=back((t-a)/0.5); place(cv,NOTE,W/2,1120+lerp(160,0,min(ee,1)),1.12+ds,al*min(1,(t-a)/0.2),bl)
            tl=VL[10]['wt'][8]
            if t>tl:
                s2=ease_out((t-tl)/0.22); place(cv,NOSTAMP,W/2+170,1330,lerp(1.8,0.8,s2)+ds,al*s2,bl)
        if k==7:
            s12=st(12)
            n=max(1,min(10,1+int(9*ease_io((t-a-0.2)/(s12-a-0.5)))))
            if n not in DAYS: DAYS[n]=days(n)
            q=ease_io((t-s12)/0.3) if t>s12 else 0
            if q<1: place(cv,DAYS[n],W/2,980,1.15*lerp(0.9,1.0,e)*(1-0.3*q)+ds,al*e*(1-q),bl+12*q)
            if t>s12:
                ee=back((t-s12)/0.45); place(cv,GITC,W/2,980,1.2*lerp(0.7,1.0,min(ee,1.1))+ds,al*min(1,(t-s12)/0.15),bl)
                TX7b.draw(cv,t,al,blur=bl)
        if k==8:
            ee=ease_out((t-a-0.3)/0.5); place(cv,QUO,W/2,860,1.12*lerp(0.9,1.0,ee)+ds,al*ee,bl+lerp(8,0,ee))
            if t>st(14):
                ee=back((t-st(14))/0.5); place(cv,DIC,W/2,1360+lerp(160,0,min(ee,1)),1.1+ds,al*min(1,(t-st(14))/0.2),bl)
        if k==9:
            kk=ease_out((t-a-0.4)/1.2); key=round(kk,2)
            if key not in PCT: PCT[key]=pct(key)
            ee=ease_out((t-a)/0.5); place(cv,PCT[key],W/2,1050,1.15*lerp(0.9,1.0,ee)+ds,al*ee,bl)
        if k==10:
            place(cv,R.PORT,W/2,700+lerp(-40,0,e),lerp(1.1,1.0,e)+ds+0.012*(t-a),al*e,bl+lerp(14,0,e))
            if t>VL[16]['wt'][5]:
                ee=ease_out((t-VL[16]['wt'][5])/0.4); place(cv,SIGN,W/2,1560,1.08*lerp(0.9,1.0,ee)+ds,al*ee,bl)
            for (x,y,s0,dl) in ((150,380,24,0.3),(940,900,18,0.6),(900,260,14,0.9)): sparkle(cv,x,y,s0*ease_out((t-a-dl)/0.4),al*ease_out((t-a-dl)/0.4))
        if k==11:
            e2=ease_out((t-a)/0.5); place_bottom(cv,R.FULL,lerp(900,700,e2),1930,1.0+ds+0.02*(t-a),al*e2,bl+lerp(14,0,e2))
        if k==12:
            e2=ease_out((t-a)/0.5); place_bottom(cv,R.HERO,W/2+20,2060,0.8+0.02*(t-a),e2*0.95,lerp(12,0,e2))
        TX[k].draw(cv,t,al,blur=bl,box='Linus' if k==0 else None)
    if t<2.8:
        _,al,_,bl=env(t,0,2.5); HK1.draw(cv,t+0.5,al,blur=bl); HK2.draw(cv,t+0.5,al,blur=bl)
    lab=LAB[min(i,len(LAB)-1)]
    if lab and t>2.5:
        if lab not in YEARS: YEARS[lab]=year_chip(lab)
        a=S[i]; pp=back((t-a)/0.35) if t-a<0.35 else 1
        place(cv,YEARS[lab],W/2,205,0.8+0.2*min(pp,1.05),min(1,(t-max(a,2.5))/0.15+0.3))
    m,col,_=wimg('@shadabdoai','w'); l=Image.new('RGBA',m.size,col+(0,)); l.putalpha(m.point(lambda v:int(v*0.9))); cv.alpha_composite(l,(int(W/2-m.width/2),120))
    g=R.GRAIN[int(t*FPS)%4]; rgb=cv.convert('RGB'); return ImageChops.overlay(rgb,Image.merge('RGB',(g,g,g)))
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
