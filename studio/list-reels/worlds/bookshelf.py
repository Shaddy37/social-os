# World: bookshelf. Shelves = rows, tools are book spines; the named book slides up out of the shelf with its cover showing.
from lr2 import *
SX,SW=80,920; SH=min(300,(950)/max(NR,1)); SY=360
COLW=[ '#7C3AED','#DB2777','#F97316','#0EA5E9','#16A34A','#EAB308','#1F2937']
def stage(ctx,t,k,m):
    H=NR*SH+40
    draw_shadow(ctx,SX,SY,SW,H,30,30,0.25); rr(ctx,SX,SY,SW,H,16); fill(ctx,'#6B4226')
    rr(ctx,SX+18,SY+18,SW-36,H-36,8); fill(ctx,'#3B2414')
    for r in range(NR):
        base=SY+20+(r+1)*SH; ctx.rectangle(SX+10,base-14,SW-20,22); fill(ctx,'#8B5A33')
        text(ctx,ROWS[r].upper(),('Black',16),SX+SW-40,base-3,'#FDE7C8',0.9,'rm',track=2)
        n=ROWN[r]; bw=min(150,(SW-120)/max(n,1)-10)
        for i in range(n):
            j=ROW0[r]+i; on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k)
            bh=SH-60-(j*13)%30; x=SX+50+i*(bw+10); y=base-14-bh
            lift=0
            if now: lift=60*clamp((t-IT[j][0])/0.25)
            col=COLW[(j*3+r)%len(COLW)] if on else '#57534E'
            if now: draw_shadow(ctx,x,y-lift,bw,bh,10,10,0.35)
            rr(ctx,x,y-lift,bw,bh,6); fill(ctx,col)
            ctx.rectangle(x,y-lift+18,bw,6); fill(ctx,'#FFFFFF',0.35); ctx.rectangle(x,y-lift+bh-26,bw,6); fill(ctx,'#FFFFFF',0.35)
            if on:
                blit(ctx,avatar(owner(j),int(min(bw-24,60))),x+bw/2,y-lift+56,1,1,'cm')
                ctx.save(); ctx.translate(x+bw/2,y-lift+bh*0.62); ctx.rotate(-math.pi/2)
                lab=AG[j][2]; text(ctx,lab,short(lab,('Black',22),bh-130),0,0,'#FFFFFF',1,'cm'); ctx.restore()
            if now: rr(ctx,x-4,y-lift-4,bw+8,bh+8,8); stroke(ctx,'#FDE68A',4,0.9)
def draw(ctx,t): frame(ctx,t,stage,'SHELF','flap',bg='#F4EEE8')
EV=base_events(lambda j,a:[(a+0.02,sfx_tick(0.08)),(a+0.22,sfx_thud(0.1))])
if __name__=='__main__': main(draw,EV)
