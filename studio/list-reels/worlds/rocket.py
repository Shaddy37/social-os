import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
T_LIFT=SEG['cta2']['t0']+0.2
ROWS=[l for l,_ in L]; NR=len(L)
RX,RW=70,360; ST_H=188; NOSE=140; RBOT=1290
def stage_y(r): return RBOT-(r+1)*ST_H     # row 0 = bottom booster
def port(j):
    r,i=divmod(j,5); y0=stage_y(r)
    if i<3: return RX+RW*(0.22+0.28*i), y0+52
    return RX+RW*(0.36+0.28*(i-3)), y0+124
def filled(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for a,b in IT if t>=a+0.1)
def lift(t):
    if t<T_LIFT or t>=T_KW: return 0.0
    u=t-T_LIFT; return 1400*(u/2.2)**2.2
def rocket(ctx,t):
    n=filled(t); dy=-lift(t); shake=0
    if T_LIFT-0.5<t<T_LIFT+0.6: shake=4*math.sin(t*80)
    ctx.save(); ctx.translate(shake,dy)
    # flames
    if t<T_HOOK_END or t>=T_LIFT-0.4 or True:
        fl=0.55+0.45*abs(math.sin(t*17)) if (t<T_HOOK_END or t>=T_LIFT-0.4) else 0.18+0.08*abs(math.sin(t*9))
        cx=RX+RW/2
        for k,(c,w) in enumerate([(O,150),(M,100),('#FDE68A',50)]):
            ctx.move_to(cx-w/2,RBOT+10); ctx.curve_to(cx-w/2,RBOT+90*fl, cx-8,RBOT+(260-60*k)*fl, cx,RBOT+(300-70*k)*fl)
            ctx.curve_to(cx+8,RBOT+(260-60*k)*fl, cx+w/2,RBOT+90*fl, cx+w/2,RBOT+10); ctx.close_path(); fill(ctx,c,0.9)
    # fins
    for sgn in (-1,1):
        bx=RX if sgn<0 else RX+RW
        ctx.move_to(bx,RBOT-180); ctx.line_to(bx+sgn*90,RBOT+20); ctx.line_to(bx,RBOT-10); ctx.close_path()
        ctx.set_source(G(bx-90,0,bx+90,0)); ctx.fill()
    # stages
    for r in range(NR):
        y=stage_y(r); full=all(j<n for j in range(r*5,r*5+5))
        draw_shadow(ctx,RX,y,RW,ST_H-8,26,22,0.12)
        rr(ctx,RX,y,RW,ST_H-8,26); fill(ctx,'#FFFFFF'); stroke(ctx,'#E4DAF2',3)
        rr(ctx,RX,y+ST_H-30,RW,14,7)
        if full: ctx.set_source(G(RX,0,RX+RW,0)); ctx.fill()
        else: fill(ctx,'#EEE8F6')
        for i in range(5):
            j=r*5+i; px,py=port(j)
            circle(ctx,px,py,37); fill(ctx,'#E9E2F3'); circle(ctx,px,py,37); stroke(ctx,'#D6CBE8',4)
            if j<n:
                sc=1.0
                if T_HOOK_END<=t<T_CTA and j==n-1: sc=spring(clamp((t-IT[j][0]-0.1)/0.3))
                circle(ctx,px,py,34*sc); fill(ctx,'#FFFFFF'); blit(ctx,avatar(AG[j][3].split('/')[0],62),px,py,1,sc,'cm')
    # nose cone
    top=stage_y(NR-1)
    ctx.move_to(RX,top+4); ctx.curve_to(RX,top-60, RX+RW/2-40,top-NOSE+10, RX+RW/2,top-NOSE)
    ctx.curve_to(RX+RW/2+40,top-NOSE+10, RX+RW,top-60, RX+RW,top+4); ctx.close_path()
    ctx.set_source(G(RX,top-NOSE,RX+RW,top)); ctx.fill()
    ctx.restore()
    if lift(t)>0:
        for k in range(14):
            u=(t-T_LIFT)*1.3-k*0.07
            if u<0: continue
            x=RX+RW/2+math.sin(k*2.3)*120*u; y=RBOT+120+30*u
            circle(ctx,x,y,40+60*u); fill(ctx,'#E9E2F3',max(0,0.6-0.25*u))
def panel(ctx,t):
    x,y,w,h=470,360,550,930
    draw_shadow(ctx,x,y,w,h,32,30,0.12); rr(ctx,x,y,w,h,32); fill(ctx,'#FFFFFF')
    if t<T_HOOK_END or t>=T_CTA:
        text(ctx,'PRE-FLIGHT',('Black',30),x+36,y+40,'#B9AFCB',1,'lt',track=3)
        for r in range(NR):
            yy=y+110+r*200
            rr(ctx,x+30,yy,w-60,170,24); fill(ctx,'#F7F3FC')
            text(ctx,ROWS[r],('ExtraBold',30),x+58,yy+28,INK)
            for i in range(5):
                j=r*5+i; blit(ctx,avatar(AG[j][3].split('/')[0],60),x+58+i*86,yy+82)
            check(ctx,x+w-56,yy+44,16,GREEN,1,1)
        return
    k=max(0,cur(IT,t)); r=k//5
    text(ctx,f'STAGE {r+1} CHECKLIST',('Black',26),x+36,y+40,'#B9AFCB',1,'lt',track=3)
    for i in range(5):
        j=r*5+i; yy=y+100+i*162; done=t>=IT[j][0]+0.1 and cur(IT,t)>=j; now=(j==cur(IT,t))
        if now:
            e=spring(clamp((t-IT[j][0])/0.3)); rr(ctx,x+20,yy-8,w-40,150,24); ctx.set_source(G(x,0,x+w,0,0.12*min(1,e))); ctx.fill()
        al=1.0 if (done or now) else 0.35
        rr(ctx,x+40,yy+30,46,46,12); stroke(ctx,V if done else '#D6CBE8',4,al)
        if done: check(ctx,x+63,yy+53,15,GREEN,1,clamp((t-IT[j][0]-0.1)/0.25))
        blit(ctx,avatar(AG[j][3].split('/')[0],64,gray=not(done or now)),x+108,yy+21,al)
        text(ctx,AG[j][2],('ExtraBold',34),x+188,yy+16,INK,al)
        star(ctx,x+198,yy+80,12,G(0,0,40,0,al)); text(ctx,f'{AG[j][4]:,}',('Bold',24),x+216,yy+66,V,al)
        if now:
            nf=('SemiBold',22); nt=AG[j][5]
            while tw(nt,nf)>w-220 and nf[1]>15: nf=(nf[0],nf[1]-1)
            text(ctx,nt,nf,x+188,yy+104,MUTED,1)
def countdown(ctx,t):
    n=filled(t); left=N-n
    lab='LIFTOFF' if (t>=T_CTA) else f'T-{left:02d}'
    f=('MonoB',34); w=tw(lab,f)+44
    rr(ctx,RX+RW/2-w/2,1408,w,58,29); fill(ctx,INK); text(ctx,lab,f,RX+RW/2,1437,'#FFFFFF',1,'cm')
    s=sum(a[4] for a in AG[:n]); st=f'{s:,}'; f2=('ExtraBold',32)
    xr=1020; text(ctx,st,f2,xr,1418,V,1,'rt'); star(ctx,xr-tw(st,f2)-22,1436,14,G(0,0,40,0))
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','20 FREE REPOS TO SHIP'),('Black',80),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','A SAAS THIS WEEKEND'),('Black',80),W/2,214,V,1,'ct'); return
    if t>=T_CTA:
        u=t-T_CTA; e=spring(clamp(u/0.45))
        text(ctx,TX('cta1',"Don't use all 20"),('Black',74),W/2,140,INK,min(1,e),'ct')
        ww=tw(TX('cta_strike','all 20'),('Black',74)); x1=W/2+tw(TX('cta1',"Don't use all 20"),('Black',74))/2
        strike(ctx,x1-ww-8,186,x1+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','One per row. Launch by Sunday.'),('ExtraBold',48),W/2,240,V,min(1,e2),'ct')
        return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'STAGE {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',72),W/2,212,INK,min(1,e),'ct'); ctx.restore()
CAP=mkcap(segs,y=1560)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    panel(ctx,t); rocket(ctx,t); countdown(ctx,t)
    ctx.set_source(lina(0,0,0,330,[(0,'#FFFFFF',1),(0.8,'#FFFFFF',0.95),(1,'#FFFFFF',0)])); ctx.rectangle(0,0,W,330); ctx.fill()
    header(ctx); top(ctx,t)
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
for j,(a,b) in enumerate(IT):
    EV.append((a+0.1,sfx_tick(0.14))); EV.append((a+0.12,sfx_pop(1000,760,0.05,0.10)))
    if j%5==0 and j>0: EV.append((a-0.25,sfx_thud(0.16)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(T_LIFT-0.4,sfx_thud(0.3)),(T_LIFT,sfx_whoosh(1.6,0.3))]
EV+=ctakw.events(KW,T_KW)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[still(draw,t,'/tmp/x.jpg',0.3) for t in ts]
        S=Image.new('RGB',(ims[0].width*len(ims),ims[0].height),'white')
        for i,im in enumerate(ims): S.paste(im,(i*im.width,0))
        S.save(sys.argv[3],quality=80)
    else:
        render(draw,DUR,f'{WORK}/{NAME}_v.mp4'); mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('dur',DUR)
