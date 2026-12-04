# World: mailroom wall of pigeonholes. Each tool is a letter that slides into its slot; rows = shelves.
from lr2 import *
COLS=5; SW=184; SH=min(230,(1260-400)/max(NR,1)-16); X0=W/2-(COLS*SW+(COLS-1)*12)/2; Y0=420
def slot_xy(r,i): return X0+i*(SW+12), Y0+r*(SH+16)
def envelope(ctx,x,y,w,h,j,al=1,open_=0.0):
    rr(ctx,x,y,w,h,10); fill(ctx,'#FFFDF8',al); rr(ctx,x,y,w,h,10); stroke(ctx,'#E2D6C3',2,al)
    ctx.move_to(x,y); ctx.line_to(x+w/2,y+h*(0.55-0.5*open_)); ctx.line_to(x+w,y); stroke(ctx,'#D9C9B0',2,al)
    col=TINT[AG[j][0]%len(TINT)]; rr(ctx,x+w-46,y+10,36,28,4); fill(ctx,col,al)
    text(ctx,'★',('Bold',16),x+w-28,y+24,'#FFFFFF',al,'cm')
def stage(ctx,t,k,m):
    wx,wy,ww,wh=X0-36,340,COLS*SW+(COLS-1)*12+72,Y0-340+NR*(SH+16)+30
    draw_shadow(ctx,wx,wy,ww,wh,30,30,0.22); rr(ctx,wx,wy,ww,wh,26); fill(ctx,'#7A4B2A')
    rr(ctx,wx+10,wy+10,ww-20,wh-20,20); fill(ctx,'#8F5B35')
    text(ctx,'APP MAILROOM',('Black',30),W/2,wy+40,'#FDE7C8',1,'cm',track=6)
    for j in range(N):
        r,i=AG[j][0],AG[j][1]; x,y=slot_xy(r,i)
        rr(ctx,x,y,SW,SH,12); fill(ctx,'#3B2414')
        filed=done(j,t)
        if m=='list' and t>=IT[j][0] and t<IT[j][0]+0.4:
            u=(t-IT[j][0])/0.4; e=1-(1-u)**3; ex=x+8; ey=y+SH-30+(1-e)*500
            envelope(ctx,ex,ey-SH*0.6,SW-16,SH*0.62,j,1)
        elif filed:
            envelope(ctx,x+8,y+SH*0.3,SW-16,SH*0.62,j)
            blit(ctx,avatar(owner(j),int(SH*0.34)),x+18,y+SH*0.38)
            text(ctx,AG[j][2],short(AG[j][2],('Bold',20),SW-30),x+SW/2,y+SH*0.82,INK,1,'cm')
            text(ctx,kstars(AG[j][4]),('ExtraBold',18),x+SW-20,y+SH*0.52,V,1,'rm')
        # brass label
        rr(ctx,x+SW/2-40,y+6,80,26,6); fill(ctx,'#D4A54A'); text(ctx,f'{chr(65+r)}{i+1}',('MonoB',16),x+SW/2,y+19,'#3B2414',1,'cm')
    for r in range(NR):
        x,y=slot_xy(r,ROWN[r]-1); 
        if ROWN[r]<COLS: text(ctx,ROWS[r],short(ROWS[r],('Bold',22),(COLS-ROWN[r])*SW),x+SW+24,y+SH/2,'#FDE7C8',1,'lm')
def draw(ctx,t): frame(ctx,t,stage,'SHELF','paper',bg='#F7EFE4')
EV=base_events(lambda j,a:[(a+0.02,sfx_tick(0.08)),(a+0.38,sfx_thud(0.18))])
if __name__=='__main__': main(draw,EV)
