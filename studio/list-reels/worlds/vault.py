import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
CX,CY,R=540,860,400
def ang(j):
    # 4 quadrants, 5 bolts each, starting at top going clockwise, small gap between quadrants
    r,i=divmod(j,5); base=-90+r*90; return math.radians(base+9+i*18)
def locked(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for a,b in IT if t>=a+0.1)
def bolt_out(j,t):
    if t<T_HOOK_END or t>=T_CTA: return 1.0
    a=IT[j][0]+0.1
    return spring(clamp((t-a)/0.3)) if t>=a else 0.0
def vault(ctx,t,dimrow=None):
    n=locked(t)
    # frame
    draw_shadow(ctx,CX-R-30,CY-R-30,2*R+60,2*R+60,R+30,40,0.18)
    circle(ctx,CX,CY,R+30); fill(ctx,'#EDE7F5')
    circle(ctx,CX,CY,R+30); stroke(ctx,'#DCD2EA',4)
    # bolts (behind door rim)
    for j in range(N):
        a=ang(j); o=bolt_out(j,t); al=0.25 if (dimrow is not None and j//5!=dimrow) else 1.0
        r0=R-60; r1=R-60+70*o
        x0,y0=CX+math.cos(a)*r0,CY+math.sin(a)*r0; x1,y1=CX+math.cos(a)*r1,CY+math.sin(a)*r1
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(34)
        ctx.move_to(x0,y0); ctx.line_to(x1,y1)
        if o>0.05: ctx.set_source(G(x0,y0,x1,y1,al)); ctx.stroke()
        else: ctx.set_source_rgba(*hexc('#CFC6DD',al)); ctx.stroke()
    # door
    circle(ctx,CX,CY,R-20); ctx.set_source(rad(CX-120,CY-140,40,R+40,[(0,'#FFFFFF',1),(1,'#F1ECF8',1)])); ctx.fill()
    circle(ctx,CX,CY,R-20); stroke(ctx,'#D9CFE8',6)
    circle(ctx,CX,CY,R-70); stroke(ctx,'#ECE5F5',3)
    # avatar sockets on the door rim
    for j in range(N):
        a=ang(j); rr_=R-112; x,y=CX+math.cos(a)*rr_,CY+math.sin(a)*rr_
        al=0.25 if (dimrow is not None and j//5!=dimrow) else 1.0
        circle(ctx,x,y,36); fill(ctx,'#E9E2F3',al)
        if j<n:
            sc=1.0
            if T_HOOK_END<=t<T_CTA and j==n-1: sc=spring(clamp((t-IT[j][0]-0.1)/0.3))
            circle(ctx,x,y,40*sc); ctx.set_source(G(x-40,y-40,x+40,y+40,al)); ctx.fill()
            blit(ctx,avatar(AG[j][3].split('/')[0],64,gray=(al<1)),x,y,al,sc,'cm')
    # dial
    rot=(n*18 + (spring(clamp((t-IT[n-1][0]-0.1)/0.35))-1)*18 if (T_HOOK_END<=t<T_CTA and n>0) else n*18)
    ctx.save(); ctx.translate(CX,CY); ctx.rotate(math.radians(rot))
    circle(ctx,0,0,150); fill(ctx,'#FFFFFF'); circle(ctx,0,0,150); stroke(ctx,'#D9CFE8',5)
    for k in range(40):
        a=math.radians(k*9); l=18 if k%5==0 else 9
        ctx.move_to(math.cos(a)*(150-8),math.sin(a)*(150-8)); ctx.line_to(math.cos(a)*(150-8-l),math.sin(a)*(150-8-l))
    ctx.set_source_rgba(*hexc('#B9AFCB')); ctx.set_line_width(3); ctx.stroke()
    for k in range(3):
        a=math.radians(k*120+90); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(0,0); ctx.line_to(math.cos(a)*118,math.sin(a)*118); ctx.set_source(G(-100,-100,100,100)); ctx.stroke()
    ctx.restore()
    circle(ctx,CX,CY,78); fill(ctx,'#FFFFFF'); circle(ctx,CX,CY,78); stroke(ctx,'#E4DAF2',4)
    text(ctx,f'{n:02d}',('Black',58),CX,CY-10,INK,1,'cm'); text(ctx,f'of {N} locked',('Bold',20),CX,CY+34,MUTED,1,'cm')
    # pointer at top
    ctx.move_to(CX-16,CY-R-46); ctx.line_to(CX+16,CY-R-46); ctx.line_to(CX,CY-R-18); ctx.close_path(); fill(ctx,M)
def info(ctx,t):
    y=1330
    if t<T_HOOK_END or t>=T_CTA:
        txt_=f'{TOTAL:,}'; f=('ExtraBold',40); lab=TX('stars_label','GitHub stars · all free')
        tot=tw(txt_,f)+tw(lab,('SemiBold',30))+70; x0=W/2-tot/2
        star(ctx,x0+18,y+52,18,G(x0,0,x0+40,0)); text(ctx,txt_,f,x0+44,y+30,V); text(ctx,lab,('SemiBold',30),x0+58+tw(txt_,f),y+38,MUTED); return
    k=cur(IT,t)
    if k<0: return
    a=AG[k]; u=t-IT[k][0]; e=spring(clamp(u/0.35)); al=min(1,e)
    x,w,h=60,960,180
    ctx.save(); ctx.translate(0,(1-e)*40)
    draw_shadow(ctx,x,y,w,h,32,28,0.12,al); rr(ctx,x,y,w,h,32); fill(ctx,'#FFFFFF',al)
    blit(ctx,avatar(a[3].split('/')[0],112),x+30,y+34,al)
    text(ctx,a[2],('ExtraBold',46),x+168,y+28,INK,al)
    star(ctx,x+180,y+108,14,G(x,0,x+w,0,al)); text(ctx,f'{a[4]:,}',('ExtraBold',30),x+200,y+91,V,al)
    nf=('SemiBold',26); nt=a[5]
    while tw(nt,nf)>w-260-tw(f'{a[4]:,}',('ExtraBold',30)) and nf[1]>16: nf=(nf[0],nf[1]-1)
    text(ctx,nt,nf,x+222+tw(f'{a[4]:,}',('ExtraBold',30)),y+95,INK,al)
    text(ctx,'github.com/'+a[3],('Medium',22),x+168,y+140,MUTED,al)
    ctx.restore()
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','20 FREE TOOLS THAT MAKE'),('Black',68),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','YOU VERY HARD TO HACK'),('Black',74),W/2,212,V,1,'ct'); return
    if t>=T_CTA:
        u=t-T_CTA; e=spring(clamp(u/0.45))
        text(ctx,TX('cta1',"Don't install all 20"),('Black',70),W/2,140,INK,min(1,e),'ct')
        ww=tw(TX('cta_strike','all 20'),('Black',70)); x1=W/2+tw(TX('cta1',"Don't install all 20"),('Black',70))/2
        strike(ctx,x1-ww-8,184,x1+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','Start with the first row, today.'),('ExtraBold',48),W/2,238,V,min(1,e2),'ct')
        return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'LAYER {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',74),W/2,212,INK,min(1,e),'ct'); ctx.restore()
CAP=mkcap(segs,y=1600)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t)
    dr=0 if (t>=T_CTA and t-T_CTA>SEG['cta2']['t0']-T_CTA+0.2) else None
    vault(ctx,t,dr); info(ctx,t)
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
for j,(a,b) in enumerate(IT):
    EV.append((a+0.1,sfx_thud(0.2))); EV.append((a+0.14,sfx_tick(0.12)))
    if j%5==0 and j>0: EV.append((a-0.25,sfx_whoosh(0.4,0.12)))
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
