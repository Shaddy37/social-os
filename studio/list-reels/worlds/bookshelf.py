import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.35; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
SH=300; BX=[260,400,540,680,820]; BW=116
PAL=[V,M,O,INK,'#5B21B6','#9D174D','#C2410C','#312E81','#F3ECFB','#BE185D']
def bh(j): return 212+((j*37)%4)*12
def bcol(j): return PAL[(j*3+j//5)%len(PAL)]
def cam(t):
    full=(0.62,900,1000)
    if t<T_HOOK_END-0.5: return full
    if t>=T_CTA:
        q=eio(clamp((t-T_CTA)/0.6)); a=cam(T_CTA-0.01); return tuple(a[i]+(full[i]-a[i])*q for i in range(3))
    k=max(0,cur(IT,t)); r=k//5; tgt=(1.05,r*SH+125,500)
    if t<T_HOOK_END+0.2:
        q=eio(clamp((t-(T_HOOK_END-0.5))/0.7)); return tuple(full[i]+(tgt[i]-full[i])*q for i in range(3))
    if k>=1 and k%5==0:
        q=eio(clamp((t-IT[k][0]+0.25)/0.5)); prev=(1.05,(r-1)*SH+125,500); return tuple(prev[i]+(tgt[i]-prev[i])*q for i in range(3))
    return tgt
def w2s(t,x,y):
    s,wy,sy=cam(t); return W/2+(x-W/2)*s, sy+(y-wy)*s, s
def spine(ctx,x,y,j,a=1.0,dim=False):
    """x center, y = bottom (on plank)"""
    h=bh(j); col=bcol(j); light=col=='#F3ECFB'; ag=AG[j]
    x0=x-BW/2; y0=y-h
    rr(ctx,x0,y0,BW,h,10); fill(ctx,col,a*(0.28 if dim else 1))
    if dim: return
    ctx.rectangle(x0,y0+20,BW,5); fill(ctx,'#FFFFFF' if not light else V,0.35*a); ctx.rectangle(x0,y0+h-26,BW,5); fill(ctx,'#FFFFFF' if not light else V,0.35*a)
    blit(ctx,avatar(ag[3].split('/')[0],66),x-33,y0+34,a)
    tc=INK if light else '#FFFFFF'; nm=ag[2]; f=('ExtraBold',28)
    while tw(nm,f)>h-130 and f[1]>15: f=(f[0],f[1]-1)
    ctx.save(); ctx.translate(x,y0+112+(h-140)/2); ctx.rotate(-math.pi/2); text(ctx,nm,f,0,0,tc,a,'cm'); ctx.restore()
def plank(ctx,r,a=1.0,glow=0.0):
    y=r*SH+250; rr(ctx,150,y,780,26,8); fill(ctx,'#E7DDF3',a); ctx.rectangle(158,y+26,764,10); fill(ctx,'#D6C8E8',a)
    if glow>0:
        rr(ctx,130,r*SH-10,820,300,30); ctx.set_source(G(130,0,950,0,glow)); ctx.set_line_width(8); ctx.stroke()
def draw_case(ctx,t):
    s,wy,sy=cam(t); k=cur(IT,t)
    ctx.save(); ctx.translate(W/2,sy); ctx.scale(s,s); ctx.translate(-W/2,-wy)
    # case back + sides
    rr(ctx,130,-60,820,6*SH+40,30); fill(ctx,'#FBF8FE'); rr(ctx,130,-60,820,6*SH+40,30); stroke(ctx,'#E7DDF3',6)
    pick=T_CTA<=t and t>SEG['cta2']['t0']+0.3
    for r in range(6):
        g=0.0
        if pick and r==1: g=spring(clamp((t-SEG['cta2']['t0']-0.3)/0.4))
        plank(ctx,r,1,min(1,g))
        # shelf label plate
        lab=L[r][0]; lw=tw(lab,('Bold',22))+30
        rr(ctx,W/2-lw/2,r*SH+282,lw,36,10); fill(ctx,'#FFFFFF'); rr(ctx,W/2-lw/2,r*SH+282,lw,36,10); stroke(ctx,'#D6C8E8',2)
        text(ctx,lab,('Bold',22),W/2,r*SH+300,MUTED,1,'cm')
    for j in range(N):
        r,i=divmod(j,5); x=BX[i]; y=r*SH+250
        if T_HOOK_END<=t<T_CTA and j==k:
            rr(ctx,x-BW/2,y-bh(j),BW,bh(j),10); ctx.set_dash([10,8]); stroke(ctx,'#CDBFE0',3); ctx.set_dash([]); continue
        if t<T_HOOK_END:
            pe=1.0
            if pe<=0: continue
            ctx.save(); ctx.translate(x,y); ctx.scale(1,pe); ctx.translate(-x,-y); spine(ctx,x,y,j); ctx.restore(); continue
        got=(j<=k) if t<T_CTA else True
        dim=(T_HOOK_END<=t<T_CTA and not got) or (pick and r!=1)
        spine(ctx,x,y,j,1,dim)
    ctx.restore()
def cover(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t); ag=AG[k]; a0=IT[k][0]; u=t-a0; r,i=divmod(k,5)
    sx,sy,s=w2s(t,BX[i],r*SH+250-bh(k)/2)
    q=eio(clamp(u/0.32)); cw,ch=580,700; cx,cy=W/2,1000
    x=sx+(cx-sx)*q; y=sy+(cy-sy)*q; sc=(0.25+0.75*q)
    ctx.save(); ctx.translate(x,y); ctx.rotate((1-q)*-0.25); ctx.scale(sc,sc)
    col=bcol(k); light=col=='#F3ECFB'
    draw_shadow(ctx,-cw/2,-ch/2,cw,ch,26,40,0.18)
    rr(ctx,-cw/2,-ch/2,cw,ch,26); fill(ctx,'#FFFFFF')
    rr(ctx,-cw/2,-ch/2,70,ch,26); fill(ctx,col); ctx.rectangle(-cw/2+40,-ch/2,30,ch); fill(ctx,col)
    ctx.rectangle(-cw/2+70,-ch/2,6,ch); fill(ctx,'#000000',0.08)
    blit(ctx,avatar(ag[3].split('/')[0],170),-85+35,-ch/2+48)
    circle(ctx,35,-ch/2+133,92); ctx.set_source(G(-60,0,130,0)); ctx.set_line_width(6); ctx.stroke()
    nm=ag[2]; f=('Black',50); lines=[nm]
    if tw(nm,f)>cw-140:
        ws=nm.split(); best=None
        for c in range(1,len(ws)):
            l1=' '.join(ws[:c]); l2=' '.join(ws[c:]); m=max(tw(l1,f),tw(l2,f))
            if best is None or m<best[0]: best=(m,[l1,l2])
        lines=best[1]
        while max(tw(l,f) for l in lines)>cw-140: f=(f[0],f[1]-2)
    yy=-ch/2+262
    for ln in lines: text(ctx,ln,f,35,yy,INK,1,'ct'); yy+=f[1]+8
    rf=('Medium',24)
    while tw(ag[3],rf)>cw-140 and rf[1]>16: rf=(rf[0],rf[1]-1)
    text(ctx,ag[3],rf,35,yy+10,MUTED,1,'ct')
    sv=int(ag[4]*ease(clamp(u/0.7))); st=f'{sv:,}'; sw=tw(st,('ExtraBold',46))
    star(ctx,35-sw/2-20,yy+92,20,G(-200,0,200,0)); text(ctx,st,('ExtraBold',46),35-sw/2+8,yy+66,V)
    # note, wrapped
    words=ag[5].split(); l=''; ly=yy+150; nf=('SemiBold',28)
    for w_ in words:
        if tw((l+' '+w_).strip(),nf)>cw-150: text(ctx,l,nf,35,ly,'#4A4058',1,'ct'); ly+=38; l=w_
        else: l=(l+' '+w_).strip()
    if l: text(ctx,l,nf,35,ly,'#4A4058',1,'ct')
    lab=f'BOOK {k+1} OF 30'; text(ctx,lab,('Black',22),35,ch/2-44,M,1,'ct',track=2)
    ctx.restore()
def tally(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t); x0=W/2-(30*28-8)/2; y=1400
    for j in range(N):
        x=x0+j*28; got=j<=k
        rr(ctx,x,y+(0 if got else 8),20,56 if got else 48,5); fill(ctx,(V if bcol(j)=='#F3ECFB' else bcol(j)) if got else '#E9E2F3')
    text(ctx,f'{k+1} / {N} '+TX('shelf_word','on your shelf'),('Bold',30),W/2,1478,MUTED,1,'ct')
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','30 FREE GITHUB REPOS'),('Black',74),W/2,140,INK,1,'ct')
        text(ctx,TX('hook2','BETTER THAN COLLEGE'),('Black',74),W/2,224,V,1,'ct')
        n=int(TOTAL*(0.72+0.28*ease(clamp(t/1.6)))); st=f'{n:,}'; f=('ExtraBold',50); rest=TX('stars_label','GitHub stars · $0 tuition')
        tot=tw(st,f)+16+tw(rest,('SemiBold',32))+46; x0=W/2-tot/2
        star(ctx,x0+18,352,20,G(x0,0,x0+40,0)); text(ctx,st,f,x0+46,324,V); text(ctx,rest,('SemiBold',32),x0+62+tw(st,f),336,MUTED)
        return
    if t>=T_CTA: return
    k=cur(IT,t); r=k//5; e=spring(clamp((t-IT[r*5][0]+0.25)/0.4))
    lab=f'SHELF {r+1} OF 6'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,130,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,157,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,L[r][0],('Black',78),W/2,205,INK,min(1,e),'ct'); ctx.restore()
def cta_pick(ctx,t):
    u=t-T_CTA; e=spring(clamp(u/0.45))
    text(ctx,TX('cta1',"Don't bookmark"),('Black',80),W/2,140,INK,min(1,e),'ct'); text(ctx,TX('cta_strike','all 30'),('Black',80),W/2,228,INK,min(1,e),'ct')
    ww=tw(TX('cta_strike','all 30'),('Black',80)); strike(ctx,W/2-ww/2-10,276,W/2+ww/2+10,clamp((u-0.45)/0.3),RED,9)
    t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
    if e2>0: text(ctx,TX('cta2','Pick one shelf.'),('ExtraBold',54),W/2,318,V,min(1,e2),'ct')
    if u>t2+1.0:
        k3=spring(clamp((u-t2-1.0)/0.4)); x,y,w,h=170,1420,740,110
        draw_shadow(ctx,x,y,w,h,30,24,0.12,min(1,k3)); rr(ctx,x,y,w,h,30); fill(ctx,'#FFFFFF',min(1,k3))
        rr(ctx,x+34,y+33,44,44,12); stroke(ctx,V,4,min(1,k3)); check(ctx,x+56,y+55,16,GREEN,min(1,k3),clamp((u-t2-1.3)/0.3))
        text(ctx,TX('cta_task','Build 1 thing from it'),('ExtraBold',42),x+104,y+55,INK,min(1,k3),'lm')
CAP=mkcap(segs,y=1640)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW: header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    draw_case(ctx,t)
    ctx.set_source(lina(0,0,0,420,[(0,'#FFFFFF',1),(0.78,'#FFFFFF',0.94),(1,'#FFFFFF',0)])); ctx.rectangle(0,0,W,420); ctx.fill()
    if T_HOOK_END<=t<T_CTA:
        ctx.set_source(lina(0,700,0,860,[(0,'#FFFFFF',0),(1,'#FFFFFF',0.96)])); ctx.rectangle(0,700,W,H-700); ctx.fill()
    header(ctx); top(ctx,t)
    if t>=T_CTA: cta_pick(ctx,t)
    cover(ctx,t); tally(ctx,t); CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.5,sfx_whoosh(0.6,0.2))]
for j,(a0,b0) in enumerate(IT):
    EV.append((a0,sfx_whoosh(0.16,0.09))); EV.append((a0+0.3,sfx_thud(0.12)))
    if j%5==0 and j>0: EV.append((a0-0.25,sfx_whoosh(0.5,0.15)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(SEG['cta2']['t0']+0.3,sfx_pop(1100,800,0.06,0.14)),(SEG['cta2']['t0']+1.3,sfx_ding(0.14))]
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
