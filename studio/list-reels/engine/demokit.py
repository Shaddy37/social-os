# demokit.py: small demo scenes, each drawn inside a 920 x 650 box at (x, y).
# Signature: fn(ctx, t, a, t0, t1, col, x, y, P). Everything animates between t0 and t1. Used by showcase3.py and agents7.py.
import math, random
from common import *
LN='#E6E0F0'; SOFT='#F5F2FA'; DIM='#B3AAC2'; DARK='#1A1524'
AV=[None]; TILE=[None]   # set by the world: AV[0](ctx,key,cx,cy,d,a) avatar or Claude mark, TILE[0](ctx,name,cx,cy,s,a) brand tile
def pp(t,t0,d=0.4): return spring(clamp((t-t0)/d)) if t>t0 else 0.0
def fi(t,t0,d=0.25): return clamp((t-t0)/d)
def sat(ctx,cx,cy,s): ctx.translate(cx,cy); ctx.scale(s,s); ctx.translate(-cx,-cy)
def card(ctx,x,y,w,h,r=26,a=1.0,fc='#FFFFFF',lc=LN,lw=2.5,sh=True):
    if a<=0.01: return
    if sh: draw_shadow(ctx,x,y,w,h,r,30,0.14,a)
    rr(ctx,x,y,w,h,r); fill(ctx,fc,a)
    if lc: rr(ctx,x,y,w,h,r); stroke(ctx,lc,lw,a)
def tkc(ctx,cx,cy,r,col=GREEN,a=1.0,p=1.0):
    circle(ctx,cx,cy,r); fill(ctx,col,a); p=clamp(p)
    if p<=0: return
    pts=[(cx-r*0.42,cy+r*0.02),(cx-r*0.1,cy+r*0.34),(cx+r*0.46,cy-r*0.3)]; ctx.new_path(); ctx.move_to(*pts[0])
    if p<0.5: q=p/0.5; ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*q,pts[0][1]+(pts[1][1]-pts[0][1])*q)
    else: ctx.line_to(*pts[1]); q=(p-0.5)/0.5; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q,pts[1][1]+(pts[2][1]-pts[1][1])*q)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke(ctx,'#FFFFFF',r*0.26,a)
def xkc(ctx,cx,cy,r,col=RED,a=1.0):
    circle(ctx,cx,cy,r); fill(ctx,col,a); s=r*0.36; ctx.new_path(); ctx.move_to(cx-s,cy-s); ctx.line_to(cx+s,cy+s); ctx.move_to(cx+s,cy-s); ctx.line_to(cx-s,cy+s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,'#FFFFFF',r*0.26,a)
def bar(ctx,x,y,w,h,col=LN,a=1.0): rr(ctx,x,y,max(w,0.5),h,min(h/2,max(w,0.5)/2)); fill(ctx,col,a)
def typed(s,t,t0,t1): return s[:int(clamp((t-t0)/max(0.05,t1-t0))*len(s)+0.5)]
def arr(ctx,x0,y0,x1,y1,col,lw=5,a=1.0,hs=14):
    if a<=0.01 or math.hypot(x1-x0,y1-y0)<2: return
    ctx.new_path(); ctx.move_to(x0,y0); ctx.line_to(x1,y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,col,lw,a); an=math.atan2(y1-y0,x1-x0)
    ctx.new_path(); ctx.move_to(x1+hs*0.5*math.cos(an),y1+hs*0.5*math.sin(an)); ctx.line_to(x1-hs*math.cos(an-0.55),y1-hs*math.sin(an-0.55)); ctx.line_to(x1-hs*math.cos(an+0.55),y1-hs*math.sin(an+0.55)); ctx.close_path(); fill(ctx,col,a)
def pill(ctx,s,cx,cy,a=1.0,f=('SemiBold',26),fg=INK,bg='#FFFFFF',lc=LN,sc=1.0,h=None):
    if a<=0.01: return 0
    w=tw(s,f)+44; h=h or f[1]+26; ctx.save(); sat(ctx,cx,cy,sc); rr(ctx,cx-w/2,cy-h/2,w,h,h/2); fill(ctx,bg,a)
    if lc: rr(ctx,cx-w/2,cy-h/2,w,h,h/2); stroke(ctx,lc,2,a)
    text(ctx,s,f,cx,cy,fg,a,'cm'); ctx.restore(); return w
def gt(ctx,s,f,cx,cy,a=1.0):
    sf=txt(s,f,'#FFFFFF'); w,h=sf.get_width(),sf.get_height(); ctx.save(); ctx.translate(cx-w/2,cy-h/2); ctx.set_source(G(0,0,w,h*0.7,a)); ctx.mask_surface(sf,0,0); ctx.restore()
def wn(ctx,x,y,w,h,a=1.0,title=None,dark=False,bar_=60):
    draw_shadow(ctx,x,y,w,h,28,34,0.18,a); rr(ctx,x,y,w,h,28); fill(ctx,DARK if dark else '#FFFFFF',a)
    ctx.save(); rr(ctx,x,y,w,h,28); ctx.clip(); ctx.rectangle(x,y,w,bar_); fill(ctx,'#241D33' if dark else '#F3EEF9',a); ctx.restore()
    for i,c in enumerate(['#F87171','#FBBF24','#34D399']): circle(ctx,x+34+i*28,y+bar_/2,9); fill(ctx,c,a)
    if title: text(ctx,title,('Mono',24),x+w/2,y+bar_/2,'#B9B0CC' if dark else MUTED,a,'cm')
def phone(ctx,x,y,w,a=1.0):
    h=w*16/9; draw_shadow(ctx,x,y,w,h,w*0.14,30,0.22,a); rr(ctx,x,y,w,h,w*0.14); fill(ctx,'#16131F',a); m=w*0.035; rr(ctx,x+m,y+m,w-2*m,h-2*m,w*0.11); return (x+m,y+m,w-2*m,h-2*m)
def play(ctx,cx,cy,r,a=1.0,col=M):
    circle(ctx,cx,cy,r); fill(ctx,'#FFFFFF',a*0.95); ctx.new_path(); ctx.move_to(cx-r*0.3,cy-r*0.45); ctx.line_to(cx+r*0.5,cy); ctx.line_to(cx-r*0.3,cy+r*0.45); ctx.close_path(); fill(ctx,col,a)
def lock(ctx,cx,cy,s,col,a=1.0):
    ctx.new_path(); ctx.arc(cx,cy-s*0.2,s*0.36,math.pi,2*math.pi); stroke(ctx,col,s*0.16,a); rr(ctx,cx-s*0.55,cy-s*0.2,s*1.1,s*0.88,s*0.18); fill(ctx,col,a)
def cmdline(ctx,x,y,w,h,s,a,fs=34):
    draw_shadow(ctx,x,y,w,h,26,26,0.2,a); rr(ctx,x,y,w,h,26); fill(ctx,INK,a); text(ctx,'>',('MonoB',fs),x+32,y+h/2,'#8B7FA8',a,'lm'); text(ctx,s,('MonoB',fs),x+74,y+h/2,'#FFFFFF',a,'lm')
def _in(t,t0,a):
    e=pp(t,t0); return (e,a*min(1,e*1.5))
# 1. a doc on the left becomes a list on the right
def d_doc2list(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+20,400,610,28,al); text(ctx,P['l'],('Mono',24),x+34,y+62,MUTED,al,'lm'); text(ctx,P['lh'],('ExtraBold',44),x+34,y+128,INK,al,'lm')
    n=clamp((t-t0-0.08*D)/(0.34*D))*7
    for i in range(7):
        q=clamp(n-i)
        if q>0: bar(ctx,x+34,y+190+i*58,(332-(i%3)*70)*q,18,col if i%3==0 else '#E3DCEF',al*(0.45 if i%3==0 else 1))
    q=fi(t,t0+0.42*D,0.25); arr(ctx,x+414,y+325,x+414+62*q,y+325,col,7,al*q,18)
    card(ctx,x+500,y+20,420,610,28,al); text(ctx,P['r'],('Mono',24),x+534,y+62,MUTED,al,'lm')
    for i,s in enumerate(P['items']):
        ti=t0+(0.5+0.08*i)*D; p=pp(t,ti,0.35)
        if p<=0: continue
        yy=y+136+i*98; ai=al*min(1,p*2); ctx.save(); sat(ctx,x+710,yy,0.8+0.2*min(p,1.06)); rr(ctx,x+524,yy-38,372,78,18); fill(ctx,SOFT,ai)
        rr(ctx,x+544,yy-18,36,36,10); fill(ctx,'#FFFFFF',ai); rr(ctx,x+544,yy-18,36,36,10); stroke(ctx,col,3.5,ai); text(ctx,s,('SemiBold',28),x+598,yy,INK,ai,'lm'); ctx.restore()
# 2. one source fans out into issue cards
def d_fanout(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x+250,y+10,420,124,26,al); text(ctx,P['src'],('Mono',24),x+282,y+46,MUTED,al,'lm'); text(ctx,P['srch'],('ExtraBold',38),x+282,y+94,INK,al,'lm')
    for i,(num,s) in enumerate(P['items']):
        ti=t0+(0.22+0.13*i)*D; p=pp(t,ti,0.4); cx=x+225+(i%2)*470; cy=y+300+(i//2)*200; q=fi(t,ti-0.12,0.2)
        if q>0:
            ctx.new_path(); ctx.move_to(x+460,y+134); ctx.curve_to(x+460,y+200,cx,y+170,cx,cy-76); ctx.set_dash([10,8]); stroke(ctx,col,3.5,al*q*0.7); ctx.set_dash([])
        if p<=0: continue
        ai=al*min(1,p*2); ctx.save(); sat(ctx,cx,cy,0.7+0.3*min(p,1.06)); card(ctx,cx-220,cy-76,440,152,24,ai)
        circle(ctx,cx-176,cy-26,15); stroke(ctx,GREEN,5,ai); circle(ctx,cx-176,cy-26,5); fill(ctx,GREEN,ai)
        text(ctx,s,('Bold',32),cx-146,cy-26,INK,ai,'lm'); text(ctx,f'#{num} · open',('Mono',24),cx-190,cy+34,MUTED,ai,'lm'); ctx.restore()
# 3. a task table where "next" moves down
def d_tasktable(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P.get('title','tasks')); rows=P['rows']; n=len(rows); k=int(clamp((t-t0-0.3*D)/(0.6*D))*(n-1)+0.001)
    for i,s in enumerate(rows):
        yy=y+124+i*104; st_='done' if i<k else 'next' if i==k else 'todo'
        rr(ctx,x+30,yy-42,860,88,18); fill(ctx,'#F1EAFE' if st_=='next' else SOFT,al)
        if st_=='next': rr(ctx,x+30,yy-42,860,88,18); stroke(ctx,col,4,al)
        text(ctx,str(i+1),('MonoB',28),x+72,yy,MUTED,al,'cm'); text(ctx,s,('SemiBold',32),x+124,yy,MUTED if st_=='done' else INK,al,'lm')
        if st_=='done': tkc(ctx,x+842,yy,22,GREEN,al,1)
        elif st_=='next': pill(ctx,'next',x+806,yy,al,('Bold',26),'#FFFFFF',col,None)
        else: pill(ctx,'waiting',x+790,yy,al,('Medium',24),MUTED,'#FFFFFF',LN)
# 4. a chain of stages, then tickets
def d_tree(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; ch=P['chain']; n=len(ch); w=250; gap=(920-n*w)/(n-1)
    for i,s in enumerate(ch):
        ti=t0+(0.03+0.16*i)*D; p=pp(t,ti,0.4); cx=x+w/2+i*(w+gap)
        if i>0: q=fi(t,ti-0.1,0.2); arr(ctx,cx-w/2-gap+10,y+90,cx-w/2-gap+10+(gap-26)*q,y+90,col,6,a*q,14)
        if p<=0: continue
        ai=a*min(1,p*2); ctx.save(); sat(ctx,cx,y+90,0.7+0.3*min(p,1.06)); card(ctx,cx-w/2,y+20,w,140,26,ai)
        text(ctx,f'0{i+1}',('MonoB',24),cx-w/2+26,y+58,col,ai,'lm'); text(ctx,s,('ExtraBold',34 if len(s)<10 else 28),cx-w/2+26,y+112,INK,ai,'lm'); ctx.restore()
    tt=t0+0.55*D; q=fi(t,tt-0.1,0.2); arr(ctx,x+460,y+172,x+460,y+172+50*q,col,6,a*q,14); p=pp(t,tt,0.4)
    if p>0:
        ai=a*min(1,p*2); card(ctx,x,y+246,920,394,28,ai); text(ctx,P['tl'],('Mono',24),x+34,y+290,MUTED,ai,'lm')
        for j,s in enumerate(P['tickets']):
            pj=pp(t,tt+0.15+j*0.09,0.35)
            if pj<=0: continue
            cx=x+30+(j%3)*290; cy=y+330+(j//3)*150; aj=ai*min(1,pj*2); rr(ctx,cx,cy,270,128,20); fill(ctx,SOFT,aj)
            rr(ctx,cx+18,cy+20,70,32,16); fill(ctx,col,aj*0.16); text(ctx,f'T-{j+1}',('MonoB',20),cx+53,cy+36,col,aj,'cm'); text(ctx,s,('SemiBold',26),cx+18,cy+90,INK,aj,'lm')
# 5. files, an approve button, then code unlocks
def d_approve(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title'])
    for i,s in enumerate(P['files']):
        p=pp(t,t0+(0.08+0.08*i)*D,0.35)
        if p<=0: continue
        yy=y+128+i*80; ai=al*min(1,p*2); rr(ctx,x+40,yy-33,500,68,16); fill(ctx,SOFT,ai); rr(ctx,x+58,yy-18,28,36,6); fill(ctx,col,ai*0.8); text(ctx,s,('Mono',28),x+104,yy,INK,ai,'lm')
    tb=t0+0.55*D; ok=t>=tb; bx,by,bw,bh=x+40,y+470,500,110; kk=1+0.06*math.exp(-7*(t-tb))*math.cos(16*(t-tb)) if ok else 1
    ctx.save(); sat(ctx,bx+bw/2,by+bh/2,kk); rr(ctx,bx,by,bw,bh,26)
    if ok: fill(ctx,GREEN,al); text(ctx,P['done'],('ExtraBold',38),bx+bw/2,by+bh/2,'#FFFFFF',al,'cm')
    else: ctx.set_source(G(bx,0,bx+bw,0,al)); ctx.fill(); text(ctx,P['btn'],('ExtraBold',38),bx+bw/2,by+bh/2,'#FFFFFF',al,'cm')
    ctx.restore(); px,py,pw,ph=x+580,y+90,300,490; rr(ctx,px,py,pw,ph,22); fill(ctx,DARK,al); text(ctx,'code',('Mono',22),px+24,py+36,'#8B7FA8',al,'lm')
    if not ok: lock(ctx,px+pw/2,py+ph/2-6,54,'#8B7FA8',al); text(ctx,'locked',('Medium',24),px+pw/2,py+ph/2+80,'#8B7FA8',al,'cm')
    else:
        n=clamp((t-tb-0.15)/(0.3*D))*7
        for i in range(7):
            q=clamp(n-i)
            if q>0: bar(ctx,px+24+(i%3)*22,py+84+i*54,(240-(i%3)*22-(i%2)*60)*q,16,['#C4B5FD','#F9A8D4','#FDBA74'][i%3],al)
    u=eio(clamp((t-t0-0.3*D)/(0.24*D))); cursor(ctx,x+800+(bx+bw*0.7-x-800)*u,y+630+(by+62-y-630)*u,al,2.4*(0.86 if 0<t-tb<0.12 else 1))
# 6. commands typed one by one, steps light up
def d_stepper(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    cm=P['cmds']; n=len(cm); sg=0.82*D/n; b=t0+0.06*D; k=min(n-1,max(0,int((t-b)/sg)))
    cmdline(ctx,x,y+10,920,110,typed(cm[k],t,b+k*sg,b+k*sg+sg*0.42),al,40); w=200; gap=(920-n*w)/(n-1)
    for i,(s,art) in enumerate(zip(P['steps'],P['arts'])):
        cx=x+w/2+i*(w+gap); td=b+i*sg+sg*0.5; done=t>=td; act=(i==k)
        if i>0: bar(ctx,cx-w/2-gap+4,y+262,gap-8,8,col if i<=k else LN,al)
        card(ctx,cx-w/2,y+180,w,170,26,al,lc=col if act else LN,lw=4 if act else 2.5)
        if done: tkc(ctx,cx,y+238,26,GREEN,al,clamp((t-td)/0.25))
        else: circle(ctx,cx,y+238,26); fill(ctx,SOFT,al); text(ctx,str(i+1),('ExtraBold',28),cx,y+238,MUTED,al,'cm')
        text(ctx,s,('Bold',28),cx,y+310,INK if (done or act) else MUTED,al,'cm'); p=pp(t,td+0.05,0.35)
        if p>0:
            ai=al*min(1,p*2); arr(ctx,cx,y+362,cx,y+404,col,5,ai,12); ctx.save(); sat(ctx,cx,y+472,0.7+0.3*min(p,1.06)); card(ctx,cx-w/2,y+424,w,96,20,ai); text(ctx,art,('Mono',24),cx,y+472,INK,ai,'cm'); ctx.restore()
    if P.get('foot'): text(ctx,P['foot'],('Medium',26),x+460,y+590,MUTED,al,'cm')
# 7. a scan line runs over code and flags one line
def d_codeflag(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    dark=P.get('dark',True); wn(ctx,x,y,920,650,al,P['title'],dark); L=P['lines']; bad=P['bad']; ts=t0+0.1*D; te=t0+0.5*D; sy=clamp((t-ts)/(te-ts))
    for i,s in enumerate(L):
        yy=y+112+i*60
        if i==bad and sy>(i+0.6)/len(L): rr(ctx,x+20,yy-28,880,56,10); fill(ctx,RED,al*0.22); ctx.rectangle(x+20,yy-28,8,56); fill(ctx,RED,al)
        text(ctx,str(i+1),('Mono',24),x+52,yy,'#6B6480' if dark else DIM,al,'lm'); text(ctx,s,('Mono',28),x+100,yy,'#E9E4F5' if dark else INK,al,'lm')
    if 0<sy<1: yl=y+82+sy*len(L)*60; ctx.rectangle(x+10,yl-36,900,36); fill(ctx,col,al*0.10); ctx.rectangle(x+10,yl,900,4); fill(ctx,col,al*0.9)
    p=pp(t,te+0.05,0.4)
    if p>0:
        ai=al*min(1,p*2); ctx.save(); sat(ctx,x+460,y+550,0.7+0.3*min(p,1.06)); card(ctx,x+50,y+480,820,146,26,ai,lc=RED,lw=4)
        circle(ctx,x+112,y+553,30); fill(ctx,RED,ai); text(ctx,'!',('Black',40),x+112,y+553,'#FFFFFF',ai,'cm')
        text(ctx,P['find'],('ExtraBold',36),x+164,y+530,INK,ai,'lm'); text(ctx,P['sub'],('Medium',26),x+164,y+578,MUTED,ai,'lm'); ctx.restore()
# 8. a prompt becomes a video (timeline on the left, phone on the right)
def d_prompt2video(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    cmdline(ctx,x,y+10,920,104,typed(P['cmd'],t,t0+0.05*D,t0+0.4*D),al,P.get('fs',30)); tv=t0+0.45*D; p=pp(t,tv,0.45)
    card(ctx,x,y+150,580,490,28,al); text(ctx,P.get('tl','timeline'),('Mono',24),x+30,y+192,MUTED,al,'lm'); rp=clamp((t-t0-0.25*D)/(0.5*D)); nt=len(P['tracks'])
    for i,(lb,ws) in enumerate(P['tracks']):
        yy=y+262+i*100; text(ctx,lb,('SemiBold',24),x+30,yy,MUTED,al,'lm'); xx=x+160
        for j,w_ in enumerate(ws):
            q=clamp(rp*(nt+2)-i*0.7-j*0.4)
            if q>0: rr(ctx,xx,yy-28,max(w_*q,14),56,12); fill(ctx,[V,M,O][(i+j)%3],al*0.85)
            xx+=w_+10
    hx=x+160+390*(((t-t0)/max(D,0.1)*1.6)%1.0); ctx.rectangle(hx,y+222,3,390); fill(ctx,INK,al*0.55)
    if p>0:
        ai=al*min(1,p*2); ctx.save(); sat(ctx,x+770,y+395,0.6+0.4*min(p,1.05)); ix,iy,iw,ih=phone(ctx,x+634,y+150,272,ai); ctx.set_source(G(ix,iy,ix+iw,iy+ih,ai)); ctx.fill()
        s1,s2=P['shots'][int((t-tv)/0.7)%len(P['shots'])]; text(ctx,s1,('ExtraBold',34),ix+iw/2,iy+ih*0.40,'#FFFFFF',ai,'cm'); text(ctx,s2,('ExtraBold',34),ix+iw/2,iy+ih*0.50,'#FFFFFF',ai,'cm')
        bar(ctx,ix+24,iy+ih-40,iw-48,8,'#FFFFFF',ai*0.35); bar(ctx,ix+24,iy+ih-40,(iw-48)*(((t-tv)*0.3)%1.0),8,'#FFFFFF',ai); ctx.restore()
    else: ctx.set_dash([12,10]); rr(ctx,x+634,y+150,272,484,40); stroke(ctx,'#CFC4E4',3,al); ctx.set_dash([])
# 9. data rows on the left, a loss curve on the right
def d_chart(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+10,360,630,28,al); text(ctx,P['l'],('Mono',24),x+30,y+54,MUTED,al,'lm')
    for i,(q_,a_) in enumerate(P['rows']):
        p=pp(t,t0+(0.06+0.07*i)*D,0.35)
        if p<=0: continue
        yy=y+96+i*106; ai=al*min(1,p*2); rr(ctx,x+24,yy,312,90,16); fill(ctx,SOFT,ai); text(ctx,q_,('SemiBold',24),x+42,yy+30,INK,ai,'lm'); text(ctx,a_,('Medium',22),x+42,yy+64,MUTED,ai,'lm')
    card(ctx,x+400,y+10,520,630,28,al); text(ctx,P['r'],('Mono',24),x+430,y+54,MUTED,al,'lm'); gx,gy,gw,gh=x+440,y+110,440,370
    for i in range(5): ctx.rectangle(gx,gy+i*gh/4,gw,2); fill(ctx,LN,al)
    pr=clamp((t-t0-0.3*D)/(0.52*D)); N=44; pts=[]
    for i in range(int(N*pr)+1): u=i/N; v=math.exp(-3.2*u)*0.85+0.08+0.03*math.sin(i*1.7)*(1-u); pts.append((gx+u*gw,gy+gh*(1-v)))
    if len(pts)>1:
        line(ctx,pts); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source(G(gx,0,gx+gw,0,al)); ctx.set_line_width(8); ctx.stroke(); circle(ctx,pts[-1][0],pts[-1][1],12); fill(ctx,col,al)
    text(ctx,P.get('xl','training steps'),('Medium',22),gx+gw/2,gy+gh+34,MUTED,al,'cm'); p=pp(t,t0+0.86*D,0.35)
    if p>0: pill(ctx,P['done'],x+660,y+578,al*min(1,p*2),('Bold',28),'#FFFFFF',GREEN,None,0.7+0.3*min(p,1.06))
# 10. a list of checks that resolve one by one
def d_rules(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title']); R=P['rows']; n=len(R); hh=530/n-18; start=P.get('start','bad')
    for i,(s,sub,fin) in enumerate(R):
        ti=t0+(0.06+0.08*i)*D; p=pp(t,ti,0.35)
        if p<=0: continue
        tf=t0+(0.45+0.1*i)*D; dn=t>=tf; state=(fin if dn else start); yy=y+94+(i+0.5)*(530/n); ai=al*min(1,p*2)
        rr(ctx,x+30,yy-hh/2,860,hh,18); fill(ctx,{'ok':'#ECFDF3','bad':'#FEF2F2','wait':SOFT}[state],ai)
        if state=='ok': tkc(ctx,x+84,yy,24,GREEN,ai,clamp((t-tf)/0.25) if dn else 1)
        elif state=='bad': xkc(ctx,x+84,yy,24,RED,ai)
        else: circle(ctx,x+84,yy,24); fill(ctx,'#FFFFFF',ai); ctx.new_path(); ctx.arc(x+84,yy,15,t*7,t*7+4.2); stroke(ctx,col,5,ai)
        text(ctx,s,('Bold',32),x+134,yy-18 if sub else yy,INK,ai,'lm')
        if sub: text(ctx,sub,('Medium',24),x+134,yy+22,MUTED,ai,'lm')
        lb={'ok':P.get('okl','fixed'),'bad':P.get('badl','issue'),'wait':P.get('waitl','checking')}[state]; pill(ctx,lb,x+790,yy,ai,('Bold',24),{'ok':GREEN,'bad':RED,'wait':MUTED}[state],'#FFFFFF',None)
# 11. palette cards and three counters
PALS=[['#0F172A','#6366F1','#A5B4FC','#EEF2FF'],['#1C1917','#EA580C','#FDBA74','#FFF7ED'],['#052E16','#16A34A','#86EFAC','#F0FDF4'],['#4A044E','#C026D3','#F0ABFC','#FDF4FF'],['#0C4A6E','#0284C7','#7DD3FC','#F0F9FF'],['#450A0A','#DC2626','#FCA5A5','#FEF2F2'],['#1E1B4B','#7C3AED','#C4B5FD','#F5F3FF'],['#422006','#CA8A04','#FDE047','#FEFCE8']]
def d_swatches(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    sel=int((t-t0)/max(0.2,D/9))%8
    for i,pal in enumerate(PALS):
        p=pp(t,t0+0.035*i*D+0.02,0.35)
        if p<=0: continue
        cx=x+(i%4)*236; cy=y+6+(i//4)*204; ai=al*min(1,p*2); on=(i==sel)
        ctx.save(); sat(ctx,cx+106,cy+92,(0.7+0.3*min(p,1.06))*(1.05 if on else 1)); card(ctx,cx,cy,212,184,22,ai,lc=col if on else LN,lw=5 if on else 2.5)
        for j,c in enumerate(pal): rr(ctx,cx+16+j*46,cy+16,40,96,10); fill(ctx,c,ai)
        text(ctx,'Aa',('ExtraBold',34),cx+18,cy+148,pal[0],ai,'lm'); bar(ctx,cx+88,cy+142,104,12,pal[1],ai); ctx.restore()
    for i,(num,lab) in enumerate(P['counts']):
        ti=t0+(0.38+0.14*i)*D; p=pp(t,ti,0.4)
        if p<=0: continue
        cx=x+150+i*310; ai=al*min(1,p*2); v=int(round(num*ease(clamp((t-ti)/0.7))))
        ctx.save(); sat(ctx,cx,y+535,0.7+0.3*min(p,1.06)); card(ctx,cx-146,y+432,292,206,26,ai); gt(ctx,str(v),('Black',84),cx,y+508,ai); text(ctx,lab,('SemiBold',26),cx,y+594,MUTED,ai,'cm'); ctx.restore()
# 12. form fields are lifted out of a PDF
def d_pdf2fields(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    F=P['fields']; card(ctx,x,y+10,400,630,20,al); rr(ctx,x+24,y+30,70,34,8); fill(ctx,RED,al); text(ctx,'PDF',('Black',22),x+59,y+47,'#FFFFFF',al,'cm'); text(ctx,P['file'],('Mono',22),x+108,y+47,MUTED,al,'lm')
    bar(ctx,x+24,y+92,240,20,INK,al*0.8); card(ctx,x+500,y+10,420,630,26,al); text(ctx,P.get('r','form fields'),('Mono',24),x+530,y+52,MUTED,al,'lm')
    for i,(k,v) in enumerate(F):
        yy=y+146+i*120; ti=t0+(0.14+0.16*i)*D; on=t>=ti
        text(ctx,k,('Medium',22),x+24,yy,MUTED,al,'lm'); rr(ctx,x+24,yy+18,352,60,10); fill(ctx,'#F1EAFE' if on else SOFT,al); rr(ctx,x+24,yy+18,352,60,10); stroke(ctx,col if on else LN,4 if on else 2,al); text(ctx,v,('SemiBold',26),x+42,yy+48,INK,al,'lm')
        if on:
            q=fi(t,ti,0.2); arr(ctx,x+412,yy+48,x+412+64*q,yy+48,col,5,al*q,12); p=pp(t,ti+0.12,0.35)
            if p>0:
                ai=al*min(1,p*2); ctx.save(); sat(ctx,x+710,yy+48,0.75+0.25*min(p,1.06)); rr(ctx,x+520,yy+2,380,92,16); fill(ctx,SOFT,ai); text(ctx,k,('Mono',21),x+540,yy+28,col,ai,'lm'); text(ctx,v,('Bold',28),x+540,yy+64,INK,ai,'lm'); ctx.restore()
# 13. Claude calls a server over MCP and a storyboard fills in
def d_mcp(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+10,300,200,28,al); AV[0](ctx,'claude',x+150,y+86,92,al); text(ctx,'Claude Code',('Bold',26),x+150,y+170,INK,al,'cm')
    for j in range(4): u=((t-t0)*1.1+j/4)%1.0; circle(ctx,x+316+u*288,y+110,8); fill(ctx,col,al*(1-u*0.6))
    pill(ctx,'MCP',x+460,y+60,al,('MonoB',26),'#FFFFFF',INK,None)
    card(ctx,x+620,y+10,300,200,28,al,lc=col,lw=4); AV[0](ctx,P['key'],x+770,y+86,92,al); text(ctx,P['name'],('Bold',24),x+770,y+170,INK,al,'cm')
    card(ctx,x,y+250,920,390,28,al); L=P['layers']
    for i in range(3):
        cx=x+30+i*292; rr(ctx,cx,y+276,276,236,20); fill(ctx,SOFT,al); pf=pp(t,t0+0.62*D+i*0.06,0.35)
        if pf>0: rr(ctx,cx,y+276,276,236,20); fill(ctx,[V,M,O][i],al*min(1,pf*2)*0.85); play(ctx,cx+138,y+376,26,al*min(1,pf*2),[V,M,O][i])
        pc=pp(t,t0+0.42*D+i*0.06,0.35)
        if pc>0: bar(ctx,cx+28,y+462,220*min(pc,1),16,'#FFFFFF' if pf>0 else INK,al*min(1,pc*2)); bar(ctx,cx+58,y+486,160*min(pc,1),12,'#FFFFFF' if pf>0 else INK,al*min(1,pc*2)*0.6)
        pv=pp(t,t0+0.22*D+i*0.06,0.35)
        if pv>0:
            for b in range(9): hh=10+26*abs(math.sin(t*6+b*1.3+i)); rr(ctx,cx+30+b*12,y+310-hh/2,7,hh,3.5); fill(ctx,'#FFFFFF' if pf>0 else col,al*min(1,pv*2))
    for i,s in enumerate(L):
        ti=t0+(0.22+0.2*i)*D; on=t>=ti; cx=x+160+i*300
        if on: tkc(ctx,cx-90,y+580,20,GREEN,al,clamp((t-ti)/0.25))
        else: circle(ctx,cx-90,y+580,20); fill(ctx,SOFT,al)
        text(ctx,s,('SemiBold',30),cx-56,y+580,INK if on else MUTED,al,'lm')
# 14. a long video is cut into three scored vertical clips
def d_long2clips(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+10,920,196,26,al,fc=DARK,lc=None); text(ctx,P['src'],('Mono',24),x+30,y+50,'#B9B0CC',al,'lm'); text(ctx,P['len'],('MonoB',24),x+890,y+50,'#FFFFFF',al,'rm')
    rr(ctx,x+30,y+106,860,60,12); fill(ctx,'#2E2640',al); R=[(0.08,0.2),(0.42,0.56),(0.74,0.9)]; sc=clamp((t-t0-0.05*D)/(0.4*D))
    for i,(u0,u1) in enumerate(R):
        if sc>u0: rr(ctx,x+30+860*u0,y+106,860*(min(sc,u1)-u0)+1,60,10); fill(ctx,[V,M,O][i],al)
    ctx.rectangle(x+30+860*sc-2,y+92,4,88); fill(ctx,'#FFFFFF',al)
    for i in range(3):
        ti=t0+(0.45+0.13*i)*D; p=pp(t,ti,0.45)
        if p<=0: continue
        cx=x+155+i*305; ai=al*min(1,p*2); ctx.save(); sat(ctx,cx,y+440,0.6+0.4*min(p,1.05)); ix,iy,iw,ih=phone(ctx,cx-104,y+262,208,ai); fill(ctx,[V,M,O][i],ai*0.9)
        play(ctx,cx,iy+ih*0.34,30,ai,[V,M,O][i]); bar(ctx,ix+22,iy+ih*0.64,iw-44,16,'#FFFFFF',ai); bar(ctx,ix+44,iy+ih*0.64+28,iw-88,14,'#FFFFFF',ai*0.7)
        v=int(round(P['scores'][i]*ease(clamp((t-ti-0.1)/0.6)))); rr(ctx,cx+26,y+240,150,60,30); fill(ctx,INK,ai); text(ctx,f'score {v}',('Bold',26),cx+101,y+270,'#FFFFFF',ai,'cm'); ctx.restore()
# 15. a Reddit post becomes a narrated vertical video
def d_reddit(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+40,520,430,28,al); TILE[0](ctx,'reddit',x+62,y+96,64,al); text(ctx,P['sub'],('Bold',28),x+110,y+84,INK,al,'lm'); text(ctx,'posted by u/example',('Medium',22),x+110,y+118,MUTED,al,'lm')
    for i,s in enumerate(P['title']): text(ctx,s,('ExtraBold',38),x+34,y+196+i*52,INK,al,'lm')
    pill(ctx,P['up'],x+110,y+410,al,('Bold',24),'#FF4500','#FFF1EC',None); pill(ctx,P['cm'],x+300,y+410,al,('Bold',24),MUTED,SOFT,None)
    ta=t0+0.3*D; q=fi(t,ta,0.25); arr(ctx,x+534,y+255,x+534+70*q,y+255,col,7,al*q,18); p=pp(t,ta+0.15,0.45)
    if p>0:
        ai=al*min(1,p*2); ctx.save(); sat(ctx,x+775,y+325,0.6+0.4*min(p,1.05)); ix,iy,iw,ih=phone(ctx,x+630,y+40,290,ai); ctx.set_source(G(ix,iy,ix+iw,iy+ih,ai)); ctx.fill()
        rr(ctx,ix+18,iy+ih*0.26,iw-36,150,18); fill(ctx,'#FFFFFF',ai*0.96); TILE[0](ctx,'reddit',ix+46,iy+ih*0.26+34,36,ai); bar(ctx,ix+74,iy+ih*0.26+26,120,14,INK,ai*0.8)
        k=int(clamp((t-ta-0.3)/(0.5*D))*3+0.999)
        for i in range(3):
            if i<k: bar(ctx,ix+34,iy+ih*0.26+68+i*26,(iw-80)-(i%2)*50,14,'#B3AAC2',ai)
        for b in range(16): hh=8+34*abs(math.sin(t*7+b*1.1)); rr(ctx,ix+30+b*14,iy+ih*0.74-hh/2,8,hh,4); fill(ctx,'#FFFFFF',ai)
        ctx.restore()
    p2=pp(t,t0+0.8*D,0.35)
    if p2>0: pill(ctx,P['done'],x+260,y+550,al*min(1,p2*2),('Bold',28),'#FFFFFF',GREEN,None,0.7+0.3*min(p2,1.06))
# 16. one subtitle line switches language, the voice track is dubbed
def d_translate(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    S_=P['subs']; n=len(S_); k=min(n-1,int(clamp((t-t0-0.1*D)/(0.8*D))*n)); tk_=t0+0.1*D+k*0.8*D/n
    draw_shadow(ctx,x,y+10,920,400,28,34,0.2,al); rr(ctx,x,y+10,920,400,28); ctx.set_source(lin(x,y+10,x+920,y+410,[(0,'#241B3D'),(1,'#3B1D4F')],al)); ctx.fill(); play(ctx,x+460,y+160,52,al*0.9)
    q=pp(t,tk_,0.3); f=('ExtraBold',36); s=S_[k][1]; w_=tw(s,f)+56
    if q>0: ctx.save(); sat(ctx,x+460,y+330,0.85+0.15*min(q,1.06)); rr(ctx,x+460-w_/2,y+296,w_,68,16); fill(ctx,'#000000',al*0.62); text(ctx,s,f,x+460,y+330,'#FFFFFF',al*min(1,q*3),'cm'); ctx.restore()
    for i,(lg_,_) in enumerate(S_):
        cx=x+460-(n-1)*110+i*220; on=(i==k)
        ctx.save(); sat(ctx,cx,y+470,1.08 if on else 1.0); rr(ctx,cx-90,y+436,180,68,34)
        if on: ctx.set_source(G(cx-90,0,cx+90,0,al)); ctx.fill()
        else: fill(ctx,'#FFFFFF',al*0.96)
        text(ctx,lg_,('ExtraBold',30),cx,y+470,'#FFFFFF' if on else MUTED,al,'cm'); ctx.restore()
    card(ctx,x,y+530,920,110,24,al); text(ctx,P.get('vl','voice'),('Mono',24),x+30,y+585,MUTED,al,'lm'); cc_=[V,M,O,'#0D9488'][k%4]
    for b in range(52): hh=8+52*abs(math.sin(t*6+b*0.9+k*2)); rr(ctx,x+150+b*13.6,y+585-hh/2,8,hh,4); fill(ctx,cc_,al)
    pill(ctx,P.get('dl','dubbed'),x+850,y+530,al*(1 if k>0 else 0),('Bold',22),'#FFFFFF',GREEN,None)
# 17. a topic is typed, four stages fill, a finished video appears
def d_pipeline(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    card(ctx,x,y+10,600,110,26,al); text(ctx,'topic',('Mono',22),x+30,y+42,MUTED,al,'lm'); text(ctx,typed(P['topic'],t,t0+0.04*D,t0+0.24*D),('ExtraBold',36),x+30,y+84,INK,al,'lm')
    ST=P['stages']; n=len(ST); done=0
    for i,s in enumerate(ST):
        ti=t0+(0.26+0.6*i/n)*D; pr=clamp((t-ti)/(0.6*D/n)); yy=y+196+i*112; dn=pr>=1; done+=dn
        rr(ctx,x,yy-44,600,92,20); fill(ctx,'#FFFFFF',al*0.96); rr(ctx,x,yy-44,max(600*pr,40) if pr>0 else 0.5,92,20); fill(ctx,col,al*0.14*(1 if pr>0 else 0))
        if dn: tkc(ctx,x+50,yy,24,GREEN,al,clamp((t-ti-0.6*D/n)/0.25))
        else: circle(ctx,x+50,yy,24); fill(ctx,SOFT,al); text(ctx,str(i+1),('ExtraBold',26),x+50,yy,MUTED,al,'cm')
        text(ctx,s,('Bold',32),x+96,yy,INK if pr>0 else MUTED,al,'lm')
        if 0<pr<1: text(ctx,f'{int(pr*100)}%',('MonoB',24),x+570,yy,col,al,'rm')
    ix,iy,iw,ih=phone(ctx,x+640,y+10,280,al)
    if done>=n:
        p=pp(t,t0+0.87*D,0.4); ctx.set_source(G(ix,iy,ix+iw,iy+ih,al)); ctx.fill(); play(ctx,ix+iw/2,iy+ih*0.36,40*min(p,1.08),al); bar(ctx,ix+26,iy+ih*0.62,iw-52,18,'#FFFFFF',al); bar(ctx,ix+52,iy+ih*0.62+30,iw-104,14,'#FFFFFF',al*0.7)
        pill(ctx,P['done'],x+780,y+570,al*min(1,p*2),('Bold',26),'#FFFFFF',GREEN,None,0.7+0.3*min(p,1.06))
    else:
        fill(ctx,'#2A2340',al)
        for i in range(done): rr(ctx,ix+20,iy+30+i*96,iw-40,80,14); fill(ctx,[V,M,O,'#0D9488'][i],al*0.85)
# 18. a browser on the left, a test list on the right, one failure gets a screenshot
def d_tests(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,540,650,al,P.get('url','localhost:3000')); bar(ctx,x+40,y+110,300,30,INK,al*0.85); bar(ctx,x+40,y+160,420,16,'#E3DCEF',al); bar(ctx,x+40,y+190,340,16,'#E3DCEF',al)
    rr(ctx,x+40,y+250,460,210,20); fill(ctx,SOFT,al); rr(ctx,x+40,y+500,220,80,20); ctx.set_source(G(x+40,0,x+260,0,al)); ctx.fill(); text(ctx,'Checkout',('Bold',28),x+150,y+540,'#FFFFFF',al,'cm')
    R=P['tests']; n=len(R); card(ctx,x+570,y,350,650,28,al); text(ctx,'tests',('Mono',24),x+600,y+44,MUTED,al,'lm'); tf=None
    for i,(s,ok) in enumerate(R):
        ti=t0+(0.15+0.12*i)*D; yy=y+120+i*92; dn=t>=ti; rr(ctx,x+590,yy-36,310,76,16); fill(ctx,SOFT if not dn else ('#ECFDF3' if ok else '#FEF2F2'),al)
        if dn and ok: tkc(ctx,x+630,yy,20,GREEN,al,clamp((t-ti)/0.25))
        elif dn: xkc(ctx,x+630,yy,20,RED,al)
        else: circle(ctx,x+630,yy,20); fill(ctx,'#FFFFFF',al); ctx.new_path(); ctx.arc(x+630,yy,12,t*7,t*7+4.2); stroke(ctx,col,4,al)
        text(ctx,s,('SemiBold',26),x+664,yy,INK,al,'lm')
        if not ok: tf=ti
    pts=[(x+420,y+610),(x+180,y+130),(x+260,y+340),(x+150,y+545),(x+150,y+545)]; u=clamp((t-t0)/(0.7*D))*(len(pts)-1); i0=min(len(pts)-2,int(u)); v=eio(u-i0)
    cursor(ctx,pts[i0][0]+(pts[i0+1][0]-pts[i0][0])*v,pts[i0][1]+(pts[i0+1][1]-pts[i0][1])*v,al,2.4)
    if tf is not None:
        if 0<t-tf<0.3: rr(ctx,x,y,540,650,28); fill(ctx,'#FFFFFF',(1-(t-tf)/0.3)*0.9*al)
        p=pp(t,tf+0.1,0.45)
        if p>0:
            ai=al*min(1,p*2); ctx.save(); ctx.translate(x+740,y+545); ctx.rotate(-0.05); s_=0.5+0.5*min(p,1.08); ctx.scale(s_,s_); draw_shadow(ctx,-140,-84,280,168,16,26,0.3,ai); rr(ctx,-140,-84,280,168,16); fill(ctx,'#FFFFFF',ai); rr(ctx,-140,-84,280,168,16); stroke(ctx,RED,4,ai)
            rr(ctx,-118,-62,150,16,8); fill(ctx,INK,ai); rr(ctx,-118,-30,236,26,8); fill(ctx,'#F3EEF9',ai); rr(ctx,-118,6,110,30,10); fill(ctx,RED,ai*0.8); text(ctx,'screenshot.png',('Mono',21),0,58,MUTED,ai,'cm'); ctx.restore()
# 19. messy code snaps into shape
def d_format(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title'],True); tf=t0+0.45*D; u=eio(clamp((t-tf)/0.45)); L=P['lines']
    for i,(b0,b1,s0,s1) in enumerate(L):
        yy=y+116+i*62+(1-u)*[0,6,-4,8,0,-6,4,0][i%8]; ind=b0+(b1-b0)*u; text(ctx,str(i+1),('Mono',24),x+50,y+116+i*62,'#6B6480',al,'lm')
        text(ctx,s1 if u>0.5 else s0,('Mono',28),x+100+ind*34,yy,'#E9E4F5',al,'lm')
        if u<0.5 and s0!=s1:
            w_=tw(s0,('Mono',28)); ctx.new_path(); xx=x+100+ind*34
            for k in range(int(w_/14)+1): (ctx.move_to if k==0 else ctx.line_to)(xx+k*14,yy+22+(4 if k%2 else 0))
            stroke(ctx,'#FBBF24',3,al*(1-u*2))
    p=pp(t,tf+0.3,0.4)
    if p>0:
        ai=al*min(1,p*2)
        for i,s in enumerate(P['chips']): pill(ctx,s,x+250+i*420,y+580,ai,('Bold',28),'#FFFFFF',GREEN,None,0.7+0.3*min(p,1.06))
# 21. a secret in a diff is caught, the push is blocked
def d_secret(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title']); L=P['lines']; bad=P['bad']; ts=t0+0.25*D; tm=t0+0.5*D; tb=t0+0.68*D; f=('Mono',27)
    for i,(sg,s) in enumerate(L):
        yy=y+118+i*64; rr(ctx,x+20,yy-29,880,58,8); fill(ctx,'#ECFDF3' if sg=='+' else '#FFFFFF',al); text(ctx,sg,f,x+42,yy,GREEN,al,'lm')
        if i==bad:
            pre,key,post=s; wp=tw(pre,f); wk=tw(key,f); text(ctx,pre,f,x+80,yy,INK,al,'lm')
            if t>=ts: rr(ctx,x+80+wp-6,yy-24,wk+12,48,8); fill(ctx,'#FDE68A' if t<tm else '#FECACA',al)
            text(ctx,key if t<tm else '•'*len(key),f,x+80+wp,yy,INK if t<tm else RED,al,'lm'); text(ctx,post,f,x+80+wp+wk,yy,INK,al,'lm')
        else: text(ctx,s,f,x+80,yy,INK,al,'lm')
    p=pp(t,ts,0.35)
    if p>0 and t<tb+0.3: pill(ctx,P['tag'],x+700,y+118+bad*64-58,al*min(1,p*2)*(1-fi(t,tb,0.3)),('Bold',24),'#92400E','#FEF3C7',None,0.7+0.3*min(p,1.06))
    p=pp(t,tb,0.4)
    if p>0:
        ai=al*min(1,p*3); ctx.save(); ctx.translate(x+460,y+520); ctx.rotate(-0.06); s_=1.6-0.6*min(p,1.0); ctx.scale(s_,s_); w_=tw(P['stamp'],('Black',64))+70
        rr(ctx,-w_/2,-58,w_,116,18); fill(ctx,'#FFFFFF',ai*0.92); rr(ctx,-w_/2,-58,w_,116,18); stroke(ctx,RED,7,ai); text(ctx,P['stamp'],('Black',64),0,0,RED,ai,'cm'); ctx.restore()
# 22. a package list is scanned, one gets flagged, then bumped
def d_deps(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title']); R=P['rows']; n=len(R); sc=clamp((t-t0-0.1*D)/(0.45*D))*n; tfix=t0+0.72*D; f=('Mono',28)
    for i,(nm,ver,fixv) in enumerate(R):
        yy=y+124+i*96; seen=sc>i+0.6; badr=fixv is not None; fx=badr and t>=tfix
        rr(ctx,x+30,yy-40,860,82,16); fill(ctx,SOFT if not seen else ('#FEF2F2' if (badr and not fx) else '#ECFDF3'),al)
        if int(sc)==i and sc<n: rr(ctx,x+30,yy-40,860,82,16); stroke(ctx,col,4,al)
        text(ctx,nm,f,x+60,yy,INK,al,'lm')
        if fx: text(ctx,ver,f,x+420,yy,DIM,al,'lm'); strike(ctx,x+416,yy,x+424+tw(ver,f),1,RED,3,al); arr(ctx,x+440+tw(ver,f),yy,x+490+tw(ver,f),yy,GREEN,4,al,10); text(ctx,fixv,('MonoB',28),x+508+tw(ver,f),yy,GREEN,al,'lm')
        else: text(ctx,ver,f,x+420,yy,INK,al,'lm')
        if seen and (not badr or fx): tkc(ctx,x+846,yy,20,GREEN,al,1)
        elif seen: pill(ctx,P.get('badl','known vulnerability'),x+748,yy,al,('Bold',22),RED,'#FFFFFF',None)
# 23. a diff with a review comment from Claude
def d_review(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title']); f=('Mono',26)
    for i,(sg,s) in enumerate(P['lines']):
        yy=y+112+i*58; p=fi(t,t0+0.04*i*D,0.2); rr(ctx,x+20,yy-26,880,52,6); fill(ctx,{'+':'#ECFDF3','-':'#FEF2F2',' ':'#FFFFFF'}[sg],al*p); text(ctx,sg,f,x+40,yy,GREEN if sg=='+' else RED,al*p,'lm'); text(ctx,s,f,x+76,yy,INK,al*p,'lm')
    tc_=t0+0.42*D; p=pp(t,tc_,0.45)
    if p>0:
        ai=al*min(1,p*2); cy=y+112+len(P['lines'])*58+10; ctx.save(); sat(ctx,x+460,cy+110,0.7+0.3*min(p,1.05)); card(ctx,x+40,cy,840,230,26,ai,lc=col,lw=4)
        AV[0](ctx,'claude',x+100,cy+62,72,ai); text(ctx,'Claude',('Bold',30),x+150,cy+48,INK,ai,'lm'); text(ctx,'commented on this line',('Medium',24),x+150,cy+84,MUTED,ai,'lm'); pill(ctx,P.get('tag','suggestion'),x+760,cy+56,ai,('Bold',22),col,'#F1EAFE',None)
        C=P['comment']; tot=sum(len(c) for c in C); nn=int(clamp((t-tc_-0.2)/(0.35*D))*tot); k=0
        for i,c in enumerate(C):
            if k<nn: text(ctx,c[:nn-k],('SemiBold',30),x+76,cy+140+i*44,INK,ai,'lm')
            k+=len(c)
        ctx.restore()
# 24. a url is crawled into pages, each page becomes markdown
def d_crawl(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    cmdline(ctx,x,y+10,920,100,typed(P['cmd'],t,t0+0.04*D,t0+0.3*D),al,30); PG=P['pages']; n=len(PG)
    card(ctx,x,y+140,430,500,28,al); text(ctx,'pages found',('Mono',24),x+30,y+182,MUTED,al,'lm'); card(ctx,x+490,y+140,430,500,28,al); text(ctx,'clean markdown',('Mono',24),x+520,y+182,MUTED,al,'lm')
    for i,s in enumerate(PG):
        ti=t0+(0.3+0.07*i)*D; p=pp(t,ti,0.3); yy=y+244+i*(380/n)
        if p>0: ai=al*min(1,p*2); rr(ctx,x+24,yy-26,382,54,14); fill(ctx,SOFT,ai); circle(ctx,x+52,yy,9); fill(ctx,col,ai); text(ctx,s,('Mono',26),x+76,yy,INK,ai,'lm')
        tj=ti+0.22*D; q=pp(t,tj,0.3)
        if q>0:
            aj=al*min(1,q*2); arr(ctx,x+438,yy,x+438+44*min(q,1),yy,col,4,aj,10); rr(ctx,x+514,yy-26,382,54,14); fill(ctx,'#ECFDF3',aj); text(ctx,(s.strip('/') or 'home')+'.md',('Mono',26),x+536,yy,INK,aj,'lm'); tkc(ctx,x+866,yy,15,GREEN,aj,clamp((t-tj)/0.25))
# 25. four score dials
def d_dials(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    for i,(lab,sc) in enumerate(P['dials']):
        ti=t0+(0.08+0.12*i)*D; p=pp(t,ti,0.4)
        if p<=0: continue
        cx=x+225+(i%2)*470; cy=y+165+(i//2)*325; ai=al*min(1,p*2); v=sc*ease(clamp((t-ti)/(0.45*D))); c_=GREEN if sc>=90 else ('#F59E0B' if sc>=50 else RED)
        ctx.save(); sat(ctx,cx,cy,0.7+0.3*min(p,1.06)); card(ctx,cx-215,cy-155,430,310,28,ai)
        ctx.new_path(); ctx.arc(cx,cy-30,82,0,2*math.pi); stroke(ctx,'#EEE9F5',18,ai); ctx.new_path(); ctx.arc(cx,cy-30,82,-math.pi/2,-math.pi/2+2*math.pi*v/100); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,c_,18,ai)
        text(ctx,str(int(round(v))),('Black',64),cx,cy-30,c_,ai,'cm'); text(ctx,lab,('Bold',28),cx,cy+104,INK,ai,'cm'); ctx.restore()
    if P.get('foot'): text(ctx,P['foot'],('Medium',22),x+460,y+648,MUTED,al*0.9,'cm')
# 26. a page with numbered pins, the issues listed beside it
def d_a11y(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,480,650,al,P.get('url','your-site.com')); bar(ctx,x+40,y+104,260,30,INK,al*0.85); text(ctx,'Limited time offer for new users',('Medium',24),x+40,y+176,'#D4CEE0',al,'lm')
    rr(ctx,x+40,y+220,400,200,18); fill(ctx,'#E9E3F3',al); circle(ctx,x+130,y+290,30); fill(ctx,'#FFFFFF',al*0.8); ctx.new_path(); ctx.move_to(x+60,y+400); ctx.line_to(x+200,y+310); ctx.line_to(x+290,y+370); ctx.line_to(x+350,y+330); ctx.line_to(x+420,y+400); ctx.close_path(); fill(ctx,'#FFFFFF',al*0.7)
    rr(ctx,x+40,y+470,180,84,20); ctx.set_source(G(x+40,0,x+220,0,al)); ctx.fill(); bar(ctx,x+250,y+500,190,24,'#E3DCEF',al)
    PIN=[(x+420,y+176),(x+420,y+240),(x+220,y+480)]; card(ctx,x+510,y,410,650,28,al); text(ctx,P.get('r','issues'),('Mono',24),x+540,y+44,MUTED,al,'lm')
    for i,(s,sub) in enumerate(P['issues']):
        ti=t0+(0.2+0.2*i)*D; p=pp(t,ti,0.4)
        if p<=0: continue
        ai=al*min(1,p*2); px_,py_=PIN[i]; ctx.save(); sat(ctx,px_,py_,0.5+0.5*min(p,1.15)); circle(ctx,px_,py_,26); fill(ctx,RED,ai); circle(ctx,px_,py_,26); stroke(ctx,'#FFFFFF',4,ai); text(ctx,str(i+1),('Black',28),px_,py_,'#FFFFFF',ai,'cm'); ctx.restore()
        yy=y+150+i*170; rr(ctx,x+530,yy-66,370,140,20); fill(ctx,'#FEF2F2',ai); circle(ctx,x+576,yy-22,22); fill(ctx,RED,ai); text(ctx,str(i+1),('Black',24),x+576,yy-22,'#FFFFFF',ai,'cm'); text(ctx,s,('Bold',28),x+612,yy-22,INK,ai,'lm'); text(ctx,sub,('Medium',23),x+552,yy+34,MUTED,ai,'lm')
# 27. links get a status code, one is broken
def d_links(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    wn(ctx,x,y,920,650,al,P['title']); R=P['rows']; n=len(R); nb=0
    for i,(s,code) in enumerate(R):
        ti=t0+(0.12+0.1*i)*D; yy=y+118+i*(440/n)+10; dn=t>=ti; ok=code==200; nb+=(dn and not ok)
        rr(ctx,x+30,yy-34,860,70,14); fill(ctx,SOFT if not dn else ('#ECFDF3' if ok else '#FEF2F2'),al); text(ctx,s,('Mono',27),x+56,yy,INK,al,'lm')
        if dn:
            pill(ctx,str(code),x+740,yy,al,('MonoB',24),'#FFFFFF',GREEN if ok else RED,None)
            if ok: tkc(ctx,x+846,yy,18,GREEN,al,clamp((t-ti)/0.25))
            else: xkc(ctx,x+846,yy,18,RED,al)
        else: ctx.new_path(); ctx.arc(x+846,yy,13,t*7,t*7+4.2); stroke(ctx,col,4,al)
    p=pp(t,t0+(0.12+0.1*n)*D,0.4)
    if p>0: pill(ctx,P['sum'],x+460,y+596,al*min(1,p*2),('Bold',28),'#FFFFFF',RED,None,0.7+0.3*min(p,1.06))
# 28. sections fly into a PDF report
def d_report(ctx,t,a,t0,t1,col,x,y,P):
    D=t1-t0; e,al=_in(t,t0,a)
    if e<=0: return
    cmdline(ctx,x,y+10,470,96,typed(P['cmd'],t,t0+0.05*D,t0+0.35*D),al,26); SEC=P['sections']; n=len(SEC); px,py,pw,ph=x+520,y+10,400,630
    draw_shadow(ctx,px,py,pw,ph,14,34,0.2,al); rr(ctx,px,py,pw,ph,14); fill(ctx,'#FFFFFF',al); rr(ctx,px+28,py+28,70,34,8); fill(ctx,RED,al); text(ctx,'PDF',('Black',22),px+63,py+45,'#FFFFFF',al,'cm'); text(ctx,P['title'],('ExtraBold',30),px+28,py+100,INK,al,'lm'); text(ctx,P['sub'],('Medium',22),px+28,py+136,MUTED,al,'lm')
    for i,(s,c_) in enumerate(SEC):
        ti=t0+(0.3+0.09*i)*D; u=eio(clamp((t-ti)/0.5)); sx,sy=x+20,y+150+i*(480/n); tx,ty=px+28,py+176+i*(430/n); cx=sx+(tx-sx)*u; cy=sy+(ty-sy)*u; w_=430+(344-430)*u; h_=(480/n-16)+((430/n-12)-(480/n-16))*u
        p=pp(t,t0+0.04*i*D+0.05,0.3)
        if p<=0: continue
        ai=al*min(1,p*2); rr(ctx,cx,cy,w_,h_,14); fill(ctx,SOFT if u<1 else '#FAF8FD',ai); rr(ctx,cx,cy,10,h_,5); fill(ctx,c_,ai); text(ctx,s,('Bold',26 if u<0.5 else 23),cx+30,cy+h_/2,INK,ai,'lm')
        if u>=1: tkc(ctx,cx+w_-28,cy+h_/2,14,GREEN,ai,clamp((t-ti-0.5)/0.25))
    p=pp(t,t0+(0.3+0.09*n)*D+0.45,0.4)
    if p>0: pill(ctx,P['done'],x+235,y+590,al*min(1,p*2),('Bold',28),'#FFFFFF',GREEN,None,0.7+0.3*min(p,1.06))
DEMOS=dict(doc2list=d_doc2list,fanout=d_fanout,tasktable=d_tasktable,tree=d_tree,approve=d_approve,stepper=d_stepper,codeflag=d_codeflag,prompt2video=d_prompt2video,chart=d_chart,rules=d_rules,swatches=d_swatches,pdf2fields=d_pdf2fields,mcp=d_mcp,long2clips=d_long2clips,reddit=d_reddit,translate=d_translate,pipeline=d_pipeline,tests=d_tests,format=d_format,secret=d_secret,deps=d_deps,review=d_review,crawl=d_crawl,dials=d_dials,a11y=d_a11y,links=d_links,report=d_report)
