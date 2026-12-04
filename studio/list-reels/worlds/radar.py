# World: weather radar. Rows are sectors, tools are blips that ping when the sweep crosses them.
from lr2 import *
CX,CY,RAD=W/2,800,440
def pos(j):
    r,i=AG[j][0],AG[j][1]; sec=2*math.pi/NR; a0=-math.pi/2+r*sec
    a=a0+sec*(i+0.5)/max(ROWN[r],1); d=RAD*(0.35+0.55*((i*37+r*11)%10)/10)
    return CX+math.cos(a)*d, CY+math.sin(a)*d, a
def stage(ctx,t,k,m):
    circle(ctx,CX,CY,RAD+30); fill(ctx,'#06140F'); circle(ctx,CX,CY,RAD+30); stroke(ctx,'#14532D',6)
    for q in (0.25,0.5,0.75,1.0): circle(ctx,CX,CY,RAD*q); stroke(ctx,'#22C55E',2,0.35)
    for q in range(12):
        a=q*math.pi/6; ctx.move_to(CX,CY); ctx.line_to(CX+math.cos(a)*RAD,CY+math.sin(a)*RAD); stroke(ctx,'#22C55E',1,0.18)
    # sector labels
    sec=2*math.pi/NR
    for r in range(NR):
        a=-math.pi/2+r*sec+0.32; lx,ly=CX+math.cos(a)*(RAD*0.9),CY+math.sin(a)*(RAD*0.9)
        lab=ROWS[r].upper(); f=('Black',20); w_=tw(lab,f)+28
        lx=clamp(lx,CX-RAD+w_/2+10,CX+RAD-w_/2-10)
        rr(ctx,lx-w_/2,ly-18,w_,36,18); fill(ctx,TINT[r%len(TINT)],0.95)
        text(ctx,lab,f,lx,ly,'#FFFFFF',1,'cm')
    # sweep
    sa=t*1.6
    if m=='list' and k>=0: sa=pos(k)[2]+min(0.0,0)+ (t-IT[k][0])*0.8
    for q in range(30):
        a=sa-q*0.02; ctx.move_to(CX,CY); ctx.arc(CX,CY,RAD,a-0.02,a); ctx.close_path(); ctx.set_source_rgba(0.13,0.77,0.37,0.28*(1-q/30)); ctx.fill()
    for j in range(N):
        if not done(j,t) and not (m=='list' and t>=IT[j][0]): continue
        x,y,_=pos(j); now=(j==k); col=TINT[AG[j][0]%len(TINT)]
        if now:
            u=(t-IT[j][0])%1.0; circle(ctx,x,y,30+u*60); stroke(ctx,'#22C55E',4,1-u)
        circle(ctx,x,y,40 if now else 30); fill(ctx,col,0.9)
        blit(ctx,avatar(owner(j),64 if now else 48),x,y,1,1,'cm')
        lab=AG[j][2]; f=('Bold',22 if now else 18)
        rr(ctx,x-tw(lab,f)/2-12,y+38,tw(lab,f)+24,34,17); fill(ctx,'#FFFFFF',0.92)
        text(ctx,lab,f,x,y+55,INK,1,'cm')
    circle(ctx,CX,CY,14); fill(ctx,'#22C55E')
    text(ctx,'LIVE',('MonoB',22),CX+RAD-30,CY-RAD-10,'#DC2626' if int(t*2)%2 else '#7F1D1D',1,'rm')
def draw(ctx,t): frame(ctx,t,stage,'SECTOR','dark',bg='#ECF5EF')
EV=base_events(lambda j,a:[(a+0.02,sfx_ding(0.06)),(a+0.3,sfx_ding(0.03))])
if __name__=='__main__': main(draw,EV)
