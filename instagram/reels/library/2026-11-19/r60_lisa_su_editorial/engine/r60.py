import json, sys, os, math
import numpy as np
from core import *
STY['q']=(SANS,92,INK)
import props as P
M=np.array(json.load(open('../au/r60_map.json')))
def N(t): return float(np.interp(t,M[:,1],M[:,0]))
# phrases (orig times) -> words evenly spread
PH=[(0.25,4.08,"In 2014, she took over a chip company worth just $2 billion."),(4.43,6.17,"Her mentors told her not to take the job."),(6.65,7.51,"She took it anyway."),
(7.92,9.81,"The stock was under $3."),(9.90,12.96,"Its rival, Intel, was worth 90 times more."),(13.17,15.73,"So she bet big on one new chip design."),(16.41,16.83,"Zen."),
(17.52,20.38,"Today, her chips power the PlayStation and the Xbox."),(20.51,22.75,"In 2022, AMD passed Intel."),(23.36,24.24,"And her biggest rival?"),(24.62,28.28,"Her own cousin, Jensen Huang, the man who built Nvidia."),
(28.96,34.47,"This September, AMD became the first company led by a woman to be worth $1 trillion."),(35.05,35.45,"Her name?"),(35.98,36.67,"Lisa Su."),(37.29,39.51,"Send this to the friend who's scared to take the hard job.")]
VL=[]
for a,b,txt in PH:
    w=txt.split(); L=np.array([len(x)+1 for x in w],float); cum=np.concatenate([[0],np.cumsum(L)[:-1]])/L.sum()
    VL.append({'start':N(a),'end':N(b),'wt':[N(a+(b-a)*c) for c in cum]})
def wt(li,wi,n): w=VL[li]['wt']; return [w[min(wi+j,len(w)-1)] for j in range(n)]
def ln(st,txt,li,wi): return (st,txt,wt(li,wi,len(txt.split(' '))))
LEAD=0.12
SC=[0,1,3,4,5,7,8,9,11,12,14]
S=[0]+[VL[i]['start']-LEAD for i in SC[1:]]+[N(39.51)+1.4]
DUR=S[-1]
LAB=['2014','2014','OCT 2014','2014','2017','TODAY','2022','FAMILY','SEPT 2026','','']
STY['q']=(SANS,92,INK)
class TCard:
    """words reveal on a white card that slides in, tilts and floats"""
    def __init__(s,lines,pos,side=1,align='center',pad=44,rest=1.5,dark=False):
        s.lines=lines; s.pos=pos; s.side=side; s.rest=rest*side; s.dark=dark
        tmp=Block(lines,(0,0),align); wmax=max(w for _,w,_ in tmp.items)
        s.cw=int(wmax+2*pad); s.ch=int(tmp.height+2*pad-10)
        s.blk=Block(lines,(s.cw/2+60 if align=='center' else pad+60, pad-8+60),align)
        c,d,p=shadow_card(s.cw,s.ch,r=28,pad=60,op=80); s.card=c
        s.t0=min(min(x) if isinstance(x,list) else x for _,_,x in lines)
    def draw(s,cv,t,al=1,ds=0,bl=0,box=None):
        e=back((t-s.t0+0.35)/0.55); ef=ease_out((t-s.t0+0.35)/0.45)
        if ef<=0: return
        L=s.card.copy(); s.blk.draw(L,t,1.0,0,box)
        ang=lerp(9*s.side,s.rest,min(e,1.08))+0.6*math.sin(t*1.3+s.side)
        im=L.rotate(ang,resample=Image.BICUBIC,expand=True)
        x=s.pos[0]+lerp(420*s.side,0,ef); y=s.pos[1]+lerp(60,0,ef)+6*math.sin(t*1.7+s.side)
        place(cv,im,x,y,lerp(0.9,1.0,min(e,1.05))+ds,al*min(1,ef*1.4),bl)
T=TCard
TX=[
 T([ln('s','In 2014, she took over',0,0),ln('s','a chip company worth just',0,5),ln('b','$2 billion.',0,10)],(540,720),-1),
 T([ln('s','Her mentors said',1,0),ln('q',"don't take",1,3),ln('q','the job.',1,7),ln('s','She took it',2,0),ln('g','anyway.',2,3)],(740,560),1,'left'),
 T([ln('s','The stock was',3,0),ln('b','under $3.',3,3)],(540,385),-1),
 T([ln('s','Its rival, Intel, was worth',4,0),ln('g','90 times more.',4,5)],(540,385),1),
 T([ln('s','So she bet big on',5,0),ln('b','one new chip.',5,5),ln('G','Zen.',6,0)],(540,385),-1),
 T([ln('s','Today her chips power the',7,0),ln('b','PlayStation',7,5),ln('b','and the Xbox.',7,6)],(420,520),1,'left'),
 T([ln('s','In 2022, AMD',8,0),ln('g','passed Intel.',8,3)],(540,385),-1),
 T([ln('s','And her biggest rival?',9,0),ln('b','Her own cousin.',10,0),ln('g','Jensen Huang.',10,3)],(540,385),1),
 T([ln('s','The first company led by a woman',11,5),ln('s','to be worth',11,12),ln('G','$1 trillion.',11,15)],(540,385),-1),
 T([ln('b','Her name?',12,0),ln('G','Lisa Su.',13,0)],(540,420),1),
 T([ln('s','Send this to the friend',14,0),ln('s',"who's scared to take",14,5),ln('b','the hard job.',14,9)],(540,640),-1),
]
TX[0].t0=1.0
CAPRY=Block([('c','Zen shipped as Ryzen, 2017.',VL[6]['start']+0.2)],(W/2,1480),gap=0.06)
CAPJ=Block([('c','First cousins, once removed:',VL[10]['wt'][4]),('c',"her grandfather is his mother's brother.",VL[10]['wt'][6])],(W/2,1520),gap=0.05)
def L(n): return Image.open('assets/'+n).convert('RGBA')
def fit_h(im,h): return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
HERO=fit_h(L('hero.png'),1120); FULL=fit_h(L('full.png'),1150); RYZ=L('ryzen_card.png'); PS5=L('ps5_card.png'); JEN=L('jensen_card.png'); PPH=Image.open('assets/paper_photo.png').convert('RGB')
def newspaper():
    w,h=780,1000; p=Image.new('RGBA',(w,h),(246,244,238,255)); d=ImageDraw.Draw(p)
    f=F(SERIFB,78); t='BREAKING NEWS'; d.text(((w-d.textlength(t,font=f))/2,26),t,font=f,fill=(20,20,20,255))
    d.line((30,140,w-30,140),fill=(20,20,20,255),width=4); d.line((30,150,w-30,150),fill=(20,20,20,255),width=1)
    f=F(SERIF,24); d.text((32,160),'SEPTEMBER 2026',font=f,fill=(60,60,60,255)); t='MARKETS EDITION'; d.text((w-32-d.textlength(t,font=f),160),t,font=f,fill=(60,60,60,255)); d.line((30,196,w-30,196),fill=(20,20,20,255),width=1)
    f=F(SANS,64); d.text((32,214),'AMD HITS',font=f,fill=(17,17,17,255)); d.text((32,284),'$1 TRILLION',font=f,fill=(17,17,17,255))
    f=F(SERIF,30); d.text((34,362),'The first woman-led company to get there.',font=f,fill=(70,70,70,255))
    ph=PPH.resize((470,407),Image.LANCZOS); p.paste(ph,(32,414)); d.rectangle((32,414,502,821),outline=(30,30,30,255),width=2)
    f=F(SERIF,22); d.text((32,829),'Lisa Su. Photo: Gene Wang, CC BY 2.0',font=f,fill=(90,90,90,255))
    r=np.random.default_rng(5)
    def col(x0,x1,y0,y1):
        y=y0
        while y<y1:
            Ll=x1-x0 if r.random()>0.15 else (x1-x0)*r.uniform(.4,.8); d.line((x0,y,x0+Ll,y),fill=(165,165,160,255),width=6); y+=17
    col(526,w-32,414,821); col(32,w//2-14,870,h-30); col(w//2+14,w-32,870,h-30); return p
PAPER=newspaper(); STAMP=stamp('$1 TRILLION',86)
PSL=P.svg_png('assets/playstation.svg',140,'#111111')
def placeR(cv,im,cx,cy,sc=1.0,al=1.0,bl=0,ang=0.0):
    if abs(ang)>0.05: im=im.rotate(ang,resample=Image.BICUBIC,expand=True)
    place(cv,im,cx,cy,sc,al,bl)
STOCK={}; SCALE={}; BARS={}; YEARS={}
def pill(cv,t,sc,al):
    if al<=0.01: return
    m,col,_=wimg('WHO IS SHE?  NAME AT THE END','p'); w,h=m.width+90,m.height+26; Lp=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(Lp)
    d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=(228,228,226,240),outline=(200,200,198,255),width=2); pr=0.5+0.5*math.sin(t*6); r=9+3*pr
    g=grad(2*int(r)+2,2*int(r)+2); mm=Image.new('L',g.size,0); ImageDraw.Draw(mm).ellipse((0,0,g.width-1,g.height-1),fill=255); g.putalpha(mm); Lp.alpha_composite(g,(int(30-r),int(h/2-r)))
    tl=Image.new('RGBA',m.size,col+(0,)); tl.putalpha(m); Lp.alpha_composite(tl,(58,13)); place(cv,Lp,W/2,1560,sc,al)
def frame(t):
    cv=BG.copy()
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        if k==2:
            arc(cv,t,a,b); ee=back((t-a-0.05)/0.5); kk=round(ease_out((t-a-0.15)/1.4),2); pr=round(lerp(3.35,2.80,kk),2)
            key=(kk,pr)
            if key not in STOCK: STOCK[key]=P.stock_card(pr,max(0.08,kk))
            placeR(cv,STOCK[key],W/2,1060+lerp(240,0,min(ee,1.2))+8*math.sin(t*1.6),0.95+0.05*min(ee,1)+ds,al*min(1,ease_out((t-a)/0.25)),bl,lerp(-8,-1.5,min(ee,1))+0.8*math.sin(t*1.2))
        if k==3:
            tp=round(ease_out((t-a-0.5)/0.9),2)
            if tp not in SCALE: SCALE[tp]=P.scale(tp)
            ee=back((t-a)/0.5); placeR(cv,SCALE[tp],W/2,1080+lerp(200,0,min(ee,1))+6*math.sin(t*1.4),0.95+ds,al*min(1,(t-a)/0.2),bl,1.2*math.sin(t*2.0))
        if k==4:
            placeR(cv,RYZ,W/2,1020+8*math.sin(t*1.5),lerp(0.7,0.95,min(back((t-a)/0.6),1.05))+ds+0.015*(t-a),al*e,bl+lerp(12,0,e),lerp(14,2,e)+1.0*math.sin(t*1.1))
            if t>VL[6]['start']: CAPRY.draw(cv,t,al,blur=bl)
        if k==5:
            ee=ease_out((t-a-0.05)/0.45); q=ease_io((t-VL[7]['wt'][5])/0.5)
            placeR(cv,PS5,lerp(W/2,250,q),lerp(1100,1060,q)+6*math.sin(t*1.5),lerp(lerp(0.85,1.0,ee),0.62,q)+ds,al*ee,bl,lerp(lerp(-12,-2,ee),-6,q))
            e2=ease_out((t-VL[7]['wt'][5]-0.1)/0.55); place_bottom(cv,FULL,lerp(1060,780,e2),1960,0.95+ds+0.02*(t-a),al*e2,bl+lerp(14,0,e2))
            e3=ease_out((t-VL[7]['wt'][7]-0.05)/0.4)
            if e3>0: place(cv,PSL,250,1380,0.8+0.2*e3,al*e3,bl)
        if k==6:
            kk=round(ease_io((t-a-0.4)/1.6),2)
            if kk not in BARS: BARS[kk]=P.bars(kk)
            ee=back((t-a)/0.5); placeR(cv,BARS[kk],W/2+lerp(-420,0,ease_out((t-a)/0.45)),1060+6*math.sin(t*1.6),lerp(0.9,1.0,min(ee,1.04))+ds,al*min(1,ease_out((t-a)/0.3)),bl,lerp(8,1,min(ee,1)))
        if k==7:
            ee=ease_out((t-VL[10]['wt'][3]+0.2)/0.5)
            placeR(cv,JEN,W/2,1040+lerp(-40,0,ee)+6*math.sin(t*1.4),lerp(1.12,1.0,ee)+ds+0.015*(t-a),al*ee,bl+lerp(16,0,ee),lerp(-10,2,ee)+0.8*math.sin(t*1.2))
            for (x,y,s0,dl) in ((170,620,26,0.3),(930,1180,20,0.6),(880,560,16,0.9),(200,1260,14,1.1)):
                tt=t-VL[10]['wt'][3]; sparkle(cv,x,y,s0*ease_out((tt-dl)/0.4),al*ease_out((tt-dl)/0.4))
            if t>VL[10]['wt'][4]: CAPJ.draw(cv,t,al,blur=bl)
        if k==8:
            ee=ease_out((t-a)/0.7); im=tilt(PAPER,lerp(1.0,0.35,ee)); place(cv,im,W/2,lerp(1500,1060,ee),lerp(0.75,0.9,ee)+0.03*(t-a)/5+ds,al*min(1,(t-a)/0.2),bl+lerp(10,0,ee))
            TS=VL[11]['wt'][15]
            if t>TS: s2=ease_out((t-TS)/0.22); place(cv,STAMP,W/2+40,1250,lerp(1.8,1.0,s2)+ds,al*s2,bl)
        if k==9:
            e2=ease_out((t-a)/0.5); place_bottom(cv,HERO,W/2+20,1990,lerp(1.08,1.0,e2)+0.02*(t-a)+ds,al*e2,bl+lerp(12,0,e2))
        if k==10:
            e2=ease_out((t-a)/0.5); place_bottom(cv,HERO,W/2+20,2060,0.82+0.02*(t-a),e2*0.95,lerp(12,0,e2))
        if k>1: TX[k].draw(cv,t,al,ds,bl,box='$1' if k==8 else None)
    if t<S[2]+0.3:
        p=ease_io((t-S[1])/0.6); cx=lerp(W/2+20,250,p); sc=lerp(1.0+0.025*t/3,1.2,p); by=lerp(1990,2120,p)
        _,al,ds,bl=env(t,0,S[2]); place_bottom(cv,HERO,cx+8*math.sin(t*0.9),by+10*math.sin(t*1.1),sc+ds,al,bl)
        for k in (0,1):
            a,b=S[k],S[k+1]
            if a<=t<b+0.3: _,al2,ds2,bl2=env(t,a,b); TX[k].draw(cv,t,al2,ds2,bl2,box='$2' if k==0 else None)
    if t<2.8:
        _,al,ds,bl=env(t,0,2.5); HKC.draw(cv,t+0.35,al,ds,bl)
    lab=LAB[min(i,len(LAB)-1)]
    if lab and t>2.9:
        if lab not in YEARS: YEARS[lab]=year_chip(lab)
        a=S[i]; pp=back((t-a)/0.35) if t-a<0.35 else 1; place(cv,YEARS[lab],W/2,190,0.8+0.2*min(pp,1.05),min(1,(t-max(a,2.5))/0.15+0.3))
    return finish(cv,t)
HKC=TCard([('b','$2 billion',-0.35),('s','to',-0.2),('G','$1 trillion.',-0.05)],(540,360),1)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[frame(x).resize((300,533)) for x in ts]
        cols=min(8,len(ims)); rows=math.ceil(len(ims)/cols); sh=Image.new('RGB',(300*cols,533*rows),'white'); d=ImageDraw.Draw(sh)
        for j,im in enumerate(ims): sh.paste(im,((j%cols)*300,(j//cols)*533)); d.text(((j%cols)*300+4,(j//cols)*533+4),'%.2f'%ts[j],fill='red')
        sh.save(sys.argv[3],quality=85)
    elif mode=='info': print('DUR',DUR,[round(x,2) for x in S])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('frames',exist_ok=True)
        for j in range(a,b): frame(j/FPS).save(f'frames/f{j:04d}.jpg',quality=92)
