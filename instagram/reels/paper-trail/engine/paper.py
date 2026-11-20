# r61 "Paper Trail": the 8 authors of Attention Is All You Need. Real arXiv page as the set, highlighter + flip cards. Shadab gradient.
import numpy as np, math, sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps
from base import *
import render as R
A='assets/'; LG='logos/'
rng=np.random.default_rng(3)
n=rng.normal(0,3.2,(H//2,W//2)); base=np.array([246,243,236],float)
bgarr=(base[None,None,:]+n[:,:,None]).clip(0,255).astype(np.uint8); BG=Image.fromarray(bgarr).resize((W,H)).convert('RGBA')
PAGE=Image.open(A+'pg-01.png').convert('RGB'); FIG=Image.open(A+'fig1.png').convert('RGB')
def tile(path,sz=120,pad=10,bg=(255,255,255,255)):
    im=Image.open(path).convert('RGBA'); im.thumbnail((sz-2*pad,sz-2*pad),Image.LANCZOS)
    t=Image.new('RGBA',(sz,sz),(0,0,0,0)); m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),26,fill=255)
    b=Image.new('RGBA',(sz,sz),bg); b.putalpha(m); t.alpha_composite(b); t.alpha_composite(im,((sz-im.width)//2,(sz-im.height)//2))
    d=ImageDraw.Draw(t); d.rounded_rectangle((0,0,sz-1,sz-1),26,outline=(225,222,215,255),width=2); return t
def mono_logo(path,col,sz=160):
    m=Image.open(path).split()[3].resize((sz,sz),Image.LANCZOS)
    if col=='grad':
        x=np.linspace(0,1,sz)[None,:,None]; y=np.linspace(0,1,sz)[:,None,None]; t=(x*0.6+y*0.4)
        a=np.array([0x47,0x96,0xE3],float); b=np.array([0x91,0x77,0xC7],float); c=np.array([0xCA,0x66,0x73],float)
        arr=np.where(t<0.5,a+(b-a)*(t/0.5),b+(c-b)*((t-0.5)/0.5)); im=Image.fromarray(arr.clip(0,255).astype(np.uint8),'RGB').convert('RGBA')
    else: im=Image.new('RGBA',(sz,sz),col+(255,))
    im.putalpha(m); return im
T={k:tile(LG+f'l_{k}.png') for k in ['cohere','character','sakana','near','openai','google']}
T['cohere']=tile(LG+'l_cohere.png',pad=14)
GEMI=mono_logo(LG+'m_googlegemini.png','grad',260); CLAU=mono_logo(LG+'m_claude.png',(0xD9,0x77,0x57),260); OAI=tile(LG+'l_openai.png',160,14)
SERB='NimbusRoman-Bold.otf'
STY.update({'p':(SANS,90,INK),'q':(SANS,90,None),'Q':(SANS,98,None)})
import base as _b; _b.GRADSTY.update({'q','Q'})
AUTH=[('Ashish Vaswani','Google Brain','essential'),('Noam Shazeer','Google Brain','character'),('Niki Parmar','Google Research','essential'),('Jakob Uszkoreit','Google Research','inceptive'),
      ('Llion Jones','Google Research','sakana'),('Aidan N. Gomez','University of Toronto','cohere'),('Lukasz Kaiser','Google Brain','openai'),('Illia Polosukhin','Google Research','near')]
CO={'essential':'Essential AI','character':'Character.AI','inceptive':'Inceptive','sakana':'Sakana AI','cohere':'Cohere','openai':'OpenAI','near':'NEAR'}
CW,CH=470,250
def card_front(name,aff):
    c,d,p=shadow_card(CW,CH,r=22,fill=(255,255,255,255),pad=50,op=60)
    ctext(d,p+CW/2,p+62,name+'*',F(SERB,44),(20,20,20,255)); ctext(d,p+CW/2,p+124,aff,F(SERIF,38),(70,70,70,255))
    d.rounded_rectangle((p+CW/2-80,p+186,p+CW/2+80,p+222),18,fill=(236,240,248,255)); ctext(d,p+CW/2,p+190,'at Google',F(SANS,24),(80,90,120,255))
    return c
def card_back(name,co):
    c,d,p=shadow_card(CW,CH,r=22,fill=(255,255,255,255),pad=50,op=60)
    if co in T: c.alpha_composite(T[co].resize((110,110),Image.LANCZOS),(p+28,p+30)); x0=p+160
    else: x0=p+34
    d=ImageDraw.Draw(c); m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((x0,p+46),CO[co],font=F(SANS,52 if len(CO[co])<10 else 44),fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.text((x0,p+112),name,font=F(SERIF,32),fill=(90,90,90,255))
    d.rounded_rectangle((p+28,p+180,p+222,p+222),20,fill=(30,30,34,255)); d.text((p+48,p+187),'LEFT GOOGLE',font=F(SANS,24),fill=(255,255,255,255))
    return c
FRONT=[card_front(a,b) for a,b,_ in AUTH]; BACK=[card_back(a,c) for a,_,c in AUTH]
def flip(i,p):
    p=max(0,min(1,p)); s=abs(math.cos(math.pi*p)); im=FRONT[i] if p<0.5 else BACK[i]
    w=max(2,int(im.width*s)); return im.resize((w,im.height),Image.BILINEAR)
def page_view(box,bw=900,bh=1060):
    # box = (cx,cy,zoom) in page px; returns card image showing that region
    cx,cy,z=box; w=bw/z; h=bh/z; x0=cx-w/2; y0=cy-h/2
    crop=PAGE.crop((int(x0),int(y0),int(x0+w),int(y0+h))).resize((bw,bh),Image.BILINEAR)
    c=Image.new('RGBA',(bw+120,bh+120),(0,0,0,0)); sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rectangle((66,84,bw+66,bh+84),fill=(0,0,0,70)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    c.paste(crop,(60,60)); return c,(x0,y0,z)
def hilite(cv,pv,origin,rect,k,al=1.0,ox=0,oy=0):
    if k<=0: return
    x0,y0,z=pv; (a,b,c2,d2)=rect
    sx=lambda x:(x-x0)*z; sy=lambda y:(y-y0)*z
    L=int(sx(a)),int(sy(b)),int(sx(a)+(sx(c2)-sx(a))*min(1,k)),int(sy(d2))
    if L[2]-L[0]<4: return
    g=grad(L[2]-L[0]+12,L[3]-L[1]+12); g.putalpha(int(95*al)); cv.alpha_composite(g,(int(origin[0]+L[0]-6),int(origin[1]+L[1]-6)))
def place_page(cv,box,cy=1030,sc=1.0,al=1.0,bl=0,hl=None):
    im,pv=page_view(box)
    if hl:
        for rect,k in hl:
            if k>0:
                x0,y0,z=pv; a,b,c2,d2=rect; sx=lambda x:(x-x0)*z+60; sy=lambda y:(y-y0)*z+60
                L=(int(sx(a))-8,int(sy(b))-6,int(sx(a)+(sx(c2)-sx(a))*min(1,k))+8,int(sy(d2))+6)
                if L[2]-L[0]>8:
                    g=grad(L[2]-L[0],L[3]-L[1]); g.putalpha(80); im.alpha_composite(g,(L[0],L[1]))
    place(cv,im,W/2,cy,sc,al,bl)
TITLE=(640,452,1226,502); AUTHR=(380,705,1560,1090); FOOT=(362,1825,858,1856)
def lerp3(a,b,k): return tuple(lerp(x,y,k) for x,y in zip(a,b))
def chatgpt(k):
    c,d,p=shadow_card(900,300)
    f=F(SANS,170); s='ChatGPT'; tw=d.textlength(s,font=f); x=p+(900-tw)/2
    d.text((x,p+50),'ChatGP',font=f,fill=(22,22,26,255)); xt=x+d.textlength('ChatGP',font=f)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((xt,p+50),'T',font=f,fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g)
    d=ImageDraw.Draw(c); ctext(d,p+450,p+240,'Generative Pre-trained Transformer',F(SERIF,34),(120,120,120,255))
    return c,(xt-p, d.textlength('T',font=f))
CHAT,TPOS=chatgpt(1)
def fig_card():
    im=FIG.copy(); im.thumbnail((640,920)); c,d,p=shadow_card(im.width+60,im.height+110,fill=(255,255,255,255)); c.paste(im,(p+30,p+30))
    d.text((p+30,p+im.height+50),'Figure 1: The Transformer, model architecture.',font=F(SERIF,28),fill=(110,110,110,255)); return c
FIGC=fig_card()
def deal_card(k):
    c,d,p=shadow_card(900,380)
    c.alpha_composite(T['google'].resize((130,130),Image.LANCZOS),(p+40,p+40)); d=ImageDraw.Draw(c)
    d.text((p+200,p+50),'Google x Character.AI',font=F(SANS,44),fill=(25,25,30,255)); d.text((p+200,p+110),'licensing deal, August 2024',font=F(SERIF,34),fill=(120,120,120,255))
    v=f'${2.7*k:.1f}B' if k<1 else '$2.7B'; m=Image.new('L',c.size,0); ImageDraw.Draw(m).text((p+40,p+200),v,font=F(SANS,140),fill=255); g=grad(c.width,c.height); g.putalpha(m); c.alpha_composite(g); d=ImageDraw.Draw(c)
    d.text((p+520,p+250),'to bring Noam back',font=F(SERIF,36),fill=(90,90,90,255)); return c
def left_card():
    c,d,p=shadow_card(900,300)
    c.alpha_composite(OAI.resize((150,150),Image.LANCZOS),(p+40,p+70)); d=ImageDraw.Draw(c)
    d.text((p+230,p+70),'Noam Shazeer',font=F(SERB,58),fill=(20,20,20,255)); d.text((p+230,p+150),'joins OpenAI, June 2026',font=F(SERIF,40),fill=(100,100,100,255))
    return c
LEFTC=left_card(); STAMP2=stamp('LEFT AGAIN'); DEAL={}
def wall():
    c,d,p=shadow_card(940,420)
    d.text((p+40,p+30),'What the 8 built next',font=F(SANS,40),fill=(30,30,34,255))
    ks=['cohere','character','sakana','near','openai']; x=p+40
    for k in ks: c.alpha_composite(T[k].resize((150,150),Image.LANCZOS),(x,p+110)); x+=176
    d=ImageDraw.Draw(c); d.text((p+40,p+300),'+ Essential AI  + Inceptive',font=F(SANS,44),fill=(90,90,96,255))
    return c
WALL=wall()
def note_card():
    c,d,p=shadow_card(760,170,fill=(255,253,240,255),pad=60)
    d.text((p+36,p+30),'named after',font=F(SERIF,36),fill=(110,110,110,255)); d.text((p+36,p+82),'"All You Need Is Love"',font=F(SERB,48),fill=(30,30,30,255)); return c
NOTE=note_card()
# ---------- timeline
VT=json.load(open('vo_timing.json')); VL=VT['lines']
def wt(li,wi,n): w=VL[li]['wt']; return [w[min(wi+j,len(w)-1)] for j in range(n)]
def W_(li,wi): return VL[li]['wt'][min(wi,len(VL[li]['wt'])-1)]
def ln(st,txt,li,wi): return (st,txt,wt(li,wi,len(txt.split(' '))))
def st(i): return VL[i]['start']
LEAD=0.12
SC=[0,3,5,7,10,19,20,22,24]
S=[0]+[st(i)-LEAD for i in SC[1:]]+[VT['dur']+1.5]; DUR=S[-1]
LAB=['JUNE 2017','THE IDEA','THE T','THE FOOTNOTE','','AUGUST 2024','JUNE 2026','THE SCORE','']
def B(lines,anchor,align='center'): return Block(lines,anchor,align)
CAP={
 0:[(B([ln('s','In 2017, eight people at Google',0,0),ln('p','published one paper.',0,7)],(W/2,300)),st(2)-0.05),(B([ln('s','One of them named it',2,0),ln('q','after a Beatles song.',2,5)],(W/2,300)),None)],
 1:[(B([ln('s','It introduced one idea.',3,0),ln('Q','The Transformer.',4,0)],(W/2,270)),None)],
 2:[(B([ln('s',"That's the T in",5,0),ln('p','ChatGPT.',5,4)],(W/2,300)),st(6)-0.05),(B([ln('s',"It's also inside",6,0),ln('p','Gemini, Claude,',6,3),ln('s','and almost every AI you use.',6,5)],(W/2,280)),None)],
 3:[(B([ln('s','The authors even wrote',7,0),ln('p','a footnote.',7,4)],(W/2,300)),st(8)-0.05),(B([ln('Q','"Listing order',8,0),ln('Q','is random."',8,2)],(W/2,290)),st(9)-0.05),(B([ln('p','Eight equal names.',9,0)],(W/2,320)),None)],
 4:[(B([ln('s','Then, one by one,',10,0),ln('q','all eight left Google.',10,4)],(W/2,280)),st(11)-0.05),
    (B([ln('s','Aidan Gomez was an intern.',11,0),ln('q','He started Cohere.',12,0)],(W/2,280)),st(13)-0.05),
    (B([ln('s','Noam Shazeer co-founded',13,0),ln('q','Character AI.',13,3)],(W/2,280)),st(14)-0.05),
    (B([ln('s','Ashish Vaswani and Niki Parmar',14,0),ln('q','started Essential AI.',14,5)],(W/2,280)),st(15)-0.05),
    (B([ln('s','Llion Jones built',15,0),ln('q','Sakana AI, in Tokyo.',15,3)],(W/2,280)),st(16)-0.05),
    (B([ln('s','Jakob Uszkoreit took it into',16,0),ln('q','biology, with Inceptive.',16,5)],(W/2,280)),st(17)-0.05),
    (B([ln('s','Illia Polosukhin built',17,0),ln('q','NEAR, a blockchain.',17,3)],(W/2,280)),st(18)-0.05),
    (B([ln('s','And Lukasz Kaiser',18,0),ln('q','joined OpenAI.',18,3)],(W/2,280)),None)],
 5:[(B([ln('s','In 2024, Google paid',19,0),ln('p','about $2.7 billion',19,5),ln('s','to bring Noam back.',19,12)],(W/2,280)),None)],
 6:[(B([ln('s','In 2026,',20,0),ln('p','he left again.',20,3),ln('q','For OpenAI.',21,0)],(W/2,280)),None)],
 7:[(B([ln('s','Google wrote',22,0),ln('p','the paper.',22,2)],(W/2,280)),st(23)-0.05),(B([ln('s','Everyone else built',23,0),ln('q','the companies.',23,3)],(W/2,280)),None)],
 8:[(B([ln('s','Send this to the friend',24,0),ln('s','who thinks the big company',24,5),ln('p','always wins.',24,10)],(W/2,560)),None)],
}
HK1=Block([('k','8 authors.',-1)],(W/2,165),gap=0); HK2=Block([('K','0 still at Google.',-1)],(W/2,232),gap=0)
# who flips when (index in AUTH)
FLIPT=[(5,st(12)),(1,W_(13,3)),(0,W_(14,5)),(2,W_(14,6)),(4,W_(15,3)),(3,W_(16,7)),(7,W_(17,3)),(6,W_(18,3))]
FOCUS={5:(11,12),1:(13,),0:(14,),2:(14,),4:(15,),3:(16,),7:(17,),6:(18,)}
def grid_pos(i):
    col=i%2; row=i//2; return (W/2-250+col*500, 640+row*290)
def frame(t):
    cv=BG.copy()
    i=max(k for k in range(len(S)-1) if S[k]<=t+1e-6) if t<DUR else len(S)-2
    left_count=sum(1 for _,tt in FLIPT if t>=tt+0.25)
    for k in (i-1,i):
        if k<0: continue
        a,b=S[k],S[k+1]
        if not (a<=t<b+0.3): continue
        e,al,ds,bl=env(t,a,b)
        if k==len(S)-2: al,ds,bl=1,0,0
        if k==0:
            # camera: title close-up -> whole top of page
            q=ease_io((t-st(1)-0.6)/1.6)
            box=lerp3((933,560,1.45),(960,760,0.95),q)
            hk=ease_out((t-st(1))/0.5) if t>st(1) else 0
            place_page(cv,box,1130,1.0+ds+0.01*t,1,bl,[(TITLE,hk)])
            if t>st(2)+0.3:
                ee=back((t-st(2)-0.3)/0.45); place(cv,NOTE,W/2+120,1560,min(ee,1.05)+ds,al*min(1,(t-st(2)-0.3)/0.2),bl)
        if k==1:
            ee=back((t-a)/0.5); place(cv,FIGC,W/2,1120+lerp(160,0,min(ee,1)),0.95+ds+0.012*(t-a),al*min(1,(t-a)/0.2),bl)
            if t>st(4):
                y=lerp(600,1640,ease_io((t-st(4))/1.0)); g=grad(760,10); g.putalpha(int(170*al)); cv.alpha_composite(g,(int(W/2-380),int(y)))
        if k==2:
            ee=back((t-a)/0.5); cy=lerp(1000,850,ease_io((t-st(6))/0.5)) if t>st(6) else 1000
            place(cv,CHAT,W/2,cy,lerp(0.8,1.0,min(ee,1.05))+ds,al*min(1,(t-a)/0.2),bl)
            if t>W_(5,4)+0.1:
                kk=ease_out((t-W_(5,4)-0.1)/0.35); sc=1.0; x0=W/2-(CHAT.width/2)+TPOS[0]+80-36; y0=cy-CHAT.height/2+80+60
                gbox(cv,(x0,y0,x0+(TPOS[1]+24)*kk,y0+150),al*kk)
            for j,(im,tt,x) in enumerate(((GEMI,W_(6,3),330),(CLAU,W_(6,4),750))):
                if t>tt-0.05:
                    ee2=back((t-tt+0.05)/0.45); place(cv,im,x,1330,min(ee2,1.1)+ds,al*min(1,(t-tt+0.05)/0.15),bl)
        if k==3:
            # page camera on footnote, then authors
            q=ease_io((t-a)/0.8); q2=ease_io((t-st(9))/0.6) if t>st(9) else 0
            box=lerp3(lerp3((960,1300,1.0),(640,1840,1.9),q),(970,900,1.0),q2)
            hk=ease_out((t-st(8))/0.5) if t>st(8) else 0
            hl=[(FOOT,hk*(1-q2))]
            if q2>0:
                for (xx,yy) in ((493,722),(723,722),(1043,722),(1517,722),(1165,875),(1253,875),(1403,875),(1037,1028)): hl.append(((xx,yy,xx+16,yy+18),q2))
            place_page(cv,box,1160,0.98+ds,al*min(1,(t-a)/0.25),bl,hl)
        if k==4:
            for j in range(8):
                x,y=grid_pos(j); dl=0.06*j; ee=back((t-a-dl)/0.5)
                if ee<=0: continue
                ft=dict(FLIPT)[j]; p=(t-ft)/0.45; im=flip(j,p)
                foc=any(st(l)-0.1<=t<(st(l+1) if l+1<len(VL) else 99)-0.05 for l in FOCUS[j])
                sc=(1.06 if foc else 1.0)*min(1,ee)*0.98+ds
                place(cv,im,x,y+lerp(120,0,min(1,ee)),sc,al*min(1,(t-a-dl)/0.2),bl)
        if k==5:
            kk=ease_out((t-W_(19,5))/0.9) if t>W_(19,5) else 0; key=round(kk,2)
            if key not in DEAL: DEAL[key]=deal_card(max(0.01,key))
            ee=back((t-a)/0.5); place(cv,DEAL[key],W/2,1000+lerp(180,0,min(ee,1)),0.95+ds,al*min(1,(t-a)/0.2),bl)
            ee2=ease_out((t-a-0.6)/0.5); place(cv,FRONT[1],W/2,1420,0.9*ee2+ds,al*ee2,bl)
        if k==6:
            ee=back((t-a)/0.5); place(cv,LEFTC,W/2,1050+lerp(180,0,min(ee,1)),0.95+ds,al*min(1,(t-a)/0.2),bl)
            tl=W_(20,4)
            if t>tl:
                s2=ease_out((t-tl)/0.22); place(cv,STAMP2,W/2+150,1290,lerp(1.8,0.85,s2)+ds,al*s2,bl)
        if k==7:
            q=ease_io((t-st(23))/0.5) if t>st(23) else 0
            place_page(cv,(960,800,0.9),lerp(1060,820,q),lerp(0.85,0.55,q)+ds,al*e,bl+lerp(10,0,e))
            if t>st(23):
                ee=back((t-st(23))/0.5); place(cv,WALL,W/2,1400+lerp(160,0,min(ee,1)),1.0+ds,al*min(1,(t-st(23))/0.2),bl)
        if k==8:
            e2=ease_out((t-a)/0.5); place(cv,WALL,W/2,1250,1.0,e2,0)
        for blk,until in CAP.get(k,[]):
            if until is None or t<until+0.25:
                a2=al*(1 if until is None or t<until else 1-ease_io((t-until)/0.25))
                blk.draw(cv,t,a2,blur=bl+(0 if until is None or t<until else 10*ease_io((t-until)/0.25)))
    if t<2.9:
        _,al,_,bl=env(t,0,2.6); HK1.draw(cv,t+0.5,al,blur=bl); HK2.draw(cv,t+0.5,al,blur=bl)
    lab=LAB[min(i,len(LAB)-1)]
    if i==4: lab=f'{left_count}/8 LEFT GOOGLE'
    if lab and t>2.6:
        if lab not in YEARS: YEARS[lab]=year_chip(lab)
        a=S[i] if i!=4 else max([S[4]]+[tt+0.25 for _,tt in FLIPT if t>=tt+0.25]); pp=back((t-a)/0.35) if t-a<0.35 else 1
        place(cv,YEARS[lab],W/2,205,0.8+0.2*min(pp,1.05),min(1,(t-max(S[i],2.6))/0.15+0.3))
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
