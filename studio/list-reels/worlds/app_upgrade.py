import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.35; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
WX,WY,WW,WH=90,400,900,740
def Q(j,t):
    if t<T_HOOK_END or t>=T_CTA: return 1.0
    return eio(clamp((t-IT[j][0]-0.12)/0.35))
def mix(a,b,q): return a+(b-a)*q
def glyph(ctx,kind,x,y,s,col,a=1.0):
    ctx.set_line_width(max(2,s*0.11)); ctx.set_line_cap(1); ctx.set_line_join(1); c=hexc(col,a); ctx.set_source_rgba(*c)
    if kind=='home':
        ctx.move_to(x-s/2,y); ctx.line_to(x,y-s/2); ctx.line_to(x+s/2,y); ctx.stroke(); ctx.rectangle(x-s*0.33,y,s*0.66,s*0.45); ctx.stroke()
    elif kind=='folder':
        ctx.move_to(x-s/2,y-s*0.3); ctx.line_to(x-s*0.1,y-s*0.3); ctx.line_to(x,y-s*0.18); ctx.line_to(x+s/2,y-s*0.18); ctx.line_to(x+s/2,y+s*0.35); ctx.line_to(x-s/2,y+s*0.35); ctx.close_path(); ctx.stroke()
    elif kind=='inbox':
        ctx.rectangle(x-s/2,y-s*0.35,s,s*0.7); ctx.stroke(); ctx.move_to(x-s/2,y); ctx.line_to(x-s*0.2,y); ctx.line_to(x-s*0.1,y+s*0.15); ctx.line_to(x+s*0.1,y+s*0.15); ctx.line_to(x+s*0.2,y); ctx.line_to(x+s/2,y); ctx.stroke()
    elif kind=='gear':
        circle(ctx,x,y,s*0.18); ctx.stroke(); circle(ctx,x,y,s*0.4); ctx.stroke()
    elif kind=='bell':
        ctx.move_to(x-s*0.35,y+s*0.25); ctx.curve_to(x-s*0.3,y-s*0.45,x+s*0.3,y-s*0.45,x+s*0.35,y+s*0.25); ctx.close_path(); ctx.stroke(); circle(ctx,x,y+s*0.38,s*0.07); ctx.fill()
    elif kind=='search':
        circle(ctx,x-s*0.08,y-s*0.08,s*0.28); ctx.stroke(); ctx.move_to(x+s*0.13,y+s*0.13); ctx.line_to(x+s*0.38,y+s*0.38); ctx.stroke()
    elif kind=='plus':
        ctx.move_to(x-s*0.3,y); ctx.line_to(x+s*0.3,y); ctx.move_to(x,y-s*0.3); ctx.line_to(x,y+s*0.3); ctx.stroke()
    elif kind=='chart':
        for i,hh in enumerate([0.3,0.6,0.45]): ctx.move_to(x-s*0.3+i*s*0.3,y+s*0.35); ctx.line_to(x-s*0.3+i*s*0.3,y+s*0.35-hh*s); ctx.stroke()
def T(ctx,s,size,x,y,col,a,anchor,qf,w='SemiBold'):
    """text that cross-fades from Serif (before) to Inter (after) by qf"""
    if qf<1: text(ctx,s,('Serif',int(size*1.05)),x,y,col if qf>0.5 else '#111111',a*(1-qf),anchor)
    if qf>0: text(ctx,s,(w,size),x,y,col,a*qf,anchor)
def card(ctx,x,y,w,h,q,qs=0.0,t=0):
    if q<1:
        ctx.rectangle(x,y,w,h); fill(ctx,'#FFFFFF',1-q); ctx.rectangle(x,y,w,h); stroke(ctx,'#9A9A9A',2,1-q)
    if q>0:
        draw_shadow(ctx,x,y,w,h,24,22,0.10,q); rr(ctx,x,y,w,h,24); fill(ctx,'#FFFFFF',q); rr(ctx,x,y,w,h,24); stroke(ctx,'#EEE7F6',2,q)
    if qs>0:
        ang=t*2.2; cx,cy=x+w/2,y+h/2; r=max(w,h)
        g=cairo.LinearGradient(cx+math.cos(ang)*r,cy+math.sin(ang)*r,cx-math.cos(ang)*r,cy-math.sin(ang)*r)
        for o,c in [(0,V),(0.5,M),(1,O)]: rr_=hexc(c,qs); g.add_color_stop_rgba(o,*rr_)
        rr(ctx,x,y,w,h,24); ctx.set_source(g); ctx.set_line_width(4); ctx.stroke()
def mockup(ctx,t,mode=None):
    q=[Q(j,t) for j in range(N)]
    if mode=='before': q=[0.0]*N
    if mode=='after': q=[1.0]*N
    qf=q[16]; qp=q[15]
    x,y,w,h=WX,WY,WW,WH
    # window
    if q[0]<1: ctx.rectangle(x,y,w,h); fill(ctx,'#FFFFFF',1); ctx.rectangle(x,y,w,h); stroke(ctx,'#7A7A7A',3,1-q[0])
    if q[0]>0: draw_shadow(ctx,x,y,w,h,34,40,0.16,q[0]); rr(ctx,x,y,w,h,34); fill(ctx,'#FFFFFF',q[0]); rr(ctx,x,y,w,h,34); stroke(ctx,'#E9E1F4',2,q[0])
    ctx.save(); rr(ctx,x,y,w,h,34*q[0]); ctx.clip()
    ctx.rectangle(x,y,w,56); fill(ctx,mix_col('#D9D9D9','#F7F4FB',q[0]))
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+34+i*28,y+28,9); fill(ctx,c if q[0]>0.5 else '#AAAAAA')
    # main bg (tailwind spacing): ugly table lines fade out, soft bg fades in
    ctx.rectangle(x+210,y+56,w-210,h-56); fill(ctx,'#FAF7FD',qp)
    # sidebar
    ctx.rectangle(x,y+56,210,h-56); fill(ctx,mix_col('#EFEFEF','#FFFFFF',q[0]))
    ctx.rectangle(x+209,y+56,2,h-56); fill(ctx,'#BBBBBB' if q[0]<0.5 else '#EFE8F7')
    T(ctx,'Acme',30,x+28,y+84,INK,1,'lt',qf,'Black')
    items=[('home','Home'),('folder','Projects'),('inbox','Inbox'),('gear','Settings')]
    for i,(g_,lab) in enumerate(items):
        yy=y+170+i*66
        if i==1 and q[0]>0: rr(ctx,x+14,yy-26,182,52,14); fill(ctx,LAV,q[0])
        if q[6]<1: circle(ctx,x+34,yy,5); fill(ctx,'#333333',1-q[6])
        if q[6]>0: glyph(ctx,g_,x+38,yy,26,V if i==1 else '#6B6280',q[6])
        T(ctx,lab,26,x+64,yy,INK if i==1 else '#4A4058',1,'lm',qf)
    # simple icons: connected brands
    if q[5]>0:
        T(ctx,'Connected',20,x+28,y+h-112,MUTED,q[5],'lt',qf)
        for i,c in enumerate(['#181717','#635BFF','#4285F4','#FF6A00']):
            circle(ctx,x+42+i*40,y+h-56,15); fill(ctx,c,q[5]); circle(ctx,x+42+i*40,y+h-56,6); fill(ctx,'#FFFFFF',q[5])
    mx=x+240; pad=mix(8,22,qp)
    # header
    by=-6*math.sin(t*5)*q[10] if 0<q[10]<=1 and T_HOOK_END<=t<T_CTA and IT[10][0]<t<IT[10][0]+1.2 else 0
    T(ctx,'Dashboard',40,mx,y+90+by,INK,1,'lt',qf,'ExtraBold')
    if q[7]>0: glyph(ctx,'search',x+w-110,y+110,30,'#6B6280',q[7]); glyph(ctx,'bell',x+w-56,y+108,30,'#6B6280',q[7]); circle(ctx,x+w-44,y+96,6); fill(ctx,M,q[7])
    # search input
    ix,iy,iw,ih=mx,y+170,400,64
    if q[2]<1: ctx.rectangle(ix,iy,iw,ih); fill(ctx,'#FFFFFF',1-q[2]); ctx.rectangle(ix,iy,iw,ih); stroke(ctx,'#767676',2,1-q[2])
    if q[2]>0:
        rr(ctx,ix,iy,iw,ih,18); fill(ctx,'#FFFFFF',q[2]); rr(ctx,ix-4,iy-4,iw+8,ih+8,22); ctx.set_source(G(ix,0,ix+iw,0,q[2]*0.8)); ctx.set_line_width(3); ctx.stroke()
        if q[7]>0: glyph(ctx,'search',ix+34,iy+32,24,MUTED,q[2])
    T(ctx,'Search projects...',24,ix+(60 if q[7]>0.5 else 16),iy+32,'#8F86A0',1,'lm',qf,'Medium')
    # button
    bx,bw=ix+iw+20,w-(ix+iw+20-x)-30
    if q[1]<1: ctx.rectangle(bx,iy,bw,ih); fill(ctx,'#E5E5E5',1-q[1]); ctx.rectangle(bx,iy,bw,ih); stroke(ctx,'#767676',2,1-q[1])
    if q[1]>0: rr(ctx,bx,iy,bw,ih,32); ctx.set_source(G(bx,0,bx+bw,0,q[1])); ctx.fill()
    tcol='#FFFFFF' if q[1]>0.5 else '#111111'
    if q[8]>0: glyph(ctx,'plus',bx+40,iy+32,26,tcol,q[8])
    T(ctx,'New project',24,bx+bw/2+(16*q[8]),iy+32,tcol,1,'cm',qf,'Bold')
    # stat card
    sx,sy,sw,sh=mx,y+262,300,200
    card(ctx,sx,sy,sw,sh,q[0],q[3] if q[3]<1 or True else 0,t)
    T(ctx,'Signups',22,sx+pad+6,sy+pad+10,MUTED,1,'lt',qf,'SemiBold')
    if q[9]>0: rr(ctx,sx+sw-70,sy+20,48,48,14); fill(ctx,LAV,q[9]); glyph(ctx,'chart',sx+sw-46,sy+44,26,V,q[9])
    if q[13]>0 and T_HOOK_END<=t<T_CTA:
        v=int(1284*ease(clamp((t-IT[13][0]-0.1)/0.9)))
    else: v=1284
    T(ctx,f'{v:,}' if qf>0.5 else str(v),58,sx+pad+6,sy+80,INK,1,'lt',qf,'Black')
    if q[0]>0: T(ctx,'+12% this week',20,sx+pad+6,sy+sh-44,GREEN,q[0],'lt',qf,'Bold')
    # chart card
    cx_,cy_,cw_,ch_=sx+sw+20,sy,w-(sx+sw+20-x)-30,sh
    card(ctx,cx_,cy_,cw_,ch_,q[0])
    hs=[0.45,0.7,0.5,0.85,0.62,0.95]
    for i,hh in enumerate(hs):
        bw2=34; gx=cx_+28+i*(bw2+14); base=cy_+ch_-26
        grow=1.0
        if q[11]>0 and T_HOOK_END<=t<T_CTA: grow=0.85+0.15*math.sin(t*4+i)
        hh2=hh*120*(grow if q[11]>0 else 1)
        if q[11]<1: ctx.rectangle(gx,base-hh*120,bw2,hh*120); fill(ctx,'#B5B5B5',1-q[11])
        if q[11]>0: rr(ctx,gx,base-hh2,bw2,hh2,8); ctx.set_source(lina(0,base-120,0,base,[(0,V,q[11]),(1,M,q[11])])); ctx.fill()
    # list card
    lx,ly,lw,lh=mx,sy+sh+20,w-(mx-x)-30,230
    card(ctx,lx,ly,lw,lh,q[0])
    rows=['Landing page','Onboarding','Billing']
    order=[0,1,2]
    if q[14]>0 and T_HOOK_END<=t<T_CTA:
        ph=(t-IT[14][0])%2.4; sw_=eio(clamp((ph-1.0)/0.4))-eio(clamp((ph-2.0)/0.4))
    else: sw_=0
    for i,lab in enumerate(rows):
        ry=ly+28+i*66
        if i<2 and sw_>0: ry+= (66*sw_ if i==0 else -66*sw_)
        slide=0
        if q[12]>0 and T_HOOK_END<=t<T_CTA and t<IT[12][0]+1.0: slide=(1-spring(clamp((t-IT[12][0]-0.1-i*0.08)/0.4)))*-60
        if qp<1: ctx.rectangle(lx,ry+56,lw,1); fill(ctx,'#B0B0B0',1-qp)
        circle(ctx,lx+40+slide,ry+28,12); fill(ctx,[V,M,O][i] if q[0]>0.5 else '#999999')
        T(ctx,lab,26,lx+70+slide,ry+28,INK,1,'lm',qf,'SemiBold')
        tx_=lx+lw-90
        if q[4]<1: ctx.rectangle(tx_+20,ry+14,28,28); stroke(ctx,'#555555',2,1-q[4])
        if q[4]>0:
            on=i!=1; rr(ctx,tx_,ry+10,64,36,18); fill(ctx,V if on else '#DDD5EA',q[4]); circle(ctx,tx_+(46 if on else 18),ry+28,14); fill(ctx,'#FFFFFF',q[4])
    # ugly table lines (before tailwind)
    if qp<1:
        for yy in (y+150,y+250): ctx.rectangle(x+210,yy,w-210,2); fill(ctx,'#C8C8C8',1-qp)
    # vaul drawer
    if q[19]>0:
        dh=84*q[19]; rr(ctx,x+260,y+h-dh,w-300,dh+30,30); fill(ctx,'#FFFFFF'); rr(ctx,x+260,y+h-dh,w-300,dh+30,30); stroke(ctx,'#E9E1F4',2)
        rr(ctx,x+260+(w-300)/2-40,y+h-dh+14,80,8,4); fill(ctx,'#D9CFE8')
        T(ctx,'Project settings',22,x+300,y+h-dh+40,INK,q[19],'lt',1,'Bold')
    # sonner toast
    if q[17]>0:
        tx2,ty2=x+w-370,y+h-(150 if q[19]>0 else 90)-(1-q[17])*-40
        draw_shadow(ctx,tx2,ty2,340,62,16,18,0.16,q[17]); rr(ctx,tx2,ty2,340,62,16); fill(ctx,'#16101F',q[17])
        check(ctx,tx2+32,ty2+31,12,GREEN,q[17]); T(ctx,'Project created',22,tx2+56,ty2+31,'#FFFFFF',q[17],'lm',1,'SemiBold')
    # cmdk palette (open for a moment, then a chip)
    if q[18]>0:
        openp=1.0 if (T_HOOK_END<=t<T_CTA and t<IT[18][0]+0.8) else 0.0
        if T_HOOK_END<=t<T_CTA and t>=IT[18][0]+0.8: openp=1-clamp((t-IT[18][0]-0.8)/0.25)
        if openp>0:
            a=q[18]*openp; ctx.rectangle(x,y,w,h); fill(ctx,'#16101F',0.25*a)
            px,py,pw,ph2=x+150,y+170,w-300,300; draw_shadow(ctx,px,py,pw,ph2,22,30,0.2,a); rr(ctx,px,py,pw,ph2,22); fill(ctx,'#FFFFFF',a)
            T(ctx,'Type a command...',26,px+30,py+40,'#8F86A0',a,'lm',1,'Medium'); ctx.rectangle(px,py+80,pw,2); fill(ctx,'#EEE7F6',a)
            for i,c in enumerate(['New project','Invite teammate','Open settings']):
                if i==0: rr(ctx,px+12,py+96,pw-24,56,12); fill(ctx,LAV,a)
                T(ctx,c,24,px+34,py+124+i*62,INK,a,'lm',1,'SemiBold')
        kq=q[18]*(1-openp)
        if kq>0: rr(ctx,x+w-210,y+92,64,40,10); stroke(ctx,'#D9CFE8',2,kq); text(ctx,'⌘K',('Bold',20),x+w-178,y+112,MUTED,kq,'cm')
    ctx.restore()
def mix_col(a,b,q):
    A=hexc(a); B=hexc(b); return '#%02X%02X%02X'%tuple(int(255*(A[i]+(B[i]-A[i])*q)) for i in range(3))
def hook_mock(ctx,t):
    # before/after wipe, payoff first
    p=0.5+0.5*eio(clamp((t-0.5)/1.6)); wx=WX+WW*(1-p)
    mockup(ctx,t,'before')
    ctx.save(); ctx.rectangle(wx,0,W,H); ctx.clip(); mockup(ctx,t,'after'); ctx.restore()
    ctx.rectangle(wx-2,WY-20,4,WH+40); fill(ctx,INK)
    circle(ctx,wx,WY+WH/2,30); fill(ctx,'#FFFFFF'); circle(ctx,wx,WY+WH/2,30); stroke(ctx,INK,4)
    for d in (-1,1): ctx.move_to(wx+d*8,WY+WH/2-8); ctx.line_to(wx+d*16,WY+WH/2); ctx.line_to(wx+d*8,WY+WH/2+8); stroke(ctx,INK,3)
    a=1-clamp((p-0.9)/0.1)
    if wx>WX+120: pill(ctx,WX+20,WY+WH+24,160,52,INK,a); text(ctx,'BEFORE',('Black',24),WX+100,WY+WH+50,'#FFFFFF',a,'cm')
    pill(ctx,WX+WW-180,WY+WH+24,160,52,None,1,grad=True); text(ctx,'AFTER',('Black',24),WX+WW-100,WY+WH+50,'#FFFFFF',1,'cm')
def item_strip(ctx,t):
    if not (T_HOOK_END<=t<T_CTA) or t<IT[0][0]: return
    k=cur(IT,t); ag=AG[k]; u=t-IT[k][0]; e=spring(clamp(u/0.3)); al=min(1,e)
    x,y,w,h=90,1180,900,160; yy=y+(1-e)*40
    draw_shadow(ctx,x,yy,w,h,32,26,0.12,al); rr(ctx,x,yy,w,h,32); fill(ctx,'#FFFFFF',al)
    blit(ctx,avatar(ag[3].split('/')[0],100),x+30,yy+30,al); circle(ctx,x+80,yy+80,54); ctx.set_source(G(x+26,0,x+134,0,al)); ctx.set_line_width(4); ctx.stroke()
    f=('ExtraBold',44); text(ctx,ag[2],f,x+160,yy+30,INK,al)
    sv=int(ag[4]*ease(clamp(u/0.6))); st=f'{sv:,}'; nx=x+160+tw(ag[2],f)+24
    star(ctx,nx+16,yy+56,16,G(nx,0,nx+30,0,al)); text(ctx,st,('ExtraBold',34),nx+40,yy+38,V,al)
    text(ctx,ag[5],('SemiBold',28),x+160,yy+100,'#4A4058',al)
def meter(ctx,t):
    if not (T_HOOK_END<=t<T_CTA): return
    k=cur(IT,t); v=0 if k<0 else (k+ease(clamp((t-IT[k][0])/0.4)))/N
    x,y,w,h=200,1390,680,28
    text(ctx,'Looks expensive',('Bold',28),x,y-44,INK,1,'lt'); text(ctx,f'{max(0,k+1)} / 20',('Bold',28),x+w,y-44,MUTED,1,'rt')
    rr(ctx,x,y,w,h,14); fill(ctx,'#EEE8F6')
    if v>0: rr(ctx,x,y,max(h,w*v),h,14); ctx.set_source(G(x,0,x+w,0)); ctx.fill()
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','20 FREE REPOS THAT MAKE'),('Black',64),W/2,140,INK,1,'ct')
        text(ctx,TX('hook2','YOUR APP LOOK EXPENSIVE'),('Black',64),W/2,214,V,1,'ct')
        n=int(TOTAL*(0.72+0.28*ease(clamp(t/1.6)))); st=f'{n:,}'; f=('ExtraBold',46); rest='GitHub stars · all free'
        tot=tw(st,f)+16+tw(rest,('SemiBold',30))+46; x0=W/2-tot/2
        star(ctx,x0+18,330,19,G(x0,0,x0+40,0)); text(ctx,st,f,x0+46,304,V); text(ctx,rest,('SemiBold',30),x0+62+tw(st,f),314,MUTED)
        return
    if t>=T_CTA: return
    if t<IT[0][0]:
        e=spring(clamp((t-T_HOOK_END)/0.4)); text(ctx,'Your app today:',('Black',78),W/2,200,INK,min(1,e),'ct'); return
    k=cur(IT,t); r=k//5; e=spring(clamp((t-IT[r*5][0]+0.25)/0.4))
    lab=f'ROW {r+1} OF 4'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,140,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,167,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,L[r][0],('Black',80),W/2,215,INK,min(1,e),'ct'); ctx.restore()
PICKS=[0,6,12,16]
def cta_pick(ctx,t):
    u=t-T_CTA; e=spring(clamp(u/0.45))
    text(ctx,TX('cta1',"Don't install"),('Black',80),W/2,130,INK,min(1,e),'ct'); text(ctx,TX('cta_strike','all 20'),('Black',80),W/2,218,INK,min(1,e),'ct')
    ww=tw(TX('cta_strike','all 20'),('Black',80)); strike(ctx,W/2-ww/2-10,266,W/2+ww/2+10,clamp((u-0.45)/0.3),RED,9)
    t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
    if e2>0: text(ctx,TX('cta2','One from each row.'),('ExtraBold',50),W/2,312,V,min(1,e2),'ct')
    for i,j in enumerate(PICKS):
        pe=spring(clamp((u-t2-0.25-i*0.18)/0.4))
        if pe<=0: continue
        cx=W/2+(i-1.5)*230; cy=1250
        draw_shadow(ctx,cx-100,cy-100,200,250,30,22,0.12,min(1,pe)); rr(ctx,cx-100,cy-100,200,250,30); fill(ctx,'#FFFFFF',min(1,pe))
        blit(ctx,avatar(AG[j][3].split('/')[0],96),cx-48,cy-76,min(1,pe)); circle(ctx,cx,cy-28,52); ctx.set_source(G(cx-52,0,cx+52,0,min(1,pe))); ctx.set_line_width(4); ctx.stroke()
        text(ctx,AG[j][2],('ExtraBold',28),cx,cy+48,INK,min(1,pe),'ct'); text(ctx,L[j//5][0],('SemiBold',22),cx,cy+90,MUTED,min(1,pe),'ct')
CAP=mkcap(segs,y=1640)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW: header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t)
    if t<T_HOOK_END: hook_mock(ctx,t)
    elif t>=T_CTA:
        ctx.save(); s=0.78; ctx.translate(W/2,WY-20); ctx.scale(s,s); ctx.translate(-W/2,-WY+20); mockup(ctx,t,'after'); ctx.restore(); cta_pick(ctx,t)
    else: mockup(ctx,t)
    item_strip(ctx,t); meter(ctx,t); CAP.draw(ctx,t); handle(ctx)
EV=[(0.5,sfx_whoosh(1.4,0.16)),(T_HOOK_END,sfx_thud(0.25))]
for j,(a0,b0) in enumerate(IT):
    EV.append((a0+0.12,sfx_pop(1000,760,0.05,0.12)))
    if j%5==0 and j>0: EV.append((a0-0.25,sfx_whoosh(0.5,0.15)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12))]+[(SEG['cta2']['t0']+0.25+i*0.18,sfx_pop(1200,900,0.05,0.12)) for i in range(4)]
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
