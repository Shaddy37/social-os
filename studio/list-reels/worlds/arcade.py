# World: arcade high-score screen. Each row is a LEVEL, each tool types its name into the leaderboard.
from lr2 import *
SX,SY,SW,SH=60,320,960,980
def crt(ctx,t):
    draw_shadow(ctx,SX,SY,SW,SH,40,40,0.3); rr(ctx,SX-14,SY-14,SW+28,SH+28,50); fill(ctx,'#1F1A2E')
    rr(ctx,SX,SY,SW,SH,36); fill(ctx,'#07050F')
    ctx.save(); rr(ctx,SX,SY,SW,SH,36); ctx.clip()
    for y in range(int(SY),int(SY+SH),6): ctx.rectangle(SX,y,SW,2)
    ctx.set_source_rgba(1,1,1,0.035); ctx.fill()
    ctx.set_source(rad(W/2,SY+SH/2,100,SH*0.8,[(0,'#7C3AED',0.10),(1,'#000000',0)])); ctx.paint()
    ctx.restore()
def typed(name,t0,t):
    n=int(clamp((t-t0)/0.32)*len(name)+0.999) if t>=t0 else 0
    return name[:n], n<len(name)
def stage(ctx,t,k,m):
    crt(ctx,t)
    blink=int(t*3)%2==0
    if m!='list':
        text(ctx,'HIGH SCORES',('MonoB',44),W/2,SY+40,'#FDE68A',1,'ct',track=6)
        y=SY+110; rh=(SH-140)/N
        for j in range(N):
            a=AG[j]; col=TINT[a[0]%len(TINT)]
            text(ctx,f'{j+1:02d}',('MonoB',int(rh*0.62)),SX+40,y+j*rh,col)
            blit(ctx,avatar(owner(j),int(rh*0.8)),SX+120,y+j*rh+2)
            text(ctx,a[2].upper(),short(a[2].upper(),('MonoB',int(rh*0.62)),520),SX+170,y+j*rh,'#FFFFFF')
            text(ctx,f'{a[4]:,}',('MonoB',int(rh*0.62)),SX+SW-40,y+j*rh,'#FDE68A',1,'rt')
        return
    r=AG[k][0]; col=TINT[r%len(TINT)]
    text(ctx,f'LEVEL {r+1}',('MonoB',52),W/2,SY+46,col,1,'ct',track=8)
    text(ctx,'RANK   PLAYER                 SCORE',('MonoB',24),SX+40,SY+140,'#8E84A3')
    for i in range(ROWN[r]):
        j=ROW0[r]+i; y=SY+200+i*150; a=AG[j]
        if t<IT[j][0]: 
            text(ctx,f'{i+1}.',('MonoB',44),SX+40,y+34,'#3B3355'); text(ctx,'_ _ _',('MonoB',44),SX+260,y+34,'#3B3355'); continue
        nm,typing=typed(a[2].upper(),IT[j][0],t); now=(j==k)
        if now: rr(ctx,SX+20,y+10,SW-40,128,18); ctx.set_source(G(SX,0,SX+SW,0,0.18)); ctx.fill()
        text(ctx,f'{i+1}.',('MonoB',44),SX+40,y+34,col)
        p=prog(j,t); blit(ctx,avatar(owner(j),96),SX+150,y+22,1,0.6+0.4*p)
        f=short(a[2].upper(),('MonoB',44),470); text(ctx,nm,f,SX+270,y+34,'#FFFFFF')
        if typing or (now and blink): ctx.rectangle(SX+270+tw(nm,f)+6,y+40,24,44); fill(ctx,'#FDE68A',0.9)
        sc=int(a[4]*clamp((t-IT[j][0])/0.5)); text(ctx,f'{sc:,}',('MonoB',40),SX+SW-40,y+40,'#FDE68A',1,'rt')
    # coin text
    if blink: text(ctx,'INSERT COIN',('MonoB',24),W/2,SY+SH-46,'#F472B6',1,'ct',track=4)
def draw(ctx,t): frame(ctx,t,stage,'LEVEL','neon',bg='#EFEAFB')
EV=base_events(lambda j,a:[(a+q*0.06,sfx_tick(0.06)) for q in range(5)]+[(a+0.35,sfx_pop(1300,1000,0.06,0.14))])
if __name__=='__main__': main(draw,EV)
