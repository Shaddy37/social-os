import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.35; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
LV=[l for l,_ in SPEC_ROWS] or ['Start from zero','Build your own LLM','Build agents','RAG and fine-tuning','Ship real apps']
XS=[170,355,540,725,910]; WY=[0,-46,18,-34,8]; ROWH=560
def npos(j):
    r,i=divmod(j,5); i2=i if r%2==0 else 4-i
    return XS[i2], r*ROWH+WY[i2]
def path_pts():
    pts=[]
    P=[npos(j) for j in range(N)]
    # catmull-rom through nodes, with side loops between levels
    ctrl=[]
    for j in range(N):
        ctrl.append(P[j])
        if j%5==4 and j<N-1:
            r=j//5; x=1020 if r%2==0 else 60; ctrl.append((x,r*ROWH+ROWH*0.5))
    C=[ctrl[0]]+ctrl+[ctrl[-1]]; out=[]; idx=[]
    for k in range(1,len(C)-2):
        p0,p1,p2,p3=C[k-1],C[k],C[k+1],C[k+2]
        if p1 in P: idx.append(len(out))
        for s in range(24):
            u=s/24; u2=u*u; u3=u2*u
            x=0.5*((2*p1[0])+(-p0[0]+p2[0])*u+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*u2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*u3)
            y=0.5*((2*p1[1])+(-p0[1]+p2[1])*u+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*u2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*u3)
            out.append((x,y))
    out.append(ctrl[-1]); idx.append(len(out)-1)
    return out,idx
PTS,PIDX=path_pts()
def cam(t):
    """returns scale, world-y at screen center-y, screen center-y"""
    full=(0.54,2.0*ROWH,1160)
    if t<T_HOOK_END-0.5: return full
    if t>=T_CTA:
        q=eio(clamp((t-T_CTA)/0.6)); a=cam(T_CTA-0.01); return tuple(a[i]+(full[i]-a[i])*q for i in range(3))
    k=max(0,cur(IT,t)); r=k//5
    tgt=(1.0,r*ROWH,700)
    if t<T_HOOK_END+0.2:
        q=eio(clamp((t-(T_HOOK_END-0.5))/0.7)); return tuple(full[i]+(tgt[i]-full[i])*q for i in range(3))
    if k>=1 and k%5==0:
        a0=IT[k][0]; q=eio(clamp((t-a0+0.25)/0.55))
        prev=(1.0,(r-1)*ROWH,700); return tuple(prev[i]+(tgt[i]-prev[i])*q for i in range(3))
    return tgt
def collected(t):
    if t<T_HOOK_END: return N  # hook shows the full map
    if t>=T_CTA: return N
    return cur(IT,t)+1
def draw_world(ctx,t):
    s,wy,sy=cam(t)
    ctx.save(); ctx.translate(W/2,sy); ctx.scale(s,s); ctx.translate(-W/2,-wy)
    n=collected(t); k=cur(IT,t)
    # base path, dashed
    ctx.set_dash([18,16]); line(ctx,PTS); stroke(ctx,'#DCD3E8',10); ctx.set_dash([])
    # progress path
    if t<T_HOOK_END: upto=len(PTS)-1; hp=0.55+0.45*clamp(t/0.9); upto=int(upto*ease(hp))
    elif t>=T_CTA: upto=len(PTS)-1
    else:
        a0=IT[k][0]; q=eio(clamp((t-a0)/0.4)); prev=PIDX[k-1] if k>0 else 0
        upto=int(prev+(PIDX[k]-prev)*q)
    if upto>1:
        seg=PTS[:upto+1]; line(ctx,seg); ctx.set_source(lin(0,-200,0,5*ROWH,[(0,V),(0.5,M),(1,O)])); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    # level flags
    for r in range(5):
        x0=60 if r%2==0 else W-60; y=r*ROWH-215; lab=f'LEVEL {r+1}'
        fw=tw(lab,('Black',30))+44; fx=x0 if r%2==0 else x0-fw
        rr(ctx,fx,y,fw,58,29); ctx.set_source(G(fx,0,fx+fw,0)); ctx.fill()
        text(ctx,lab,('Black',30),fx+fw/2,y+29,'#FFFFFF',1,'cm')
        if s<0.8:
            text(ctx,LV[r],('ExtraBold',54),fx+(fw+16 if r%2==0 else -16),y+29,INK,1,'lm' if r%2==0 else 'rm')
    # nodes
    for j,a in enumerate(AG):
        x,y=npos(j); got=j<n
        pe=1.0
        if t<T_HOOK_END: pe=1.0 if j<14 else spring(clamp((t-(j-14)*0.03)/0.35))
        if pe<=0: continue
        R=66
        if j==k and T_HOOK_END<=t<T_CTA:
            a0=IT[k][0]; q=spring(clamp((t-a0-0.1)/0.45)); R=66+22*q
            circle(ctx,x,y,R+18+6*math.sin(t*6)); fill(ctx,M,0.10)
        circle(ctx,x,y,(R+8)*pe); fill(ctx,'#FFFFFF')
        blit(ctx,avatar(a[3].split('/')[0],int(R*2),not got),x-R*pe,y-R*pe,1,pe)
        circle(ctx,x,y,(R+6)*pe)
        if got: ctx.set_source(G(x-R,y,x+R,y)); ctx.set_line_width(7); ctx.stroke()
        else: stroke(ctx,'#E4DCEE',5)
        if got and j!=k and T_HOOK_END<=t<T_CTA: check(ctx,x+R*0.72,y-R*0.72,17,GREEN)
    ctx.restore()
def info_card(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t); a=AG[k]; a0=IT[k][0]; u=t-a0
    e=spring(clamp(u/0.35)); x,y,w,h=60,980,960,330; yy=y+(1-e)*60; al=min(1,e)
    draw_shadow(ctx,x,yy,w,h,40,34,0.13,al); rr(ctx,x,yy,w,h,40); fill(ctx,'#FFFFFF',al)
    blit(ctx,avatar(a[3].split('/')[0],132),x+44,yy+44,al)
    circle(ctx,x+110,yy+110,72); ctx.set_source(G(x+38,0,x+182,0,al)); ctx.set_line_width(5); ctx.stroke()
    f=('ExtraBold',54)
    while tw(a[2],f)>w-280 and f[1]>34: f=(f[0],f[1]-2)
    text(ctx,a[2],f,x+210,yy+52,INK,al)
    text(ctx,'github.com/'+a[3],('Medium',26),x+212,yy+128,MUTED,al)
    sv=int(a[4]*ease(clamp(u/0.7))); st=f'{sv:,}'
    star(ctx,x+232,yy+194,20,G(x,0,x+w,0,al)); text(ctx,st,('ExtraBold',44),x+264,yy+170,V,al)
    text(ctx,'stars',('SemiBold',30),x+272+tw(st,('ExtraBold',44)),yy+180,MUTED,al)
    text(ctx,a[5],('SemiBold',32),x+44,yy+262,INK,al)
    # step chip
    lab=f'{k%5+1} of 5'; cw=tw(lab,('Bold',26))+34
    rr(ctx,x+w-cw-34,yy+40,cw,46,23); fill(ctx,LAV,al); text(ctx,lab,('Bold',26),x+w-34-cw/2,yy+63,V,al,'cm')
def xp_bar(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    n=collected(t); k=cur(IT,t); a0=IT[k][0]; q=ease(clamp((t-a0)/0.4)); v=(k+q)/N
    x,y,w,h=120,1400,840,30
    text(ctx,'XP',('Black',30),x-60,y+15,INK,1,'lm')
    rr(ctx,x,y,w,h,15); fill(ctx,'#EEE8F6')
    if v>0: rr(ctx,x,y,max(h,w*v),h,15); ctx.set_source(G(x,0,x+w,0)); ctx.fill()
    text(ctx,f'{n} / {N} repos',('Bold',30),x+w,y+56,MUTED,1,'rt')
def top(ctx,t):
    if t<T_HOOK_END:
        e=1.0
        text(ctx,TX('hook1','25 FREE GITHUB REPOS'),('Black',76),W/2,150,INK,e,'ct')
        text(ctx,TX('hook2','TO LEARN AI'),('Black',96),W/2,240,V,e,'ct')
        p=clamp(t/1.6); n=int(TOTAL*(0.72+0.28*ease(p)))
        txt_=f'{n:,}'; f=('ExtraBold',50); tot=tw(txt_,f)+16+tw(TX('stars_label','GitHub stars · 5 levels · $0'),('SemiBold',32))+40
        x0=W/2-tot/2; star(ctx,x0+18,404,20,G(x0,0,x0+40,0,e)); text(ctx,txt_,f,x0+46,376,V,e)
        text(ctx,TX('stars_label','GitHub stars · 5 levels · $0'),('SemiBold',32),x0+46+tw(txt_,f)+16,388,MUTED,e)
        return
    if t>=T_CTA: return
    k=cur(IT,t); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'LEVEL {r+1} OF 5'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,140,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,167,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,LV[r],('Black',80),W/2,220,INK,min(1,e),'ct'); ctx.restore()
def cta_pick(ctx,t):
    u=t-T_CTA; e=spring(clamp(u/0.45))
    text(ctx,TX('cta1',"Don't start"),('Black',82),W/2,150,INK,min(1,e),'ct')
    text(ctx,TX('cta_strike','all 25'),('Black',82),W/2,242,INK,min(1,e),'ct')
    ww=tw(TX('cta_strike','all 25'),('Black',82)); strike(ctx,W/2-ww/2-10,292,W/2+ww/2+10,clamp((u-0.45)/0.3),RED,9)
    t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
    if e2>0:
        text(ctx,TX('cta2','Pick your level.'),('ExtraBold',56),W/2,350,V,min(1,e2),'ct')
    # tap level flag via cursor + dim the rest (draw overlay on world in screen coords)
    if u>t2+0.3:
        s,wy,sy=cam(t); r=0
        fx=W/2+(60-W/2)*s; fy=sy+(r*ROWH-215-wy)*s
        q=eio(clamp((u-t2-0.3)/0.6)); cx=W/2+(fx+60-W/2)*q; cy=1500+(fy+30-1500)*q
        if q>=1:
            k2=spring(clamp((u-t2-0.9)/0.4)); circle(ctx,fx+60,fy+15,40+30*k2); fill(ctx,M,0.25*(1-k2))
        cursor(ctx,cx,cy,1,1.3)
    if u>t2+1.2:
        k3=spring(clamp((u-t2-1.2)/0.4)); x,y,w,h=150,1380,780,110
        draw_shadow(ctx,x,y,w,h,30,24,0.12,min(1,k3)); rr(ctx,x,y,w,h,30); fill(ctx,'#FFFFFF',min(1,k3))
        rr(ctx,x+34,y+33,44,44,12); stroke(ctx,V,4,min(1,k3)); check(ctx,x+56,y+55,16,GREEN,min(1,k3),clamp((u-t2-1.5)/0.3))
        text(ctx,TX('cta_task','Finish 1 repo this month'),('ExtraBold',42),x+104,y+55,INK,min(1,k3),'lm')
CAP=mkcap(segs,y=1640)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    draw_world(ctx,t)
    # top fade so headline reads
    ctx.set_source(lina(0,0,0,440,[(0,'#FFFFFF',1),(0.75,'#FFFFFF',0.92),(1,'#FFFFFF',0)])); ctx.rectangle(0,0,W,440); ctx.fill()
    header(ctx); top(ctx,t)
    if t>=T_CTA: cta_pick(ctx,t)
    if T_HOOK_END<=t<T_CTA:
        ctx.set_source(lina(0,1180,0,1420,[(0,'#FFFFFF',0),(1,'#FFFFFF',1)])); ctx.rectangle(0,1180,W,H-1180); ctx.fill()
    info_card(ctx,t); xp_bar(ctx,t)
    CAP.draw(ctx,t); handle(ctx)
EV=[((j-14)*0.03,sfx_pop(1300,1000,0.04,0.05)) for j in range(14,N)]+[(T_HOOK_END-0.5,sfx_whoosh(0.6,0.2))]
for j,(a0,b0) in enumerate(IT):
    EV.append((a0+0.1,sfx_pop(900,700,0.05,0.12)))
    if j%5==0 and j>0: EV.append((a0-0.25,sfx_whoosh(0.5,0.16)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(SEG['cta2']['t0']+0.9,sfx_pop(1200,900,0.06,0.14)),(SEG['cta2']['t0']+1.5,sfx_ding(0.14))]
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
