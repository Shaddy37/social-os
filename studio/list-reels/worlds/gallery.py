# World: museum gallery wall. Rows are rooms; each tool is a framed artwork with a brass plaque; a spotlight hits the named one.
from lr2 import *
def stage(ctx,t,k,m):
    ctx.rectangle(0,300,W,1020); ctx.set_source(lin(0,300,0,1320,[(0,'#EDE6DA'),(1,'#D9CFC0')])); ctx.fill()
    ctx.rectangle(0,1240,W,80); fill(ctx,'#8B6B4A')
    rows=NR; rh=min(440,880/rows)
    for r in range(NR):
        n=ROWN[r]; fw=min(170,(W-100)/max(n,1)-24); fh=rh*0.55; y=330+r*rh
        text(ctx,'ROOM '+str(r+1)+' · '+ROWS[r].upper(),('Black',18),60,y+12,'#6B5B45',1,'lm',track=2)
        x0=W/2-(n*fw+(n-1)*24)/2
        for i in range(n):
            j=ROW0[r]+i; on=done(j,t) or (m=='list' and t>=IT[j][0]); now=(j==k); x=x0+i*(fw+24); fy=y+40
            if now:
                ctx.move_to(x+fw/2-30,300); ctx.line_to(x-40,fy+fh+60); ctx.line_to(x+fw+40,fy+fh+60); ctx.line_to(x+fw/2+30,300); ctx.close_path()
                ctx.set_source_rgba(1,0.97,0.8,0.35); ctx.fill()
            draw_shadow(ctx,x,fy,fw,fh,12,10,0.3)
            ctx.rectangle(x,fy,fw,fh); ctx.set_source(lin(x,fy,x+fw,fy+fh,[(0,'#D4A54A'),(0.5,'#F5D58A'),(1,'#A8792E')])); ctx.fill()
            ctx.rectangle(x+12,fy+12,fw-24,fh-24); fill(ctx,'#FFFFFF')
            if on:
                ctx.rectangle(x+16,fy+16,fw-32,fh-32); ctx.set_source(G(x,fy,x+fw,fy+fh,0.18)); ctx.fill()
                blit(ctx,avatar(owner(j),int(min(fw,fh)*0.5)),x+fw/2,fy+fh/2,1,1,'cm')
            else:
                text(ctx,'?',('Black',44),x+fw/2,fy+fh/2,'#D1D5DB',1,'cm')
            py=fy+fh+18; rr(ctx,x+10,py,fw-20,58,4); fill(ctx,'#C9A55A' if on else '#BDB4A6')
            if on:
                text(ctx,AG[j][2],short(AG[j][2],('Bold',17),fw-30),x+fw/2,py+20,'#2B2116',1,'cm')
                text(ctx,'★ '+kstars(AG[j][4]),('ExtraBold',15),x+fw/2,py+42,'#5B3A12',1,'cm')
def draw(ctx,t): frame(ctx,t,stage,'ROOM','banner',bg='#F5F1EA')
EV=base_events(lambda j,a:[(a+0.02,sfx_ding(0.05)),(a+0.1,sfx_tick(0.04))])
if __name__=='__main__': main(draw,EV)
