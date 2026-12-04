# World: receipt printer. Each tool prints as a line item, stars are the "price", rows are receipt sections.
from lr2 import *
PX,PW=150,780; SLOT=430
LH,SH=46,58
LINES=[]  # (kind,j or r,height)
for r in range(NR):
    LINES.append(('sec',r,SH))
    for i in range(ROWN[r]): LINES.append(('item',ROW0[r]+i,LH))
LINES.append(('total',0,92))
FULL=sum(h for _,_,h in LINES)
def printed_h(t):
    m=mode(t)
    if m!='list': return FULL
    h=0
    for kind,j,hh in LINES:
        if kind=='sec':
            if t>=row_t0(j)-0.3: h+=hh*clamp((t-row_t0(j)+0.3)/0.25)
        elif kind=='item':
            if t>=IT[j][0]: h+=hh*ease(clamp((t-IT[j][0])/0.22))
    return h
def printer(ctx,t):
    draw_shadow(ctx,PX-50,SLOT-120,PW+100,150,36,30,0.2)
    rr(ctx,PX-50,SLOT-120,PW+100,150,36); ctx.set_source(lin(0,SLOT-120,0,SLOT+30,[(0,'#2A2342'),(1,'#16112A')])); ctx.fill()
    rr(ctx,PX-20,SLOT-8,PW+40,18,9); fill(ctx,'#0B0816')
    text(ctx,'TOKEN BILL',('Black',30),PX-20,SLOT-92,'#FFFFFF',1,'lt',track=4)
    on=(int(t*4)%2==0) or mode(t)!='list'
    circle(ctx,PX+PW,SLOT-76,10); fill(ctx,'#22C55E' if on else '#14532D')
    text(ctx,'@shadabdoai',('SemiBold',20),PX+PW-24,SLOT-86,'#B9AFCB',1,'rt')
def stage(ctx,t,k,m):
    ph=printed_h(t); sc=1.0
    view=1300-SLOT-50
    if m!='list': sc=min(1.0,view/FULL)
    ctx.save(); ctx.translate(W/2,SLOT+4); ctx.scale(sc,sc); ctx.translate(-W/2,-(SLOT+4))
    # paper: newest line at the slot, older lines pushed down
    top_y=SLOT+34; bot=top_y+ph
    ctx.save(); ctx.rectangle(PX-20,SLOT,PW+40,(1300-SLOT) if m=='list' else 4000); ctx.clip()
    ctx.save(); rr(ctx,PX,top_y-40,PW,ph+40,0); ctx.clip()
    draw_shadow(ctx,PX,top_y,PW,ph,6,22,0.14); ctx.rectangle(PX,top_y-40,PW,ph+40); fill(ctx,'#FFFDF7')
    # zigzag bottom
    y=bot-(FULL if m!='list' else ph)  # y of first line top
    y=top_y+ph-ph  # first printed line sits at the bottom of the strip
    acc=0; ys=[]
    for kind,j,hh in LINES: ys.append(acc); acc+=hh
    # in list mode content is laid out top->bottom in print order, then the whole strip is offset so the newest line is at the slot
    off=top_y
    hl=-1
    for (kind,j,hh),yy in zip(LINES,ys):
        if yy>ph-1: break
        Y=off+yy
        if m=='list': Y=off+(ph-yy-hh)  # reverse: newest at top
        if kind=='sec':
            text(ctx,'- '+ROWS[j].upper()+' -',('Black',26),W/2,Y+16,'#6B6180',1,'ct',track=2)
        elif kind=='item':
            a=AG[j]; now=(j==k)
            if now:
                rr(ctx,PX+14,Y+3,PW-28,hh-6,10); ctx.set_source(G(PX,0,PX+PW,0,0.16)); ctx.fill()
            blit(ctx,avatar(owner(j),34),PX+30,Y+6)
            text(ctx,a[2],short(a[2],('Bold',28),330),PX+76,Y+8,INK)
            pr=kstars(a[4]); f=('Bold',28); xr=PX+PW-34
            text(ctx,pr,f,xr,Y+8,V if now else INK,1,'rt')
            xs=PX+90+tw(a[2],short(a[2],('Bold',28),330)); xe=xr-tw(pr,f)-16
            ctx.set_dash([2,8]); ctx.move_to(xs,Y+30); ctx.line_to(xe,Y+30); stroke(ctx,'#CFC6B6',3); ctx.set_dash([])
        else:
            ctx.move_to(PX+20,Y+8); ctx.line_to(PX+PW-20,Y+8); ctx.set_dash([12,8]); stroke(ctx,'#BDB3A3',3); ctx.set_dash([])
            text(ctx,'TOTAL STARS',('Black',34),PX+34,Y+28,INK); text(ctx,f'{TOTAL:,}',('Black',38),PX+PW-34,Y+24,V,1,'rt')
    ctx.restore()
    # zigzag edge
    ctx.new_path(); zx=PX; n=26; zw=PW/n
    ctx.move_to(PX,bot)
    for i in range(n): ctx.line_to(PX+zw*i+zw/2,bot+12); ctx.line_to(PX+zw*(i+1),bot)
    ctx.line_to(PX+PW,bot-2); ctx.line_to(PX,bot-2); ctx.close_path(); fill(ctx,'#FFFDF7')
    if m=='cta' or m=='hook':
        u=(t-T_CTA) if m=='cta' else 1.0; e=spring(clamp(u/0.4)) if m=='cta' else 1.0
        ctx.save(); ctx.translate(PX+PW-150,top_y+FULL-200); ctx.rotate(math.radians(-14)); ctx.scale(e,e)
        rr(ctx,-120,-56,240,112,20); stroke(ctx,RED,8,0.85); text(ctx,'$0',('Black',64),0,-4,RED,0.85,'cm'); text(ctx,'TO START',('Black',20),0,40,RED,0.85,'cm',track=3)
        ctx.restore()
    ctx.restore()
    ctx.restore()
    printer(ctx,t)
def draw(ctx,t): frame(ctx,t,stage,'SECTION','paper',bg='#F7F1E6')
EV=base_events(lambda j,a:[(a,sfx_type(5,0.035,0.06)),(a+0.2,sfx_tick(0.1))])
if __name__=='__main__': main(draw,EV)
