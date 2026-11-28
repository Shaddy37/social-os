from common import *
from ill import pop as _pop
TYPE0=0.8; DT=0.09
def timeline(kw):
    te=TYPE0+DT*len(kw); tp=te+0.3; td=tp+0.55
    return te,tp,td
def ig_ring(ctx,x,y,r,a=1.0):
    circle(ctx,x,y,r); ctx.set_source(lin(x-r,y+r,x+r,y-r,[(0,'#F58529'),(0.5,'#DD2A7B'),(1,'#8134AF')],a)); ctx.set_line_width(5); ctx.stroke()
    circle(ctx,x,y,r-8); ctx.set_source(G(x-r,y,x+r,y,a)); ctx.fill()
    text(ctx,'S',('Black',int(r*0.9)),x,y,'#FFFFFF',a,'cm')
def kw_scene(ctx,u,kw,n,anchor):
    te,tp,td=timeline(kw)
    e=spring(clamp((u-0.05)/0.45))
    if e>0:
        text(ctx,f'Want all {n} links?',('ExtraBold',60),W/2,250+(1-e)*30,INK,min(1,e),'ct')
    e2=spring(clamp((u-0.25)/0.5))
    if e2>0:
        fs=96
        while fs>60 and tw('Comment',('Black',fs))+24+tw(kw,('Black',fs))+64>940: fs-=4
        f=('Black',fs); cw=tw('Comment',f); kwf=('Black',fs); kw_w=tw(kw,kwf)+64
        tot=cw+24+kw_w; x0=W/2-tot/2; y=400+(96-fs)/2
        ctx.save(); ctx.translate(W/2,y+56); s=0.6+0.4*e2+0.03*math.sin(u*6)*clamp(u-1); ctx.scale(s,s); ctx.translate(-W/2,-(y+56))
        text(ctx,'Comment',f,x0,y,INK,min(1,e2))
        px=x0+cw+24; rr(ctx,px,y-8,kw_w,128,28); ctx.set_source(G(px,0,px+kw_w,0,min(1,e2))); ctx.fill()
        text(ctx,kw,kwf,px+kw_w/2,y+56,'#FFFFFF',min(1,e2),'cm')
        # sansser corner brackets
        for (bx,by,sx,sy) in [(px-14,y-22,1,1),(px+kw_w+14,y-22,-1,1),(px-14,y+134,1,-1),(px+kw_w+14,y+134,-1,-1)]:
            ctx.move_to(bx,by+sy*34); ctx.line_to(bx,by); ctx.line_to(bx+sx*34,by); stroke(ctx,INK,6,min(1,e2))
        ctx.restore()
    # comment composer
    e3=spring(clamp((u-0.5)/0.45))
    if e3>0:
        x,y,w,h=110,640,860,150; yy=y+(1-e3)*80; a=min(1,e3)
        draw_shadow(ctx,x,yy,w,h,40,30,0.12,a); rr(ctx,x,yy,w,h,40); fill(ctx,'#FFFFFF',a); rr(ctx,x,yy,w,h,40); stroke(ctx,'#ECE4F6',2,a)
        circle(ctx,x+76,yy+h/2,38); ctx.set_source(G(x+38,0,x+114,0,a)); ctx.fill()
        text(ctx,'you',('Bold',24),x+76,yy+h/2,'#FFFFFF',a,'cm')
        if u<tp:
            k=int(clamp((u-TYPE0)/DT,0,len(kw))) if u>=TYPE0 else 0
            s=kw[:k]
            if k==0: text(ctx,'Add a comment...',('Medium',38),x+140,yy+h/2,'#A79DB6',a,'lm')
            else: text(ctx,s,('ExtraBold',44),x+140,yy+h/2,INK,a,'lm')
            if int(u*3)%2==0:
                cx=x+140+(tw(s,('ExtraBold',44))+6 if k else 0); rr(ctx,cx,yy+h/2-28,4,56,2); fill(ctx,V,a)
            ready=k==len(kw)
            text(ctx,'Post',('ExtraBold',38),x+w-50,yy+h/2,V if ready else '#C9C1D4',a,'rm')
            if ready and u>tp-0.15:
                q=clamp((u-(tp-0.15))/0.3); circle(ctx,x+w-90,yy+h/2,20+60*q); fill(ctx,V,0.25*(1-q)*a)
        else:
            text(ctx,'you',('ExtraBold',32),x+140,yy+52,INK,a,'lm'); text(ctx,'just now',('Medium',26),x+140+tw('you',('ExtraBold',32))+16,yy+54,'#A79DB6',a,'lm')
            text(ctx,kw,('ExtraBold',44),x+140,yy+104,INK,a,'lm')
            hp=spring(clamp((u-tp)/0.4)); heart(ctx,x+w-70,yy+h/2,22*max(hp,0.01),M,a) if 'heart' in globals() else text(ctx,'Posted',('Bold',28),x+w-50,yy+h/2,'#22C55E',a,'rm')
    # DM arrives
    e4=spring(clamp((u-td)/0.5))
    if e4>0:
        x,y,w,h=110,860,860,330; yy=y+(1-e4)*120; a=min(1,e4)
        draw_shadow(ctx,x,yy,w,h,44,36,0.14,a); rr(ctx,x,yy,w,h,44); fill(ctx,'#FFFFFF',a); rr(ctx,x,yy,w,h,44); stroke(ctx,'#ECE4F6',2,a)
        ig_ring(ctx,x+70,yy+70,36,a)
        text(ctx,'shadabdoai',('ExtraBold',34),x+124,yy+46,INK,a)
        text(ctx,'sent you a message',('Medium',26),x+124,yy+86,'#8A8098',a)
        bx,by=x+40,yy+136; bt=f'Here are all {n} links'
        bw=tw(bt,('Bold',34))+60; rr(ctx,bx,by,bw,72,36); ctx.set_source(G(bx,0,bx+bw,0,a)); ctx.fill()
        text(ctx,bt,('Bold',34),bx+30,by+36,'#FFFFFF',a,'lm')
        lt=f'gopickstack.com/reels/{anchor}'; lf=('ExtraBold',32)
        while tw(lt,lf)>w-160 and lf[1]>22: lf=(lf[0],lf[1]-2)
        ly=by+92; rr(ctx,bx,ly,w-80,76,24); fill(ctx,'#F6F2FB',a); rr(ctx,bx,ly,w-80,76,24); stroke(ctx,'#E4DAF2',2,a)
        # link icon (two rings)
        for dx in (0,16):
            rr(ctx,bx+26+dx,ly+28,26,20,10); stroke(ctx,V,4,a)
        text(ctx,lt,lf,bx+84,ly+38,V,a,'lm')
def heart(ctx,x,y,r,col,a=1.0):
    ctx.move_to(x,y+r*0.9)
    ctx.curve_to(x-r*1.6,y-r*0.2,x-r*0.6,y-r*1.4,x,y-r*0.5)
    ctx.curve_to(x+r*0.6,y-r*1.4,x+r*1.6,y-r*0.2,x,y+r*0.9); ctx.close_path(); fill(ctx,col,a)
def events(kw,t0):
    te,tp,td=timeline(kw)
    ev=[(t0+0.25,sfx_pop(900,600,0.08,0.18))]
    ev+= [(t0+TYPE0+i*DT,sfx_tick(0.09)) for i in range(len(kw))]
    ev+= [(t0+tp-0.1,sfx_pop(1200,900,0.06,0.16)),(t0+td,sfx_ding(0.18))]
    return ev
def make_cta(kw,n,anchor):
    def f(ctx,t,s,u): kw_scene(ctx,u,kw,n,anchor)
    return f
