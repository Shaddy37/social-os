import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
RAR=['COMMON','RARE','EPIC','LEGEND','MYTHIC']
# binder page: 5 slots in a row per category page; show 5 rows of small slots in hook
def got(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for a,b in IT if t>=a+0.15)
def holo(ctx,x,y,w,h,t,a=1.0,seed=0):
    g=cairo.LinearGradient(x,y,x+w,y+h)
    ph=(t*0.35+seed*0.13)%1
    cols=['#7C3AED','#DB2777','#F97316','#FDE68A','#7C3AED']
    for i,c in enumerate(cols):
        r_,g_,b_,_=hexc(c); g.add_color_stop_rgba(min(1,max(0,(i/4+ph)%1.0001)),r_,g_,b_,a)
    return g
def card(ctx,j,cx,cy,sc,t,a=1.0,flip=1.0,big=False):
    # flip: 0 = back, 1 = front (horizontal squash)
    w,h=300*sc,420*sc; ag=AG[j]
    ctx.save(); ctx.translate(cx,cy); fx=abs(math.cos((1-flip)*math.pi/2)) if flip<1 else 1.0
    ctx.scale(max(0.02,fx),1)
    x,y=-w/2,-h/2
    draw_shadow(ctx,x,y,w,h,int(22*sc),int(26*sc),0.18,a)
    front=flip>0.5
    if not front:
        rr(ctx,x,y,w,h,22*sc); ctx.set_source(G(x,y,x+w,y+h,a)); ctx.fill()
        rr(ctx,x+14*sc,y+14*sc,w-28*sc,h-28*sc,16*sc); stroke(ctx,'#FFFFFF',3*sc,0.6*a)
        text(ctx,TX('card_back1','AGENT'),('Black',int(46*sc)),0,-20*sc,'#FFFFFF',a,'cm'); text(ctx,TX('card_back2','STACK'),('Black',int(46*sc)),0,28*sc,'#FFFFFF',a,'cm')
        ctx.restore(); return
    rr(ctx,x,y,w,h,22*sc); ctx.set_source(holo(ctx,x,y,w,h,t,a,j)); ctx.fill()
    rr(ctx,x+10*sc,y+10*sc,w-20*sc,h-20*sc,16*sc); fill(ctx,'#FFFFFF',a)
    r=j//5
    # rarity strip
    rr(ctx,x+22*sc,y+22*sc,w-44*sc,40*sc,20*sc); ctx.set_source(G(x,0,x+w,0,a)); ctx.fill()
    text(ctx,RAR[r],('Black',int(20*sc)),0,y+42*sc,'#FFFFFF',a,'cm',track=2)
    # art window
    rr(ctx,x+22*sc,y+74*sc,w-44*sc,170*sc,14*sc); ctx.set_source(holo(ctx,x,y,w,h,t*1.6,0.22*a,j+3)); ctx.fill()
    blit(ctx,avatar(ag[3].split('/')[0],int(120*sc)),0,y+159*sc,a,1,'cm')
    nm=ag[2]; f=('ExtraBold',int(32*sc))
    while tw(nm,f)>w-40*sc and f[1]>12: f=(f[0],f[1]-1)
    text(ctx,nm,f,0,y+262*sc,INK,a,'ct')
    st=f'{ag[4]:,}'; f2=('ExtraBold',int(26*sc))
    sw=tw(st,f2)+30*sc; star(ctx,-sw/2+10*sc,y+322*sc,11*sc,G(-50,0,50,0,a)); text(ctx,st,f2,-sw/2+26*sc,y+306*sc,V,a)
    if big:
        nf=('SemiBold',int(20*sc)); nt=ag[5]
        while tw(nt,nf)>w-40*sc and nf[1]>10: nf=(nf[0],nf[1]-1)
        text(ctx,nt,nf,0,y+352*sc,MUTED,a,'ct')
    text(ctx,f'#{j+1:02d}/{N}',('MonoB',int(18*sc)),x+w-26*sc,y+h-34*sc,'#B9AFCB',a,'rt')
    ctx.restore()
def binder(ctx,t,dimrow=None):
    # 5 rows x 5 sleeves, compact
    n=got(t)
    sc=0.29; cw,chh=300*sc,420*sc; gx=12; gy=18
    x0=W/2-(5*cw+4*gx)/2; y0=900 if (T_HOOK_END<=t<T_CTA) else 560
    if t<T_HOOK_END or t>=T_CTA: sc=0.5; cw,chh=300*sc,420*sc; gx=18; gy=22; x0=W/2-(5*cw+4*gx)/2; y0=420
    ph,pw=5*(chh+gy)+40,5*cw+4*gx+56
    draw_shadow(ctx,x0-28,y0-28,pw,ph,30,30,0.10); rr(ctx,x0-28,y0-28,pw,ph,30); fill(ctx,'#F4F0FA')
    for j in range(N):
        r,i=divmod(j,5); cx=x0+i*(cw+gx)+cw/2; cy=y0+r*(chh+gy)+chh/2
        rr(ctx,cx-cw/2,cy-chh/2,cw,chh,10); fill(ctx,'#FFFFFF'); stroke(ctx,'#E3DAF0',2)
        if j<n and not (T_HOOK_END<=t<T_CTA and j==cur(IT,t)):
            al=0.28 if (dimrow is not None and r!=dimrow) else 1.0
            card(ctx,j,cx,cy,sc,t,al)
    return x0,y0,cw,chh,gx,gy,sc
def featured(ctx,t,geo):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t)
    if k<0:
        e=spring(clamp((t-T_HOOK_END)/0.4)); card(ctx,0,W/2,600,1.0*e if e>0 else 0.01,t,min(1,e),flip=0.0); return
    u=t-IT[k][0]; nxt=IT[k+1][0] if k+1<N else T_CTA
    x0,y0,cw,chh,gx,gy,sc=geo; r,i=divmod(k,5)
    tx,ty=x0+i*(cw+gx)+cw/2, y0+r*(chh+gy)+chh/2
    fl=clamp(u/0.28)
    left=nxt-t
    if left<0.3:
        q=eio(1-left/0.3); cx=W/2+(tx-W/2)*q; cy=610+(ty-610)*q; s=1.12+(sc-1.12)*q
    else: cx,cy,s=W/2,610,1.12
    e=spring(clamp(u/0.3))
    card(ctx,k,cx,cy-(1-e)*60,s,t,1.0,flip=fl,big=True)
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','25 FREE REPOS TO BUILD'),('Black',76),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','YOUR OWN AI AGENT'),('Black',76),W/2,214,V,1,'ct')
        txt_=f'{TOTAL:,}'; f=('ExtraBold',40); lab=TX('stars_label','GitHub stars · code to production')
        tot=tw(txt_,f)+tw(lab,('SemiBold',30))+70; x0=W/2-tot/2; y=318
        star(ctx,x0+18,y+22,18,G(x0,0,x0+40,0)); text(ctx,txt_,f,x0+44,y,V); text(ctx,lab,('SemiBold',30),x0+58+tw(txt_,f),y+8,MUTED)
        return
    if t>=T_CTA:
        u=t-T_CTA; e=spring(clamp(u/0.45))
        text(ctx,TX('cta1',"Don't use all 25"),('Black',74),W/2,140,INK,min(1,e),'ct')
        ww=tw(TX('cta_strike','all 25'),('Black',74)); x1=W/2+tw(TX('cta1',"Don't use all 25"),('Black',74))/2
        strike(ctx,x1-ww-8,186,x1+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','One from each row. Ship one agent.'),('ExtraBold',44),W/2,240,V,min(1,e2),'ct')
        return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'PACK {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',72),W/2,212,INK,min(1,e),'ct'); ctx.restore()
def tally(ctx,t,geo):
    n=got(t) if T_HOOK_END<=t<T_CTA else N
    x0,y0,cw,chh,gx,gy,sc=geo
    y=y0+5*(chh+gy)+24
    text(ctx,f'COLLECTED {n:02d}/{N}',('MonoB',28),x0-10,y,INK)
    s=sum(a[4] for a in AG[:n]); st=f'{s:,}'; f2=('ExtraBold',30)
    xr=x0+5*cw+4*gx+10; text(ctx,st,f2,xr,y-2,V,1,'rt'); star(ctx,xr-tw(st,f2)-22,y+16,13,G(0,0,40,0))
CAP=mkcap(segs,y=1740)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t)
    dr=None
    if t>=T_CTA and t-T_CTA>SEG['cta2']['t0']-T_CTA+0.2: dr=-1
    geo=binder(ctx,t,None if dr is None else -1)
    if dr is not None:
        # highlight one card per row: the first of each row stays lit, rest dimmed
        x0,y0,cw,chh,gx,gy,sc=geo; q=spring(clamp((t-SEG['cta2']['t0']-0.2)/0.4))
        for r in range(NR):
            j=r*5; cx=x0+cw/2; cy=y0+r*(chh+gy)+chh/2
            card(ctx,j,cx,cy,sc*(1+0.08*min(1,q)),t,1.0)
            rr(ctx,cx-cw/2-6,cy-chh/2-6,cw+12,chh+12,14); ctx.set_source(G(cx-cw,0,cx+cw,0,min(1,q))); ctx.set_line_width(5); ctx.stroke()
    featured(ctx,t,geo); tally(ctx,t,geo)
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
for j,(a,b) in enumerate(IT):
    EV.append((a,sfx_whoosh(0.25,0.10))); EV.append((a+0.2,sfx_pop(1300,1000,0.05,0.13)))
    if j%5==0 and j>0: EV.append((a-0.25,sfx_ding(0.08)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(SEG['cta2']['t0']+0.3,sfx_ding(0.12))]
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
