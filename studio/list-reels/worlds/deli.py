# World: deli counter "NOW SERVING" board. Each tool takes a number; tickets hang on rails, the named one is pulled and the LED flips.
from lr2 import *
def stage(ctx,t,k,m):
    # LED board
    bx,by,bw,bh=160,330,760,200
    draw_shadow(ctx,bx,by,bw,bh,24,24,0.25); rr(ctx,bx,by,bw,bh,22); fill(ctx,'#B91C1C')
    rr(ctx,bx+20,by+20,bw-40,bh-40,14); fill(ctx,'#140606')
    text(ctx,'NOW SERVING',('Black',30),bx+60,by+bh/2,'#FCA5A5',1,'lm',track=4)
    n=0 if (m!='list' or k<0) else k+1
    if m=='cta': n=N
    text(ctx,f'{n:02d}',('MonoB',110),bx+bw-70,by+bh/2+4,'#F87171',1,'rm')
    # ticket rails
    top=600; rh=min(330,(1290-top)/max(NR,1))
    for r in range(NR):
        ry=top+r*rh; ctx.rectangle(90,ry,900,8); fill(ctx,'#9CA3AF')
        text(ctx,ROWS[r].upper(),('Black',18),94,ry+rh-26,TINT[r%len(TINT)],1,'lm',track=2)
        for i in range(ROWN[r]):
            j=ROW0[r]+i; tx=110+i*172; on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k)
            dy=0
            if now: dy=-18*clamp((t-IT[j][0])/0.2)
            tw_,th=150,rh-70
            ctx.save(); ctx.translate(tx+tw_/2,ry+4+dy); ctx.rotate(0.03*math.sin(j*1.7+(t*6 if now else 0)))
            rr(ctx,-tw_/2,0,tw_,th,6); fill(ctx,'#FFF7ED' if on else '#F3F4F6')
            rr(ctx,-tw_/2,0,tw_,th,6); stroke(ctx,TINT[r%len(TINT)] if on else '#D1D5DB',4 if now else 2)
            for q in range(8): circle(ctx,-tw_/2+q*tw_/7,th,6); fill(ctx,'#FFFFFF')
            text(ctx,f'{j+1:02d}',('MonoB',34),0,32,'#B91C1C' if on else '#9CA3AF',1,'cm')
            if on:
                blit(ctx,avatar(owner(j),64),0,th*0.5,1,1,'cm')
                text(ctx,AG[j][2],short(AG[j][2],('Bold',17),tw_-14),0,th-30,INK,1,'cm')
            ctx.restore()
def draw(ctx,t): frame(ctx,t,stage,'COUNTER','banner',bg='#FDF1EC')
EV=base_events(lambda j,a:[(a+0.02,sfx_ding(0.08)),(a+0.12,sfx_pop(800,600,0.05,0.1))])
if __name__=='__main__': main(draw,EV)
