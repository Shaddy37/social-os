# World: bingo card. Each tool is a square that gets daubed as it is named; a full row shouts BINGO.
from lr2 import *
COLS=5; CW=176; GAPX=12; CX0=W/2-(COLS*CW+(COLS-1)*GAPX)/2
CH=min(330,(1280-560)/max(NR,1)-14); CY0=540
LET='BINGO'
def stage(ctx,t,k,m):
    x0,y0,w,h=CX0-30,330,COLS*CW+(COLS-1)*GAPX+60,CY0-330+NR*(CH+14)+40
    draw_shadow(ctx,x0,y0,w,h,40,36,0.2); rr(ctx,x0,y0,w,h,40); ctx.set_source(G(x0,y0,x0+w,y0+h)); ctx.fill()
    rr(ctx,x0+12,y0+12,w-24,h-24,30); fill(ctx,'#FFFFFF')
    for i,c in enumerate(LET):
        cx=CX0+i*(CW+GAPX)+CW/2; circle(ctx,cx,420,62); ctx.set_source(G(cx-62,360,cx+62,480)); ctx.fill()
        text(ctx,c,('Black',72),cx,420,'#FFFFFF',1,'cm')
    for j in range(N):
        r,i=AG[j][0],AG[j][1]; x=CX0+i*(CW+GAPX); y=CY0+r*(CH+14)
        rr(ctx,x,y,CW,CH,20); fill(ctx,'#F6F2FB'); rr(ctx,x,y,CW,CH,20); stroke(ctx,'#E4DAF2',3)
        blit(ctx,avatar(owner(j),96),x+CW/2,y+CH*0.36,1,1,'cm')
        text(ctx,AG[j][2],short(AG[j][2],('Bold',22),CW-16),x+CW/2,y+CH*0.62,INK,1,'ct')
        text(ctx,kstars(AG[j][4]),('ExtraBold',20),x+CW/2,y+CH*0.62+32,V,1,'ct')
        if done(j,t):
            p=prog(j,t,0.28); col=TINT[r%len(TINT)]
            circle(ctx,x+CW/2,y+CH*0.42,78*(0.6+0.4*p)); fill(ctx,col,0.28*min(1,p))
            circle(ctx,x+CW/2,y+CH*0.42,78*(0.6+0.4*p)); stroke(ctx,col,5,0.6*min(1,p))
    # BINGO banner when a row is complete
    if m=='list' and k>=0:
        r=AG[k][0]; last=ROW0[r]+ROWN[r]-1
        if t>=IT[last][0]+0.3:
            u=t-IT[last][0]-0.3; e=spring(clamp(u/0.35)); al=min(1,e)*(1-clamp((u-1.2)/0.3))
            if al>0:
                y=CY0+r*(CH+14)+CH/2
                ctx.save(); ctx.translate(W/2,y); ctx.rotate(math.radians(-6)); ctx.scale(e,e)
                rr(ctx,-260,-60,520,120,60); ctx.set_source(G(-260,0,260,0,al)); ctx.fill()
                text(ctx,'BINGO!',('Black',72),0,0,'#FFFFFF',al,'cm'); ctx.restore()
def draw(ctx,t): frame(ctx,t,stage,'ROW','tile',bg='#F4F0FF')
def per(j,a):
    ev=[(a+0.05,sfx_thud(0.25)),(a+0.08,sfx_pop(700,420,0.07,0.14))]
    if AG[j][1]==ROWN[AG[j][0]]-1: ev.append((a+0.32,sfx_ding(0.14)))
    return ev
EV=base_events(per)
if __name__=='__main__': main(draw,EV)
