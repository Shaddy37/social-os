# World: pizza builder. Row 1 = the base, row 2 = the sauce, row 3+ = toppings; each tool lands on the pizza.
from lr2 import *
CX,CY,PR=W/2,720,330
def slot(j):
    r,i=AG[j][0],AG[j][1]; n=ROWN[r]; ring=[0.78,0.5,0.22][min(r,2)]
    a=-math.pi/2+2*math.pi*(i+0.5*r)/n
    return CX+math.cos(a)*PR*ring, CY+math.sin(a)*PR*ring
def stage(ctx,t,k,m):
    # board + crust
    circle(ctx,CX,CY,PR+60); fill(ctx,'#C08A55'); circle(ctx,CX,CY,PR+60); stroke(ctx,'#9A6B3F',6)
    showbase = m!='list' or (k>=0 and t>=row_t0(0))
    circle(ctx,CX,CY,PR+18); fill(ctx,'#E8B86B' if showbase else '#F1DDB4')
    if NR>1 and (m!='list' or (k>=0 and t>=row_t0(1))):
        circle(ctx,CX,CY,PR-10); fill(ctx,'#DC2626',0.85)
        circle(ctx,CX,CY,PR-30); fill(ctx,'#FDE68A',0.55)
    for j in range(N):
        if not done(j,t) and not (m=='list' and t>=IT[j][0]): continue
        x,y=slot(j); now=(j==k)
        if m=='list' and t>=IT[j][0]:
            u=clamp((t-IT[j][0])/0.3); y=y-(1-u)**2*400; sc=1.4-0.4*u
        else: sc=1.0
        col=TINT[AG[j][0]%len(TINT)]
        circle(ctx,x,y,46*sc); fill(ctx,'#FFFFFF'); circle(ctx,x,y,46*sc); stroke(ctx,col,5)
        blit(ctx,avatar(owner(j),int(72*sc)),x,y,1,1,'cm')
        if now: circle(ctx,x,y,58+6*math.sin(t*10)); stroke(ctx,M,3,0.8)
    # order ticket on the right side? keep a compact layer legend under the pizza
    ly=CY+PR+100
    for r in range(NR):
        x=110+r*300; lab=ROWS[r].split(':')[0].upper(); col=TINT[r%len(TINT)]
        on = m!='list' or (k>=0 and t>=row_t0(r))
        rr(ctx,x,ly,270,64,32); fill(ctx,col if on else '#E5E7EB')
        text(ctx,lab,('Black',24),x+135,ly+32,'#FFFFFF' if on else '#9CA3AF',1,'cm',track=2)
def draw(ctx,t): frame(ctx,t,stage,'LAYER','banner',bg='#FFF4E8')
EV=base_events(lambda j,a:[(a+0.25,sfx_thud(0.2)),(a+0.28,sfx_pop(500,360,0.06,0.1))])
if __name__=='__main__': main(draw,EV)
