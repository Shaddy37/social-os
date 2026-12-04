# World: periodic table. Each tool is an element tile (number, 2-letter symbol, name, stars); rows are element groups.
from lr2 import *
COLS=max(ROWN); TW_,TH_,GAP=170,196,14
GX=W/2-(COLS*TW_+(COLS-1)*GAP)/2; GY=430 if NR<=3 else 360
def sym(n):
    w=[c for c in n if c.isalnum()]; s=w[0].upper()
    for c in w[1:]:
        if c.lower() not in 'aeiou' and c.isalpha(): s+=c.lower(); break
    return s
def tile(ctx,j,x,y,sc,lit,now,al=1.0):
    r=AG[j][0]; col=TINT[r]
    ctx.save(); ctx.translate(x+TW_/2,y+TH_/2); ctx.scale(sc,sc); ctx.translate(-TW_/2,-TH_/2)
    if now: draw_shadow(ctx,0,0,TW_,TH_,14,30,0.3)
    rr(ctx,0,0,TW_,TH_,14)
    if lit: ctx.set_source(lin(0,0,TW_,TH_,[(0,col),(1,'#FFFFFF')],0.22)); ctx.fill(); rr(ctx,0,0,TW_,TH_,14); fill(ctx,'#FFFFFF',0.55)
    else: fill(ctx,'#F4F1F8')
    rr(ctx,0,0,TW_,TH_,14); stroke(ctx,col if lit else '#DED6EA',6 if now else 3)
    text(ctx,str(j+1),('Bold',22),14,12,col if lit else '#B9AFCB')
    blit(ctx,avatar(owner(j),34,gray=not lit),TW_-46,10)
    text(ctx,sym(AG[j][2]),('Black',70),TW_/2,92,INK if lit else '#C9C1D4',1,'cm')
    text(ctx,AG[j][2],short(AG[j][2],('Bold',18),TW_-16),TW_/2,136,INK if lit else '#C9C1D4',1,'ct')
    text(ctx,kstars(AG[j][4]),('ExtraBold',18),TW_/2,162,col if lit else '#D5CDE0',1,'ct')
    ctx.restore()
def stage(ctx,t,k,m):
    text(ctx,'THE TABLE OF AGENT TEAMS',('Black',24),W/2,GY-60,'#8E84A3',1,'ct',track=4)
    order=[j for j in range(N) if j!=k]+([k] if k>=0 else [])
    for j in order:
        r,i=AG[j][0],AG[j][1]; x=GX+i*(TW_+GAP); y=GY+r*(TH_+GAP)
        lit=done(j,t); now=(j==k); p=prog(j,t)
        sc=1.0+(0.22*p if now else 0)
        if now: y-=14*p
        tile(ctx,j,x,y,sc,lit,now)
    # legend
    ly=GY+NR*(TH_+GAP)+18; x=GX
    for r in range(NR):
        lab=ROWS[r]; wv=tw(lab,('Bold',22))+52
        rr(ctx,x,ly,wv,44,22); fill(ctx,TINT[r],0.12 if (m=='list' and k>=0 and AG[k][0]!=r) else 0.22)
        circle(ctx,x+22,ly+22,8); fill(ctx,TINT[r]); text(ctx,lab,('Bold',22),x+38,ly+10,INK); x+=wv+12
def draw(ctx,t): frame(ctx,t,stage,'GROUP','tile',bg='#F1F5FF')
EV=base_events(lambda j,a:[(a+0.05,sfx_pop(760+40*(j%5),460,0.08,0.18)),(a+0.12,sfx_tick(0.08))])
if __name__=='__main__': main(draw,EV)
