import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
# board
BX,BY,BW,BH=60,330,960,1000; CELL=48
COLS=BW//CELL; RWS=BH//CELL
def gp(c,r): return BX+CELL*(c+0.5), BY+CELL*(r+0.5)
# pellet grid cells per row (5 per row), hand-placed zigzags
CELLS=[[(4,4),(15,3),(16,11),(5,13),(10,8)],
       [(3,18),(9,16),(16,18),(17,7),(10,3)],
       [(2,9),(7,6),(13,10),(18,15),(12,19)],
       [(6,20),(2,15),(8,11),(15,6),(18,2)],
       [(13,2),(7,3),(3,7),(9,13),(14,15)]]
PEL=[gp(*CELLS[j//5][j%5]) for j in range(N)]
START=gp(10,12)
# build L-shaped path through pellets
pts=[START]; marks=[]
cx,cy=START
for j,(px,py) in enumerate(PEL):
    if j%2==0: pts.append((px,cy)); pts.append((px,py))
    else: pts.append((cx,py)); pts.append((px,py))
    cx,cy=px,py; marks.append(len(pts)-1)
# dedupe + cumulative
P=[pts[0]]; MK=[]
for i,p in enumerate(pts[1:],1):
    if abs(p[0]-P[-1][0])+abs(p[1]-P[-1][1])>0.5: P.append(p)
    if i in marks: MK.append(len(P)-1)
CUM=[0.0]
for i in range(1,len(P)): CUM.append(CUM[-1]+math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]))
S_EAT=[CUM[m] for m in MK]
def at(s):
    s=max(0,min(CUM[-1],s))
    import bisect
    i=max(1,bisect.bisect_left(CUM,s)); i=min(i,len(P)-1)
    a,b=CUM[i-1],CUM[i]; u=0 if b==a else (s-a)/(b-a)
    return P[i-1][0]+(P[i][0]-P[i-1][0])*u, P[i-1][1]+(P[i][1]-P[i-1][1])*u, (P[i][0]-P[i-1][0], P[i][1]-P[i-1][1])
T_EAT=[a+0.12 for a,b in IT]
def head_s(t):
    if t>=T_CTA or t<T_HOOK_END: return CUM[-1] if (t>=T_CTA or t<T_HOOK_END) else 0
    if t<T_EAT[0]:
        u=clamp((t-T_HOOK_END)/(T_EAT[0]-T_HOOK_END)); return S_EAT[0]*eio(u)
    for j in range(N-1):
        if t<T_EAT[j+1]:
            u=clamp((t-T_EAT[j])/(T_EAT[j+1]-T_EAT[j])); return S_EAT[j]+(S_EAT[j+1]-S_EAT[j])*eio(u)
    return S_EAT[-1]
def eaten(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for te in T_EAT if t>=te)
SP=76
def board(ctx,t,dim_rows=None):
    # board frame + grid
    draw_shadow(ctx,BX-10,BY-10,BW+20,BH+20,36,30,0.10); rr(ctx,BX-10,BY-10,BW+20,BH+20,36); fill(ctx,'#FFFFFF')
    rr(ctx,BX,BY,BW,BH,28); fill(ctx,'#FBF9FE')
    ctx.set_line_width(1.5)
    for c in range(1,COLS):
        ctx.move_to(BX+c*CELL,BY+6); ctx.line_to(BX+c*CELL,BY+BH-6)
    for r in range(1,RWS):
        ctx.move_to(BX+6,BY+r*CELL); ctx.line_to(BX+BW-6,BY+r*CELL)
    ctx.set_source_rgba(*hexc('#EEE8F6')); ctx.stroke()
    n=eaten(t); hs=head_s(t)
    # pellets of the current row not yet eaten
    if T_HOOK_END<=t<T_CTA:
        k=cur(IT,t); r=max(0,k//5) if k>=0 else 0
        if k>=0 and k%5==4 and t>T_EAT[k]+0.25 and r+1<NR: r=r+1
        for j in range(r*5,r*5+5):
            if j<n: continue
            x,y=PEL[j]; ap=spring(clamp((t-max(T_HOOK_END,IT[r*5][0]-0.6 if r>0 else T_HOOK_END)-(j%5)*0.06)/0.35))
            pul=1+0.06*math.sin(t*6+j)
            circle(ctx,x,y,40*pul*ap); ctx.set_source(G(x-40,y-40,x+40,y+40,0.9)); ctx.fill()
            blit(ctx,avatar(AG[j][3].split('/')[0],64),x,y,min(1,ap),ap,'cm')
    # body trail
    tail_s=max(0,hs-SP*(n+0.6))
    if hs-tail_s>2:
        steps=max(2,int((hs-tail_s)/6)); 
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        x0,y0,_=at(tail_s); ctx.move_to(x0,y0)
        for q in range(1,steps+1):
            x,y,_=at(tail_s+(hs-tail_s)*q/steps); ctx.line_to(x,y)
        ctx.set_line_width(54); ctx.set_source(G(BX,BY,BX+BW,BY+BH,1)); ctx.stroke()
    # beads (first eaten nearest the head)
    for i in range(n-1,-1,-1):
        s=hs-SP*(i+1)
        x,y,_=at(max(0,s))
        rr_=i//5; al=1.0
        if dim_rows is not None and rr_ not in dim_rows: al=0.25
        sc=1.0
        if T_HOOK_END<=t<T_CTA and i==n-1: sc=spring(clamp((t-T_EAT[i])/0.3))
        circle(ctx,x,y,38*sc); fill(ctx,"#FFFFFF",al)
        blit(ctx,avatar(AG[i][3].split("/")[0],66,gray=(al<1)),x,y,al,sc,'cm')
    # head
    x,y,(dx,dy)=at(hs); L_=math.hypot(dx,dy) or 1; ux,uy=dx/L_,dy/L_
    if t<T_HOOK_END or t>=T_CTA: ux,uy=(ux,uy)
    circle(ctx,x,y,38); ctx.set_source(G(x-38,y-38,x+38,y+38)); ctx.fill()
    px,py=-uy,ux
    for sgn in (-1,1):
        ex,ey=x+ux*12+px*14*sgn,y+uy*12+py*14*sgn
        circle(ctx,ex,ey,9); fill(ctx,'#FFFFFF'); circle(ctx,ex+ux*3,ey+uy*3,4.5); fill(ctx,INK)
    if int(t*3)%2==0:
        ctx.set_line_width(5); ctx.move_to(x+ux*38,y+uy*38); ctx.line_to(x+ux*58,y+uy*58)
        ctx.set_source_rgba(*hexc(M)); ctx.stroke()
    # eat pop text
    if T_HOOK_END<=t<T_CTA:
        k=n-1
        if k>=0 and t-T_EAT[k]<0.7:
            u=(t-T_EAT[k])/0.7; X,Y=PEL[k]
            text(ctx,f'+{kstars(AG[k][4])}',('Black',34),X,Y-50-40*u,O,1-u,'cm')
def hud(ctx,t):
    n=eaten(t) if T_HOOK_END<=t<T_CTA else N
    y=BY+22
    lab=f'SCORE {n:02d}/{N}'; f=('MonoB',30)
    rr(ctx,BX+18,y,tw(lab,f)+36,50,25); fill(ctx,INK,0.92); text(ctx,lab,f,BX+36,y+25,'#FFFFFF',1,'lm')
    s=sum(a[4] for a in AG[:n]) if T_HOOK_END<=t<T_CTA else TOTAL
    st=f'{s:,}'; f2=('ExtraBold',32); w2=tw(st,f2)+70
    rr(ctx,BX+BW-18-w2,y,w2,50,25); fill(ctx,'#FFFFFF'); stroke(ctx,'#E6DDF3',2)
    star(ctx,BX+BW-18-w2+28,y+25,13,G(0,0,40,0)); text(ctx,st,f2,BX+BW-18-w2+48,y+25,V,1,'lm')
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','25 PYTHON LIBRARIES'),('Black',82),W/2,140,INK,1,'ct')
        text(ctx,TX('hook2','THAT FEEL LIKE CHEATING'),('Black',62),W/2,232,V,1,'ct')
        return
    if t>=T_CTA: return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'LEVEL {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',78),W/2,212,INK,min(1,e),'ct'); ctx.restore()
def info(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t)
    if k<0:
        e=ease(clamp((t-T_HOOK_END)/0.3)); text(ctx,'PRESS START',('MonoB',44),W/2,1430,V,e*(0.5+0.5*math.sin(t*10)),'cm'); return
    a=AG[k]; u=t-IT[k][0]; e=spring(clamp(u/0.35)); al=min(1,e)
    x,y,w,h=60,1362,960,190
    ctx.save(); ctx.translate(0,(1-e)*40)
    draw_shadow(ctx,x,y,w,h,32,28,0.12,al); rr(ctx,x,y,w,h,32); fill(ctx,'#FFFFFF',al)
    blit(ctx,avatar(a[3].split('/')[0],116),x+30,y+37,al)
    text(ctx,a[2],('ExtraBold',48),x+172,y+30,INK,al)
    text(ctx,'github.com/'+a[3],('Medium',24),x+172,y+90,MUTED,al)
    star(ctx,x+184,y+144,15,G(x,0,x+w,0,al)); text(ctx,f'{a[4]:,}',('ExtraBold',32),x+206,y+126,V,al)
    nf=('SemiBold',27); nt=a[5]
    text(ctx,nt,nf,x+206+tw(f'{a[4]:,}',('ExtraBold',32))+24,y+130,INK,al)
    ctx.restore()
def cta(ctx,t):
    u=t-T_CTA; e=spring(clamp(u/0.45))
    text(ctx,TX('cta1',"Don't learn all 25"),('Black',72),W/2,140,INK,min(1,e),'ct')
    ww=tw(TX('cta_strike','all 25'),('Black',72)); x1=W/2+tw(TX('cta1',"Don't learn all 25"),('Black',72))/2
    strike(ctx,x1-ww-8,186,x1+8,clamp((u-0.45)/0.3),RED,8)
    t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
    if e2>0: text(ctx,TX('cta2','Pick the row you need.'),('ExtraBold',52),W/2,232,V,min(1,e2),'ct')
CAP=mkcap(segs,y=1640)
def dimrows(t):
    if t>=T_CTA and t-T_CTA>SEG['cta2']['t0']-T_CTA+0.3: return {0}
    return None
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t)
    if t>=T_CTA: cta(ctx,t)
    board(ctx,t,dimrows(t)); hud(ctx,t)
    if t<T_HOOK_END:
        txt_=f'{TOTAL:,}'; f=('ExtraBold',40); lab=TX('stars_label','GitHub stars · all free')
        tot=tw(txt_,f)+tw(lab,('SemiBold',30))+70; x0=W/2-tot/2; y=1400
        star(ctx,x0+18,y+22,18,G(x0,0,x0+40,0)); text(ctx,txt_,f,x0+44,y,V); text(ctx,lab,('SemiBold',30),x0+58+tw(txt_,f),y+8,MUTED)
    info(ctx,t)
    if t>=T_CTA and dimrows(t):
        x,y,w,h=150,1380,780,110; k3=spring(clamp((t-SEG['cta2']['t0']-0.3)/0.4))
        draw_shadow(ctx,x,y,w,h,30,24,0.12,min(1,k3)); rr(ctx,x,y,w,h,30); fill(ctx,'#FFFFFF',min(1,k3))
        text(ctx,TX('cta_pick','Speed it up  ·  this week'),('ExtraBold',42),W/2,y+55,INK,min(1,k3),'cm')
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18)),(T_HOOK_END+0.05,sfx_tick(0.12))]
for j,te in enumerate(T_EAT):
    EV.append((te,sfx_pop(1100+40*(j%5),800,0.05,0.14)))
    if j%5==0 and j>0: EV.append((IT[j][0]-0.25,sfx_whoosh(0.4,0.12)))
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
