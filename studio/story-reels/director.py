import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dhead import *
from dhead import _S
GRID=['stained-glass','shadow-puppet','cel-anime-80s','neon-tubes','papercut-red','blueprint','lowpoly-island','silent-film','art-deco','manga-panels','ink-wash','woodcut']
NICE={'stained-glass':'Stained Glass','shadow-puppet':'Shadow Puppet','cel-anime-80s':'80s Cel Anime','neon-tubes':'Neon Tubes','papercut-red':'Red Papercut','blueprint':'Blueprint','lowpoly-island':'Low-Poly Island','silent-film':'Silent Film','art-deco':'Art Deco','manga-panels':'Manga Panels','ink-wash':'Ink Wash','woodcut':'Woodcut'}
def C(s,k=1): return f'{s}_{k}'
def lcard(ctx,cid,u,cx,cy,w,rot=0,sc=1.0,a=1.0,r=18): card(ctx,cid,u,cx,cy,w,w*9/16,rot,sc,a,r)
def credit(ctx,a=1.0):
    text(ctx,'films: Lemo-Opuscar by Lemomo (LemoLab) · CC BY 4.0 · trimmed, muted',('Medium',20),W/2,1545,MUTED,a*0.9,'ct')
def scene_hook(ctx,t,out=0.0):
    a0=1-out; dy=-out*200
    e=appear(t,0.0,0.3)
    text(ctx,'DID YOU KNOW',('Bold',26),W/2,150+dy,M,a0*min(1,e),'ct',track=6)
    _dw=tw('DID YOU KNOW',('Bold',26),6)/2+26
    for sx in (-1,1): circle(ctx,W/2+sx*_dw,165+dy,5); fill(ctx,O,a0*min(1,e))
    lines=[['one','free','Claude','plugin'],['can','direct','a','film'],['in','99','styles?']]
    f=('Black',80); y=196+dy
    w0=[w for w in WT if w[3]==0]; used=set()
    for ln in lines:
        ws=[tw(w,f) for w in ln]; tot=sum(ws)+20*(len(ln)-1); x=W/2-tot/2
        for w,wd in zip(ln,ws):
            t0=0
            for j,(a,b,sw,si) in enumerate(w0):
                if j in used: continue
                key=sw.strip('?.,').lower(); ww=w.strip('?').lower()
                if key==ww or (ww=='99' and key.startswith('ninety')) or (ww=='styles' and key.startswith('styles')):
                    t0=a; used.add(j); break
            p=appear(t,t0-0.06,0.3)
            if p<=0: text(ctx,w,f,x,y,'#E2DAEC',a0)
            else:
                ctx.save(); ctx.translate(x+wd/2,y+46+(1-min(p,1))*20); ctx.scale(0.7+0.3*p); ctx.translate(-(x+wd/2),-(y+46))
                if w in ('99','styles?'): gtext(ctx,w,f,x,y,a0*min(1,p))
                else: text(ctx,w,f,x,y,INK,a0*min(1,p))
                ctx.restore()
            x+=wd+20
        y+=96
    tc=wt(0,'ninety')
    n=12 if t<tc-0.1 else 12+int(clamp((t-tc)/0.9)**1.4*87)
    dpill(ctx,f'styles: {n}',W/2,530+dy,('MonoB',30),a0*min(1,appear(t,0.2,0.3)))
    cw,ch,g=300,169,14; x0=W/2-(3*cw+2*g)/2; y0=590+dy*1.4
    for i,s in enumerate(GRID):
        c,r=i%3,i//3; cx=x0+c*(cw+g)+cw/2; cy=y0+r*(ch+g)+ch/2
        p=appear(t,0.05+i*0.06,0.35)
        if p>0: card(ctx,C(s),t,cx,cy,cw,ch,0,0.5+0.5*p,a0*min(1,p),14)
    if a0>0.02: credit(ctx,a0)
def scene_render(ctx,t,out=0.0):
    t1=st(1); e=appear(t,t1,0.45)
    if e<=0: return
    a=(1-out)*min(1,e)
    lcard(ctx,C('stained-glass',2),t-t1,W/2,470,940,0,0.85+0.15*e,a,24)
    x,y,w,h=90,780,900,420
    yy=y+(1-min(e,1))*300
    draw_shadow(ctx,x,yy,w,h,26,26,0.22,a); rr(ctx,x,yy,w,h,26); fill(ctx,'#17121F',a)
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+34+i*28,yy+32,8); fill(ctx,c,a)
    text(ctx,'build.sh',('SemiBold',24),x+w/2,yy+32,'#C9C1D4',a,'cm')
    f=('Mono',30); lx=x+36; ly=yy+84
    text(ctx,'$ ./build.sh',f,lx,ly,'#FFFFFF',a)
    n=int(clamp((t-t1-0.2)/1.8)*1440)
    text(ctx,'drawing frame',f,lx,ly+56,'#B794F6',a); text(ctx,f'{n:04d} / 1440',('MonoB',30),lx+260,ly+56,'#FDBA74',a)
    rr(ctx,lx,ly+112,w-72,14,7); fill(ctx,'#2B2338',a); rr(ctx,lx,ly+112,max(14,(w-72)*n/1440),14,7); ctx.set_source(G(lx,0,lx+w,0,a)); ctx.fill()
    tv=wt(1,'video')-0.1
    if t>tv:
        text(ctx,'video model:',f,lx,ly+160,'#E9E3F2',a)
        pn=appear(t,tv+0.2,0.3); dpill(ctx,'none',lx+300,ly+178,('MonoB',30),a*min(1,pn),'l',bg=GREEN,sc=pn)
    tm=wt(1,'model',end=True)
    if t>tm: text(ctx,'source: canvas + WebGL',f,lx,ly+232,'#8F86A0',a*fade(t,tm))
    credit(ctx,a)
_AV={}
def avatar_s(sz):
    if sz not in _AV:
        im=Image.open(f'{AVD}/lemomo-ai.png').convert('RGBA').resize((sz*2,sz*2),Image.LANCZOS)
        bg=Image.new('RGBA',im.size,'#FFFFFF'); bg.alpha_composite(im); im=bg
        m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((0,0,im.width-1,im.height-1),fill=255); im.putalpha(m)
        _AV[sz]=surf_from_pil(im.resize((sz,sz),Image.LANCZOS))
    return _AV[sz]
def scene_repo(ctx,t,out=0.0):
    t2=st(2); e=appear(t,t2,0.45)
    if e<=0: return
    a=(1-out)*min(1,e)
    x,y,w,h=80,560,920,560
    ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.8+0.2*e); ctx.translate(-W/2,-(y+h/2))
    draw_shadow(ctx,x,y,w,h,32,30,0.2,a); rr(ctx,x,y,w,h,32); fill(ctx,'#FFFFFF',a); rr(ctx,x,y,w,h,32); stroke(ctx,'#ECE4F6',2,a)
    try: blit(ctx,avatar_s(120),x+50,y+50,a)
    except Exception: circle(ctx,x+110,y+110,60); ctx.set_source(G(x+50,y+50,x+170,y+170,a)); ctx.fill()
    text(ctx,'lemomo-ai /',('SemiBold',36),x+200,y+62,MUTED,a); text(ctx,'lemo-opuscar',('Black',58),x+200,y+108,INK,a)
    text(ctx,'Film styles made in code for Claude Code.',('Medium',32),x+50,y+222,'#5C5470',a)
    text(ctx,'99 ready to use, plus your own.',('Medium',32),x+50,y+266,'#5C5470',a)
    star(ctx,x+80,y+380,30,O,a)
    odometer(ctx,25116,clamp((t-t2-0.15)/1.1),x+130,y+340,('Black',76),INK,a)
    text(ctx,'stars',('Bold',34),x+520,y+370,MUTED,a)
    cx=x+50
    for i,tg in enumerate(['claude-code-plugin','canvas','webgl','ffmpeg','text-to-speech']):
        p=appear(t,t2+0.4+i*0.08,0.3); ww=tw(tg,('SemiBold',24))+32
        if cx+ww>x+w-40: break
        if p>0: rr(ctx,cx,y+470,ww,44,22); fill(ctx,'#F1EBFA',a*min(1,p)); text(ctx,tg,('SemiBold',24),cx+16,y+492,V,a*min(1,p),'lm')
        cx+=ww+12
    ctx.restore()
    mascot(ctx,x+w-120,y-60,t,a,8)
FILES=[('TREATMENT.md','the story','story'),('shot list','every camera move','shot'),('cue map','music cues','music'),('frames/','0001 to 1440','frame')]
def scene_term(ctx,t,out=0.0):
    t3=st(3); e=appear(t,t3,0.45)
    if e<=0: return
    a=1-out
    x,y,w,h=70,300,940,1060
    yy=y+(1-min(e,1))*900
    ctx.save(); ctx.translate(0,yy-y)
    draw_shadow(ctx,x,y,w,h,28,30,0.24,a); rr(ctx,x,y,w,h,28); fill(ctx,'#17121F',a)
    rr(ctx,x,y,w,64,28); fill(ctx,'#221B2E',a); ctx.rectangle(x,y+36,w,28); fill(ctx,'#221B2E',a)
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+36+i*30,y+32,9); fill(ctx,c,a)
    text(ctx,'Claude Code',('SemiBold',26),x+w/2,y+32,'#C9C1D4',a,'cm')
    bx=x+34; by=y+100
    full='make a 40 s film | style: stained-glass | topic: a lighthouse keeper\'s last night'
    tp=wt(3,'style')-0.3; k=int(clamp((t-tp)/1.6)*len(full)) if t>tp else 0
    s=full[:k].split(' | ')
    text(ctx,'>',('MonoB',32),bx,by,O,a)
    for i,l in enumerate(s): text(ctx,l,('Mono',31),bx+40,by+i*48,'#FFFFFF',a)
    if int(t*3)%2==0 and k<len(full):
        cx=bx+40+tw(s[-1],('Mono',31))+4; rr(ctx,cx,by+(len(s)-1)*48,14,36,2); fill(ctx,M,a)
    gy=by+190
    for i,(fn,sub,key) in enumerate(FILES):
        tk=wt(4,key)-0.1; p=appear(t,tk,0.35)
        if p<=0: continue
        ry=gy+i*118
        ctx.save(); ctx.translate(0,(1-min(p,1))*30)
        rr(ctx,bx,ry,w-68,96,18); fill(ctx,'#221B2E',a*min(1,p))
        check(ctx,bx+48,ry+48,24,GREEN,a*min(1,p),clamp((t-tk-0.1)/0.3))
        text(ctx,fn,('MonoB',34),bx+96,ry+30,'#FFFFFF',a*min(1,p)); text(ctx,sub,('Medium',26),bx+w-110,ry+48,'#A79DB6',a*min(1,p),'rm')
        ctx.restore()
    tf=wt(4,'code')-0.15; pf=appear(t,tf,0.4)
    if pf>0:
        ry=gy+4*118+20
        ctx.save(); ctx.translate(W/2,ry+60); ctx.scale(max(pf,0.01)); ctx.translate(-W/2,-(ry+60))
        rr(ctx,bx,ry,w-68,120,22); ctx.set_source(G(bx,0,bx+w,0,a)); ctx.fill()
        text(ctx,'film.mp4',('Black',48),bx+40,ry+60,'#FFFFFF',a,'lm'); text(ctx,'every frame in code',('Bold',28),bx+w-110,ry+60,'#FFFFFF',a,'rm')
        ctx.restore()
    ctx.restore()
SW=['stained-glass','shadow-puppet','cel-anime-80s','neon-tubes','papercut-red']
def scene_styles(ctx,t,out=0.0):
    a=1-out
    for j,s in enumerate(SW):
        s0=st(5+j); s1=st(6+j)
        if t<s0-0.01: continue
        p=ease(clamp((t-s0)/0.32))
        if t<s1:
            for q in range(min(j,3)):
                lcard(ctx,C(SW[j-1-q],2),t,W/2+(q+1)*18,820-(q+1)*40,1000,(q+1)*-3,0.92-0.04*q,a*0.5,22)
            lcard(ctx,C(s),t-s0,W/2+(1-p)*900,820,1000,(1-p)*8,1.0,a,24)
            gpill(ctx,NICE[s],W/2,430,('ExtraBold',44),a*min(1,p),0.7+0.3*appear(t,s0,0.4))
            dpill(ctx,f'{j+1} / 99',W/2,1180,('MonoB',30),a*min(1,p))
        elif j==4:
            q=ease(clamp((t-s1)/0.35)); lcard(ctx,C(s),t-s0,W/2,820-q*250,1000,0,1-0.4*q,a*(1-q),24)
    credit(ctx,a)
RULES=[('palette','color'),('camera','camera'),('sound palette','sound'),('native moves',None)]
FAN=['blueprint','lowpoly-island','silent-film','art-deco','manga-panels','ink-wash','woodcut']
def scene_rules(ctx,t,out=0.0):
    t10=st(10); a=1-out
    for i,s in enumerate(FAN):
        p=appear(t,t10+i*0.06,0.4)
        if p<=0: continue
        k=i-3; an=k*11
        cx=W/2+math.sin(math.radians(an))*900*min(p,1); cy=1450-math.cos(math.radians(an))*900*min(p,1)
        lcard(ctx,C(s,2),t-t10,cx,cy,360,an*0.8,0.6+0.4*p,a*min(1,p)*0.95,14)
    e=appear(t,t10+0.35,0.45)
    if e<=0: return
    x,y,w,h=170,720,740,560
    ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.7+0.3*e); ctx.translate(-W/2,-(y+h/2))
    aa=a*min(1,e)
    draw_shadow(ctx,x,y,w,h,26,30,0.22,aa); rr(ctx,x,y,w,h,26); fill(ctx,'#FFFFFF',aa)
    ctx.move_to(x+w-70,y); ctx.line_to(x+w,y+70); ctx.line_to(x+w-70,y+70); ctx.close_path(); fill(ctx,'#EDE5F7',aa)
    text(ctx,'styles/',('MonoB',28),x+44,y+44,MUTED,aa); text(ctx,'<style>/STYLE.md',('MonoB',34),x+44,y+82,V,aa)
    for i,(lab,key) in enumerate(RULES):
        ry=y+170+i*92
        on=(t>=wt(10,key)-0.1) if key else (t>=wt(10,'sound',end=True)+0.1)
        rr(ctx,x+40,ry,w-80,72,16); fill(ctx,'#F6F2FB',aa)
        if on: rr(ctx,x+40,ry,w-80,72,16); ctx.set_source(G(x,0,x+w,0,aa)); ctx.set_line_width(4); ctx.stroke()
        check(ctx,x+84,ry+36,20,GREEN if on else '#D9D1E4',aa,1 if on else 0)
        text(ctx,lab,('Bold',34),x+124,ry+36,INK,aa,'lm')
    ctx.restore()
    dpill(ctx,'99 folders, 99 rulebooks',W/2,1335,('MonoB',30),a*min(1,e))
    credit(ctx,a)
def scene_stars(ctx,t,out=0.0):
    t11=st(11); e=appear(t,t11,0.45)
    if e<=0: return
    a=(1-out)*min(1,e)
    x,y,w,h=80,420,920,820
    draw_shadow(ctx,x,y,w,h,30,30,0.2,a); rr(ctx,x,y,w,h,30); fill(ctx,'#FFFFFF',a)
    star(ctx,x+70,y+80,26,O,a); text(ctx,'GitHub stars · lemo-opuscar',('Bold',32),x+110,y+80,INK,a,'lm')
    px0,py0,px1,py1=x+110,y+h-150,x+w-90,y+200
    v0,v1=13937,25116; lo,hi=0,28000
    def Y(v): return py0-(v-lo)/(hi-lo)*(py0-py1)
    for gv in (0,10000,20000):
        ctx.move_to(px0,Y(gv)); ctx.line_to(px1,Y(gv)); stroke(ctx,'#F0EAF6',2,a); text(ctx,f'{gv//1000}K',('Medium',22),px0-16,Y(gv),MUTED,a,'rm')
    ta=wt(11,'November'); tb=wt(11,'Today')
    p1=appear(t,ta-0.1,0.35)
    if p1>0:
        circle(ctx,px0,Y(v0),12*min(p1,1.2)); fill(ctx,V,a)
        dpill(ctx,'13,937',px0+20,Y(v0)-56,('MonoB',28),a*min(1,p1),'l')
        text(ctx,'Nov 9',('Bold',26),px0,py0+40,MUTED,a*min(1,p1),'ct')
    pl=ease(clamp((t-tb+0.3)/0.8))
    if pl>0:
        xe=px0+(px1-px0)*pl; ye=Y(v0+(v1-v0)*pl)
        ctx.move_to(px0,Y(v0)); ctx.line_to(xe,ye); ctx.set_source(G(px0,0,px1,0,a)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        circle(ctx,xe,ye,12); fill(ctx,O,a)
    if pl>=1:
        p2=appear(t,tb+0.5,0.35)
        dpill(ctx,'25,116',px1-200,Y(v1)-60,('MonoB',30),a*min(1,p2),'l',bg=M)
        text(ctx,'Dec 4',('Bold',26),px1,py0+40,MUTED,a*min(1,p2),'ct')
    pd=appear(t,wt(11,'twenty')+0.2,0.4)
    gpill(ctx,'+11,179 in 25 days',W/2,y+h-50,('ExtraBold',36),a*min(1,pd),pd)
LIC=[('Code','MIT licence','code'),('Your films','yours, client work too','free')]
def scene_license(ctx,t,out=0.0):
    a=1-out
    for i,(tt,sub,key) in enumerate(LIC):
        p=appear(t,wt(12,key)-0.15,0.4)
        if p<=0: continue
        x,y,w,h=110,520+i*270,860,220
        ctx.save(); ctx.translate(W/2,y+h/2); ctx.scale(0.7+0.3*p); ctx.translate(-W/2,-(y+h/2))
        aa=a*min(1,p)
        draw_shadow(ctx,x,y,w,h,34,26,0.18,aa); rr(ctx,x,y,w,h,34); fill(ctx,'#FFFFFF',aa)
        circle(ctx,x+100,y+h/2,52); ctx.set_source(G(x+48,y,x+152,y+h,aa)); ctx.fill()
        if i==0: text(ctx,'</>',('MonoB',36),x+100,y+h/2,'#FFFFFF',aa,'cm')
        else:
            ctx.move_to(x+86,y+h/2-24); ctx.line_to(x+124,y+h/2); ctx.line_to(x+86,y+h/2+24); ctx.close_path(); fill(ctx,'#FFFFFF',aa)
        text(ctx,tt,('Black',54),x+180,y+58,INK,aa); text(ctx,sub,('SemiBold',32),x+182,y+132,MUTED,aa)
        check(ctx,x+w-70,y+h/2,30,GREEN,aa,clamp((t-wt(12,key))/0.35))
        ctx.restore()
    pk=appear(t,wt(12,'free')+0.1,0.4)
    text(ctx,'style docs: CC BY-NC, plus a permission to make your own films',('Medium',22),W/2,1100,MUTED,a*min(1,pk),'ct')
def cta(ctx,u):
    te,tp,td=ctakw.timeline(KW)
    e=spring(clamp((u-0.05)/0.45))
    if e>0: text(ctx,'Want the repo + install steps?',('ExtraBold',54),W/2,250+(1-e)*30,INK,min(1,e),'ct')
    ctx.save(); ctx.rectangle(0,330,W,H); ctx.clip(); ctakw.kw_scene(ctx,u,KW,0,'director'); ctx.restore()
    pm=appear(u,td+0.4,0.4); mascot(ctx,860,1240,u,min(1,pm),10)
_ORIG_TEXT=ctakw.text
def _tx(ctx,s,*a,**k):
    if s=='Here are all 0 links': s='The repo + install steps'
    return _ORIG_TEXT(ctx,s,*a,**k)
ctakw.text=_tx
_ORIG_TW=ctakw.tw
ctakw.tw=lambda s,f,track=0: _ORIG_TW('The repo + install steps' if s=='Here are all 0 links' else s,f,track)
T_CTA=S[13][0]-0.15
def draw(ctx,t):
    bgdraw(ctx,t)
    if t>=T_CTA: cta(ctx,t-T_CTA); handle(ctx); return
    if t<st(1)+0.5: scene_hook(ctx,t,ease(clamp((t-st(1)+0.1)/0.45)))
    if st(1)<=t<st(2)+0.35: scene_render(ctx,t,ease(clamp((t-st(2)+0.05)/0.35)))
    if st(2)<=t<st(3)+0.4: scene_repo(ctx,t,ease(clamp((t-st(3)+0.05)/0.4)))
    if st(3)<=t<st(5)+0.35: scene_term(ctx,t,ease(clamp((t-st(5)+0.05)/0.35)))
    if st(5)<=t<st(10)+0.4: scene_styles(ctx,t,ease(clamp((t-st(10)+0.05)/0.4)))
    if st(10)<=t<st(11)+0.4: scene_rules(ctx,t,ease(clamp((t-st(11)+0.05)/0.4)))
    if st(11)<=t<st(12)+0.4: scene_stars(ctx,t,ease(clamp((t-st(12)+0.05)/0.4)))
    if st(12)<=t<T_CTA: scene_license(ctx,t,ease(clamp((t-T_CTA+0.3)/0.3)))
    CAP.draw(ctx,t); handle(ctx)
EV=[(0.05+i*0.06,sfx_pop(700+i*40,500,0.06,0.10)) for i in range(12)]
EV+=[(wt(0,'ninety'),sfx_whoosh(0.4,0.12))]+[(wt(0,'ninety')+k*0.08,sfx_tick(0.06)) for k in range(10)]
EV+=[(st(1),sfx_whoosh(0.5,0.18)),(st(1)+0.2,sfx_type(14,0.12,0.05)),(wt(1,'video'),sfx_ding(0.10))]
EV+=[(st(2),sfx_whoosh(0.45,0.15)),(st(2)+0.15,sfx_tick(0.1))]+[(st(2)+0.4+i*0.08,sfx_pop(1000,700,0.05,0.10)) for i in range(5)]
EV+=[(st(3),sfx_whoosh(0.5,0.16)),(wt(3,'style')-0.3,sfx_type(20,0.08,0.06))]
EV+=[(wt(4,k)-0.1,sfx_pop(900,600,0.07,0.15)) for _,_,k in FILES]+[(wt(4,'code')-0.15,sfx_ding(0.12))]
EV+=[(st(5+j),sfx_whoosh(0.35,0.17)) for j in range(5)]+[(st(5+j)+0.25,sfx_thud(0.18)) for j in range(5)]
EV+=[(st(10)+i*0.06,sfx_pop(700+i*60,500,0.06,0.10)) for i in range(7)]+[(wt(10,k)-0.1,sfx_tick(0.12)) for k in ('color','camera','sound')]
EV+=[(st(11),sfx_whoosh(0.45,0.15)),(wt(11,'November'),sfx_pop(900,600,0.07,0.15)),(wt(11,'Today')-0.3,sfx_whoosh(0.6,0.12)),(wt(11,'Today')+0.5,sfx_ding(0.12))]
EV+=[(wt(12,'code')-0.15,sfx_pop(900,600,0.08,0.16)),(wt(12,'free')-0.15,sfx_pop(1000,700,0.08,0.16))]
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
        if a==0: mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav')
        print('dur',DUR)
