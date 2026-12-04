# World: vending machine. Shelves = rows, each tool is a snack with a stars price tag; named items drop to the tray.
from lr2 import *
MX,MY,MW,MH=110,320,860,990; GX,GY,GW=MX+40,MY+60,600
SH_=min(250,(MH-330)/max(NR,1))
def slot(r,i): return GX+20+i*(GW-40)/5+((GW-40)/5)/2, GY+40+r*SH_+SH_/2-20
def snack(ctx,j,cx,cy,sc=1.0,a=1.0):
    col=TINT[AG[j][0]%len(TINT)]
    ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc)
    rr(ctx,-48,-62,96,124,18); ctx.set_source(lin(0,-62,0,62,[(0,col),(1,'#FFFFFF')],a*0.9)); ctx.fill()
    for zx in range(-48,48,12): ctx.move_to(zx,-62); ctx.line_to(zx+6,-70); ctx.line_to(zx+12,-62)
    ctx.set_source_rgba(*hexc(col,a)); ctx.fill()
    blit(ctx,avatar(owner(j),64),0,-6,a,1,'cm')
    ctx.restore()
def dropped(j,t): return mode(t)=='list' and t>=IT[j][0]+0.05
def stage(ctx,t,k,m):
    draw_shadow(ctx,MX,MY,MW,MH,40,40,0.25)
    rr(ctx,MX,MY,MW,MH,40); ctx.set_source(lin(MX,MY,MX+MW,MY,[(0,M),(1,V)])); ctx.fill()
    text(ctx,'DATA SNACKS',('Black',34),GX+GW/2,MY+14,'#FFFFFF',1,'ct',track=4)
    rr(ctx,GX,GY,GW,MH-200,24); fill(ctx,'#F7F3FD')
    for r in range(NR):
        y=GY+40+r*SH_+SH_-40; ctx.rectangle(GX+12,y,GW-24,10); fill(ctx,'#D9CFE8')
        text(ctx,ROWS[r],short(ROWS[r],('Bold',18),GW-60),GX+24,y+14,'#8E84A3')
    for j in range(N):
        r,i=AG[j][0],AG[j][1]; cx,cy=slot(r,i)
        # spiral
        for q in range(4): ctx.new_path(); ctx.arc(cx,cy+60,14+q*2,0,math.pi); 
        if dropped(j,t) and t>IT[j][0]+0.8: pass
        if not dropped(j,t) or m!='list': snack(ctx,j,cx,cy)
        else:
            u=t-IT[j][0]-0.05; fy=cy+min(1,u/0.45)**2*(GY+MH-230-cy)
            if u<0.45: snack(ctx,j,cx,fy,1.0)
        text(ctx,kstars(AG[j][4]),('ExtraBold',18),cx,cy+70,INK,1,'ct')
        text(ctx,f'{chr(65+r)}{i+1}',('MonoB',16),cx-44,cy-84,'#8E84A3')
    # tray
    ty=GY+MH-200+20; rr(ctx,GX,ty,GW,110,20); fill(ctx,'#1B1430')
    if m=='list' and k>=0 and t>=IT[k][0]+0.5:
        snack(ctx,k,GX+GW/2,ty+52,0.8)
    text(ctx,'PUSH',('Black',20),GX+GW-60,ty+40,'#8E84A3',1,'cm')
    # keypad panel
    px=GX+GW+30; pw=MX+MW-px-30
    rr(ctx,px,GY,pw,180,18); fill(ctx,'#0E0A1C')
    code='--' if (m!='list' or k<0) else f'{chr(65+AG[k][0])}{AG[k][1]+1}'
    text(ctx,code,('MonoB',58),px+pw/2,GY+90,'#22C55E',1,'cm')
    for q in range(9):
        bx=px+22+(q%3)*((pw-44)/3); by=GY+210+(q//3)*70; rr(ctx,bx,by,(pw-44)/3-10,56,12); fill(ctx,'#FFFFFF',0.85)
        text(ctx,str(q+1),('Bold',24),bx+((pw-44)/3-10)/2,by+28,INK,1,'cm')
    rr(ctx,px+pw/2-14,GY+440,28,90,14); fill(ctx,'#0E0A1C'); text(ctx,'COINS',('Bold',16),px+pw/2,GY+546,'#FFFFFF',0.8,'ct')
    tot=TOTAL if m!='list' else sum(AG[j][4] for j in range(k+1)) if k>=0 else 0
    text(ctx,f'{tot:,}',('Black',30),px+pw/2,GY+620,'#FFFFFF',1,'ct'); text(ctx,'stars collected',('Bold',16),px+pw/2,GY+660,'#FFFFFF',0.8,'ct')
def draw(ctx,t): frame(ctx,t,stage,'SHELF','ticket',bg='#FDF0F6')
EV=base_events(lambda j,a:[(a+0.02,sfx_tick(0.08)),(a+0.5,sfx_thud(0.3))])
if __name__=='__main__': main(draw,EV)
