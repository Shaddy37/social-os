# World: hotel key rack. Rows = hook rails, each tool is a brass key with a round tag; the named key swings and glows.
from lr2 import *
BX,BY,BW=80,340,920
COLS=5; RH=min(300,(960)/max(NR,1)); BH=RH*NR+90
def key(ctx,x,y,j,ang,lit):
    ctx.save(); ctx.translate(x,y); ctx.rotate(ang)
    circle(ctx,0,0,9); fill(ctx,'#3F3F46')
    ctx.move_to(0,0); ctx.line_to(0,40); stroke(ctx,'#A1A1AA',3)
    # brass key
    rr(ctx,-7,40,14,70,5); ctx.set_source(lin(-7,40,7,110,[(0,'#FCD34D'),(1,'#B45309')])); ctx.fill()
    rr(ctx,0,88,16,7,2); fill(ctx,'#B45309'); rr(ctx,0,100,12,7,2); fill(ctx,'#B45309')
    # tag
    col=TINT[AG[j][0]%len(TINT)]
    circle(ctx,0,150,52); fill(ctx,'#FFFDF5'); circle(ctx,0,150,52); stroke(ctx,col,6 if lit else 3)
    blit(ctx,avatar(owner(j),58,gray=not lit),0,140,1,1,'cm')
    text(ctx,f'{AG[j][0]+1}{AG[j][1]+1:02d}',('MonoB',16),0,183,col,1,'cm')
    ctx.restore()
def stage(ctx,t,k,m):
    draw_shadow(ctx,BX,BY,BW,BH,30,30,0.25); rr(ctx,BX,BY,BW,BH,24)
    ctx.set_source(lin(BX,BY,BX+BW,BY+BH,[(0,'#5B3A22'),(1,'#3E2716')])); ctx.fill()
    rr(ctx,BX+BW/2-150,BY+18,300,44,10); fill(ctx,'#D4A54A'); text(ctx,'RECEPTION',('Black',24),BX+BW/2,BY+40,'#3E2716',1,'cm',track=6)
    for r in range(NR):
        ry=BY+90+r*RH; ctx.rectangle(BX+30,ry,BW-60,10); fill(ctx,'#A1A1AA')
        text(ctx,ROWS[r].upper(),('Black',18),BX+40,ry+RH-34,TINT[r%len(TINT)],1,'lm',track=2)
    for j in range(N):
        r,i=AG[j][0],AG[j][1]; n=ROWN[r]; x=BX+90+i*(BW-180)/max(COLS-1,1); y=BY+95+r*RH
        on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k)
        ang=0.0
        if now: u=t-IT[j][0]; ang=0.35*math.exp(-2.2*u)*math.sin(u*9)
        if now: circle(ctx,x,y+150,70+5*math.sin(t*8)); stroke(ctx,M,4,0.6)
        key(ctx,x,y,j,ang,on)
        lab=AG[j][2]; f=('Bold',18)
        if on: text(ctx,lab,short(lab,f,170),x,y+228,'#FDE7C8',1,'cm')
def draw(ctx,t): frame(ctx,t,stage,'RAIL','ticket',bg='#F6EFE6')
EV=base_events(lambda j,a:[(a+0.02,sfx_ding(0.06)),(a+0.08,sfx_tick(0.06))])
if __name__=='__main__': main(draw,EV)
