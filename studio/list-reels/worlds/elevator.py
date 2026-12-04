# World: elevator panel. Rows are floors, tools are lit buttons; the floor display climbs as it goes.
from lr2 import *
PX,PY,PW,PH=170,330,740,990
def stage(ctx,t,k,m):
    draw_shadow(ctx,PX,PY,PW,PH,36,30,0.25)
    rr(ctx,PX,PY,PW,PH,36); ctx.set_source(lin(PX,PY,PX+PW,PY+PH,[(0,'#E5E7EB'),(0.5,'#F9FAFB'),(1,'#D1D5DB')])); ctx.fill()
    rr(ctx,PX,PY,PW,PH,36); stroke(ctx,'#9CA3AF',3)
    # display
    rr(ctx,PX+60,PY+40,PW-120,120,16); fill(ctx,'#0B0A0F')
    fl=0 if (m!='list' or k<0) else k+1; arrow='▲' if m=='list' else ''
    text(ctx,f'{arrow} {fl:02d}',('MonoB',70),PX+PW/2,PY+100,'#F97316',1,'cm')
    rh=(PH-260)/max(N,1); rh=min(rh,110)
    y=PY+200; f=('Bold',int(min(30,rh*0.36)))
    order=list(range(N))[::-1]
    for idx,j in enumerate(order):
        a=AG[j]; yy=y+idx*rh; lit=done(j,t) and (m!='list' or t>=IT[j][0]); now=(j==k)
        bx=PX+90; by=yy+rh/2
        circle(ctx,bx,by,rh*0.36); 
        if lit: ctx.set_source(G(bx-40,by-40,bx+40,by+40)); ctx.fill()
        else: fill(ctx,'#F3F4F6')
        circle(ctx,bx,by,rh*0.36); stroke(ctx,'#9CA3AF',3)
        text(ctx,str(j+1),('Black',int(rh*0.34)),bx,by,'#FFFFFF' if lit else '#6B7280',1,'cm')
        if now: circle(ctx,bx,by,rh*0.36+10+6*math.sin(t*10)); stroke(ctx,M,3,0.7)
        blit(ctx,avatar(owner(j),int(rh*0.55),gray=not lit),bx+rh*0.55,by-rh*0.27)
        text(ctx,a[2],short(a[2],f,330),bx+rh*1.25,by,INK if lit else '#9CA3AF',1,'lm')
        text(ctx,kstars(a[4]),('ExtraBold',int(rh*0.3)),PX+PW-60,by,V if lit else '#C4C4CC',1,'rm')
        # floor group marker
        if a[1]==0:
            text(ctx,ROWS[a[0]].upper(),('Black',16),PX+PW-60,by-rh*0.42,TINT[a[0]%len(TINT)],1,'rm',track=2)
def draw(ctx,t): frame(ctx,t,stage,'FLOOR','tile',bg='#F3F2F7')
EV=base_events(lambda j,a:[(a+0.02,sfx_pop(900,700,0.05,0.12)),(a+0.3,sfx_ding(0.06))])
if __name__=='__main__': main(draw,EV)
