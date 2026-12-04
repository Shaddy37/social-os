# World: cassette mixtape. Row = side of the tape, tools = tracks; reels spin, the tape flips for Side B.
from lr2 import *
TX0,TY0,TW0,TH0=140,330,800,470
def tape(ctx,t,side,flipp=1.0):
    ctx.save(); ctx.translate(W/2,TY0+TH0/2); ctx.scale(max(0.02,abs(flipp)),1); ctx.translate(-W/2,-(TY0+TH0/2))
    draw_shadow(ctx,TX0,TY0,TW0,TH0,34,30,0.25); rr(ctx,TX0,TY0,TW0,TH0,34); fill(ctx,'#1E1A2B')
    rr(ctx,TX0+40,TY0+40,TW0-80,TH0-170,20); ctx.set_source(G(TX0,TY0,TX0+TW0,TY0)); ctx.fill()
    rr(ctx,TX0+60,TY0+60,TW0-120,64,10); fill(ctx,'#FFFFFF',0.92)
    text(ctx,f'MEETING MIX  ·  SIDE {"AB"[side]}',('Black',30),W/2,TY0+92,INK,1,'cm')
    # window + reels
    wx,wy,ww,wh=TX0+170,TY0+150,TW0-340,130; rr(ctx,wx,wy,ww,wh,60); fill(ctx,'#2A2440')
    sp=t*(3 if mode(t)=='list' else 1)
    for cx in (wx+70,wx+ww-70):
        circle(ctx,cx,wy+wh/2,56); fill(ctx,'#F4F0FF')
        for q in range(6):
            an=sp+q*math.pi/3; ctx.move_to(cx,wy+wh/2); ctx.line_to(cx+math.cos(an)*44,wy+wh/2+math.sin(an)*44)
        ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#2A2440')); ctx.stroke()
        circle(ctx,cx,wy+wh/2,16); fill(ctx,'#2A2440')
    rr(ctx,TX0+200,TY0+TH0-90,TW0-400,70,14); fill(ctx,'#2E2840')
    for hx in (TX0+260,TX0+TW0-260): circle(ctx,hx,TY0+TH0-55,14); fill(ctx,'#14111F')
    ctx.restore()
def stage(ctx,t,k,m):
    side=AG[k][0] if (m=='list' and k>=0) else 0
    fl=1.0
    if m=='list' and side>0:
        u=t-row_t0(side)+0.35; fl=math.cos(clamp(u/0.5)*math.pi) if u<0.5 else 1.0
        if u<0.25: side=side-1
    tape(ctx,t,min(side,1),fl)
    # J-card track list
    jy=TY0+TH0+40; jh=1290-jy
    rr(ctx,TX0-40,jy,TW0+80,jh,24); fill(ctx,'#FFFDF7'); rr(ctx,TX0-40,jy,TW0+80,jh,24); stroke(ctx,'#E9E0D0',3)
    rows=[side] if m=='list' else list(range(NR))
    lh=min(80,(jh-60)/max(1,sum(ROWN[r] for r in rows)+len(rows)))
    y=jy+26
    for r in rows:
        text(ctx,ROWS[r].upper(),('Black',int(lh*0.42)),TX0-10,y,TINT[r%len(TINT)],1,'lt',track=2); y+=lh*0.8
        for i in range(ROWN[r]):
            j=ROW0[r]+i; a=AG[j]; now=(j==k); dn=done(j,t)
            if now:
                rr(ctx,TX0-24,y-6,TW0+48,lh-4,12); ctx.set_source(G(TX0,0,TX0+TW0,0,0.14)); ctx.fill()
                for b in range(4):
                    hb=10+abs(math.sin(t*9+b*1.3))*(lh*0.4); ctx.rectangle(TX0+TW0-10-b*12,y+lh*0.55-hb,8,hb); fill(ctx,M)
            blit(ctx,avatar(owner(j),int(lh*0.6),gray=not dn),TX0-10,y+2)
            text(ctx,f'{"AB"[min(r,1)]}{i+1}',('MonoB',int(lh*0.34)),TX0+lh*0.7,y+lh*0.12,'#8E84A3')
            text(ctx,a[2],short(a[2],('Bold',int(lh*0.42)),420),TX0+lh*0.7+60,y+lh*0.06,INK if dn else '#C9C1D4')
            text(ctx,kstars(a[4]),('ExtraBold',int(lh*0.38)),TX0+TW0-70,y+lh*0.08,V if dn else '#D5CDE0',1,'rt')
            y+=lh
def draw(ctx,t): frame(ctx,t,stage,'SIDE','banner',bg='#F6F1E8')
EV=base_events(lambda j,a:[(a+0.05,sfx_tick(0.07)),(a+0.1,sfx_pop(520,380,0.06,0.10))])
if __name__=='__main__': main(draw,EV)
