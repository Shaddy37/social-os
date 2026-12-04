# World: phone home screen. Each row is a page (or a folder on frame 1), each tool an app that installs with a ring.
from lr2 import *
PX,PY_,PW,PH=250,330,580,980; IC=124
def squircle(ctx,x,y,s,r=30): rr(ctx,x,y,s,s,r)
def app(ctx,j,x,y,s,state,p=1.0):
    # state: 0 empty slot, 1 installing, 2 installed
    if state==0:
        squircle(ctx,x,y,s); ctx.set_dash([8,8]); stroke(ctx,'#FFFFFF',3,0.6); ctx.set_dash([]); return
    draw_shadow(ctx,x,y,s,s,30,14,0.18); squircle(ctx,x,y,s); fill(ctx,'#FFFFFF')
    blit(ctx,avatar(owner(j),int(s*0.78)),x+s/2,y+s/2,1,1,'cm')
    if state==1:
        squircle(ctx,x,y,s); fill(ctx,'#000000',0.35*(1-p))
        ctx.new_path(); ctx.arc(x+s/2,y+s/2,s*0.28,-math.pi/2,-math.pi/2+2*math.pi*p); ctx.set_line_width(8); ctx.set_source_rgba(1,1,1,0.95*(1-p*0.6)); ctx.stroke()
def phone(ctx,t):
    draw_shadow(ctx,PX-16,PY_-16,PW+32,PH+32,80,40,0.28)
    rr(ctx,PX-16,PY_-16,PW+32,PH+32,80); fill(ctx,'#14101F')
    rr(ctx,PX,PY_,PW,PH,66); ctx.set_source(lin(PX,PY_,PX+PW,PY_+PH,[(0,V),(0.55,M),(1,O)])); ctx.fill()
    rr(ctx,PX,PY_,PW,PH,66); ctx.set_source(rad(PX+PW*0.3,PY_+PH*0.25,40,PH,[(0,'#FFFFFF',0.28),(1,'#FFFFFF',0)])); ctx.fill()
    rr(ctx,W/2-70,PY_+18,140,38,19); fill(ctx,'#0B0816')
    text(ctx,'9:41',('Bold',24),PX+54,PY_+24,'#FFFFFF')
def page(ctx,r,ox,t,k):
    # title + 3x2 grid
    text(ctx,ROWS[r],short(ROWS[r],('Black',40),PW-80),PX+PW/2+ox,PY_+100,'#FFFFFF',1,'ct')
    for i in range(ROWN[r]):
        j=ROW0[r]+i; c,rw=i%3,i//3; x=PX+44+c*(IC+40)+ox; y=PY_+200+rw*(IC+80)
        if mode(t)!='list': st,p=2,1.0
        else:
            if t<IT[j][0]: st,p=0,0
            else:
                p=clamp((t-IT[j][0])/0.35); st=2 if p>=1 else 1
        sc=1.0+(0.12*(1-p) if st==1 else 0)
        app(ctx,j,x,y,IC,st,p)
        if st: text(ctx,AG[j][2],short(AG[j][2],('SemiBold',20),IC+30),x+IC/2,y+IC+12,'#FFFFFF',1,'ct')
def folders(ctx,t):
    text(ctx,f'{N} FREE APPS',('Black',40),PX+PW/2,PY_+100,'#FFFFFF',1,'ct')
    for r in range(NR):
        c,rw=r%2,r//2; s=220; x=PX+50+c*(s+40); y=PY_+190+rw*(s+90)
        rr(ctx,x,y,s,s,48); fill(ctx,'#FFFFFF',0.32)
        for i in range(min(9,ROWN[r])):
            j=ROW0[r]+i; cc,rr_=i%3,i//3; m_=56; blit(ctx,avatar(owner(j),m_),x+18+cc*(m_+10),y+18+rr_*(m_+10))
        text(ctx,ROWS[r],short(ROWS[r],('Bold',24),s+20),x+s/2,y+s+14,'#FFFFFF',1,'ct')
def stage(ctx,t,k,m):
    phone(ctx,t)
    ctx.save(); rr(ctx,PX,PY_,PW,PH,66); ctx.clip()
    if m!='list': folders(ctx,t)
    else:
        r=AG[k][0] if k>=0 else 0; a0=row_t0(r)-0.35; p=ease(clamp((t-a0)/0.4))
        if r>0 and p<1: page(ctx,r-1,-PW*p,t,k)
        page(ctx,r,PW*(1-p) if r>0 else 0,t,k)
    ctx.restore()
    # page dots + dock
    r=AG[k][0] if (m=='list' and k>=0) else -1
    for i in range(NR):
        circle(ctx,W/2-(NR-1)*14+i*28,PY_+PH-170,7); fill(ctx,'#FFFFFF',1.0 if i==r else 0.45)
    rr(ctx,PX+24,PY_+PH-136,PW-48,112,40); fill(ctx,'#FFFFFF',0.3)
    for i in range(NR):
        j=ROW0[i]; x=PX+60+i*((PW-120)/NR)+((PW-120)/NR-84)/2
        if done(j,t): squircle(ctx,x,PY_+PH-122,84,22); fill(ctx,'#FFFFFF'); blit(ctx,avatar(owner(j),66),x+42,PY_+PH-80,1,1,'cm')
def draw(ctx,t): frame(ctx,t,stage,'PAGE','banner',bg='#FFF1F6')
EV=base_events(lambda j,a:[(a+0.05,sfx_tick(0.08)),(a+0.35,sfx_pop(980,620,0.08,0.18))])
if __name__=='__main__': main(draw,EV)
