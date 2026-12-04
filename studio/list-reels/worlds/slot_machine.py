# World: slot machine. Each row is a spin; reel i stops on tool i as its name is said. Paytable shows every row.
from lr2 import *
MX,MY,MW,MH=80,320,920,600; RW,RH=150,260; RX0=MX+(MW-5*RW-4*16)/2; RY=MY+150
STRIP=list(range(N))
def reel_state(t,r,i):
    """returns (offset in symbols, stopped symbol j or None)"""
    if mode(t)!='list': return 0,ROW0[NR-1]+min(i,ROWN[NR-1]-1) if i<ROWN[NR-1] else None
    k=kk(t); cr=AG[k][0]
    if i>=ROWN[cr]: return 0,None
    j=ROW0[cr]+i; t0=row_t0(cr)-0.35
    if t>=IT[j][0]+0.05: return 0,j
    return (t-t0)*14+i*1.7,None
def stage(ctx,t,k,m):
    # cabinet
    draw_shadow(ctx,MX,MY,MW,MH,50,40,0.25)
    rr(ctx,MX,MY,MW,MH,50); ctx.set_source(G(MX,MY,MX+MW,MY+MH)); ctx.fill()
    rr(ctx,MX+16,MY+16,MW-32,MH-32,40); fill(ctx,'#1B1430')
    # marquee with bulbs
    cr=AG[k][0] if (m=='list' and k>=0) else -1
    lab=ROWS[cr].upper() if cr>=0 else 'JACKPOT'
    rr(ctx,MX+60,MY+40,MW-120,84,42); fill(ctx,'#0E0A1C')
    for b in range(22):
        bx=MX+80+b*((MW-160)/21); on=((b+int(t*8))%3==0)
        circle(ctx,bx,MY+40,7); fill(ctx,'#FDE68A' if on else '#7C6A2B')
        circle(ctx,bx,MY+124,7); fill(ctx,'#FDE68A' if not on else '#7C6A2B')
    text(ctx,lab,short(lab,('Black',40),MW-200),W/2,MY+82,'#FFFFFF',1,'cm',track=2)
    # reels
    for i in range(5):
        x=RX0+i*(RW+16)
        rr(ctx,x,RY,RW,RH,22); fill(ctx,'#FFFFFF')
        ctx.save(); rr(ctx,x,RY,RW,RH,22); ctx.clip()
        off,stop=reel_state(t,cr,i)
        if stop is None and m=='list' and (cr>=0 and i>=ROWN[cr]):
            text(ctx,'-',('Black',60),x+RW/2,RY+RH/2,'#D8D0E4',1,'cm')
        elif stop is not None:
            p=prog(stop,t,0.3); dy=(1-p)*-40
            for d in (-1,0,1):
                j=(stop+d)%N; s=104 if d==0 else 70
                blit(ctx,avatar(owner(j),s,gray=(d!=0)),x+RW/2,RY+RH/2+d*120+dy,1 if d==0 else 0.5,1,'cm')
        else:
            base=int(off); fr=off-base
            for d in (-2,-1,0,1,2):
                j=(base+d+i*3)%N; yy=RY+RH/2+(d-fr)*120
                blit(ctx,avatar(owner(j),84,gray=True),x+RW/2,yy,0.8,1,'cm')
            ctx.rectangle(x,RY,RW,46); fill(ctx,'#FFFFFF',0.6); ctx.rectangle(x,RY+RH-46,RW,46); fill(ctx,'#FFFFFF',0.6)
        ctx.restore()
        rr(ctx,x,RY,RW,RH,22); stroke(ctx,'#FDE68A' if stop is not None else '#3B2F5C',5)
    ctx.move_to(RX0-14,RY+RH/2); ctx.line_to(RX0+5*RW+4*16+14,RY+RH/2); ctx.set_source_rgba(*hexc(RED,0.6)); ctx.set_line_width(3); ctx.stroke()
    # credit display
    if cr>=0:
        got=sum(AG[j][4] for j in range(ROW0[cr],ROW0[cr]+ROWN[cr]) if done(j,t)); lab2='STARS THIS SPIN'
    else: got=TOTAL; lab2='TOTAL STARS'
    rr(ctx,W/2-260,RY+RH+40,520,96,20); fill(ctx,'#0E0A1C'); rr(ctx,W/2-260,RY+RH+40,520,96,20); stroke(ctx,'#3B2F5C',4)
    text(ctx,f'{got:,}',('Black',52),W/2,RY+RH+76,'#FDE68A',1,'cm'); text(ctx,lab2,('Bold',18),W/2,RY+RH+116,'#B9AFCB',1,'cm',track=3)
    # lever
    lp=0.0
    if m=='list' and cr>=0: lp=1-ease(clamp((t-row_t0(cr)+0.35)/0.5)) if t<row_t0(cr)+0.15 else 0
    lx=MX+MW+28; ly=MY+200
    rr(ctx,lx-14,ly,28,180,14); fill(ctx,'#2A2342')
    ky=ly-60+lp*140; ctx.move_to(lx,ly+90); ctx.line_to(lx,ky); ctx.set_source_rgba(*hexc('#9CA3AF')); ctx.set_line_width(12); ctx.stroke()
    circle(ctx,lx,ky,30); ctx.set_source(rad(lx-8,ky-8,4,34,[(0,'#FCA5A5',1),(1,RED,1)])); ctx.fill()
    # paytable
    py=MY+MH+30; rr(ctx,MX,py,MW,1300-py,34); fill(ctx,'#FFFFFF'); rr(ctx,MX,py,MW,1300-py,34); stroke(ctx,'#ECE6F4',4)
    rowh=(1300-py-30)/NR
    for r in range(NR):
        y=py+18+r*rowh; act=(m!='list') or (cr>=r)
        text(ctx,ROWS[r],short(ROWS[r],('Bold',24),300),MX+28,y+rowh/2-14,INK if act else '#C9C1D4')
        for i in range(ROWN[r]):
            j=ROW0[r]+i; s=min(56,int(rowh-14)); bx=MX+360+i*(s+40)
            blit(ctx,avatar(owner(j),s,gray=not done(j,t)),bx,y+rowh/2,1,1,'lm' if False else 'lt') if False else blit(ctx,avatar(owner(j),s,gray=not done(j,t)),bx,y+(rowh-s)/2)
def draw(ctx,t): frame(ctx,t,stage,'SPIN','ticket',bg='#FFF6E8')
def per(j,a):
    ev=[(a+0.05,sfx_thud(0.18)),(a+0.08,sfx_ding(0.06))]
    if AG[j][1]==0:
        ev+=[(a-0.35+q*0.07,sfx_tick(0.05)) for q in range(6)]
    return ev
EV=base_events(per)
if __name__=='__main__': main(draw,EV)
