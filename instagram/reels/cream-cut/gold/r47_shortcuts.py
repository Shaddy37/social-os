# Reel 47: 7 Claude Code shortcuts almost nobody uses. Cream Cut, LIGHT from frame 0 (no dark hook), numbered list with n/7 header.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cream import *
from cream import _TC
A=os.environ.get('ASSETS','assets/')  # doc crops from mission 56
caps=json.load(open(os.environ.get('CAPS','r47_caps.json')))
FIX={'*7 Claude Code shortcuts':'*7* Claude Code shortcuts','And *number seven':'And *number seven*','Run any *terminal command':'Run any *terminal command*',
 '*Exclamation mark.':'*Exclamation mark.*','*Shift + Tab.':'*Shift + Tab.*',"That's *plan mode.":"That's *plan mode.*",'It shrinks a *long chat,':'It shrinks a *long chat,*',
 'Type *claude -c.':'Type *claude -c.*','It reopens your *last chat,':'It reopens your *last chat,*','*Save this':'*Save this*','The *@ sign.':'The *@* sign.'}
for c in caps: c['d']=FIX.get(c['d'],c['d'])
END=round(caps[-1]['e']+0.25,2); caps[-1]['e']=END
CY=640; WHITE=(255,255,255); GR=(150,146,140)
def T(s,k='ib',z=40,c=INK2): return text(s,k,z,c)
# ---------- keycap
def keyimg(label,w,h,pr,fill='#FFFFFF',ink=INK2,size=None,kind='ib',side='#D9D3CA'):
    pr=round(pr*4)/4; k=('key',label,w,h,pr,fill,str(ink),size,kind)
    if k in _TC: return _TC[k]
    D=18; im=Image.new('RGBA',(w,h+D),(0,0,0,0))
    im.alpha_composite(rrect(w,h,int(h*0.22),side,shadow=False).img,(0,D))
    top=rrect(w,h,int(h*0.22),fill,'#E4DFD7' if fill=='#FFFFFF' else None,3,shadow=False).img.copy()
    size=size or int(h*0.42); t=text(label,kind,size,ink)
    top.alpha_composite(t.img,(int(w/2-t.w/2-t.ox),int(h/2-t.h/2-t.oy)))
    im.alpha_composite(top,(0,int(pr*(D-4))))
    sp=soft(im,int(h*0.22)); _TC[k]=sp; return sp
def key(fr,label,x,y,pr=0,a=1,sc=1,w=300,h=200,rot=0,**kw): place(fr,keyimg(label,w,h,pr,**kw),x,y,anchor='c',a=a,sc=sc,rot=rot)
def press(lt,t0,d=0.16): return 1.0 if t0<=lt<t0+d else (cl(1-(lt-t0-d)/0.08) if lt>=t0+d else 0)
def slam(fr,label,lt,w=420,h=280,size=None,tp=0.55,**kw):
    p=eo(prog(lt,0,0.18)); sc=1.35-0.35*p
    if lt>0.18: sc=1+0.05*math.exp(-(lt-0.18)*14)*math.cos((lt-0.18)*40)
    key(fr,label,540,CY,pr=press(lt,tp),a=cl(lt/0.08),sc=sc,w=w,h=h,size=size,**kw)
# ---------- header: n/7 + name (persistent, the reference's numbered title)
STARTS=[caps[i]['s'] for i in (4,9,15,19,24,29,33,37)]; NAMES=['/init','@ file','! command','Shift + Tab','Esc','/compact','claude -c','save this']
def corners(fr,t):
    # two big Claude tiles floating in the top corners (gstack-reel style), they bounce when a new item starts
    hit=max([x for x in STARTS if x<=t] or [-9]); lt=t-hit
    pulse=1+0.14*math.exp(-lt*7)*math.cos(lt*22) if lt<0.8 else 1
    for i,(x,y,ph) in enumerate([(118,150,0.0),(962,150,1.7)]):
        yy=y+16*math.sin(t*1.5+ph); rot=(-1 if i==0 else 1)*(9+5*math.sin(t*1.1+ph))
        a=eo(prog(t,0,0.25)); place(fr,claude_tile(150),x,yy,anchor='c',rot=rot,sc=pulse*(0.8+0.2*a))
def header(fr,t):
    corners(fr,t)
    if t<STARTS[0]:
        tt=T('7 CLAUDE CODE SHORTCUTS','ib',46,INK2); place(fr,tt,540,250,anchor='c'); return
    n=max(i for i in range(8) if STARTS[i]<=t); lt=t-STARTS[n]
    num=f'{min(n+1,7)}/7' if n<7 else '7/7'
    k=('pill',num)
    if k not in _TC:
        tt=T(num,'ib',46,WHITE); b=rrect(int(tt.w+56),76,38,TERRA,shadow=False).img.copy(); b.alpha_composite(tt.img,(28-tt.ox,int(38-tt.h/2-tt.oy))); _TC[k]=soft(b,38)
    pill=_TC[k]; nm=T(NAMES[n],'serif',56,INK2)
    tot=pill.w+24+nm.w; x0=540-tot/2
    sc=1+0.18*math.exp(-lt*9)*math.cos(lt*26) if lt<0.6 else 1
    place(fr,pill,x0+pill.w/2,250,anchor='c',sc=sc); place(fr,nm,x0+pill.w+24,250,anchor='lc')
    # 7 step dots under the title (checklist, not a progress bar)
    d=ImageDraw.Draw(fr)
    for i in range(7):
        x=540-3*34+i*34; f=TERRA if i<=min(n,6) else '#D9D3CA'
        d.ellipse([x-8,312,x+8,328],fill=hexc(f)+(255,))
# ---------- B0 hook: 7 keys rain in from frame 0
KEYS=[('/init',230,440),('@',540,440),('!',850,440),('⇧ Tab',230,660),('esc',540,660),('/compact',850,660),('?',540,880)]
def drawgrid(fr,lt,drop=True,dim=0):
    for i,(lb,x,y) in enumerate(KEYS):
        t0=-0.42+i*0.11; tt=lt-t0 if drop else 9
        if tt<0: continue
        fall=0.30
        if tt<fall: yy=y-(1-(tt/fall)**2)*700
        else: yy=y-26*abs(math.sin((tt-fall)*11))*math.exp(-(tt-fall)*7)
        last=(lb=='?')
        key(fr,lb,x,yy,w=270,h=170,size=60 if len(lb)<6 else 46,fill=TERRA if last else '#FFFFFF',ink=WHITE if last else INK2,side='#B9603F' if last else '#D9D3CA',a=1-dim*(0 if last else 1))
        if last and tt>fall: place(fr,emoji('🔒',70),x+120,yy-80,anchor='c',rot=10*math.sin(lt*14))
def b0(fr,lt,T_,t): drawgrid(fr,lt)
WEBS=[(150,0.15,330),(930,0.45,350)]
def b1(fr,lt,T_,t):
    drawgrid(fr,9,drop=False)
    for x,t0,L in WEBS:
        tt=lt-t0
        if tt<0: continue
        y=min(L,L*(tt/0.25)**2) if tt<0.25 else L-20*abs(math.sin((tt-0.25)*8))*math.exp(-(tt-0.25)*4)
        rect(fr,x-1,0,2,y-50,'#C9C3BA'); place(fr,emoji('🕸️',150),x,y,anchor='c',rot=8*math.sin(tt*5))
def b2(fr,lt,T_,t):
    p=eo(prog(lt,0,0.22)); sc=0.7+0.3*eback(prog(lt,0,0.3))
    key(fr,'?',540,CY,w=440,h=300,size=150,fill=TERRA,ink=WHITE,side='#B9603F',sc=sc,a=p,rot=4*math.sin(lt*18)*math.exp(-lt*1.5))
    place(fr,emoji('🔒',130),540+200,CY-150,anchor='c',a=p,rot=14*math.sin(lt*16))
    place(fr,T('#7','serif',120,TERRA),540,CY+250,anchor='c',a=eo(prog(lt,0.25,0.2)))
def stopwatch():
    k='sw'
    if k not in _TC:
        b=svg(f'<rect x="170" y="10" width="60" height="44" rx="10" fill="{DARK}"/><circle cx="200" cy="250" r="185" fill="#FFFFFF" stroke="{DARK}" stroke-width="22"/>'+''.join(f'<rect x="196" y="82" width="8" height="26" rx="4" fill="#C9C3BA" transform="rotate({i*30} 200 250)"/>' for i in range(12)),400,450).img
        _TC[k]=soft(b,100)
    return _TC[k]
def b3(fr,lt,T_,t):
    show(fr,stopwatch(),540,CY,lt,0); a,dy,_=ent(lt,0)
    hand=svg(f'<rect x="192" y="40" width="16" height="170" rx="8" fill="{TERRA}"/>',400,400,key=('hand',))
    place(fr,hand,540,CY+25+dy,anchor='c',rot=-lt*1100,a=a); place(fr,claude_tile(80),540,CY+25+dy,anchor='c',a=a)
    for i in range(3):
        tt=lt-0.25-i*0.22
        if tt>0: place(fr,T('+1h','ib',64,TERRA),[800,880,780][i],CY-120-tt*220-i*95,anchor='c',a=cl(1-tt/0.9))
# ---------- 1 /init
def b4(fr,lt,T_,t): slam(fr,'/init',lt,size=120,tp=0.45)
ROWS=[('📁','src'),('📁','tests'),('📄','package.json'),('📄','README.md'),('📄','index.ts')]
def tree(fr,lt,dy,a,newrow=None):
    k='tree'
    if k not in _TC: _TC[k]=window(860,600,'~/my-app')
    w=_TC[k]; place(fr,w,540,CY+dy,anchor='c',a=a); x0=540-430; y0=CY-300+dy
    rows=ROWS if newrow is None else [newrow]+ROWS
    for i,(ic,nm) in enumerate(rows):
        yy=y0+110+i*84
        if newrow is not None and i==0:
            p=eo(prog(lt,0.05,0.3)); rect(fr,x0+30,yy-36,800,72,'#FBEDE6',a*p)
            n=int(len(nm)*cl((lt-0.15)/0.45)); place(fr,emoji('📝',50),x0+70,yy,anchor='c',a=p); place(fr,T(nm[:n],'mono',44,INK2),x0+120,yy,anchor='lc',a=p)
            if lt>0.65:
                bd=_TC.get('newb')
                if bd is None:
                    tt=T('NEW','ib',30,WHITE); b=rrect(110,50,25,TERRA,shadow=False).img.copy(); b.alpha_composite(tt.img,(int(55-tt.w/2-tt.ox),int(25-tt.h/2-tt.oy))); bd=S(b); _TC['newb']=bd
                pp=eback(prog(lt,0.65,0.3)); place(fr,bd,x0+560,yy,anchor='c',sc=max(0.01,pp))
            continue
        place(fr,emoji(ic,50),x0+70,yy,anchor='c',a=a); place(fr,T(nm,'mono',42,(60,58,55)),x0+120,yy,anchor='lc',a=a)
def b5(fr,lt,T_,t):
    a,dy,_=ent(lt,0); tree(fr,lt,dy,a)
    i=int(cl(lt/0.85)*5) if lt<0.9 else 4; yy=CY-300+dy+110+min(i,4)*84
    rect(fr,140,yy-36,800,72,TERRA,0.18*a); place(fr,claude_tile(90),930,CY-300+dy,anchor='c',a=a)
    place(fr,emoji('👀',70),860,yy,anchor='c',a=a)
def b6(fr,lt,T_,t): tree(fr,lt,0,1,newrow=('📝','CLAUDE.md')); place(fr,claude_tile(90),930,CY-300,anchor='c')
def docwin(name,path,title,w=940):
    k=('doc',name)
    if k not in _TC:
        im=Image.open(path).convert('RGBA'); iw=w-40; ih=round(im.height*iw/im.width); im=im.resize((iw,ih),Image.LANCZOS)
        b=window(w,ih+90,title).img.copy(); ox=56; b.alpha_composite(im,(ox+20,ox+70)); _TC[k]=S(b,56,56)
    return _TC[k]
def b7(fr,lt,T_,t):
    show(fr,docwin("mem",A+"doc_memory.png","code.claude.com/docs · memory (real page)"),540,CY,lt,0); return
# ---------- 2 @
def b8(fr,lt,T_,t): slam(fr,'@',lt,w=320,h=280,size=170,tp=0.6)
def inputbox(fr,dy,a,txt):
    k='inp'
    if k not in _TC: _TC[k]=window(900,200,'Claude Code')
    place(fr,_TC[k],540,CY-170+dy,anchor='c',a=a)
    place(fr,T('>','mono',50,TERRA),130,CY-150+dy,anchor='lc',a=a); place(fr,T(txt,'mono',50,INK2),180,CY-150+dy,anchor='lc',a=a)
def b9(fr,lt,T_,t):
    a,dy,_=ent(lt,0); s='@src/au'; n=int(len(s)*cl((lt-0.1)/0.6)); inputbox(fr,dy,a,s[:n]+('|' if int(lt*4)%2==0 else ''))
    if lt>0.45:
        p=eo(prog(lt,0.45,0.2)); k='drop'
        if k not in _TC: _TC[k]=rrect(900,320,26,'#FFFFFF','#E8E4DE',2)
        place(fr,_TC[k],540,CY+120+(1-p)*30,anchor='c',a=p)
        sel=min(2,int(cl((lt-0.6)/0.6)*3))
        for i,nm in enumerate(['src/auth.ts','src/api.ts','src/app.ts']):
            yy=CY+20+i*96
            if i==sel: rect(fr,110,yy-40,860,80,'#FBEDE6',p)
            place(fr,emoji('📄',44),150,yy,anchor='c',a=p); place(fr,T(nm,'mono',44,INK2),190,yy,anchor='lc',a=p)
def b10(fr,lt,T_,t):
    k='ctx'
    if k not in _TC:
        b=svg(f'<path d="M30 0 V300 Q30 340 70 340 H630 Q670 340 670 300 V0" fill="none" stroke="{DARK}" stroke-width="16" stroke-linecap="round"/>',700,350).img; _TC[k]=soft(b,30)
    show(fr,_TC[k],540,CY+170,lt,0); a,_,_=ent(lt,0)
    place(fr,T('context','serif',64,TERRA),540,CY+250,anchor='c',a=a)
    tt=lt-0.15
    if tt>0:
        y=min(CY+120,CY-380+2600*tt*tt); land=CY-380+2600*tt*tt>=CY+120
        rot=0 if land else -18+tt*60
        k2='fcard'
        if k2 not in _TC:
            b=rrect(360,130,24,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy(); b.alpha_composite(emoji('📄',60).img,(28,35)); tt2=T('auth.ts','mono',46,INK2); b.alpha_composite(tt2.img,(110-tt2.ox,int(65-tt2.h/2-tt2.oy))); _TC[k2]=soft(b,24)
        sq=1.0 if not land else 1-0.06*math.exp(-(lt-0.6)*10)
        place(fr,_TC[k2],540,y,anchor='c',rot=rot,sc=sq)
def b11(fr,lt,T_,t): show(fr,docwin('at',A+'doc_at.png','docs · @ = File path mention (real)',w=960),540,CY,lt,0)
# ---------- 3 !
def b12(fr,lt,T_,t): slam(fr,'!',lt,w=320,h=280,size=180,tp=0.5)
def chatwin(fr,dy,a,title='Claude Code',h=640):
    k=('chat',title,h)
    if k not in _TC:
        w=window(900,h,title); b=w.img.copy(); d=ImageDraw.Draw(b); ox,oy=w.ox,w.oy
        d.rounded_rectangle([ox+360,oy+90,ox+860,oy+160],radius=24,fill=(244,242,238,255)); bars(d,ox+40,oy+200,[600,520,640],h=16,gap=38)
        _TC[k]=S(b,ox,oy)
    place(fr,_TC[k],540,CY+40+dy,anchor='c',a=a)
def b13(fr,lt,T_,t):
    a,dy,_=ent(lt,0); chatwin(fr,dy,a)
    y0=CY-280+dy; s='! git status'; n=int(len(s)*cl((lt-0.1)/0.7))
    rect(fr,130,y0+360,820,90,'#FFFFFF',a); place(fr,T(s[:n],'mono',50,INK2),150,y0+405,anchor='lc',a=a)
    place(fr,T('!','mono',50,TERRA),150,y0+405,anchor='lc',a=a if n>0 else 0)
    if lt>1.0:
        pr=press(lt,1.0); kk=keyimg('return',220,110,pr,size=38); place(fr,kk,820,y0+560,anchor='c',a=eo(prog(lt,0.85,0.15)))
    if lt>1.25:
        p=eo(prog(lt,1.25,0.25)); k='out'
        if k not in _TC: _TC[k]=rrect(820,150,20,'#F7F5F1','#E8E4DE',2,shadow=False)
        place(fr,_TC[k],130,y0+470,a=p); place(fr,T('On branch main','mono',42,(22,163,74)),160,y0+515,anchor='lc',a=p)
        d=ImageDraw.Draw(fr); bars(d,160,y0+570,[420],h=14,gap=30,col=(214,210,203,int(255*p)))
# ---------- 4 Shift+Tab
def b14(fr,lt,T_,t):
    p=eo(prog(lt,0,0.18)); pr=press(lt,0.42,0.22)
    key(fr,'⇧ shift',350,CY,pr=pr,w=380,h=230,size=70,a=p,sc=1.3-0.3*p); key(fr,'tab',790,CY,pr=pr,w=300,h=230,size=76,a=p,sc=1.3-0.3*p)
    place(fr,T('+','ib',90,GR),580,CY-10,anchor='c',a=p)
def b15(fr,lt,T_,t):
    k='mode'
    if k not in _TC:
        tt=T('plan mode on','mono',58,(37,99,235)); b=rrect(int(tt.w+170),130,65,'#FFFFFF','#BFD3FB',4,shadow=False).img.copy(); d=ImageDraw.Draw(b)
        d.rounded_rectangle([52,44,64,86],radius=4,fill=(37,99,235,255)); d.rounded_rectangle([74,44,86,86],radius=4,fill=(37,99,235,255))
        b.alpha_composite(tt.img,(110-tt.ox,int(65-tt.h/2-tt.oy))); _TC[k]=soft(b,65)
    show(fr,_TC[k],540,CY-60,lt,0)
    p=eo(prog(lt,0.15,0.25)); tk='tog'
    tg=rrect(220,120,60,'#2563EB' if lt>0.35 else '#D9D3CA',shadow=False,key=('tg',lt>0.35)); place(fr,tg,540,CY+150,anchor='c',a=p)
    kx=540-50+100*eio(prog(lt,0.3,0.15)); place(fr,rrect(96,96,48,'#FFFFFF',shadow=True),kx,CY+150,anchor='c',a=p)
def b16(fr,lt,T_,t):
    k='plan'
    if k not in _TC: _TC[k]=window(860,520,'Plan')
    show(fr,_TC[k],540,CY-60,lt,0); a,dy,_=ent(lt,0); x0=110; y0=CY-320+dy
    d=ImageDraw.Draw(fr)
    for i in range(3):
        tt=lt-0.15-i*0.18
        if tt<0: continue
        q=eo(prog(tt,0,0.2)); yy=y0+140+i*110
        place(fr,T(f'{i+1}.','ib',52,TERRA),x0+50,yy,anchor='lc',a=q); bars(d,x0+130,yy-9,[[520,440,580][i]],h=18,gap=0,col=(214,210,203,int(255*q)))
    if lt>0.72:
        p=eback(prog(lt,0.72,0.3)); k2='zero'
        if k2 not in _TC:
            tt=T('0 files changed','ib',50,INK2); b=rrect(int(tt.w+150),110,55,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy(); b.alpha_composite(emoji('🔒',56).img,(34,27)); b.alpha_composite(tt.img,(110-tt.ox,int(55-tt.h/2-tt.oy))); _TC[k2]=soft(b,55)
        place(fr,_TC[k2],540,CY+290,anchor='c',sc=max(0.01,p))
# ---------- 5 Esc
def b17(fr,lt,T_,t): slam(fr,'esc',lt,w=380,h=260,size=110,tp=0.34)
def b18(fr,lt,T_,t):
    d=ImageDraw.Draw(fr); stop=1.05; u_end=cl(lt/stop)*1.0
    pts=[(120+i*12, CY+120 - 300*math.sin(min(1,i/60)*1.2)*(i/60)) for i in range(61)]
    m=int(60*eio(cl(lt/stop)))
    for i in range(0,m,2): x,y=pts[i]; d.ellipse([x-7,y-7,x+7,y+7],fill=(201,195,186,255))
    place(fr,emoji('❌',120),900,CY-230,anchor='c',a=0.35 if lt>stop else 1)
    x,y=pts[min(m,60)]; place(fr,claude_tile(110),x,y,anchor='c',rot=8*math.sin(lt*20) if lt>stop else 0)
    if lt>stop-0.12:
        p=eo(prog(lt,stop-0.12,0.14)); sc=1.4-0.4*p if lt<stop+0.02 else 1+0.06*math.exp(-(lt-stop)*12)*math.cos((lt-stop)*40)
        place(fr,emoji('🛑',260),640,CY-40,anchor='c',a=p,sc=sc)
# ---------- 6 /compact
def b19(fr,lt,T_,t): slam(fr,'/compact',lt,w=560,h=260,size=96,tp=0.5)
def b20(fr,lt,T_,t):
    k='lc'
    if k not in _TC: _TC[k]=window(620,640,'long chat')
    show(fr,_TC[k],380,CY+40,lt,0); a,dy,_=ent(lt,0); d=ImageDraw.Draw(fr)
    sq=eio(prog(lt,0.3,0.4)); x0=110; y0=CY+40-320+dy
    n=8; top=y0+90; hh=(1-sq)*510+sq*110
    if sq<0.98:
        for i in range(n):
            y=top+i*hh/n; w_=[400,340,420,300,380,360,410,320][i]
            d.rounded_rectangle([x0+40+(0 if i%2 else 80),y,x0+40+(0 if i%2 else 80)+w_*(1-0.3*sq),y+max(4,40*(1-sq))],radius=12,fill=(226,222,215,255))
    if sq>0.6:
        p=eo(prog(lt,0.65,0.2)); k2='sum'
        if k2 not in _TC:
            tt=T('summary','serif',48,TERRA); b=rrect(520,110,22,'#FBEDE6','#F0C9B8',2,shadow=False).img.copy(); b.alpha_composite(tt.img,(int(260-tt.w/2-tt.ox),int(55-tt.h/2-tt.oy))); _TC[k2]=S(b)
        place(fr,_TC[k2],380,top+55,anchor='c',a=p)
    # context meter
    v=0.94-0.73*eio(prog(lt,0.3,0.5)); col='#DC2626' if v>0.8 else (TERRA if v>0.5 else '#16A34A')
    rect(fr,780,CY-260+dy,110,620,'#EEEAE4',a); rect(fr,780,CY+360+dy-int(620*v),110,int(620*v),col,a)
    place(fr,T(f'{int(v*100)}%','ib',58,hexc(col)),835,CY-320+dy,anchor='c',a=a)
def b21(fr,lt,T_,t):
    b20(fr,9,T_,t); fr.paste(bg(),(0,0)); top=CY-370+90
    place(fr,window(620,640,'long chat'),380,CY+40,anchor='c'); top=CY+40-320+90; place(fr,_TC['sum'],380,top+55,anchor='c'); d=ImageDraw.Draw(fr)
    for i in range(4):
        tt=lt-0.05-i*0.16
        if tt<0: continue
        p=eo(prog(tt,0,0.2)); y=top+150+i*90+20*(1-p); w_=[380,300,400,280][i]; x=150+(0 if i%2 else 80)
        d.rounded_rectangle([x,y,x+w_,y+40],radius=12,fill=(226,222,215,int(255*p)))
    rect(fr,780,CY-260,110,620,'#EEEAE4'); v=0.21+0.05*cl(lt/0.9); rect(fr,780,CY+360-int(620*v),110,int(620*v),'#16A34A')
    place(fr,T(f'{int(v*100)}%','ib',58,(22,163,74)),835,CY-320,anchor='c')
# ---------- 7 claude -c (open loop pays off)
def b22(fr,lt,T_,t):
    flip=cl((lt-0.3)/0.25); lab='?' if flip<0.5 else '-c'; sx=abs(math.cos(flip*math.pi))
    im=keyimg(lab,440,300,0,size=150 if lab=='?' else 140,fill=TERRA,ink=WHITE,side='#B9603F').img
    im2=im.resize((max(1,int(im.width*max(0.02,sx))),im.height)); place(fr,S(im2,56*max(0.02,sx),56),540,CY,anchor='c')
    if lt<0.3: place(fr,emoji('🔒',130),740,CY-150,anchor='c',rot=14*math.sin(lt*30))
    else:
        tt=lt-0.3; place(fr,emoji('🔓',130),740+300*tt,CY-150-500*tt+1400*tt*tt,anchor='c',rot=tt*400,a=cl(1-tt/0.5))
def b23(fr,lt,T_,t):
    k='term'
    if k not in _TC: _TC[k]=window(900,360,'~/my-app')
    show(fr,_TC[k],540,CY-40,lt,0); a,dy,_=ent(lt,0)
    s='claude -c'; n=int(len(s)*cl((lt-0.1)/0.5))
    place(fr,T('$','mono',64,TERRA),140,CY-60+dy,anchor='lc',a=a); place(fr,T(s[:n]+('|' if int(lt*4)%2==0 else ''),'mono',64,INK2),200,CY-60+dy,anchor='lc',a=a)
    if lt>0.6: place(fr,keyimg('return',240,120,press(lt,0.75),size=40),540,CY+250,anchor='c',a=eo(prog(lt,0.6,0.15)))
def b24(fr,lt,T_,t):
    a,dy,_=ent(lt,0); chatwin(fr,dy,a,title='~/my-app · last chat',h=640); d=ImageDraw.Draw(fr); y0=CY+40-320+dy
    for i in range(3):
        y=y0+300+i*76; d.rounded_rectangle([150+(100 if i==1 else 0),y,150+(100 if i==1 else 0)+[520,480,560][i],y+44],radius=14,fill=(226,222,215,int(255*a)))
    yy=y0+540
    if int(lt*3)%2==0: rect(fr,150,yy-30,8,60,TERRA,a)
    tt=lt-1.05
    if tt>0:
        y=min(y0+150,y0-200+3000*tt*tt); place(fr,emoji('🔖',150),880,y,anchor='c',rot=6*math.sin(tt*10)*math.exp(-tt*3))
    if lt>1.3:
        p=eback(prog(lt,1.3,0.3)); k='here'
        if k not in _TC:
            tt2=T('you left off here','serif',48,TERRA); b=rrect(int(tt2.w+70),96,48,'#FBEDE6','#F0C9B8',2,shadow=False).img.copy(); b.alpha_composite(tt2.img,(35-tt2.ox,int(48-tt2.h/2-tt2.oy))); _TC[k]=soft(b,48)
        place(fr,_TC[k],560,yy,anchor='c',sc=max(0.01,p))
# ---------- CTA
def b25(fr,lt,T_,t):
    filled=lt>0.42
    body=f'<path d="M30 14 Q30 0 46 0 H214 Q230 0 230 14 V300 L130 220 L30 300 Z" fill="{TERRA if filled else "#FFFFFF"}" stroke="{DARK}" stroke-width="16" stroke-linejoin="round"/>'
    bm=svg(body,260,320,vb='-15 -10 260 320',key=('bm',filled)); sc=1 if not filled else 1+0.12*math.exp(-(lt-0.42)*10)*math.cos((lt-0.42)*30)
    a=eo(prog(lt,0,0.2)); place(fr,bm,540,CY-90,anchor='c',a=a,sc=sc*(0.9+0.1*a))
    cx=900-260*eio(prog(lt,0,0.4)); cy=CY+300-270*eio(prog(lt,0,0.4)); place(fr,cursor(),cx,cy,sc=0.85 if 0.4<lt<0.5 else 1)
    for i,(lb,_,_) in enumerate(KEYS):
        tt=lt-0.6-i*0.09
        if tt<0: continue
        p=eback(prog(tt,0,0.25)); lb2='-c' if lb=='?' else lb
        key(fr,lb2,108+i*144,CY+260,w=130,h=90,size=30 if len(lb2)<5 else 22,sc=max(0.01,p),fill=TERRA if lb=='?' else '#FFFFFF',ink=WHITE if lb=='?' else INK2,side='#B9603F' if lb=='?' else '#D9D3CA')
TBI=[0,1,2,3,4,6,7,8,9,11,13,14,15,17,19,21,22,24,26,29,31,32,33,34,35,37]
TB=[caps[i]['s'] for i in TBI]+[END]
FN=[b0,b1,b2,b3, b4,b5,b6,b7, b8,b9,b10,b11, b12,b13, b14,b15,b16, b17,b18, b19,b20,b21, b22,b23,b24, b25]
def wrap(fn):
    def g(fr,lt,T_,t): fn(fr,lt,T_,t); header(fr,t)
    return g
BEATS=[(TB[i],TB[i+1],wrap(FN[i])) for i in range(len(FN))]
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[]
        for x in sys.argv[2:]: ims+=render2(BEATS,caps,END,None,None,preview=int(float(x)*FPS))
        sheet(ims,sys.argv[-1] if sys.argv[-1].endswith('.jpg') else 'preview.jpg')
    else: render2(BEATS,caps,END,None,'r47_video.mp4')
