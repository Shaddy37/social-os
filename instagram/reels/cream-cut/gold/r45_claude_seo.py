# GOLD: reel 45 Claude SEO, the first Cream Cut reel (Nov 12, 2026). Copy the SHAPE of a beat, never re-post it.
# Usage: ASSETS=<screenshots dir> CAPS=r45_caps.json python r45_claude_seo.py preview 2.4 9.5 ...   |   python r45_claude_seo.py full
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cream import *
from cream import _TC
A=os.environ.get('ASSETS','assets/')  # real screenshots: c_seo_repo.png, c_seo_results.png (cropped, upscaled)
caps=json.load(open(os.environ.get('CAPS','r45_caps.json')))  # from align.py
FIX={"It's called *Claude SEO.":"It's called *Claude SEO.*",'*28,000 stars':'*28,000+* stars','Up to *17 at once.':'Up to *17* at once.',
 '*ChatGPT is to cite you.':'*ChatGPT* is to cite you.','You get *a plan,':'You get a *plan,*','*/seo audit':'*/seo audit*','*One catch.':'One *catch.*',
 'Almost *11,000 clicks':'Almost *11,000* clicks','in *15 minutes.':'in *15 minutes.*','does it *free...':'does it *free...*','up to *$15,000':'up to *$15,000*',
 'and *19 specialist agents':'and *19* specialist agents','run on *Opus,':'run on *Opus,*','*3 commands.':'*3* commands.','in *12 weeks.':'in *12* weeks.',
 'Speed.':'*Speed.*','Schema.':'*Schema.*','Broken pages.':'*Broken* pages.','what matters most.':'what matters *most.*','an agency for SEO.':'an *agency* for SEO.'}
for c in caps: c['d']=FIX.get(c['d'],c['d'])
caps[-1]['e']=40.7
CY=560  # object center
WHITE=(255,255,255)
def T(s,k='ib',z=40,c=INK2): return text(s,k,z,c)
# B1 invoice: total ticks from frame 0 (motion on frame 0)
def b1(fr,lt,T_,t):
    k='inv'
    if k not in _TC:
        b=rrect(760,640,30,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy(); d=ImageDraw.Draw(b)
        b.alpha_composite(T('INVOICE','ib',34,(150,146,140)).img,(48,44)); b.alpha_composite(T('SEO audit · agency','ib',48).img,(48,100))
        bars(d,48,220,[520,440,560,380],h=18,gap=56)
        d.line([48,470,712,470],fill=(232,228,222,255),width=3); b.alpha_composite(T('Total','ib',40,(150,146,140)).img,(48,520))
        _TC[k]=soft(b,30)
    p=eio(prog(lt,0,1.9)); v=int(2000+13000*p); v=v-v%50 if p<1 else 15000
    place(fr,_TC[k],540,CY,anchor='c',a=1)
    place(fr,T(f'${v:,}','ib',96,TERRA),540+330,CY-320+540,anchor='rc')
# B2 money flying
rng=random.Random(4); BILLS=[(rng.uniform(80,1000),rng.uniform(-0.5,0.4),rng.uniform(-60,60),rng.uniform(-200,200)) for _ in range(14)]
def b2(fr,lt,T_,t):
    for x,t0,r0,vr in BILLS:
        tt=lt-t0
        if tt<0: continue
        y=150+900*tt*tt+120*tt
        if y<1000: place(fr,emoji('💵',130),x,y,anchor='c',rot=r0+vr*tt)
    show(fr,emoji('💸',330),540,CY,lt,0,d=0.3)
# B3 magnifier on site
def b3(fr,lt,T_,t):
    k='site'
    if k not in _TC:
        w=window(880,560,'yoursite.com'); b=w.img.copy(); d=ImageDraw.Draw(b); ox,oy=w.ox,w.oy
        d.rounded_rectangle([ox+40,oy+90,ox+840,oy+250],radius=18,fill=(245,235,225,255)); bars(d,ox+40,oy+290,[700,620,760,540,660],h=16,gap=44)
        _TC[k]=S(b,ox,oy)
    show(fr,_TC[k],540,CY,lt,0)
    ang=lt*3.2; x=540+260*math.cos(ang); y=CY+110*math.sin(ang*1.3)
    if lt>0.15: place(fr,emoji('🔍',230),x,y,anchor='c')
# B4 claude tile + plug snapping in
def b4(fr,lt,T_,t):
    p=eo(prog(lt,0.35,0.35)); snap=lt>=0.7
    sc=1.0 if not snap else 1+0.06*math.exp(-(lt-0.7)*12)*math.cos((lt-0.7)*30)
    show(fr,claude_tile(340),440,CY,lt,0)
    if snap: place(fr,claude_tile(340),440,CY,anchor='c',sc=sc)
    place(fr,emoji('🔌',220),900-200*p,CY+10,anchor='c',a=eo(prog(lt,0.3,0.1)),rot=135)
# B5 price tag drops on a string and swings
def b5(fr,lt,T_,t):
    k='tag0'
    if k not in _TC:
        b=svg(f'<path d="M130 0 L260 70 V400 Q260 420 240 420 H20 Q0 420 0 400 V70 Z" fill="{DARK}"/><circle cx="130" cy="62" r="18" fill="#F4F2EE"/>',260,420).img.copy()
        tt=T('$0','ib',150,WHITE); b.alpha_composite(tt.img,(130-tt.w//2-tt.ox,260-tt.h//2-tt.oy)); _TC[k]=soft(b,20)
    tt=lt; y=CY+20 - max(0,700*(1-tt/0.35))*(1 if tt<0.35 else 0)
    if tt>=0.35: y=CY+20 - 60*abs(math.sin((tt-0.35)*9))*math.exp(-(tt-0.35)*5)
    rot=14*math.exp(-tt*3)*math.sin(tt*10)
    rect(fr,538,0,4,max(0,y-148),'#B8B2AA')
    place(fr,_TC[k],540,y,anchor='c',rot=rot)
# B6 stopwatch
def b6(fr,lt,T_,t):
    k='sw'
    if k not in _TC:
        b=svg(f'<rect x="170" y="10" width="60" height="44" rx="10" fill="{DARK}"/><circle cx="200" cy="250" r="185" fill="#FFFFFF" stroke="{DARK}" stroke-width="22"/>'+''.join(f'<rect x="196" y="82" width="8" height="26" rx="4" fill="#C9C3BA" transform="rotate({i*30} 200 250)"/>' for i in range(12)),400,450).img
        _TC[k]=soft(b,100)
    show(fr,_TC[k],540,CY,lt,0)
    a,dy,sc=ent(lt,0)
    ang=lt*900; cx,cy_=540,CY+25+dy
    hand=svg(f'<rect x="192" y="40" width="16" height="170" rx="8" fill="{TERRA}"/>',400,400,key=('hand',))
    place(fr,hand,cx,cy_,anchor='c',rot=-ang,a=a)
    place(fr,claude_tile(70),cx,cy_,anchor='c',a=a)
# B7 real repo screenshot in a window
def b7(fr,lt,T_,t):
    k='repo'
    if k not in _TC:
        w=window(940,380,'github.com/AgriciDaniel/claude-seo'); b=w.img.copy(); im=imgcard(A+'c_seo_repo.png',900,r=14,border=None,shadow=False).img
        b.alpha_composite(im,(w.ox+20,w.oy+62)); _TC[k]=S(b,w.ox,w.oy)
    show(fr,_TC[k],540,CY,lt,0)
# B8 stars counter
rs=random.Random(9); STARS=[(rs.uniform(150,930),rs.uniform(0,1.4),rs.uniform(50,90)) for _ in range(16)]
def b8(fr,lt,T_,t):
    show(fr,logo('github',150),540,CY-140,lt,0)
    p=eo(prog(lt,0.1,1.2)); a,dy,sc=ent(lt,0.05)
    place(fr,T(f'{int(28456*p):,}','ib',170),540,CY+150+dy,anchor='c',a=a)
    for x,t0,sz in STARS:
        tt=lt-t0
        if 0<tt<0.9: place(fr,emoji('⭐',int(sz)),x,CY+330-tt*420,anchor='c',a=1-tt/0.9)
# B9 type the URL, cursor clicks Run audit
def b9(fr,lt,T_,t):
    k='b9'
    if k not in _TC:
        w=window(900,460,'Claude Code'); b=w.img.copy(); d=ImageDraw.Draw(b); ox,oy=w.ox,w.oy
        d.rounded_rectangle([ox+40,oy+110,ox+860,oy+210],radius=50,fill=(246,244,240,255),outline=(232,228,222,255),width=2)
        _TC[k]=S(b,ox,oy)
    show(fr,_TC[k],540,CY,lt,0)
    url='https://yoursite.com'; n=int(len(url)*cl((lt-0.1)/0.6)); a,dy,_=ent(lt,0)
    place(fr,T(url[:n]+('|' if n<len(url) else ''),'mono',42,INK2),150,CY-230+160+dy,anchor='lc',a=a)
    pressed=0.95<=lt<1.1
    bt=rrect(300,96,48,TERRA,shadow=False); place(fr,bt,540,CY+120+dy,anchor='c',a=a,sc=0.92 if pressed else 1)
    place(fr,T('Run audit','ib',40,WHITE),540,CY+120+dy,anchor='c',a=a,sc=0.92 if pressed else 1)
    cp=eio(prog(lt,0.45,0.5)); place(fr,cursor(),860-300*cp,CY+330-190*cp,a=a,sc=0.9 if pressed else 1)
# B10 / B23 the real 19-agent rack
AG=['technical','performance','schema','sitemap','content','geo','agentic','backlinks','cluster','local','maps','ecommerce','google','visual','sxo','drift','flow','image-gen','dataforseo']
OPUS={'technical','content','geo','agentic','visual'}
def tile(name,state):
    k=('t2',name,state)
    if k in _TC: return _TC[k]
    fill={'off':'#2A2826','on':'#3A2A22','opus':TERRA,'dim':'#232120'}[state]
    b=rrect(158,96,18,fill,'#3A3734' if state!='opus' else None,2,shadow=False).img.copy(); d=ImageDraw.Draw(b)
    led=(120,116,110) if state in('off','dim') else ((74,222,128) if state=='on' else (255,255,255))
    d.ellipse([14,14,26,26],fill=led+(255,))
    tt=text(name,'mono',19,(235,232,228) if state!='dim' else (110,106,100)); b.alpha_composite(tt.img,(int(79-tt.w/2-tt.ox),int(60-tt.h/2-tt.oy)))
    if state=='opus': o=text('Opus','ib',18,(255,255,255)); b.alpha_composite(o.img,(int(150-o.w-o.ox),int(12-o.oy)))
    sp=S(b); _TC[k]=sp; return sp
def rack(fr,lt,mode):
    k='rack'
    if k not in _TC: _TC[k]=window(900,600,'19 agents',dark=True)
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    for i,n in enumerate(AG):
        r,c=divmod(i,5); x=540-2*173+c*173; y=CY-230+90+r*112+dy
        if r==3: x=540-1.5*173+c*173
        if mode=='boot': st='on' if lt>=0.15+i*0.07 else 'off'
        else: st=('opus' if n in OPUS else 'dim') if lt>=0.25 else 'on'
        place(fr,tile(n,st),x,y,anchor='c',a=a)
def b10(fr,lt,T_,t): rack(fr,lt,'boot')
def b23(fr,lt,T_,t): rack(fr,lt,'opus')
# B11 17 parallel bars
SP=[random.Random(i).uniform(0.6,1.25) for i in range(17)]
def b11(fr,lt,T_,t):
    k='run17'
    if k not in _TC: _TC[k]=window(880,640,'Running · 17 at once')
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    for i in range(17):
        y=CY-320+80+i*31+dy; rect(fr,120,y,840,14,'#EEEAE4',a)
        w_=int(840*cl((lt-0.1)*SP[i]/1.1)); rect(fr,120,y,w_,14,'#22C55E' if w_>=840 else TERRA,a)
# B12-14 single props
def b12(fr,lt,T_,t): show(fr,emoji('⚡',340),540,CY,lt,0,rot=8*math.sin(lt*12)*math.exp(-lt*3))
def b13(fr,lt,T_,t):
    p=eo(prog(lt,0,.35)); place(fr,emoji('🧩',300),540-260*(1-p),CY,anchor='c',a=p,rot=-30*(1-p))
def b14(fr,lt,T_,t):
    k='p404'
    if k not in _TC:
        b=rrect(620,700,30,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy(); tt=T('404','ib',190,TERRA); b.alpha_composite(tt.img,(310-tt.w//2-tt.ox,90-tt.oy)); _TC[k]=soft(b,30)
    tilt=-7*eo(prog(lt,0.35,0.4)); show(fr,_TC[k],540,CY,lt,0,rot=tilt)
    for i,w_ in enumerate([440,380,470,320]):
        tt=max(0,lt-0.35-i*0.07); y=CY+40+i*60+900*tt*tt; r=(i%2*2-1)*60*tt
        if y<1050: place(fr,rrect(w_,22,11,'#E2DED7',shadow=False),540,y,anchor='c',rot=r)
# B15 ChatGPT window with a citation chip
def b15(fr,lt,T_,t):
    k='chat'
    if k not in _TC:
        w=window(900,620,'ChatGPT'); b=w.img.copy(); d=ImageDraw.Draw(b); ox,oy=w.ox,w.oy
        d.rounded_rectangle([ox+420,oy+90,ox+860,oy+170],radius=30,fill=(240,237,232,255)); bars(d,ox+450,oy+118,[300],h=18)
        lg=logo('openai',44,tile=False).img; b.alpha_composite(lg,(ox+40,oy+215))
        bars(d,ox+110,oy+225,[700,640,690,520],h=18,gap=44)
        _TC[k]=S(b,ox,oy)
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    if lt>=0.84:
        al,sc=pop(lt,0.84,.3); ch=_TC.get('cite')
        if ch is None:
            tt=T('yoursite.com','ib',38,(120,60,30)); b=rrect(int(tt.w+70),80,40,'#F5EBE1',TERRA,3,shadow=False).img.copy(); b.alpha_composite(tt.img,(35-tt.ox,int(40-tt.h/2-tt.oy))); ch=soft(b,40); _TC['cite']=ch
        place(fr,ch,540,CY+215,anchor='c',a=al,sc=sc)
# B16 warnings rain into a pile
rw=random.Random(2); WARN=[(rw.uniform(220,860),rw.uniform(0,1.6),rw.uniform(-40,40),rw.uniform(0,1)) for _ in range(14)]
def b16(fr,lt,T_,t):
    for i,(x,t0,r,j) in enumerate(WARN):
        tt=lt-t0
        if tt<0: continue
        ground=880-(i//4)*90-j*30; y=min(ground,100+2200*tt*tt)
        place(fr,emoji('⚠️',150),x,y,anchor='c',rot=r if y>=ground else r*tt*2)
# B17 fix list rows re-sort by priority
PR=[('LOW','#78716C'),('CRITICAL','#DC2626'),('MEDIUM','#D97706'),('HIGH','#EA580C'),('LOW','#78716C')]
ORDER={'CRITICAL':0,'HIGH':1,'MEDIUM':2,'LOW':3}
def row(i):
    k=('row2',i)
    if k in _TC: return _TC[k]
    lab,col=PR[i]; b=rrect(800,92,22,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy(); d=ImageDraw.Draw(b)
    tt=text(lab,'ib',28,(255,255,255)); pw=int(tt.w+36); pl=rrect(pw,48,24,col,shadow=False).img.copy(); pl.alpha_composite(tt.img,(18-tt.ox,int(24-tt.h/2-tt.oy))); b.alpha_composite(pl,(26,22))
    d.rounded_rectangle([pw+60,38,pw+60+[300,380,260,340,280][i],56],radius=9,fill=(226,222,215,255)); sp=S(b); _TC[k]=sp; return sp
def b17(fr,lt,T_,t):
    k='fix'
    if k not in _TC: _TC[k]=window(880,660,'Fix list')
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    srt=sorted(range(5),key=lambda i:(ORDER[PR[i][0]],i)); p=eio(prog(lt,0.55,0.6))
    for i in range(5):
        y0=CY-330+90+i*108; y1=CY-330+90+srt.index(i)*108; y=y0+(y1-y0)*p
        place(fr,row(i),540,y+dy+46,anchor='c',a=a)
# B18 real README results screenshot in a window
def b18(fr,lt,T_,t):
    k='res'
    if k not in _TC:
        w=window(940,660,'claude-seo README · real results'); b=w.img.copy(); im=imgcard(A+'c_seo_results.png',900,r=14,border=None,shadow=False).img
        b.alpha_composite(im,(w.ox+20,w.oy+62)); _TC[k]=S(b,w.ox,w.oy)
    show(fr,_TC[k],540,CY,lt,0)
# B19 clicks chart, Claude tile rides the line
PTS=[(i/40, (i/40)**1.6*0.85+0.08*math.sin(i*1.7)*(i/40)+0.03) for i in range(41)]
def b19(fr,lt,T_,t):
    k='chart'
    if k not in _TC: _TC[k]=window(900,620,'Search Console · clicks',dark=True)
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    p=eio(prog(lt,0.15,1.6)); n=max(2,int(41*p))
    x0,y0,wc,hc=150,CY+230+dy,780,400
    pts=[(x0+u*wc,y0-v*hc) for u,v in PTS[:n]]
    d=ImageDraw.Draw(fr); d.line(pts,fill=(74,222,128,255),width=8,joint='curve')
    place(fr,claude_tile(70),pts[-1][0],pts[-1][1]-20,anchor='c',a=a)
    place(fr,T(f'{10.8*p:.1f}K clicks','ib',56,(255,255,255)),140,CY-200+dy,a=a)
    place(fr,T('week 1','mono',26,(140,136,130)),150,CY+245+dy,a=a)
    w12=T('week 12','mono',26,(140,136,130)); place(fr,w12,930-w12.w,CY+245+dy,a=a)
# B20/B21 terminal
CMDS=['/plugin marketplace add AgriciDaniel/claude-seo','/plugin install claude-seo@agricidaniel-claude-seo','/seo setup']
def b20(fr,lt,T_,t):
    k='term'
    if k not in _TC: _TC[k]=window(960,520,'Terminal',dark=True)
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    for i,c in enumerate(CMDS):
        n=int(len(c)*cl((lt-0.1-i*0.42)/0.38))
        if n>0: place(fr,T('> '+c[:n],'mono',26,(232,228,222)),100,CY-150+i*90+dy)
        if n>=len(c): place(fr,T(str(i+1),'ib',30,TERRA),70,CY-150+i*90+dy)
def b21(fr,lt,T_,t):
    k='term2'
    if k not in _TC: _TC[k]=window(960,520,'Terminal',dark=True)
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    l1='> /seo audit'; l2='  https://yoursite.com'; full=len(l1)+len(l2); n=int(full*cl((lt-0.1)/0.9))
    place(fr,T(l1[:n],'mono',56,(251,191,150)),90,CY-160+dy)
    if n>len(l1): place(fr,T(l2[:n-len(l1)],'mono',56,(251,191,150)),90,CY-60+dy)
    if lt>=1.15:
        pressed=1.29<=lt<1.45
        kk=rrect(240,110,22,'#F4F2EE','#C9C3BA',4,shadow=False); place(fr,kk,540,CY+150+dy,anchor='c',sc=0.9 if pressed else 1,a=eo(prog(lt,1.15,.2)))
        place(fr,T('return','ib',40),540,CY+150+dy,anchor='c',sc=0.9 if pressed else 1,a=eo(prog(lt,1.15,.2)))
# B22 the catch
def b22(fr,lt,T_,t): show(fr,emoji('🎣',330),540,CY,lt,0,rot=12*math.sin(lt*9)*math.exp(-lt*2))
# B24 plan usage fills to red
def b24(fr,lt,T_,t):
    k='use'
    if k not in _TC: _TC[k]=window(880,480,'Claude plan · usage')
    show(fr,_TC[k],540,CY,lt,0); a,dy,_=ent(lt,0)
    p=eio(prog(lt,0.2,2.0)); v=0.3+0.62*p
    rect(fr,140,CY+10+dy,800,60,'#EEEAE4',a)
    col='#22C55E' if v<0.55 else (TERRA if v<0.8 else '#DC2626')
    rect(fr,140,CY+10+dy,int(800*v),60,col,a)
    place(fr,T(f'{int(v*100)}%','ib',90,INK2 if v<0.8 else (220,38,38)),540,CY-110+dy,anchor='c',a=a)
    place(fr,T('one full audit','m',36,(150,146,140)),540,CY+130+dy,anchor='tc',a=a)
# B25 CTA: paper plane + repo pill
def b25(fr,lt,T_,t):
    p=eio(prog(lt,0,1.1)); x=120+800*p; y=CY+120-260*p+60*math.sin(p*3.14)
    d=ImageDraw.Draw(fr)
    for q in range(int(p*30)):
        u=q/30; xx=120+800*u; yy=CY+120-260*u+60*math.sin(u*3.14)
        if q%2==0: d.ellipse([xx-5,yy-5,xx+5,yy+5],fill=(201,195,186,255))
    plane=svg(f'<path d="M8 92 L180 20 L120 176 L92 112 Z" fill="{TERRA}"/><path d="M92 112 L180 20" stroke="#F4F2EE" stroke-width="6"/>',190,190)
    place(fr,plane,x,y,anchor='c')
    if lt>0.8:
        pill=_TC.get('pill45')
        if pill is None:
            g=logo('github',36,tile=False).img; tt=T('github.com/AgriciDaniel/claude-seo','mono',32,INK2); b=rrect(int(tt.w+110),78,39,'#FFFFFF','#E8E4DE',2,shadow=False).img.copy()
            b.alpha_composite(g,(28,21)); b.alpha_composite(tt.img,(78-tt.ox,int(39-tt.h/2-tt.oy))); pill=soft(b,39); _TC['pill45']=pill
        show(fr,pill,540,CY+330,lt,0.8)
TB=[0,1.53,2.91,3.97,5.27,6.27,7.61,8.80,10.61,12.03,14.25,15.58,16.13,16.72,17.94,20.08,22.16,24.14,25.90,28.29,29.81,32.14,32.72,34.29,36.88,40.7]
FN=[b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25]
BEATS=[(TB[i],TB[i+1],FN[i]) for i in range(len(FN))]
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[]
        for x in sys.argv[2:]: ims+=render2(BEATS,caps,TB[-1],None,None,preview=int(float(x)*FPS))
        sheet(ims,'preview.jpg')
    else: render2(BEATS,caps,TB[-1],None,'r45_video.mp4')
