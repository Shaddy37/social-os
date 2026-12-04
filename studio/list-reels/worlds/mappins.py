# World: folded paper map. Rows are regions; each tool drops in as a map pin with a bounce; dashed route links them.
from lr2 import *
MX,MY,MW,MH=60,330,960,940
import random
def pos(j):
    r,i=AG[j][0],AG[j][1]; rnd=random.Random(j*31+7)
    cx=MX+MW*(0.28 if r%2==0 else 0.72); cy=MY+MH*(0.3+0.4*(r//2))+ (0 if NR<=2 else 0)
    if NR<=2: cy=MY+MH*0.5
    a=2*math.pi*i/max(ROWN[r],1)+r; d=150+rnd.uniform(-20,40)
    return cx+math.cos(a)*d, cy+math.sin(a)*d*1.25
def stage(ctx,t,k,m):
    draw_shadow(ctx,MX,MY,MW,MH,26,26,0.2); rr(ctx,MX,MY,MW,MH,14); fill(ctx,'#F4EBD9')
    for q in range(1,3): ctx.move_to(MX+MW*q/3,MY); ctx.line_to(MX+MW*q/3,MY+MH); stroke(ctx,'#D6C7A9',3,0.6)
    ctx.move_to(MX,MY+MH/2); ctx.line_to(MX+MW,MY+MH/2); stroke(ctx,'#D6C7A9',3,0.6)
    # water + roads
    ctx.move_to(MX,MY+MH*0.82); ctx.curve_to(MX+MW*0.3,MY+MH*0.74,MX+MW*0.6,MY+MH*0.95,MX+MW,MY+MH*0.86); ctx.line_to(MX+MW,MY+MH); ctx.line_to(MX,MY+MH); ctx.close_path(); fill(ctx,'#BFDBFE',0.8)
    for q in range(5):
        ctx.move_to(MX,MY+80+q*190); ctx.curve_to(MX+300,MY+40+q*190,MX+600,MY+160+q*170,MX+MW,MY+90+q*180); stroke(ctx,'#FFFFFF',8,0.8)
    for r in range(NR):
        cx=MX+MW*(0.28 if r%2==0 else 0.72); cy=MY+(MH*0.5 if NR<=2 else MH*(0.3+0.4*(r//2)))
        circle(ctx,cx,cy,210); ctx.set_source_rgba(*hexc(TINT[r%len(TINT)],0.08)); ctx.fill()
        rr(ctx,cx-150,MY+24+(r//2)*(MH*0.4),300,44,22); fill(ctx,TINT[r%len(TINT)]); text(ctx,ROWS[r].upper(),short(ROWS[r].upper(),('Black',18),270),cx,MY+46+(r//2)*(MH*0.4),'#FFFFFF',1,'cm')
    prev=None
    for j in range(N):
        on=done(j,t) or (m=='list' and t>=IT[j][0])
        if not on: continue
        x,y=pos(j); now=(j==k)
        if prev:
            ctx.move_to(*prev); ctx.line_to(x,y); ctx.set_dash([10,10]); stroke(ctx,'#7C3AED',3,0.6); ctx.set_dash([])
        prev=(x,y)
    for j in range(N):
        on=done(j,t) or (m=='list' and t>=IT[j][0])
        if not on: continue
        x,y=pos(j); now=(j==k); col=TINT[AG[j][0]%len(TINT)]
        dy=0
        if m=='list' and t>=IT[j][0]: u=clamp((t-IT[j][0])/0.35); dy=-(1-u)*220*abs(math.cos(u*3.2))
        ctx.save(); ctx.translate(x,y+dy)
        ctx.move_to(0,0); ctx.curve_to(-38,-50,-46,-80,0,-104); ctx.curve_to(46,-80,38,-50,0,0); fill(ctx,col)
        circle(ctx,0,-70,30); fill(ctx,'#FFFFFF'); blit(ctx,avatar(owner(j),52),0,-70,1,1,'cm')
        ctx.restore()
        if now: circle(ctx,x,y,22+12*math.sin(t*8)); stroke(ctx,col,3,0.6)
        lab=AG[j][2]; f=('Bold',20); w_=tw(lab,f)+20
        rr(ctx,x-w_/2,y+8,w_,32,16); fill(ctx,'#FFFFFF',0.95); text(ctx,lab,f,x,y+24,INK,1,'cm')
def draw(ctx,t): frame(ctx,t,stage,'REGION','tile',bg='#EEF3F7')
EV=base_events(lambda j,a:[(a+0.3,sfx_thud(0.14)),(a+0.32,sfx_pop(700,500,0.05,0.1))])
if __name__=='__main__': main(draw,EV)
