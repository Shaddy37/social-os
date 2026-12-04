# World: stock ticker terminal. Each tool is a listed stock; stars are the price, a sparkline climbs as it is named.
from lr2 import *
BX,BY,BW,BH=40,320,1000,1000
def spark(ctx,x,y,w,h,seed,p,col,al=1):
    import random; rnd=random.Random(seed); pts=[]; v=0.3
    for q in range(24): v=clamp(v+rnd.uniform(-0.12,0.18),0.05,0.95); pts.append(v)
    pts[-1]=0.95; n=max(2,min(24,int(24*clamp(p))))
    ctx.new_path()
    for q in range(n): ctx.line_to(x+q*w/23,y+h-pts[q]*h)
    ctx.set_line_width(4); ctx.set_source_rgba(*hexc(col,al)); ctx.stroke()
def stage(ctx,t,k,m):
    draw_shadow(ctx,BX,BY,BW,BH,30,30,0.25); rr(ctx,BX,BY,BW,BH,28); fill(ctx,'#0A0D14')
    text(ctx,'STARS EXCHANGE',('MonoB',34),BX+36,BY+28,'#FDE68A',1,'lt',track=4)
    tot=TOTAL if m!='list' else (sum(AG[j][4] for j in range(k+1)) if k>=0 else 0)
    text(ctx,f'INDEX {tot:,}',('MonoB',30),BX+BW-36,BY+30,'#22C55E',1,'rt')
    # scrolling tape
    ty=BY+86; ctx.rectangle(BX,ty,BW,48); fill(ctx,'#121826')
    tape='   '.join(f"{AG[j][2].upper().replace(' ','')[:10]} ▲{kstars(AG[j][4])}" for j in range(N))
    ctx.save(); ctx.rectangle(BX,ty,BW,48); ctx.clip()
    tw_=tw(tape+'   ',('MonoB',24)); off=(t*160)%max(tw_,1)
    for q in range(3): text(ctx,tape,('MonoB',24),BX+20-off+q*tw_,ty+24,'#22C55E',1,'lm')
    ctx.restore()
    hy=ty+70; rh=min(88,(BY+BH-hy-30)/max(N,1))
    for x,lab in [(BX+36,'SYMBOL'),(BX+520,'CHART'),(BX+BW-36,'PRICE (★)')]:
        text(ctx,lab,('MonoB',18),x,hy,'#6B7280',1,'rt' if 'PRICE' in lab else 'lt')
    for j in range(N):
        a=AG[j]; y=hy+30+j*rh; now=(j==k); col=TINT[a[0]%len(TINT)]
        listed=(m!='list') or t>=IT[j][0]
        if now: rr(ctx,BX+16,y-4,BW-32,rh-8,10); ctx.set_source(G(BX,0,BX+BW,0,0.22)); ctx.fill()
        ctx.move_to(BX+16,y+rh-10); ctx.line_to(BX+BW-16,y+rh-10); stroke(ctx,'#1F2937',1)
        if not listed:
            text(ctx,'—— PENDING ——',('MonoB',int(rh*0.3)),BX+36,y+rh*0.38,'#374151',1,'lm'); continue
        rr(ctx,BX+30,y+rh*0.12,8,rh*0.56,4); fill(ctx,col)
        blit(ctx,avatar(owner(j),int(rh*0.6)),BX+52,y+rh*0.06)
        f=('MonoB',int(rh*0.34)); text(ctx,a[2].upper(),short(a[2].upper(),f,360),BX+52+rh*0.72,y+rh*0.38,'#FFFFFF',1,'lm')
        p=prog(j,t,0.6) if m=='list' else 1
        spark(ctx,BX+520,y+rh*0.1,220,rh*0.5,j*7+3,p,'#22C55E')
        val=int(a[4]*(p if m=='list' else 1)); text(ctx,f'{val:,}',('MonoB',int(rh*0.36)),BX+BW-70,y+rh*0.38,'#FFFFFF',1,'rm')
        text(ctx,'▲',('Bold',int(rh*0.3)),BX+BW-36,y+rh*0.38,'#22C55E',1,'rm')
    # row legend
    ly=BY+BH-34
    for r in range(NR): text(ctx,ROWS[r],short(ROWS[r],('Bold',18),300),BX+36+r*320,ly,TINT[r%len(TINT)],1,'lm')
def draw(ctx,t): frame(ctx,t,stage,'SECTOR','dark',bg='#EEF1F7')
EV=base_events(lambda j,a:[(a+0.02,sfx_ding(0.05)),(a+0.12,sfx_tick(0.05))])
if __name__=='__main__': main(draw,EV)
