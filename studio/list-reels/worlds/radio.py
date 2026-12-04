# World: vintage radio tuner. Tools are stations on the dial; the needle slides to each one as it is named, the speaker pulses.
from lr2 import *
RX,RY,RW,RH=60,340,960,820
def fx(j): return RX+110+(RW-220)*(j+0.5)/N
def stage(ctx,t,k,m):
    draw_shadow(ctx,RX,RY,RW,RH,40,30,0.28); rr(ctx,RX,RY,RW,RH,48)
    ctx.set_source(lin(RX,RY,RX,RY+RH,[(0,'#8B5A2B'),(1,'#5C3A1A')])); ctx.fill()
    gx,gy,gw,gh=RX+60,RY+60,RW-120,330; rr(ctx,gx,gy,gw,gh,26); fill(ctx,'#E9DCC3')
    puls=0.0
    if m=='list' and k>=0: puls=0.5+0.5*math.sin(t*22)
    for q in range(17):
        yy=gy+22+q*18; ctx.move_to(gx+30,yy); ctx.line_to(gx+gw-30,yy); stroke(ctx,'#B79E78',3+2*puls*(q%2),0.8)
    text(ctx,'STARS FM',('Black',40),RX+RW/2,gy+gh/2,'#5C3A1A',0.85,'cm',track=8)
    dx,dy,dw,dh=RX+60,RY+430,RW-120,250; rr(ctx,dx,dy,dw,dh,18); fill(ctx,'#FDF6E3'); rr(ctx,dx,dy,dw,dh,18); stroke(ctx,'#3F2A14',4)
    for q in range(41):
        x=dx+30+(dw-60)*q/40; h=30 if q%5==0 else 14; ctx.move_to(x,dy+20); ctx.line_to(x,dy+20+h); stroke(ctx,'#3F2A14',2)
    for j in range(N):
        on=done(j,t) or (m=='list' and t>=IT[j][0]); x=fx(j); col=TINT[AG[j][0]%len(TINT)]
        ctx.move_to(x,dy+60); ctx.line_to(x,dy+80); stroke(ctx,col,4)
        if on:
            blit(ctx,avatar(owner(j),56,gray=(j!=k and m=='list')),x,dy+120,1,1,'cm')
            ctx.save(); ctx.translate(x,dy+200); ctx.rotate(-0.6)
            text(ctx,AG[j][2],short(AG[j][2],('Bold',18),160),0,0,INK,1,'cm'); ctx.restore()
    if m=='list' and k>=0:
        x0=fx(max(k-1,0)) if k>0 else dx+30; x1=fx(k); u=clamp((t-IT[k][0])/0.3); e=1-(1-u)**3; nx=x0+(x1-x0)*e
    elif m=='hook': nx=dx+30+(dw-60)*(0.5+0.5*math.sin(t*1.5))
    else: nx=fx(N-1)
    ctx.move_to(nx,dy+10); ctx.line_to(nx,dy+dh-10); stroke(ctx,'#DC2626',5)
    for q,lab in enumerate(ROWS[:3]):
        kx=RX+180+q*(RW-360)/max(min(NR,3)-1,1) if NR>1 else RX+RW/2; ky=RY+RH-60
        circle(ctx,kx,ky,34); fill(ctx,'#C9A36B'); circle(ctx,kx,ky,34); stroke(ctx,'#3F2A14',3); ctx.move_to(kx,ky); ctx.line_to(kx+24*math.cos(t*2+q),ky+24*math.sin(t*2+q)); stroke(ctx,'#3F2A14',4)
        on_r = m!='list' or (k>=0 and AG[k][0]==q)
        text(ctx,lab.upper(),short(lab.upper(),('Black',15),260),kx,ky-50,'#FDE7C8' if on_r else '#B08A5C',1,'cm',track=2)
def draw(ctx,t): frame(ctx,t,stage,'BAND','dark',bg='#F3EEE6')
EV=base_events(lambda j,a:[(a+0.02,sfx_tick(0.05)),(a+0.28,sfx_ding(0.05))])
if __name__=='__main__': main(draw,EV)
