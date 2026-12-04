# Explainer world: "Did you know one Claude skill can make unlimited reels?"
# Story reel (not a list). Needs WORK/<name>_segs.json = list of {t0,t1,text,parts?} (one per sentence),
# WORK/<name>_vo.wav, and CLIPS dir with real reel frames (clips/<id>/%04d.jpg) + thumbs/<n>.jpg.
import os, sys, glob, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from common import *
import common, ctakw
_S=common._S
def handle(ctx,a=0.85):
    text(ctx,'@shadabdoai',('SemiBold',26),W/2,1850,MUTED,a,'ct')
NAME=os.environ.get('REEL','unlimited'); WORK=os.environ.get('REEL_WORK','/home/user/u1/work')
CLIPS=os.environ.get('CLIPS','/home/user/u1/clips'); THUMBS=os.environ.get('THUMBS','/home/user/u1/thumbs')
KW=os.environ.get('KW','UNLIMITED')
SG=json.load(open(f'{WORK}/{NAME}_segs.json'))
S=[(g['t0'],g['t1']) for g in SG]; TXT=[g['text'] for g in SG]
DUR=round(S[-1][1]+3.2,2)
WT=[]
for si,g in enumerate(SG):
    for a,b,tx in g.get('parts',[[g['t0'],g['t1'],g['text']]]):
        WT+= [(x0,x1,w,si) for x0,x1,w,_ in word_times([(a,b,tx)])]
def wt(si,sub,k=0,end=False):
    c=0
    for a,b,w,s in WT:
        if s==si and sub.lower() in w.lower():
            if c==k: return b if end else a
            c+=1
    return S[si][1] if end else S[si][0]
def st(i): return S[i][0]-0.12
CAP=Captions([(0,1,'x')],y=1452,f=('ExtraBold',56))
CAP.words=[w for w in WT if w[3]<len(SG)-1]; CAP.lines=build_lines(CAP.words,CAP.f)
_FR={}
def frames(cid):
    if cid not in _FR: _FR[cid]=sorted(glob.glob(f'{CLIPS}/{cid}/*.jpg'))
    return _FR[cid]
_CF={}
def clipsurf(cid,u,w,h):
    fr=frames(cid); i=int(max(u,0)*30)%len(fr); k=(cid,i,w,h)
    if k in _CF: return _CF[k]
    if len(_CF)>60: _CF.clear()
    im=Image.open(fr[i]).convert('RGBA')
    r=max(w/im.width,h/im.height); im=im.resize((int(im.width*r+1),int(im.height*r+1)),Image.LANCZOS)
    x0=(im.width-w)//2; y0=(im.height-h)//2; im=im.crop((x0,y0,x0+w,y0+h))
    s=surf_from_pil(im); _CF[k]=s; return s
def thumb(n,w,h):
    k=('th',n,w,h)
    if k not in _S:
        im=Image.open(f'{THUMBS}/{n}.jpg').convert('RGBA').resize((w,h),Image.LANCZOS); _S[k]=surf_from_pil(im)
    return _S[k]
def card(ctx,cid,u,cx,cy,w,h,rot=0,sc=1.0,a=1.0,r=26,border=True):
    if a<=0.01 or sc<=0.01: return
    ctx.save(); ctx.translate(cx,cy); ctx.rotate(math.radians(rot)); ctx.scale(sc,sc)
    draw_shadow(ctx,-w/2,-h/2,w,h,r,26,0.20,a)
    rr(ctx,-w/2-6,-h/2-6,w+12,h+12,r+5); fill(ctx,'#FFFFFF',a)
    ctx.save(); rr(ctx,-w/2,-h/2,w,h,r); ctx.clip()
    s=clipsurf(cid,u,int(w),int(h)) if not str(cid).startswith('th') else thumb(int(cid[2:]),int(w),int(h))
    blit(ctx,s,-w/2,-h/2,a); ctx.restore(); ctx.restore()
def bgdraw(ctx,t):
    if 'xbg' not in _S:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); c.paint()
        for y in range(18,H,40):
            for x in range(18,W,40): c.arc(x,y,1.7,0,2*math.pi); c.set_source_rgba(*hexc('#E6DEF0')); c.fill()
        _S['xbg']=s
    ctx.set_source_surface(_S['xbg'],0,0); ctx.paint()
    for (cx,cy,r,col,ph) in [(160,520,520,V,0),(960,980,560,M,2.1),(420,1560,520,O,4.0)]:
        x=cx+50*math.sin(t*0.45+ph); y=cy+40*math.cos(t*0.35+ph)
        ctx.set_source(rad(x,y,0,r,[(0,col,0.09),(0.6,col,0.03),(1,col,0.0)])); ctx.paint()
def gtext(ctx,s,f,x,y,a=1.0,anchor='lt',sc=1.0):
    sf=txt(s,f,'#FFFFFF'); w,h=sf.get_width()*sc,sf.get_height()*sc
    if anchor[0]=='c': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    ctx.save(); ctx.translate(x-4*sc,y-4*sc); ctx.scale(sc,sc)
    ctx.set_source(G(0,0,sf.get_width(),sf.get_height()*0.6,a)); ctx.mask_surface(sf,0,0); ctx.restore(); return w
def burst(ctx,cx,cy,r,rot=0,a=1.0):
    ctx.save(); ctx.translate(cx,cy); ctx.rotate(rot)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(r*0.2)
    for k in range(12):
        an=k*math.pi/6; l=r*(1.0 if k%2==0 else 0.78)
        ctx.move_to(math.cos(an)*r*0.16,math.sin(an)*r*0.16); ctx.line_to(math.cos(an)*l,math.sin(an)*l)
    ctx.set_source(G(-r,-r,r,r,a)); ctx.stroke(); ctx.restore()
def tile(ctx,cx,cy,s,t,a=1.0,sc=1.0):
    if sc<=0.01 or a<=0.01: return
    ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc)
    draw_shadow(ctx,-s/2,-s/2,s,s,s*0.26,24,0.18,a); rr(ctx,-s/2,-s/2,s,s,s*0.26); fill(ctx,'#FFFFFF',a)
    rr(ctx,-s/2,-s/2,s,s,s*0.26); stroke(ctx,'#EFE7F8',3,a)
    burst(ctx,0,0,s*0.32,t*0.6,a); ctx.restore()
MASC=["..XXXXX..",".XXXXXXX.","XXoXXXoXX","XXXXXXXXX","XmXXXXXmX",".XX...XX.",".X.....X."]
def mascot(ctx,x,y,t,a=1.0,px=9):
    if a<=0.01: return
    hop=abs(math.sin(t*5))*8
    for j,row in enumerate(MASC):
        for i,ch in enumerate(row):
            if ch=='.': continue
            col={'X':V,'o':'#FFFFFF','m':O}[ch]
            if ch=='o' and int(t*1.3)%4==0 and (t*1.3)%1<0.15: col=V
            ctx.rectangle(x+i*px,y+j*px-hop,px,px); fill(ctx,col,a)
    for i in range(9):
        if MASC[3][i]=='X': ctx.rectangle(x+i*px,y+3*px-hop,px,px); fill(ctx,M,a*0.85)
def dpill(ctx,s,x,y,f=('MonoB',30),a=1.0,anchor='c',bg=INK,fg='#FFFFFF',sc=1.0):
    if a<=0.01: return
    w=tw(s,f)+48; h=f[1]+30
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc)
    x0=-w/2 if anchor=='c' else 0
    draw_shadow(ctx,x0,-h/2,w,h,h/2,16,0.16,a); rr(ctx,x0,-h/2,w,h,h/2); fill(ctx,bg,a)
    text(ctx,s,f,x0+24,0,fg,a,'lm'); ctx.restore(); return w
def gpill(ctx,s,x,y,f=('ExtraBold',34),a=1.0,sc=1.0):
    if a<=0.01: return
    w=tw(s,f)+56; h=f[1]+30
    ctx.save(); ctx.translate(x,y); ctx.scale(sc,sc)
    draw_shadow(ctx,-w/2,-h/2,w,h,h/2,16,0.18,a); rr(ctx,-w/2,-h/2,w,h,h/2); ctx.set_source(G(-w/2,0,w/2,0,a)); ctx.fill()
    text(ctx,s,f,0,0,'#FFFFFF',a,'cm'); ctx.restore()
def appear(t,t0,d=0.35): return spring(clamp((t-t0)/d))
def fade(t,t0,d=0.25): return clamp((t-t0)/d)
FAN=['s137','s138','s142','s143','s136']
def scene_hook(ctx,t,out=0.0):
    a0=1-out; dy=-out*260
    e=appear(t,0.0,0.3)
    text(ctx,'DID YOU KNOW',('Bold',26),W/2,182+dy,M,a0*min(1,e),'ct',track=6)
    _dw=tw('DID YOU KNOW',('Bold',26),6)/2+26; circle(ctx,W/2-_dw,197+dy,5); fill(ctx,O,a0*min(1,e)); circle(ctx,W/2+_dw,197+dy,5); fill(ctx,O,a0*min(1,e))
    lines=[['one','Claude','skill'],['can','make','unlimited'],['animated','reels?']]
    f=('Black',88); y=236+dy; idx=3
    for li,ln in enumerate(lines):
        ws=[tw(w,f) for w in ln]; tot=sum(ws)+22*(len(ln)-1); x=W/2-tot/2
        for w,wd in zip(ln,ws):
            t0=WT[idx][0]-0.08 if idx<len(WT) and WT[idx][3]==0 else 0; idx+=1
            p=appear(t,t0,0.3)
            if p<=0: text(ctx,w,f,x,y,'#E2DAEC',a0)
            if p>0:
                ctx.save(); ctx.translate(x+wd/2,y+50+(1-min(p,1))*24); ctx.scale(0.7+0.3*p); ctx.translate(-(x+wd/2),-(y+50))
                if w=='unlimited': gtext(ctx,w,f,x,y,a0*min(1,p))
                else: text(ctx,w,f,x,y,INK,a0*min(1,p))
                ctx.restore()
            x+=wd+22
        y+=106
    ty=700+dy; ts=0.15
    pd=appear(t,ts-0.1,0.35)
    if pd>0:
        x,y,w,h=150,ty-110,170,215
        ctx.save(); ctx.translate(x+w/2,y+h/2); ctx.rotate(math.radians(-6)); ctx.scale(pd); ctx.translate(-(x+w/2),-(y+h/2))
        draw_shadow(ctx,x,y,w,h,16,20,0.16,a0); rr(ctx,x,y,w,h,16); fill(ctx,'#FFFFFF',a0)
        ctx.move_to(x+w-44,y); ctx.line_to(x+w,y+44); ctx.line_to(x+w-44,y+44); ctx.close_path(); fill(ctx,'#EDE5F7',a0)
        for k in range(5): rr(ctx,x+24,y+60+k*22,(w-48)*(0.9 if k%2 else 0.6),9,4); fill(ctx,'#E4DCEE',a0)
        text(ctx,'.skill',('MonoB',30),x+w/2,y+h-40,V,a0,'ct')
        ctx.restore()
    pl=clamp((t-ts-0.2)/0.5)
    if pl>0:
        x0,x1=345,455; n=int(9*pl)
        for k in range(n): circle(ctx,x0+k*(x1-x0)/8,ty,4.5); fill(ctx,M,a0)
    pt=appear(t,ts+0.35,0.4)
    tile(ctx,560,ty,190,t,a0,pt)
    mascot(ctx,610,ty-148,t,a0*min(1,pt),8)
    tr=wt(0,'unlimited')
    pc=appear(t,tr-0.2,0.3)
    if pc>0:
        n=int(clamp((t-tr)/1.2)**1.6*99)
        s='reels: '+str(n)
        if t>wt(0,'reels',end=True)-0.1: s='reels: unlimited'
        ctx.save(); ctx.translate(690,ty); ctx.scale(pc)
        f2=('MonoB',32); w=tw(s,f2)+44
        draw_shadow(ctx,0,-32,w,64,18,16,0.16,a0); rr(ctx,0,-32,w,64,18); fill(ctx,INK,a0); text(ctx,s,f2,22,0,'#FFFFFF',a0,'lm')
        ctx.restore()
    tf=0.25
    for i,cid in enumerate(FAN):
        p=appear(t,tf+i*0.09,0.4)
        if p<=0: continue
        k=i-2; cx=W/2+k*172; cy=1110+abs(k)*30+dy*1.6+(1-min(p,1))*200
        card(ctx,cid,t-tf,cx,cy,230,409,k*7,0.6+0.4*p,a0*min(1,p),20)
CODE=[('import','V'),(' engine, worlds','I'),('spec = load("gpu.json")','I'),('for row in spec.rows:','M'),('    world.draw(row)','I'),('voice = tts("Puck")','O'),('render(1080, 1920, 30)','I'),('mix(voice, bed, sfx)','O'),('save("reel.mp4")','M')]
def term(ctx,t,x,y,w,h,a=1.0,prompt='',k=0,code_n=0,write=False):
    draw_shadow(ctx,x,y,w,h,28,30,0.24,a); rr(ctx,x,y,w,h,28); fill(ctx,'#17121F',a)
    rr(ctx,x,y,w,64,28); fill(ctx,'#221B2E',a); ctx.rectangle(x,y+36,w,28); fill(ctx,'#221B2E',a)
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+36+i*30,y+32,9); fill(ctx,c,a)
    text(ctx,'Claude Code',('SemiBold',26),x+w/2,y+32,'#C9C1D4',a,'cm')
    bx=x+28; by=y+90
    rr(ctx,bx,by,w-56,70,14); stroke(ctx,O,2,a); burst(ctx,bx+36,by+35,15,0,a)
    text(ctx,'Welcome to Claude Code',('Mono',26),bx+66,by+35,'#E9E3F2',a,'lm')
    py=by+120
    text(ctx,'>',('MonoB',30),bx,py,O,a,'lt')
    s=prompt[:k]; f=('Mono',29); maxw=w-110; lines=[]; cur=''
    for wd in s.split(' '):
        c=(cur+' '+wd).strip()
        if tw(c,f)>maxw and cur: lines.append(cur); cur=wd
        else: cur=c
    lines.append(cur)
    for i,l in enumerate(lines): text(ctx,l,f,bx+40,py+i*42,'#FFFFFF',a)
    if k<len(prompt) or not write:
        if int(t*3)%2==0:
            cx=bx+40+tw(lines[-1],f)+4; rr(ctx,cx,py+(len(lines)-1)*42,14,34,2); fill(ctx,M,a)
    if write:
        yy=py+len(lines)*42+30
        circle(ctx,bx+10,yy+16,8); fill(ctx,'#28C840',a)
        text(ctx,'Write(',('MonoB',28),bx+30,yy,'#FFFFFF',a); text(ctx,'reel.py',('MonoB',28),bx+30+tw('Write(',('MonoB',28)),yy,O,a)
        text(ctx,')',('MonoB',28),bx+30+tw('Write(reel.py',('MonoB',28)),yy,'#FFFFFF',a)
        cm={'V':'#B794F6','I':'#E9E3F2','M':'#F472B6','O':'#FDBA74'}
        for i in range(min(code_n,len(CODE))):
            s2,c=CODE[i]; ly=yy+52+i*40
            text(ctx,f'{i+1:>2}',('Mono',24),bx+20,ly+3,'#6E6580',a)
            text(ctx,s2,('Mono',26),bx+64,ly,cm[c],a)
def scene_term(ctx,t,out=0.0):
    t1=st(1); e=appear(t,t1-0.05,0.5)
    if e<=0: return
    x,y,w,h=70,300,700,880
    yy=y+(1-min(e,1))*900; a=1-out
    prompt='make a reel about 20 free repos to run AI on your GPU'
    tp0=wt(2,'topic')-0.4; k=int(clamp((t-tp0)/1.5)*len(prompt)) if t>tp0 else 0
    tw0=wt(2,'writes')-0.1; write=t>tw0
    cn=int(clamp((t-tw0)/1.3)*len(CODE)) if write else 0
    ctx.save(); ctx.translate(0,yy-y); term(ctx,t,x,y,w,h,a,prompt,k,cn,write); ctx.restore()
    pi=appear(t,tp0,0.35)
    gpill(ctx,'one topic',300,250+(yy-y),('ExtraBold',32),a*min(1,pi),pi)
    mascot(ctx,690,198+(yy-y),t,a*min(1,e),8)
    tr=wt(2,'whole')-0.15; pr=appear(t,tr,0.45)
    if pr>0:
        card(ctx,'big145',t-tr,820,820,330,587,5,0.5+0.5*pr,a*min(1,pr),22)
        gpill(ctx,'the whole reel',820,470,('ExtraBold',32),a*min(1,pr),pr)
def scene_code(ctx,t,out=0.0):
    t3=st(3); e=appear(t,t3,0.45)
    if e<=0: return
    a=1-out; x,y,w,h=150,330,780,860
    ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.8+0.2*e); ctx.translate(-W/2,-(y+h/2))
    draw_shadow(ctx,x,y,w,h,30,30,0.2,a*min(1,e)); rr(ctx,x-6,y-6,w+12,h+12,34); fill(ctx,'#FFFFFF',a*min(1,e))
    ctx.save(); rr(ctx,x,y,w,h,30); ctx.clip()
    s=clipsurf('big144',t-t3,w,h); blit(ctx,s,x,y,a*min(1,e))
    tc=wt(3,'Code.')-0.1; pc=ease(clamp((t-tc)/0.45))
    if pc>0:
        cx=x+w-(w*0.5)*pc
        ctx.rectangle(cx,y,w*0.5+2,h); fill(ctx,'#17121F',0.94*a)
        cm={'V':'#B794F6','I':'#E9E3F2','M':'#F472B6','O':'#FDBA74'}
        for i,(s2,c) in enumerate(CODE*2): text(ctx,s2[:18],('Mono',22),cx+24,y+120+i*40,cm[c],a*0.9)
    ctx.restore()
    bx,by=x+30,y+40
    tf=wt(3,'Code.')-0.2; fl=clamp((t-tf)/0.35)
    sx=abs(math.cos(fl*math.pi)); front=fl<0.5
    lab='video AI' if front else '</> code'
    f=('MonoB',30) if not front else ('ExtraBold',30); bw=tw(lab,f)+44
    ctx.save(); ctx.translate(bx+bw/2,by+30); ctx.scale(max(sx,0.02),1)
    rr(ctx,-bw/2,-30,bw,60,16); fill(ctx,M if front else INK,a)
    text(ctx,lab,f,0,0,'#FFFFFF' if front else O,a,'cm')
    if front: strike(ctx,-bw/2+10,0,bw/2-10,clamp((t-wt(3,'AI.')-0.05)/0.25),'#FFFFFF',5,a)
    ctx.restore(); ctx.restore()
    tz=wt(3,'zero')-0.15; pz=appear(t,tz,0.4)
    if pz>0:
        px,py,pw,ph=W/2-300,1250,600,96
        ctx.save(); ctx.translate(W/2,py+ph/2); ctx.scale(pz); ctx.translate(-W/2,-(py+ph/2))
        draw_shadow(ctx,px,py,pw,ph,24,20,0.16,a); rr(ctx,px,py,pw,ph,24); fill(ctx,'#FFFFFF',a)
        text(ctx,'video credits used',('Bold',32),px+34,py+ph/2,INK,a,'lm')
        rr(ctx,px+370,py+ph/2-5,120,10,5); fill(ctx,'#EEE8F5',a)
        rr(ctx,px+pw-84,py+16,62,64,14); stroke(ctx,'#DDD3EA',3,a)
        text(ctx,'0',('Black',44),px+pw-53,py+ph/2,INK,a,'cm')
        ctx.restore()
STY=[('big141','a snake game'),('big144','a rocket launch'),('big140','a vault that cracks open'),('big145','a keyboard that types')]
FAN2=['s137','s138','s142','s143','s139','s133']
def scene_styles(ctx,t,out=0.0):
    t4=st(4); a=1-out
    if t<st(5):
        for i,cid in enumerate(FAN2):
            p=appear(t,t4+i*0.07,0.45)
            if p<=0: continue
            k=i-2.5; an=k*13
            cx=W/2+math.sin(math.radians(an))*560*min(p,1.05); cy=1250-math.cos(math.radians(an))*560*min(p,1.05)+120
            card(ctx,cid,t-t4,cx,cy,250,444,an*0.9,0.5+0.5*p,a*min(1,p),20)
        gpill(ctx,'any style',W/2,1260,('ExtraBold',40),a*min(1,appear(t,t4+0.2)),appear(t,t4+0.2))
        return
    for j,(cid,lab) in enumerate(STY):
        s0=st(5+j); s1=st(6+j) if j<3 else st(9)
        if t<s0-0.01: continue
        p=ease(clamp((t-s0)/0.35))
        if t<s1:
            cx=W/2+(1-p)*700; rot=(1-p)*12
            card(ctx,cid,t-s0,cx,840,560,996,rot,1.0,a,30)
            gpill(ctx,lab,W/2,250,('ExtraBold',40),a*min(1,p),0.7+0.3*appear(t,s0,0.4))
        else:
            q=ease(clamp((t-s1)/0.35))
            if q<1 and j<3: card(ctx,cid,t-s0,W/2-q*620,840+q*80,560,996,-q*14,1-0.3*q,a*(1-q),30)
def scene_same(ctx,t,out=0.0):
    t9=st(9); a=1-out; q=ease(clamp((t-t9)/0.45))
    for j,(cid,lab) in enumerate(STY):
        ang=math.radians(-60+j*40); r0=480
        sx=W/2+math.sin(ang)*r0*(1-q); sy=800-math.cos(ang)*r0*0.6*(1-q)
        card(ctx,cid,t,sx,sy+60,300,533,(j-1.5)*10*(1-q),(1-q)*0.9+0.05,a*(1-q*0.9),22)
    pt=appear(t,t9+0.3,0.4)
    tile(ctx,W/2,820,300,t,a,pt)
    mascot(ctx,W/2+110,600,t,a*min(1,pt),10)
    pp=appear(t,wt(9,'every')-0.1,0.35)
    dpill(ctx,'same .skill · every time',W/2,1070,('MonoB',34),a*min(1,pp),sc=pp)
_WAV=None
def wav_env():
    global _WAV
    if _WAV is None:
        import soundfile as sf
        v,sr=sf.read(f'{WORK}/{NAME}_vo.wav')
        if v.ndim>1: v=v.mean(1)
        n=int(len(v)/sr*12); e=[float(np.abs(v[int(i*sr/12):int((i+1)*sr/12)]).max()) for i in range(n)]
        m=max(e) or 1; _WAV=[x/m for x in e]
    return _WAV
def scene_editor(ctx,t,out=0.0):
    t10=st(10); e=appear(t,t10,0.5)
    if e<=0: return
    a=(1-out)*min(1,e); x,y,w,h=50,250,980,1080
    ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.86+0.14*e); ctx.translate(-W/2,-(y+h/2))
    draw_shadow(ctx,x,y,w,h,28,34,0.2,a); rr(ctx,x,y,w,h,28); fill(ctx,'#FFFFFF',a); rr(ctx,x,y,w,h,28); stroke(ctx,'#ECE4F6',2,a)
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+34+i*28,y+32,8); fill(ctx,c,a)
    text(ctx,'reel.py  ·  timeline',('SemiBold',24),x+w/2,y+32,MUTED,a,'cm')
    ctx.move_to(x,y+62); ctx.line_to(x+w,y+62); stroke(ctx,'#F0EAF6',2,a)
    pw,ph=270,480; px,py=x+w/2-pw/2-150,y+90
    rr(ctx,px-14,py-14,pw+28,ph+28,22); fill(ctx,'#17121F',a)
    ctx.save(); rr(ctx,px,py,pw,ph,14); ctx.clip(); ctx.translate(px,py); ctx.scale(pw/W)
    bgdraw(ctx,t); scene_hook(ctx,(t-t10)%3.6+0.5); ctx.restore()
    rx=px+pw+60
    for i,(k,v) in enumerate([('voice','Puck'),('music','chill bed'),('fps','30'),('size','1080x1920'),('credits','0')]):
        yy=py+20+i*90
        text(ctx,k,('Medium',24),rx,yy,MUTED,a); text(ctx,v,('ExtraBold',32),rx,yy+30,INK if k!='credits' else GREEN,a)
    ty=py+ph+60; tx0=x+130; tx1=x+w-40; tl=tx1-tx0
    for i in range(11):
        xx=tx0+i*tl/10; ctx.move_to(xx,ty-26); ctx.line_to(xx,ty-14); stroke(ctx,'#D5CBE3',2,a)
        text(ctx,f'0:{i*4:02d}',('Medium',18),xx,ty-50,MUTED,a,'ct')
    tracks=['TEXT','ANIM','VOICE','MUSIC','SFX']; th=62
    hl={'TEXT':wt(11,'word'),'ANIM':wt(11,'animation'),'SFX':wt(11,'sound')}
    env=wav_env(); tot=DUR
    for r,nm in enumerate(tracks):
        yy=ty+r*(th+14); on=nm in hl and t>=hl[nm]-0.1
        text(ctx,nm,('Bold',20),x+30,yy+th/2,V if on else MUTED,a,'lm')
        rr(ctx,tx0,yy,tl,th,12); fill(ctx,'#F6F2FB',a)
        if on: rr(ctx,tx0-4,yy-4,tl+8,th+8,14); ctx.set_source(G(tx0,0,tx1,0,a)); ctx.set_line_width(4); ctx.stroke()
        if nm=='TEXT':
            for k,(a0,b0) in enumerate(S[:-1]):
                xa=tx0+a0/tot*tl; xb=tx0+b0/tot*tl; rr(ctx,xa+1,yy+12,max(xb-xa-3,4),th-24,8); ctx.set_source(G(xa,0,xb,0,a*(1 if on else 0.55))); ctx.fill()
        elif nm=='ANIM':
            pk=appear(t,hl['ANIM']-0.1,0.4)
            for k in range(24):
                xx=tx0+(k+0.5)*tl/24; s=9*(1 if not on else 0.8+0.6*pk)
                ctx.save(); ctx.translate(xx,yy+th/2); ctx.rotate(math.pi/4); ctx.rectangle(-s,-s,2*s,2*s); ctx.restore(); fill(ctx,M if on else '#CDBFE0',a)
        elif nm=='VOICE':
            for k in range(0,len(env),2):
                xx=tx0+k/12/tot*tl
                if xx>tx1: break
                hh=max(2,env[k]*(th-14)); ctx.rectangle(xx,yy+th/2-hh/2,2.6,hh); ctx.set_source(G(tx0,0,tx1,0,a)); ctx.fill()
        elif nm=='MUSIC':
            for k in range(160):
                xx=tx0+k*tl/160; hh=8+10*abs(math.sin(k*0.7))+6*abs(math.sin(k*0.23)); ctx.rectangle(xx,yy+th/2-hh/2,3,hh); fill(ctx,'#C4B5FD',a)
        elif nm=='SFX':
            for k in range(30):
                xx=tx0+(k*0.033+0.01)*tl; circle(ctx,xx,yy+th/2,6); fill(ctx,O if on else '#E7C7A9',a)
    phx=tx0+clamp(t/tot)*tl
    ctx.move_to(phx,ty-30); ctx.line_to(phx,ty+5*(th+14)); stroke(ctx,M,3,a)
    ctx.move_to(phx-9,ty-34); ctx.line_to(phx+9,ty-34); ctx.line_to(phx,ty-22); ctx.close_path(); fill(ctx,M,a)
    sy=ty+4*(th+14)
    for k,(lab,dx) in enumerate([('pop',0.18),('whoosh',0.46),('ding',0.74)]):
        p=appear(t,hl['SFX']+k*0.12,0.35)
        if p>0: dpill(ctx,lab,tx0+dx*tl,sy-28,('Bold',24),a*min(1,p),bg=O,sc=p)
    for k,(lab,tr,dx) in enumerate([('every word','TEXT',0.2),('every animation','ANIM',0.55)]):
        p=appear(t,hl[tr]-0.05,0.35)
        if p>0: dpill(ctx,lab,tx0+dx*tl,ty+tracks.index(tr)*(th+14)-26,('Bold',24),a*min(1,p),bg=V,sc=p)
    ctx.restore()
    pm=appear(t,wt(10,'Claude')-0.1,0.4)
    dpill(ctx,'render local · 0 video credits',W/2,1372,('MonoB',28),(1-out)*min(1,pm),sc=pm)
    mascot(ctx,x+w-120,y-50,t,(1-out)*min(1,e),8)
def scene_grid(ctx,t,out=0.0,dim=0.0):
    t12=st(12); e=appear(t,t12,0.4)
    if e<=0: return
    a=(1-out); cols,rows=8,5; tw_,th_=100,178; gx,gy=10,12
    x0=W/2-(cols*tw_+(cols-1)*gx)/2; y0=448
    gd=max(0.8,(S[12][1]-S[12][0])*0.85)
    nshow=int(clamp((t-t12-0.1)/gd)*38+0.999) if t>t12 else 0
    for i in range(min(38,nshow)):
        c,r=i%cols,i//cols; cx=x0+c*(tw_+gx)+tw_/2; cy=y0+r*(th_+gy)+th_/2
        p=appear(t,t12+0.1+i*(gd/38),0.3)
        card(ctx,f'th{108+i}',0,cx,cy,tw_,th_,0,p,a*min(1,p)*(1-dim*0.8),10)
    n=min(38,nshow)
    text(ctx,str(n),('Black',150),W/2-40,200,INK,a*min(1,e)*(1-dim),'rt')
    gtext(ctx,'reels',('Black',96),W/2-10,240,a*min(1,e)*(1-dim))
    pd=appear(t,wt(12,'days')-0.2,0.35)
    gpill(ctx,'in 7 days',W/2,404,('ExtraBold',30),a*min(1,pd)*(1-dim),pd)
FREE=[('Voice','Gemini TTS, free tier','voice'),('Music','CC0 beds from Openverse','music'),('Render','Python, Cairo, FFmpeg','renders')]
def icon(ctx,kind,cx,cy,a):
    circle(ctx,cx,cy,44); ctx.set_source(G(cx-44,cy-44,cx+44,cy+44,a)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind=='Voice':
        rr(ctx,cx-11,cy-24,22,34,11); fill(ctx,'#FFFFFF',a)
        ctx.new_path(); ctx.arc(cx,cy-2,20,0.15*math.pi,0.85*math.pi); stroke(ctx,'#FFFFFF',4,a)
        ctx.move_to(cx,cy+18); ctx.line_to(cx,cy+26); stroke(ctx,'#FFFFFF',4,a)
    elif kind=='Music':
        circle(ctx,cx-8,cy+14,9); fill(ctx,'#FFFFFF',a); circle(ctx,cx+16,cy+8,9); fill(ctx,'#FFFFFF',a)
        ctx.move_to(cx,cy+14); ctx.line_to(cx,cy-22); ctx.line_to(cx+24,cy-28); ctx.line_to(cx+24,cy+8); stroke(ctx,'#FFFFFF',5,a)
    else: text(ctx,'</>',('MonoB',30),cx,cy,'#FFFFFF',a,'cm')
def scene_free(ctx,t,out=0.0):
    t13=st(13)
    if t<t13-0.1: return
    a=1-out
    for i,(tt,sub,key) in enumerate(FREE):
        p=appear(t,wt(13,key)-0.15,0.4)
        if p<=0: continue
        x,y,w,h=110,400+i*250,860,210
        ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.7+0.3*p); ctx.translate(-W/2,-(y+h/2))
        aa=a*min(1,p)
        draw_shadow(ctx,x,y,w,h,34,26,0.18,aa); rr(ctx,x,y,w,h,34); fill(ctx,'#FFFFFF',aa); rr(ctx,x,y,w,h,34); stroke(ctx,'#ECE4F6',2,aa)
        icon(ctx,tt,x+90,y+h/2,aa)
        text(ctx,tt,('Black',52),x+165,y+52,INK,aa); text(ctx,sub,('SemiBold',28),x+167,y+122,MUTED,aa)
        gtext(ctx,'$0',('Black',64),x+w-170,y+h/2,aa,'lm')
        check(ctx,x+w-50,y+h/2,24,GREEN,aa,clamp((t-wt(13,key)-0.1)/0.35))
        ctx.restore()
def cta(ctx,u):
    e=spring(clamp((u-0.05)/0.45))
    if e>0: text(ctx,'Want every free tool behind it?',('ExtraBold',52),W/2,250+(1-e)*30,INK,min(1,e),'ct')
    ctx.save(); ctx.rectangle(0,330,W,H); ctx.clip(); ctakw.kw_scene(ctx,u,KW,0,NAME); ctx.restore()
    te,tp,td=ctakw.timeline(KW); pm=appear(u,td+0.4,0.4)
    mascot(ctx,860,1240,u,min(1,pm),10)
_ORIG_TEXT=ctakw.text
def _tx(ctx,s,*a,**k):
    if s=='Here are all 0 links': s='Every free tool, step by step'
    return _ORIG_TEXT(ctx,s,*a,**k)
ctakw.text=_tx
_ORIG_TW=ctakw.tw
ctakw.tw=lambda s,f,track=0: _ORIG_TW('Every free tool, step by step' if s=='Here are all 0 links' else s,f,track)
T_CTA=S[14][0]-0.15
def draw(ctx,t):
    bgdraw(ctx,t)
    if t>=T_CTA:
        cta(ctx,t-T_CTA); handle(ctx); return
    if t<st(1)+0.6:
        o=ease(clamp((t-st(1)+0.1)/0.5)); scene_hook(ctx,t,o)
    if st(1)-0.1<=t<st(3)+0.4:
        o=ease(clamp((t-st(3)+0.05)/0.4)); scene_term(ctx,t,o)
    if st(3)<=t<st(4)+0.35:
        o=ease(clamp((t-st(4)+0.05)/0.35)); scene_code(ctx,t,o)
    if st(4)<=t<st(9)+0.05: scene_styles(ctx,t)
    if st(9)<=t<st(10)+0.4:
        o=ease(clamp((t-st(10)+0.05)/0.4)); scene_same(ctx,t,o)
    if st(10)<=t<st(12)+0.4:
        o=ease(clamp((t-st(12)+0.05)/0.4)); scene_editor(ctx,t,o)
    if st(12)<=t<T_CTA:
        d=ease(clamp((t-st(13)+0.1)/0.4)); o=ease(clamp((t-T_CTA+0.3)/0.3))
        scene_grid(ctx,t,o,d); scene_free(ctx,t,o)
    CAP.draw(ctx,t); handle(ctx)
EV=[(0.0,sfx_pop(700,500,0.08,0.14))]
w0=[a for a,b,w,s in WT if s==0]
EV+=[(x,sfx_tick(0.07)) for x in w0[:9]]
EV+=[(0.15,sfx_pop(900,600,0.08,0.16)),(0.5,sfx_pop(1100,800,0.07,0.15)),(wt(0,'unlimited'),sfx_whoosh(0.4,0.12))]
EV+=[(0.25+i*0.09,sfx_pop(800+i*80,600,0.07,0.13)) for i in range(5)]
EV+=[(st(1),sfx_whoosh(0.5,0.18))]
EV+=[(wt(2,'topic')-0.4,sfx_type(18,0.08,0.07))]
EV+=[(wt(2,'writes')-0.1,sfx_type(12,0.1,0.06)),(wt(2,'whole')-0.15,sfx_pop(1000,700,0.08,0.18))]
EV+=[(st(3),sfx_whoosh(0.45,0.15)),(wt(3,'AI.'),sfx_tick(0.12)),(wt(3,'Code.')-0.1,sfx_whoosh(0.3,0.12)),(wt(3,'zero')-0.15,sfx_ding(0.12))]
EV+=[(st(4)+i*0.07,sfx_pop(700+i*90,500,0.07,0.12)) for i in range(6)]
EV+=[(st(5+j),sfx_whoosh(0.35,0.16)) for j in range(4)]
EV+=[(st(9),sfx_whoosh(0.45,0.16)),(st(9)+0.35,sfx_thud(0.25)),(wt(9,'every')-0.1,sfx_pop(1000,700,0.08,0.15))]
EV+=[(st(10),sfx_whoosh(0.5,0.16)),(wt(10,'Claude')-0.1,sfx_ding(0.12))]
EV+=[(wt(11,'word')-0.1,sfx_pop(900,600,0.07,0.15)),(wt(11,'animation')-0.1,sfx_pop(1000,700,0.07,0.15))]
EV+=[(wt(11,'sound')+k*0.12,sfx_pop(1200,900,0.06,0.14)) for k in range(3)]
EV+=[(st(12),sfx_whoosh(0.4,0.14))]
gd=max(0.8,(S[12][1]-S[12][0])*0.85)
EV+=[(st(12)+0.1+i*gd/38,sfx_tick(0.06)) for i in range(0,38,2)]
EV+=[(wt(12,'days')-0.2,sfx_ding(0.10))]
EV+=[(wt(13,k)-0.15,sfx_pop(900,600,0.08,0.16)) for _,_,k in FREE]
EV+=[(wt(13,k)+0.1,sfx_tick(0.1)) for _,_,k in FREE]
EV+=ctakw.events(KW,T_CTA)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[still(draw,t,'/tmp/x.jpg',0.3) for t in ts]
        S2=Image.new('RGB',(ims[0].width*min(len(ims),8),ims[0].height*((len(ims)+7)//8)),'white')
        for i,im in enumerate(ims): S2.paste(im,((i%8)*im.width,(i//8)*im.height))
        S2.save(sys.argv[3],quality=80)
    else:
        a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else None
        out=f'{WORK}/{NAME}_v.mp4' if b is None and a==0 else f'{WORK}/{NAME}_v_{a}.mp4'
        render(draw,DUR,out,a,b)
        if b is None and a==0: mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav')
        print('dur',DUR)
