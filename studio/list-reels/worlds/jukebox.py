# World: jukebox. Rows are sides of the record rack; each tool is a record title strip; the named record spins on the turntable.
from lr2 import *
JX,JY,JW,JH=160,330,760,960
AC=JY+380
def stage(ctx,t,k,m):
    draw_shadow(ctx,JX,JY,JW,JH,40,30,0.25)
    ctx.move_to(JX,AC); ctx.arc(JX+JW/2,AC,JW/2,math.pi,0); ctx.line_to(JX+JW,JY+JH); ctx.line_to(JX,JY+JH); ctx.close_path()
    ctx.set_source(lin(JX,JY,JX+JW,JY,[(0,'#7C3AED'),(0.5,'#DB2777'),(1,'#F97316')])); ctx.fill()
    ctx.move_to(JX+40,AC); ctx.arc(JX+JW/2,AC,JW/2-40,math.pi,0); ctx.line_to(JX+JW-40,JY+JH-40); ctx.line_to(JX+40,JY+JH-40); ctx.close_path(); fill(ctx,'#1A1024')
    cx,cy=JX+JW/2,JY+290; circle(ctx,cx,cy,170); fill(ctx,'#2A1B3A')
    spin=t*(6 if m=='list' else 2)
    circle(ctx,cx,cy,150); fill(ctx,'#0B0B0F')
    for q in range(6): circle(ctx,cx,cy,60+q*15); stroke(ctx,'#27272A',2)
    ctx.save(); ctx.translate(cx,cy); ctx.rotate(spin)
    circle(ctx,0,0,55); ctx.set_source(G(-55,-55,55,55)); ctx.fill()
    if m=='list' and k>=0: blit(ctx,avatar(owner(k),70),0,0,1,1,'cm')
    else: text(ctx,'♪',('Black',50),0,0,'#FFFFFF',1,'cm')
    ctx.restore()
    for q in range(9):
        a=math.pi+math.pi*q/8; bx=cx+math.cos(a)*(JW/2-20); by=AC+math.sin(a)*(JW/2-20)
        circle(ctx,bx,by,9); fill(ctx,'#FDE68A',0.4+0.6*((math.sin(t*5+q)+1)/2))
    top=JY+500; sw=(JW-120)/2; sh=min(70,(JH-580)/max(math.ceil(N/2)+NR,1))
    y=top
    for r in range(NR):
        text(ctx,f'SIDE {chr(65+r)} · {ROWS[r].upper()}',('Black',17),JX+60,y+sh*0.4,'#FDE68A',1,'lm',track=2); y+=sh*0.8
        for i in range(ROWN[r]):
            j=ROW0[r]+i; c=i%2; x=JX+60+c*sw; yy=y+(i//2)*sh; on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k)
            rr(ctx,x,yy,sw-16,sh-10,6); fill(ctx,'#FFF8E7' if on else '#3B2A4A')
            if now: rr(ctx,x-3,yy-3,sw-10,sh-4,8); stroke(ctx,'#FDE68A',4)
            text(ctx,f'{chr(65+r)}{i+1}',('MonoB',18),x+16,yy+(sh-10)/2,'#DB2777',1,'lm')
            if on: text(ctx,AG[j][2],short(AG[j][2],('Bold',22),sw-150),x+62,yy+(sh-10)/2,INK,1,'lm'); text(ctx,kstars(AG[j][4]),('ExtraBold',18),x+sw-30,yy+(sh-10)/2,V,1,'rm')
        y+=math.ceil(ROWN[r]/2)*sh+10
def draw(ctx,t): frame(ctx,t,stage,'SIDE','neon',bg='#F6F0FA')
EV=base_events(lambda j,a:[(a+0.02,sfx_pop(600,900,0.05,0.12)),(a+0.2,sfx_tick(0.05))])
if __name__=='__main__': main(draw,EV)
