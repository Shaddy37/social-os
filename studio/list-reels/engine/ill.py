from common import *
import random
def wob_rect(ctx,x,y,w,h,seed,p=1.0,j=3.5):
    rnd=random.Random(seed); pts=[]
    corners=[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
    for a,b in zip(corners,corners[1:]):
        for q in np.linspace(0,1,8,endpoint=False): pts.append((a[0]+(b[0]-a[0])*q+rnd.uniform(-j,j),a[1]+(b[1]-a[1])*q+rnd.uniform(-j,j)))
    pts.append((x+rnd.uniform(-j,j),y+rnd.uniform(-j,j)))
    n=max(2,int(len(pts)*clamp(p))); line(ctx,pts[:n])
def bez(ctx,p0,p1,p2,p3,p=1.0):
    ctx.new_path(); N=40; ctx.move_to(*p0)
    for i in range(1,int(N*clamp(p))+1):
        t=i/N; x=(1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0]; y=(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]; ctx.line_to(x,y)
def arrow_head(ctx,x,y,ang,col,a=1.0,s=16):
    ctx.new_path(); ctx.move_to(x,y); ctx.line_to(x-s*math.cos(ang-0.45),y-s*math.sin(ang-0.45)); ctx.move_to(x,y); ctx.line_to(x-s*math.cos(ang+0.45),y-s*math.sin(ang+0.45)); stroke(ctx,col,4,a)
def pop(u,t0,d=0.4): return spring(clamp((u-t0)/d))
def card_box(ctx,x,y,w,h,r=22,fillc='#FFFFFF',a=1.0,sh=True,border='#ECE4F6'):
    if sh: draw_shadow(ctx,x,y,w,h,r,18,0.10,a)
    rr(ctx,x,y,w,h,r); fill(ctx,fillc,a); 
    if border: rr(ctx,x,y,w,h,r); stroke(ctx,border,2,a)
def scaled(ctx,cx,cy,s):
    ctx.save(); ctx.translate(cx,cy); ctx.scale(max(s,0.001),max(s,0.001)); ctx.translate(-cx,-cy)
def page(ctx,x,y,w,h,a=1.0,tag='PDF',tagc='#E5484D'):
    card_box(ctx,x,y,w,h,14,a=a)
    for k in range(5): rr(ctx,x+18,y+56+k*24,(w-36)*(0.95 if k%2 else 0.7),10,5); fill(ctx,'#E7E1EF',a)
    rr(ctx,x+14,y+14,62,30,8); fill(ctx,tagc,a); text(ctx,tag,('ExtraBold',18),x+45,y+29,'#FFFFFF',a,'cm')
def device_phone(ctx,x,y,w,h,a=1.0,scr='#1D1530'):
    rr(ctx,x,y,w,h,22); fill(ctx,'#16101F',a); rr(ctx,x+7,y+7,w-14,h-14,16); fill(ctx,scr,a)
def device_laptop(ctx,x,y,w,h,a=1.0,scr='#1D1530'):
    rr(ctx,x,y,w,h*0.82,12); fill(ctx,'#16101F',a); rr(ctx,x+8,y+8,w-16,h*0.82-16,6); fill(ctx,scr,a)
    ctx.new_path(); ctx.move_to(x-22,y+h*0.86); ctx.line_to(x+w+22,y+h*0.86); ctx.line_to(x+w+6,y+h); ctx.line_to(x-6,y+h); ctx.close_path(); fill(ctx,'#2A2236',a)
def server(ctx,x,y,w,a=1.0,t=0):
    for k in range(3):
        yy=y+k*58; rr(ctx,x,yy,w,48,12); fill(ctx,'#221A30',a)
        for j in range(3):
            on=(math.sin(t*6+k*1.7+j)>0)
            circle(ctx,x+w-26-j*20,yy+24,5); fill(ctx,'#22C55E' if on else '#3B3348',a)
        rr(ctx,x+18,yy+18,w*0.42,12,6); fill(ctx,'#3B3348',a)
# ------------- R5 -------------
def ex_draw(ctx,x,y,w,h,u):
    col='#6965DB'
    boxes=[(x+60,y+120,200,110,'Idea'),(x+316,y+300,200,110,'Plan'),(x+560,y+120,200,110,'Ship')]
    for i,(bx,by,bw,bh,lab) in enumerate(boxes):
        p=clamp((u-0.2-i*0.55)/0.45)
        if p>0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            wob_rect(ctx,bx,by,bw,bh,i*7+1,p); stroke(ctx,col,4.5)
            wob_rect(ctx,bx+2,by-1,bw,bh,i*7+3,p,2.5); stroke(ctx,col,2,0.5)
            text(ctx,lab,('Bold',40),bx+bw/2,by+bh/2,INK,clamp((p-0.6)/0.4),'cm')
    for i,((a0,b0),(a1,b1)) in enumerate([((x+262,y+190),(x+316,y+340)),((x+518,y+340),(x+560,y+190))]):
        p=clamp((u-0.55-i*0.55)/0.4)
        if p>0:
            bez(ctx,(a0,b0),(a0+60,b0),(a1-60,b1),(a1,b1),p); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,col,4)
            if p>=1: arrow_head(ctx,a1,b1,0 if i==0 else -0.3,col)
    # cursor path
    cpts=[(x+180,y+260),(x+420,y+420),(x+670,y+250),(x+430,y+560)]
    q=clamp(u/2.6)*3; i=min(2,int(q)); f=eio(q-i); cxp=cpts[i][0]+(cpts[i+1][0]-cpts[i][0])*f; cyp=cpts[i][1]+(cpts[i+1][1]-cpts[i][1])*f
    cursor(ctx,cxp,cyp,1,1.1)
    e=pop(u,2.1)
    if e>0:
        scaled(ctx,x+w/2,y+580,e); pw=330
        card_box(ctx,x+w/2-pw/2,y+548,pw,66,33)
        text(ctx,'Share link',('Bold',30),x+w/2+18,y+581,INK,1,'cm')
        circle(ctx,x+w/2-pw/2+40,y+581,18); ctx.set_source(G(x,0,x+80,0)); ctx.fill(); text(ctx,'↗',('Bold',22),x+w/2-pw/2+40,y+581,'#FFFFFF',1,'cm')
        check(ctx,x+w/2+pw/2-36,y+581,16,GREEN,1,clamp((u-2.35)/0.3)); ctx.restore()
def stirling_draw(ctx,x,y,w,h,u):
    m=ease(clamp((u-0.5)/0.7))
    for k,ox in enumerate([-230,0,230]):
        px=x+w/2-95+ox*(1-m)+k*10*m; py=y+70-k*8*m+ (1-m)*30*abs(k-1)
        page(ctx,px,py,190,250,1)
    e=pop(u,1.25)
    if e>0:
        scaled(ctx,x+w/2,y+225,e); pill(ctx,x+w/2+60,y+90,170,52,GREEN); text(ctx,'merged.pdf',('Bold',22),x+w/2+145,y+116,'#FFFFFF',1,'cm'); ctx.restore()
    # signature
    sp=clamp((u-2.2)/0.7)
    if sp>0:
        pts=[(x+w/2-70+i*4,y+262+18*math.sin(i*0.55)*math.exp(-i/22)) for i in range(40)]
        line(ctx,pts[:max(2,int(40*sp))]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx,'#2B4ACB',4)
    tools=['Merge','Split','Sign','OCR']; tw0=172; gap=18; x0=x+w/2-(4*tw0+3*gap)/2
    for i,lab in enumerate(tools):
        e=pop(u,1.0+i*0.32); 
        if e<=0: continue
        bx=x0+i*(tw0+gap); by=y+440
        scaled(ctx,bx+tw0/2,by+50,e); card_box(ctx,bx,by,tw0,100,24)
        text(ctx,lab,('Bold',32),bx+24,by+30,INK); check(ctx,bx+tw0-34,by+50,18,GREEN,1,clamp((u-1.25-i*0.32)/0.25)); ctx.restore()
    text(ctx,'All in your browser',('SemiBold',28),x+w/2,y+600,MUTED,clamp((u-2.4)/0.4),'ct')
def affine_draw(ctx,x,y,w,h,u):
    # toggle
    tg=ease(clamp((u-1.6)/0.4)); tx=x+w/2-160; ty=y+30
    rr(ctx,tx,ty,320,60,30); fill(ctx,'#EFE9F7'); rr(ctx,tx+6+154*tg,ty+6,154,48,24); ctx.set_source(G(tx,0,tx+320,0)); ctx.fill()
    text(ctx,'Page',('Bold',26),tx+83,ty+30,'#FFFFFF' if tg<0.5 else '#6B6278',1,'cm'); text(ctx,'Edgeless',('Bold',26),tx+237,ty+30,'#FFFFFF' if tg>=0.5 else '#6B6278',1,'cm')
    # doc
    dx,dy,dw,dh=x+36,y+120,330,520; card_box(ctx,dx,dy,dw,dh,20)
    rr(ctx,dx+24,dy+28,200,24,8); fill(ctx,INK)
    for k in range(9):
        p=clamp((u-0.2-k*0.13)/0.25); ww=(dw-48)*(0.6+0.35*((k*37)%10)/10)*p
        if ww>2: rr(ctx,dx+24,dy+82+k*44,ww,12,6); fill(ctx,'#D9D1E4')
    # canvas
    cx,cy,cw,ch=x+396,y+120,380,520; rr(ctx,cx,cy,cw,ch,20); fill(ctx,'#FFFFFF'); rr(ctx,cx,cy,cw,ch,20); stroke(ctx,'#ECE4F6',2)
    for gx in range(int(cx)+20,int(cx+cw),28):
        for gy in range(int(cy)+20,int(cy+ch),28): circle(ctx,gx,gy,1.8); fill(ctx,'#DCD3E8')
    notes=[(cx+40,cy+50,'#FDE68A','Goals'),(cx+200,cy+170,'#FBCFE8','Ideas'),(cx+60,cy+320,'#BFDBFE','Launch')]
    for i,(nx,ny,c,lab) in enumerate(notes):
        e=pop(u,0.6+i*0.35)
        if e<=0: continue
        scaled(ctx,nx+65,ny+55,e); ctx.save(); ctx.translate(nx+65,ny+55); ctx.rotate((-0.06,0.05,-0.03)[i]); ctx.translate(-nx-65,-ny-55)
        draw_shadow(ctx,nx,ny,130,110,10,10,0.14); rr(ctx,nx,ny,130,110,10); fill(ctx,c); text(ctx,lab,('Bold',26),nx+65,ny+55,'#3A2E1A',1,'cm'); ctx.restore(); ctx.restore()
    for i,(a,b) in enumerate([((cx+170,cy+110),(cx+250,cy+170)),((cx+250,cy+280),(cx+150,cy+330))]):
        p=clamp((u-1.4-i*0.3)/0.35)
        if p>0: bez(ctx,a,(a[0]+40,a[1]),(b[0],b[1]-40),b,p); stroke(ctx,'#9A8CB0',3)
def vault_draw(ctx,x,y,w,h,u,vlogo=None):
    cx,cy=x+w/2,y+300
    # devices around
    devs=[(x+80,y+90,'Phone'),(x+80,y+400,'Laptop'),(x+w-230,y+90,'Browser'),(x+w-230,y+400,'Tablet')]
    for i,(dx,dy,lab) in enumerate(devs):
        e=pop(u,0.5+i*0.18)
        if e<=0: continue
        p=clamp((u-0.8-i*0.18)/0.4)
        ctx.save(); ctx.set_dash([10,10],-u*60); ctx.new_path(); ctx.move_to(dx+75,dy+70); ctx.line_to(cx,cy); stroke(ctx,V,3,0.55*p); ctx.restore()
        scaled(ctx,dx+75,dy+70,e); card_box(ctx,dx,dy,150,140,24)
        blit(ctx,logo('gh/bitwarden.png',56,'rsq'),dx+47,dy+18); text(ctx,lab,('Bold',24),dx+75,dy+100,INK,1,'cm'); ctx.restore()
    e=pop(u,0.1,0.5)
    scaled(ctx,cx,cy,e)
    draw_shadow(ctx,cx-110,cy-110,220,220,50,24,0.2); rr(ctx,cx-110,cy-110,220,220,50); fill(ctx,'#16101F')
    blit(ctx,logo('gh/vaultwarden.png',130,'circle'),cx-65,cy-75)
    ctx.restore()
    # password field
    fy=y+580; fw=420; fx=cx-fw/2
    card_box(ctx,fx,fy,fw,74,37)
    nd=int(clamp((u-1.0)/1.0)*10)
    for k in range(nd): circle(ctx,fx+44+k*30,fy+37,8); fill(ctx,INK)
    check(ctx,fx+fw-40,fy+37,20,GREEN,clamp((u-2.0)/0.2),clamp((u-2.05)/0.3))
def penpot_draw(ctx,x,y,w,h,u):
    # artboard
    ax,ay,aw,ah=x+36,y+40,430,600; rr(ctx,ax,ay,aw,ah,18); fill(ctx,'#FFFFFF'); rr(ctx,ax,ay,aw,ah,18); stroke(ctx,'#E5DDF0',2)
    text(ctx,'Sign up',('Bold',22),ax,ay-30,MUTED)
    rr(ctx,ax+40,ay+60,260,28,10); fill(ctx,INK); rr(ctx,ax+40,ay+110,340,14,7); fill(ctx,'#DDD5E8'); rr(ctx,ax+40,ay+136,300,14,7); fill(ctx,'#DDD5E8')
    for k in range(2): rr(ctx,ax+40,ay+190+k*86,350,64,14); stroke(ctx,'#DDD5E8',2)
    rad_=10+18*eio(clamp((u-0.6)/0.9))
    bx,by,bw,bh=ax+40,ay+390,350,84
    rr(ctx,bx,by,bw,bh,rad_); ctx.set_source(G(bx,by,bx+bw,by+bh)); ctx.fill(); text(ctx,'Get started',('Bold',32),bx+bw/2,by+bh/2,'#FFFFFF',1,'cm')
    sel=clamp(u/0.3)
    ctx.save(); ctx.set_dash([]); ctx.rectangle(bx-6,by-6,bw+12,bh+12); stroke(ctx,'#2F80ED',2.5,sel)
    for hx,hy in [(bx-6,by-6),(bx+bw+6,by-6),(bx-6,by+bh+6),(bx+bw+6,by+bh+6)]: ctx.rectangle(hx-7,hy-7,14,14); fill(ctx,'#FFFFFF',sel); ctx.rectangle(hx-7,hy-7,14,14); stroke(ctx,'#2F80ED',2.5,sel)
    ctx.restore()
    cu=eio(clamp((u-0.3)/0.6)); cursor(ctx,bx+bw+6-40*(1-cu)+ (8*eio(clamp((u-0.6)/0.9))),by-6+60*(1-cu)+ (8*eio(clamp((u-0.6)/0.9))),1,1.1)
    # inspect panel
    e=ease(clamp((u-1.1)/0.45)); px0=x+w-330+ (1-e)*360
    card_box(ctx,px0,y+40,300,600,20,'#16101F',1,True,None)
    text(ctx,'Inspect  ·  CSS',('Bold',22),px0+24,y+66,'#B9AFCB')
    code=[('.button {','#F0EAF8'),('  border-radius:',"#C4B5FD"),(f'    {int(rad_)}px;','#FDBA74'),('  background:','#C4B5FD'),('    #7C3AED;','#FDBA74'),('  padding:','#C4B5FD'),('    18px 32px;','#FDBA74'),('}','#F0EAF8')]
    nchar=int(clamp((u-1.4)/1.6)*sum(len(c) for c,_ in code)); yy=y+120
    for c,col in code:
        if nchar<=0: break
        s=c[:nchar]; nchar-=len(c); text(ctx,s,('Mono',26),px0+24,yy,col); yy+=56
def jelly_draw(ctx,x,y,w,h,u):
    fx,fy=x+50,y+120
    card_box(ctx,fx,fy,300,420,24); text(ctx,'Movies',('Bold',28),fx+24,fy+22,INK)
    cols=[('#7C3AED','#DB2777'),('#0EA5E9','#22C55E'),('#F97316','#E11D48'),('#14B8A6','#6366F1'),('#EAB308','#F97316'),('#DB2777','#7C3AED')]
    for i,(c1,c2) in enumerate(cols):
        e=pop(u,0.15+i*0.08)
        if e<=0: continue
        px_=fx+24+(i%3)*88; py_=fy+76+(i//3)*160
        scaled(ctx,px_+38,py_+66,e); rr(ctx,px_,py_,76,132,10); ctx.set_source(lin(px_,py_,px_+76,py_+132,[(0,c1),(1,c2)])); ctx.fill()
        ctx.new_path(); ctx.move_to(px_+30,py_+50); ctx.line_to(px_+52,py_+66); ctx.line_to(px_+30,py_+82); ctx.close_path(); fill(ctx,'#FFFFFF',0.85); ctx.restore()
    blit(ctx,logo('gh/jellyfin.png',72,'rsq'),fx+204,fy+330)
    # devices
    devs=[('tv',x+440,y+70,320,200),('phone',x+450,y+340,120,220),('laptop',x+610,y+380,170,150)]
    for i,(kind,dx,dy,dw,dh) in enumerate(devs):
        e=pop(u,0.6+i*0.25)
        if e<=0: continue
        # stream dots
        for k in range(6):
            q=((u*1.3+k/6)%1.0); sx0,sy0=fx+300,fy+210; ex,ey=dx+dw/2,dy+dh/2
            circle(ctx,sx0+(ex-sx0)*q,sy0+(ey-sy0)*q-40*math.sin(q*math.pi),5); fill(ctx,V,0.6*clamp((u-0.8-i*0.25)*3))
        scaled(ctx,dx+dw/2,dy+dh/2,e)
        if kind=='tv':
            rr(ctx,dx,dy,dw,dh,16); fill(ctx,'#16101F'); rr(ctx,dx+10,dy+10,dw-20,dh-20,10); ctx.set_source(lin(dx,dy,dx+dw,dy+dh,[(0,'#3B0764'),(1,'#9D174D')])); ctx.fill()
            rr(ctx,dx+dw/2-40,dy+dh+4,80,14,6); fill(ctx,'#2A2236')
            pg=clamp((u-1.0)/2.5); rr(ctx,dx+24,dy+dh-36,(dw-48),8,4); fill(ctx,'#FFFFFF',0.3); rr(ctx,dx+24,dy+dh-36,(dw-48)*pg,8,4); ctx.set_source(G(dx,0,dx+dw,0)); ctx.fill()
            ctx.new_path(); ctx.move_to(dx+dw/2-14,dy+dh/2-26); ctx.line_to(dx+dw/2+20,dy+dh/2-6); ctx.line_to(dx+dw/2-14,dy+dh/2+14); ctx.close_path(); fill(ctx,'#FFFFFF',0.9)
        elif kind=='phone': device_phone(ctx,dx,dy,dw,dh,1,'#4C1D95')
        else: device_laptop(ctx,dx,dy,dw,dh,1,'#831843')
        ctx.restore()
def next_draw(ctx,x,y,w,h,u):
    sx_,sy_=x+w/2-110,y+200
    # files
    for i,(lab,c) in enumerate([('DOC','#2563EB'),('IMG','#DB2777'),('XLS','#16A34A'),('PDF','#E5484D')]):
        q=((u*0.6+i*0.25)%1.0) if u>0.4 else 0
        fx=x+60+i*12; fy=y+120+i*120
        ex,ey=sx_+60,sy_+60
        px_=fx+(ex-fx)*eio(q); py_=fy+(ey-fy)*eio(q)
        a=1-clamp((q-0.8)/0.2)
        if u>0.4: card_box(ctx,px_,py_,96,110,14,'#FFFFFF',a); rr(ctx,px_+14,py_+14,56,26,7); fill(ctx,c,a); text(ctx,lab,('ExtraBold',16),px_+42,py_+27,'#FFFFFF',a,'cm')
    e=pop(u,0.1,0.5); scaled(ctx,sx_+110,sy_+90,e)
    server(ctx,sx_,sy_,220,1,u)
    blit(ctx,logo('gh/nextcloud.png',84,'rsq'),sx_+68,sy_-110)
    text(ctx,'Your own box',('Bold',30),sx_+110,sy_+200,INK,1,'ct'); ctx.restore()
    # sync ring
    ang=u*3; cx,cy=sx_+110,sy_+90
    ctx.new_path(); ctx.arc(cx,cy,190,ang,ang+1.9); stroke(ctx,V,6,0.7); ctx.new_path(); ctx.arc(cx,cy,190,ang+math.pi,ang+math.pi+1.9); stroke(ctx,M,6,0.7)
    # google drive crossed
    e2=pop(u,1.0)
    if e2>0:
        gx,gy=x+w-190,y+260; scaled(ctx,gx+70,gy+70,e2)
        card_box(ctx,gx,gy,140,140,30); blit(ctx,svg_icon('si/googledrive.svg',80,'#1FA463'),gx+30,gy+30,0.5)
        strike(ctx,gx+14,gy+126,gx+126,clamp((u-1.4)/0.3),RED,7); strike(ctx,gx+14,gy+14,gx+126,0,RED,7)
        ctx.new_path(); p=clamp((u-1.4)/0.3); ctx.move_to(gx+18,gy+18); ctx.line_to(gx+18+104*p,gy+18+104*p); stroke(ctx,RED,7)
        ctx.restore()
def immich_tease(ctx,x,y,w,h,u):
    for i in range(14):
        a=i/14*math.pi*2+u; r=170+20*math.sin(u*3+i)
        circle(ctx,x+w/2+r*math.cos(a),y+h/2+r*math.sin(a),6); ctx.set_source(G(x,y,x+w,y+h,0.7)); ctx.fill()
    text(ctx,'?',('Black',220),x+w/2,y+h/2,V,0.25+0.1*math.sin(u*6),'cm')
def immich_draw(ctx,x,y,w,h,u):
    px_,py_,pw_,ph_=x+60,y+60,220,440; device_phone(ctx,px_,py_,pw_,ph_,1,'#FFFFFF')
    cols=['#F97316','#DB2777','#7C3AED','#0EA5E9','#22C55E','#EAB308','#E11D48','#6366F1','#14B8A6','#F43F5E','#8B5CF6','#F59E0B']
    tiles=[]
    for i,c in enumerate(cols):
        tx_=px_+18+(i%3)*64; ty_=py_+40+(i//3)*92; tiles.append((tx_,ty_,c))
    sx_,sy_=x+w-300,y+160
    for i,(tx_,ty_,c) in enumerate(tiles):
        q=clamp((u-0.4-i*0.09)/0.6); qe=eio(q)
        ex,ey=sx_+90,sy_+70
        cx_=tx_+(ex-tx_)*qe; cy_=ty_+(ey-ty_)*qe-80*math.sin(qe*math.pi)
        sc=1-0.5*qe
        rr(ctx,tx_,ty_,56,82,8); fill(ctx,c,0.35)
        if q<1:
            rr(ctx,cx_,cy_,56*sc,82*sc,8); ctx.set_source(lin(cx_,cy_,cx_+56,cy_+82,[(0,c),(1,'#FFFFFF')])); ctx.fill()
    e=pop(u,0.15,0.5); scaled(ctx,sx_+120,sy_+90,e); server(ctx,sx_,sy_,240,1,u)
    blit(ctx,logo('gh/immich-app.png',90,'rsq'),sx_+75,sy_-120); ctx.restore()
    n=int(clamp((u-0.4)/1.6)*4127)
    text(ctx,f'{n:,} photos backed up',('Bold',28),sx_+120,sy_+210,INK,clamp((u-0.4)*3),'ct')
    # face search chips
    e2=pop(u,2.0)
    if e2>0:
        fx0=x+w/2-260; fy0=y+560; scaled(ctx,x+w/2,fy0+40,e2)
        card_box(ctx,fx0,fy0,520,90,45)
        text(ctx,'Face search',('Bold',28),fx0+30,fy0+30,INK)
        for k,c in enumerate(['#F97316','#7C3AED','#DB2777','#0EA5E9']):
            ccx=fx0+300+k*56; circle(ctx,ccx,fy0+45,22); fill(ctx,c,0.9); circle(ctx,ccx,fy0+38,8); fill(ctx,'#FFFFFF',0.9)
            ctx.new_path(); ctx.arc(ccx,fy0+62,13,math.pi,0); fill(ctx,'#FFFFFF',0.9)
        ctx.restore()
