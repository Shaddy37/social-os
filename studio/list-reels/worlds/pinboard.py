import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
# world: board 1600 x 2000, clusters
HUB=[(400,420),(1200,440),(800,1010),(400,1600),(1200,1580)]
OFF=[(-230,-170),(0,-260),(230,-170),(-210,170),(210,170)]
TILT=[-6,3,-3,5,-4,4,-5,2,-2,6,-3,5,-6,3,-4,4,-2,6,-5,2,-4,3,-6,5,-3]
def ppos(j):
    r,i=divmod(j,5); hx,hy=HUB[r]; dx,dy=OFF[i]; return hx+dx,hy+dy
def got(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for a,b in IT if t>=a+0.08)
FULL=(0.5,800,1000,870)   # scale, world cx, world cy, screen cy
def cam(t):
    if t<T_HOOK_END-0.3 or t>=T_CTA+0.4: return FULL
    k=max(0,cur(IT,t)); r=k//5
    tgt=(1.05,HUB[r][0],HUB[r][1],760)
    # transition from previous cluster/full over 0.55s at row start
    a0=IT[r*5][0]-0.4 if k>=0 else T_HOOK_END-0.3
    prev=FULL if r==0 else (1.05,HUB[r-1][0],HUB[r-1][1],760)
    if t<T_HOOK_END: prev=FULL; a0=T_HOOK_END-0.3
    if t>=T_CTA: return tuple(tgt[q]+(FULL[q]-tgt[q])*eio(clamp((t-T_CTA)/0.4)) for q in range(4))
    q=eio(clamp((t-a0)/0.55))
    return tuple(prev[i]+(tgt[i]-prev[i])*q for i in range(4))
def W2S(x,y,c):
    s,cx,cy,sy=c; return W/2+(x-cx)*s, sy+(y-cy)*s
def pin(ctx,x,y,s):
    circle(ctx,x+2*s,y+3*s,13*s); fill(ctx,'#000000',0.15)
    circle(ctx,x,y,13*s); ctx.set_source(rad(x-4*s,y-4*s,1,14*s,[(0,'#FF8AC2',1),(1,M,1)])); ctx.fill()
def string(ctx,a,b,s,al=1.0):
    (x0,y0),(x1,y1)=a,b; mx,my=(x0+x1)/2,(y0+y1)/2+40*s
    ctx.move_to(x0,y0); ctx.curve_to(mx,my,mx,my,x1,y1); ctx.set_line_width(4*s); ctx.set_source_rgba(*hexc(M,0.85*al)); ctx.stroke()
def polaroid(ctx,j,x,y,s,t,al=1.0,pop=1.0):
    a=AG[j]; w,h=200*s*pop,236*s*pop
    ctx.save(); ctx.translate(x,y); ctx.rotate(math.radians(TILT[j]))
    draw_shadow(ctx,-w/2,-h/2,int(w),int(h),int(6*s),int(18*s),0.16,al)
    rr(ctx,-w/2,-h/2,w,h,6*s); fill(ctx,'#FFFFFF',al)
    rr(ctx,-w/2+14*s*pop,-h/2+14*s*pop,w-28*s*pop,w-28*s*pop,4*s); fill(ctx,'#F1ECF8',al)
    blit(ctx,avatar(a[3].split('/')[0],max(8,int(118*s*pop))),0,-h/2+14*s*pop+(w-28*s*pop)/2,al,1,'cm')
    nm=a[2]; f=('ExtraBold',max(8,int(24*s*pop)))
    while tw(nm,f)>w-20*s and f[1]>8: f=(f[0],f[1]-1)
    text(ctx,nm,f,0,h/2-34*s*pop,INK,al,'cm')
    ctx.restore()
    pin(ctx,x,y-h/2+10*s,s)
def sticky(ctx,r,x,y,s,al=1.0):
    w,h=250*s,120*s
    ctx.save(); ctx.translate(x,y); ctx.rotate(math.radians(-2+r))
    draw_shadow(ctx,-w/2,-h/2,int(w),int(h),int(8*s),int(14*s),0.14,al)
    rr(ctx,-w/2,-h/2,w,h,8*s); ctx.set_source(G(-w/2,-h/2,w/2,h/2,al)); ctx.fill()
    f=('Black',max(8,int(30*s))); lab=ROWS[r]
    while tw(lab,f)>w-24*s and f[1]>8: f=(f[0],f[1]-1)
    text(ctx,lab,f,0,0,'#FFFFFF',al,'cm')
    ctx.restore()
def board(ctx,t,dimrow=None):
    c=cam(t); s=c[0]; n=got(t)
    # board surface
    x0,y0=W2S(0,0,c); x1,y1=W2S(1600,2000,c)
    rr(ctx,x0,y0,x1-x0,y1-y0,40*s); fill(ctx,'#FBF9FD')
    ctx.set_source_rgba(*hexc('#E9E2F3'))
    step=60
    for gx in range(30,1600,step):
        for gy in range(30,2000,step):
            X,Y=W2S(gx,gy,c)
            if -10<X<W+10 and -10<Y<H+10: ctx.rectangle(X-1.5*s,Y-1.5*s,3*s,3*s)
    ctx.fill()
    # strings between hubs
    for r in range(NR-1):
        if r+1 <= (n-1)//5 or n==N:
            string(ctx,W2S(*HUB[r],c),W2S(*HUB[r+1],c),s,0.5)
    for j in range(N):
        if j>=n: continue
        r=j//5; al=0.25 if (dimrow is not None and r!=dimrow) else 1.0
        string(ctx,W2S(*HUB[r],c),W2S(*ppos(j),c),s,al)
    for r in range(NR):
        if r*5<n or t<T_HOOK_END:
            al=0.25 if (dimrow is not None and r!=dimrow) else 1.0
            sticky(ctx,r,*W2S(*HUB[r],c),s,al)
    for j in range(N):
        if j>=n: continue
        r=j//5; al=0.25 if (dimrow is not None and r!=dimrow) else 1.0
        pop=1.0
        if T_HOOK_END<=t<T_CTA and j==n-1: pop=0.4+0.6*spring(clamp((t-IT[j][0]-0.08)/0.35))
        X,Y=W2S(*ppos(j),c); polaroid(ctx,j,X,Y,s,t,al,pop)
def info(ctx,t):
    y=1330
    if t<T_HOOK_END or t>=T_CTA: return
    k=cur(IT,t)
    if k<0: return
    a=AG[k]; u=t-IT[k][0]; e=spring(clamp(u/0.35)); al=min(1,e)
    x,w,h=60,960,170
    ctx.save(); ctx.translate(0,(1-e)*40)
    draw_shadow(ctx,x,y,w,h,32,28,0.12,al); rr(ctx,x,y,w,h,32); fill(ctx,'#FFFFFF',al)
    blit(ctx,avatar(a[3].split('/')[0],108),x+30,y+31,al)
    text(ctx,a[2],('ExtraBold',44),x+164,y+26,INK,al)
    star(ctx,x+176,y+104,14,G(x,0,x+w,0,al)); text(ctx,f'{a[4]:,}',('ExtraBold',30),x+196,y+87,V,al)
    nf=('SemiBold',26); nt=a[5]; sw=tw(f'{a[4]:,}',('ExtraBold',30))
    while tw(nt,nf)>w-250-sw and nf[1]>16: nf=(nf[0],nf[1]-1)
    text(ctx,nt,nf,x+218+sw,y+91,INK,al)
    ctx.restore()
def tally(ctx,t):
    n=got(t); y=1530 if (T_HOOK_END<=t<T_CTA) else 1420
    text(ctx,f'PINNED {n:02d}/{N}',('MonoB',28),80,y,INK)
    s=sum(a[4] for a in AG[:n]); st=f'{s:,}'; f2=('ExtraBold',30)
    text(ctx,st,f2,1000,y-2,V,1,'rt'); star(ctx,1000-tw(st,f2)-22,y+16,13,G(0,0,40,0))
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','25 FREE APPS TO BUILD'),('Black',80),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','A SECOND BRAIN'),('Black',96),W/2,212,V,1,'ct'); return
    if t>=T_CTA:
        u=t-T_CTA; e=spring(clamp(u/0.45))
        text(ctx,TX('cta1',"Don't switch apps"),('Black',72),W/2,130,INK,min(1,e),'ct')
        text(ctx,TX('cta_strike','every week'),('Black',72),W/2,206,INK,min(1,e),'ct')
        ww=tw(TX('cta_strike','every week'),('Black',72)); strike(ctx,W/2-ww/2-8,250,W/2+ww/2+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','One per row. Keep it a month.'),('ExtraBold',46),W/2,292,V,min(1,e2),'ct')
        return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'CLUSTER {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',70),W/2,212,INK,min(1,e),'ct'); ctx.restore()
CAP=mkcap(segs,y=1640)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    dr=0 if (t>=T_CTA and t-T_CTA>SEG['cta2']['t0']-T_CTA+0.2) else None
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    board(ctx,t,dr)
    ctx.set_source(lina(0,0,0,360,[(0,'#FFFFFF',1),(0.78,'#FFFFFF',0.95),(1,'#FFFFFF',0)])); ctx.rectangle(0,0,W,360); ctx.fill()
    if T_HOOK_END<=t<T_CTA:
        ctx.set_source(lina(0,1260,0,1480,[(0,'#FFFFFF',0),(1,'#FFFFFF',1)])); ctx.rectangle(0,1260,W,H-1260); ctx.fill()
    header(ctx); top(ctx,t); info(ctx,t); tally(ctx,t)
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
for j,(a,b) in enumerate(IT):
    EV.append((a+0.08,sfx_pop(1200,900,0.05,0.12)))
    if j%5==0 and j>0: EV.append((a-0.4,sfx_whoosh(0.5,0.14)))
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
