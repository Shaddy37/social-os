# World: subway map. Each row is a colored line, each tool a station, a train rides the route as names are said.
from lr2 import *
X0,X1=170,910
YS=[430+i*(820/max(1,NR-1)) for i in range(NR)] if NR>1 else [800]
def sta(j):
    r,i=AG[j][0],AG[j][1]; n=ROWN[r]; f=i/(n-1) if n>1 else 0.5
    x=X0+(X1-X0)*(f if r%2==0 else 1-f); return x,YS[r]
def route_pts():
    pts=[]
    for j in range(N): pts.append(sta(j))
    return pts
P=route_pts()
def seglen(a,b): return math.hypot(b[0]-a[0],b[1]-a[1])
def draw_line(ctx,r,al=1.0,w=26):
    a=ROW0[r]; b=a+ROWN[r]-1; x0,y0=sta(a); x1,y1=sta(b)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w)
    ctx.move_to(x0,y0); ctx.line_to(x1,y1); ctx.set_source_rgba(*hexc(TINT[r],al)); ctx.stroke()
    if r<NR-1:  # curve to next line
        nx,ny=sta(b+1); side=1 if r%2==0 else -1; cx=x1+side*120
        ctx.move_to(x1,y1); ctx.curve_to(cx,y1,cx,ny,nx,ny)
        ctx.set_source(lin(0,y1,0,ny,[(0,TINT[r]),(1,TINT[r+1])],al*0.9)); ctx.stroke()
def train_pos(t,k):
    if k<0: return P[-1] if mode(t)!='hook' else P[0]
    a=IT[k][0]; p=ease(clamp((t-a+0.05)/0.35))
    if k==0: return P[0]
    (x0,y0),(x1,y1)=P[k-1],P[k]
    if AG[k][1]==0:  # around the bend
        side=1 if AG[k-1][0]%2==0 else -1; cx=x0+side*120
        u=p; bx=(1-u)**3*x0+3*(1-u)**2*u*cx+3*(1-u)*u*u*cx+u**3*x1; by=(1-u)**3*y0+3*(1-u)**2*u*y0+3*(1-u)*u*u*y1+u**3*y1
        return bx,by
    return x0+(x1-x0)*p,y0+(y1-y0)*p
def stage(ctx,t,k,m):
    # map paper
    rr(ctx,60,320,960,980,40); fill(ctx,'#FFFFFF'); rr(ctx,60,320,960,980,40); stroke(ctx,'#ECE6F4',4)
    for gx in range(100,1000,60):
        ctx.move_to(gx,330); ctx.line_to(gx,1290)
    ctx.set_source_rgba(*hexc('#F1ECF8')); ctx.set_line_width(2); ctx.stroke()
    for r in range(NR): draw_line(ctx,r,0.28 if m=='list' else 1.0)
    if m=='list' and k>=0:  # travelled part in full color
        for r in range(AG[k][0]):
            draw_line(ctx,r,1.0)
        r=AG[k][0]; a=ROW0[r]; x0,y0=sta(a); tx,ty=train_pos(t,k)
        if AG[k][1]>0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(26); ctx.move_to(x0,y0); ctx.line_to(tx,ty); ctx.set_source_rgba(*hexc(TINT[r])); ctx.stroke()
    # line badges
    for r in range(NR):
        x0,y0=sta(ROW0[r]); bx=70 if r%2==0 else 1010; lab=f'L{r+1}'
        circle(ctx,bx+(26 if r%2==0 else -26),y0-70,24); fill(ctx,TINT[r]); text(ctx,lab,('Black',22),bx+(26 if r%2==0 else -26),y0-70,'#FFFFFF',1,'cm')
        nm=ROWS[r]; text(ctx,nm,('ExtraBold',24),bx+(60 if r%2==0 else -60),y0-84,TINT[r],1,'lt' if r%2==0 else 'rt')
    for j in range(N):
        x,y=sta(j); dn=done(j,t); now=(j==k); p=prog(j,t)
        rad_=48*(1+0.18*(p if now else 0))
        circle(ctx,x,y,rad_+8); fill(ctx,'#FFFFFF'); circle(ctx,x,y,rad_+8); stroke(ctx,TINT[AG[j][0]] if dn else '#D8D0E4',7)
        blit(ctx,avatar(owner(j),int(rad_*1.7),gray=not dn),x,y,1,1,'cm')
        f=short(AG[j][2],('Bold',20),150); text(ctx,AG[j][2],f,x,y+rad_+16,INK if dn else '#B9AFCB',1,'ct')
    # train
    tx,ty=train_pos(t,k)
    ctx.save(); ctx.translate(tx,ty-74)
    draw_shadow(ctx,-54,-24,108,48,24,16,0.25); rr(ctx,-54,-24,108,48,24); ctx.set_source(G(-54,0,54,0)); ctx.fill()
    for wx in (-30,-6,18): rr(ctx,wx,-12,18,16,5); fill(ctx,'#FFFFFF',0.9)
    ctx.restore()
def draw(ctx,t): frame(ctx,t,stage,'LINE','dark',bg='#EEF2FB')
EV=base_events(lambda j,a:[(a+0.05,sfx_whoosh(0.25,0.06)),(a+0.32,sfx_ding(0.07))])
if __name__=='__main__': main(draw,EV)
