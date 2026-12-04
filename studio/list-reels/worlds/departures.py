# World: airport departure board (split-flap). Each tool is a flight; letters flip into place as it is named.
from lr2 import *
BX,BY,BW=40,330,1000; RH=min(74,(1280-BY-110)/max(N,1)); CHARS='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def flap(txt_,t0,t,seed):
    if mode(t)!='list' or t>=t0+0.55: return txt_
    if t<t0: return ''
    out=''
    for i,c in enumerate(txt_):
        if t>=t0+0.03*i+0.2: out+=c
        elif c==' ': out+=' '
        else: out+=CHARS[(int(t*40)+i*7+seed)%len(CHARS)]
    return out
def stage(ctx,t,k,m):
    rr(ctx,BX,BY,BW,BY_H if False else (RH*N+110),20); fill(ctx,'#0B0A0F')
    text(ctx,'DEPARTURES',('MonoB',40),BX+40,BY+24,'#FDE68A',1,'lt',track=6)
    # plane glyph
    px,py=BX+BW-80,BY+46; ctx.save(); ctx.translate(px,py); ctx.rotate(-0.5)
    ctx.move_to(-30,0); ctx.line_to(30,0); ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#FDE68A')); ctx.stroke()
    ctx.move_to(-2,0); ctx.line_to(-14,-22); ctx.line_to(4,0); ctx.line_to(-14,22); ctx.close_path(); ctx.fill(); ctx.restore()
    hy=BY+80; f=('MonoB',int(RH*0.36))
    for x,lab in [(BX+30,'TIME'),(BX+150,'FLIGHT'),(BX+640,'GATE'),(BX+800,'STARS')]: text(ctx,lab,('MonoB',18),x,hy,'#8E84A3')
    for j in range(N):
        a=AG[j]; y=hy+28+j*RH; now=(j==k)
        rr(ctx,BX+20,y,BW-40,RH-8,8); fill(ctx,'#1A1820' if not now else '#2A2142')
        ctx.move_to(BX+20,y+(RH-8)/2); ctx.line_to(BX+BW-20,y+(RH-8)/2); stroke(ctx,'#000000',2)
        t0=IT[j][0] if mode(t)=='list' else 0
        hh=13+j//2; mm=(j*7)%60
        if mode(t)=='list' and t<t0: 
            text(ctx,'-- --',f,BX+30,y+(RH-8)/2,'#3A3644',1,'lm'); continue
        text(ctx,f'{hh:02d}:{mm:02d}',f,BX+30,y+(RH-8)/2,'#FDE68A',1,'lm')
        blit(ctx,avatar(owner(j),int(RH*0.62)),BX+150,y+(RH-8)/2,1,1,'lm')
        nm=flap(a[2].upper(),t0,t,j); text(ctx,nm,short(a[2].upper(),f,420),BX+150+RH*0.75,y+(RH-8)/2,'#FFFFFF',1,'lm')
        g=f'{chr(65+a[0])}{a[1]+1}'; text(ctx,flap(g,t0+0.1,t,j+3),f,BX+640,y+(RH-8)/2,TINT[a[0]%len(TINT)] if a[0]<3 else '#FDE68A',1,'lm')
        st=kstars(a[4]); text(ctx,flap(st,t0+0.15,t,j+5),f,BX+800,y+(RH-8)/2,'#22C55E' if now else '#FDE68A',1,'lm')
    # gate legend
    ly=hy+28+N*RH+8
    for r in range(NR):
        x=BX+30+r*320; text(ctx,f'GATE {chr(65+r)}',('MonoB',18),x,ly,TINT[r%len(TINT)]); text(ctx,ROWS[r],short(ROWS[r],('Bold',18),220),x+100,ly,'#C9C1D4')
def draw(ctx,t): frame(ctx,t,stage,'GATE','flap',bg='#F2F0F7')
EV=base_events(lambda j,a:[(a+0.03*q,sfx_tick(0.05)) for q in range(8)]+[(a+0.5,sfx_ding(0.05))])
if __name__=='__main__': main(draw,EV)
