# World: exam paper. Each tool is a question on a lined test sheet; the named one gets a red-pen tick and a grade (stars).
from lr2 import *
PX,PY,PW=110,330,860
def pen_tick(ctx,x,y,s,p):
    ctx.new_path(); pts=[(x,y),(x+s*0.35,y+s*0.4),(x+s,y-s*0.5)]
    L1=math.dist(pts[0],pts[1]); L2=math.dist(pts[1],pts[2]); L=(L1+L2)*clamp(p)
    ctx.move_to(*pts[0])
    if L<=L1: ctx.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*L/L1, pts[0][1]+(pts[1][1]-pts[0][1])*L/L1)
    else:
        ctx.line_to(*pts[1]); q=(L-L1)/L2; ctx.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*q, pts[1][1]+(pts[2][1]-pts[1][1])*q)
    ctx.set_line_width(9); ctx.set_line_cap(1); ctx.set_source_rgba(*hexc('#DC2626',1)); ctx.stroke()
def stage(ctx,t,k,m):
    rh=min(120,820/max(N+NR,1)); PH=150+(N+NR)*rh+60
    ctx.save(); ctx.translate(PX+PW/2,PY+PH/2); ctx.rotate(-0.012); ctx.translate(-PX-PW/2,-PY-PH/2)
    draw_shadow(ctx,PX,PY,PW,PH,24,20,0.22); ctx.rectangle(PX,PY,PW,PH); fill(ctx,'#FFFEF8')
    ctx.move_to(PX+90,PY); ctx.line_to(PX+90,PY+PH); stroke(ctx,'#F87171',2,0.7)
    text(ctx,'AI EVALUATION TEST',('Black',32),PX+120,PY+50,INK,1,'lm',track=3)
    text(ctx,'Name: your app      Date: tonight',('Medium',22),PX+120,PY+92,'#6B7280',1,'lm')
    done_n=sum(1 for j in range(N) if done(j,t) and (m!='list' or t>=IT[j][0]))
    circle(ctx,PX+PW-90,PY+80,58); stroke(ctx,'#DC2626',5)
    text(ctx,f'{done_n}/{N}',('Black',34),PX+PW-90,PY+80,'#DC2626',1,'cm')
    y=PY+150; q=0
    for r in range(NR):
        text(ctx,f'SECTION {chr(65+r)}: {ROWS[r].upper()}',('Black',20),PX+120,y+rh*0.5,TINT[r%len(TINT)],1,'lm',track=2); y+=rh
        for i in range(ROWN[r]):
            j=ROW0[r]+i; q+=1; on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k)
            ctx.move_to(PX+100,y+rh-6); ctx.line_to(PX+PW-30,y+rh-6); stroke(ctx,'#BFDBFE',2)
            text(ctx,f'{q}.',('Bold',26),PX+120,y+rh*0.5,INK,1,'lm')
            if on:
                blit(ctx,avatar(owner(j),int(rh*0.62)),PX+165,y+rh*0.18)
                text(ctx,AG[j][2],short(AG[j][2],('Bold',30),360),PX+165+rh*0.75,y+rh*0.5,INK,1,'lm')
                text(ctx,kstars(AG[j][4])+' ★',('ExtraBold',26),PX+PW-190,y+rh*0.5,'#DC2626',1,'rm')
                p=clamp((t-IT[j][0])/0.35) if (m=='list' and now) else 1
                pen_tick(ctx,PX+PW-150,y+rh*0.55,46,p)
            else:
                text(ctx,'________________',('Medium',26),PX+165,y+rh*0.55,'#D1D5DB',1,'lm')
            y+=rh
    ctx.restore()
def draw(ctx,t): frame(ctx,t,stage,'SECTION','paper',bg='#F1F4F9')
EV=base_events(lambda j,a:[(a+0.05,sfx_tick(0.06)),(a+0.25,sfx_tick(0.05))])
if __name__=='__main__': main(draw,EV)
