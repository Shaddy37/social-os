# World: library card catalog. Oak cabinet of drawers; the named drawer slides out and its index card pops up.
from lr2 import *
COLS=5; DW=170; GAP=12
DH=min(170,560/max(NR,1)-52)
CW=COLS*DW+(COLS-1)*GAP+60; CX0=W/2-CW/2; CY0=380
def dxy(r,i): return CX0+30+i*(DW+GAP), CY0+70+r*(DH+GAP+40)
def stage(ctx,t,k,m):
    CH=70+NR*(DH+GAP+40)+40
    draw_shadow(ctx,CX0,CY0,CW,CH,30,30,0.25); rr(ctx,CX0,CY0,CW,CH,18)
    ctx.set_source(lin(CX0,CY0,CX0,CY0+CH,[(0,'#A0703F'),(1,'#7A5230')])); ctx.fill()
    text(ctx,'CARD CATALOG',('Black',28),W/2,CY0+38,'#FDF2DC',1,'cm',track=6)
    for r in range(NR):
        _,ry=dxy(r,0); text(ctx,ROWS[r].upper(),('Black',17),CX0+34,ry-18,'#FDF2DC',0.9,'lm',track=2)
    cardj=None
    for j in range(N):
        r,i=AG[j][0],AG[j][1]; x,y=dxy(r,i); now=(j==k)
        out=0
        if now: out=clamp((t-IT[j][0])/0.25)
        rr(ctx,x,y,DW,DH,8); fill(ctx,'#3A2614')
        ox=0; oy=out*16; sc=1+0.06*out
        rr(ctx,x-3*out,y-oy,DW+6*out,DH,8); ctx.set_source(lin(x,y,x,y+DH,[(0,'#C08A55'),(1,'#9C6B3D')])); ctx.fill()
        # brass label + pull
        rr(ctx,x+DW/2-60,y-oy+DH*0.18,120,34,4); fill(ctx,'#E8C77A'); rr(ctx,x+DW/2-56,y-oy+DH*0.18+4,112,26,3); fill(ctx,'#FFF8E6')
        on=done(j,t) or (m=='list' and t>=IT[j][0])
        lab=AG[j][2] if on else f'{chr(65+r)}{i+1}'
        text(ctx,lab,short(lab,('Bold',15),104),x+DW/2,y-oy+DH*0.18+17,INK if on else '#9C6B3D',1,'cm')
        circle(ctx,x+DW/2,y-oy+DH*0.68,13); fill(ctx,'#E8C77A'); circle(ctx,x+DW/2,y-oy+DH*0.68,6); fill(ctx,'#8A6A2A')
        if now: cardj=(j,x,y-oy,out)
    if cardj:
        j,x,y,out=cardj; cw,chh=640,250; cx=W/2-cw/2; cy=CY0+CH+40+(1-out)*-80
        ctx.move_to(x+DW/2,y+DH); ctx.line_to(cx+cw/2,cy); stroke(ctx,'#9C6B3D',3,0.5*out)
        draw_shadow(ctx,cx,cy,cw,chh,16,16,0.25); rr(ctx,cx,cy,cw,chh,10); fill(ctx,'#FFFDF7',out)
        ctx.move_to(cx+24,cy+70); ctx.line_to(cx+cw-24,cy+70); stroke(ctx,'#EF4444',2,0.6*out)
        for q in range(4): ctx.move_to(cx+24,cy+112+q*34); ctx.line_to(cx+cw-24,cy+112+q*34); stroke(ctx,'#93C5FD',1,0.6*out)
        text(ctx,f'{chr(65+AG[j][0])}{AG[j][1]+1}',('MonoB',22),cx+cw-30,cy+38,'#9C6B3D',out,'rm')
        text(ctx,AG[j][2],short(AG[j][2],('Black',40),cw-200),cx+30,cy+40,INK,out,'lm')
        blit(ctx,avatar(owner(j),110),cx+cw-140,cy+96,out)
        text(ctx,'★ '+kstars(AG[j][4]),('ExtraBold',34),cx+30,cy+128,V,out,'lm')
        text(ctx,ROWS[AG[j][0]],('Bold',24),cx+30,cy+196,'#6B7280',out,'lm')
def draw(ctx,t): frame(ctx,t,stage,'DRAWER','paper',bg='#F5EFE3')
EV=base_events(lambda j,a:[(a+0.02,sfx_thud(0.12)),(a+0.2,sfx_tick(0.07))])
if __name__=='__main__': main(draw,EV)
