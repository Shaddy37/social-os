from st import *
W=1080*7
def obj(n,x,y,w,rot=0,z=1,sh=True): return f'<img src="file://{RL}{n}.png" class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};{"filter:drop-shadow(0 30px 40px rgba(20,20,40,.18))" if sh else ""}">'
def card(x,y,w,inner,rot=0,z=3,dark=False,pad=28):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};background:{"#0F0F14" if dark else "#fff"};color:{"#E6E6EE" if dark else INK};border-radius:26px;padding:{pad}px;box-shadow:0 24px 60px rgba(15,15,30,.16),inset 0 0 0 1.5px {"#22222B" if dark else LN}">{inner}</div>'
def avi(o,s=56): return f'<img src="file://{AV}{o}.png" style="width:{s}px;height:{s}px;border-radius:{int(s*.26)}px;flex:none">'
def time(x,t,lab):
    return f'<div class="a" style="left:{x}px;top:96px;z-index:4"><div class="m" style="font:800 30px JBM;letter-spacing:2px;color:{G1}">{t}</div><div style="font:900 86px/0.98 Inter;letter-spacing:-4px;margin-top:12px;width:860px">{lab}</div></div>'
def dot(x,y): return f'<div class="a" style="left:{x-22}px;top:{y-22}px;width:44px;height:44px;border-radius:50%;background:#fff;border:9px solid {INK};z-index:5"></div>'
pts=[(160,1180),(1240,1000),(2330,1130),(3390,960),(4460,1120),(5540,990),(6620,1110),(7400,1060)]
d=f'M{pts[0][0]} {pts[0][1]} '+' '.join(f'S {(a[0]+b[0])//2} {b[1]+120 if i%2 else b[1]-120}, {b[0]} {b[1]}' for i,(a,b) in enumerate(zip(pts,pts[1:])))
path=f'<svg class="a" style="left:0;top:0;z-index:2" width="{W}" height="1350"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#6D28D9"/><stop offset=".55" stop-color="#C026D3"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><path d="{d}" fill="none" stroke="url(#g)" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 26"/></svg>'
b=path
# S1 intro
b+=f'''<div class="a" style="left:64px;top:90px;z-index:4"><div class="m" style="font:800 26px JBM;letter-spacing:3px;color:{G1}">ONE LONG DESK · SWIPE</div><div style="font:900 128px/0.92 Inter;letter-spacing:-6.5px;margin-top:20px">My AI<br>workday,<br>{gw("hour by hour.")}</div></div>
{obj("latte",640,560,250,6,3)}{card(110,700,420,f'<div style="display:flex;align-items:center;gap:14px"><span style="font:800 22px JBM;color:{G1}">7:30</span><span style="font:800 28px Inter">No screens yet</span></div><div style="font:500 26px/1.4 Inter;color:{G1};margin-top:10px">Coffee, a walk, then I write the 3 things that must ship today.</div>',-3)}
{card(160,960,360,'<div style="font:800 22px JBM;color:#A3A3AD">today.md</div><div style="font:600 27px/1.6 JBM;margin-top:10px">1. fix search bug<br>2. ship pricing page<br>3. review 2 PRs</div>',2,dark=True)}'''
# S2 9:00 plan
X=1080
b+=time(X+64,'09:00','Plan with the agent. No code yet.')+obj('laptop-open-dark',X+380,560,620,0,1)+card(X+60,520,520,f'<div style="display:flex;align-items:center;gap:12px">{ico("claude",40)}<span style="font:800 26px Inter">Claude Code</span><span style="margin-left:auto;font:700 18px JBM;color:#fff;background:#16A34A;padding:6px 12px;border-radius:8px">PLAN MODE</span></div><div style="font:500 24px/1.6 JBM;margin-top:16px;color:#3A3A44">› fix the search bug<br><span style="color:#9A9AA4">1. read src/search.ts<br>2. find the empty-query crash<br>3. add a test, then fix</span></div>',-2,5)+card(X+130,1000,380,'<div style="font:800 26px Inter">I read the plan first.</div><div style="font:500 24px/1.4 Inter;color:#6B6B76;margin-top:8px">5 minutes here saves an hour of undo.</div>',3,5)
# S3 10:30 parallel agents
X=2160
term=lambda lg,nm,task,st,col: f'<div style="display:flex;align-items:center;gap:12px">{(avi(lg[1:],38) if lg.startswith("@") else ico(lg,34,"#fff"))}<span style="font:800 24px Inter;color:#fff">{nm}</span><span style="margin-left:auto;font:700 17px JBM;color:{col}">{st}</span></div><div style="font:500 22px/1.5 JBM;margin-top:12px;color:#A3A3AD">{task}</div>'
b+=time(X+64,'10:30','3 agents work. I just review.')
b+=card(X+90,470,560,term('claude','Claude Code','› fix search bug<br>  ✓ test added · editing 2 files','RUNNING','#86EFAC'),-4,4,True)
b+=card(X+300,700,560,term('openai','Codex','› build pricing page<br>  writing components/Pricing.tsx','RUNNING','#86EFAC'),2,5,True)
b+=card(X+120,930,560,term('@anomalyco','OpenCode','› write release notes<br>  ✓ done, waiting for you','DONE','#FDBA74'),-2,6,True)
b+=obj('headphones',X+880,420,330,14,1)
# S4 13:00 lunch
X=3240
b+=time(X+64,'13:00','Lunch. The agents keep going.')+obj('salad',X+80,560,560,-6,2)+obj('phone',X+760,840,480,12,3)
b+=card(X+520,560,500,f'<div style="display:flex;align-items:center;gap:14px">{avi("github" if False else "vercel",0)}{ico("github",44)}<div><div style="font:800 24px Inter">GitHub</div><div style="font:500 20px Inter;color:{G1}">now</div></div></div><div style="font:700 28px/1.35 Inter;margin-top:14px">PR #212 is ready for review</div><div style="font:500 22px Inter;color:{G1};margin-top:6px">fix: crash on empty search · +38 −6</div>',4,6)
# S5 15:00 review
X=4320
chk=lambda t: f'<div style="display:flex;align-items:center;gap:14px;padding:14px 0;border-top:1.5px solid {LN};font:600 26px Inter"><span style="width:34px;height:34px;border-radius:50%;background:#16A34A;color:#fff;display:inline-flex;align-items:center;justify-content:center;font:900 20px Inter">✓</span>{t}</div>'
b+=time(X+64,'15:00','Review. Merge only on green.')
b+=card(X+80,500,640,f'<div style="display:flex;align-items:center;gap:12px">{ico("github",40)}<span style="font:800 28px Inter">fix: crash on empty search</span></div><div style="font:600 22px JBM;color:{G1};margin:10px 0 14px">#212 · 2 files changed</div>{chk("tests · 48 passed")}{chk("lint · clean")}{chk("preview deploy · ready")}<div style="margin-top:18px;display:inline-block;font:800 26px Inter;color:#fff;background:#16A34A;padding:16px 28px;border-radius:14px">Merge pull request</div>',-2,4,pad=34)
b+=obj('notebook',X+820,880,440,10,2)+card(X+700,560,300,'<div style="font:800 24px Inter">My rule</div><div style="font:500 24px/1.4 Inter;color:#6B6B76;margin-top:8px">I read every diff. Agents write, I approve.</div>',5,5)
# S6 17:30 ship
X=5400
b+=time(X+64,'17:30','Ship it, then tell Google.')
b+=card(X+80,500,600,f'<div style="display:flex;align-items:center;gap:14px">{ico("cloudflare",48,"#F38020")}<span style="font:800 28px Inter">Deploy</span><span style="margin-left:auto;font:800 20px JBM;color:#16A34A">● LIVE</span></div><div style="font:500 24px/1.6 JBM;color:#3A3A44;margin-top:14px">main → production<br><span style="color:#9A9AA4">built in 41s</span></div>',-3,4)
b+=card(X+260,820,600,'<div style="font:800 22px JBM;color:#A3A3AD">ping.sh</div><div style="font:500 24px/1.6 JBM;margin-top:10px">curl -X POST /indexnow<br><span style="color:#86EFAC">✓ 3 URLs submitted</span></div>',3,5,True)
b+=obj('macmini',X+860,1000,460,-4,2)
# S7 18:00 close
X=6480
b+=f'''<div class="a" style="left:{X+64}px;top:96px;z-index:4"><div class="m" style="font:800 30px JBM;letter-spacing:2px;color:{G1}">18:00</div><div style="font:900 104px/0.95 Inter;letter-spacing:-5px;margin-top:12px">Laptop closed.<br>{gw("Agents off.")}</div></div>
{obj("laptop",X+300,560,620,-3,2)}{obj("sleepmask",X+90,820,360,8,3)}
<div class="a" style="left:{X+64}px;right:64px;top:1030px;width:952px;z-index:6;border-radius:28px;border:3px solid {INK};background:#fff;padding:30px 34px;box-shadow:0 10px 0 {INK};display:flex;align-items:center;gap:24px"><div><div style="font:700 26px Inter;color:{G1}">Want my exact day template?</div><div style="font:900 64px/1 Inter;letter-spacing:-2.5px;margin-top:8px">Comment {gw("DAY")}</div></div><div style="margin-left:auto;font:900 60px Inter">→</div></div>'''
for (x,y) in pts[1:7]: b+=dot(x,y)
for i in range(7): b+=f'<div class="a" style="left:{i*1080+64}px;bottom:44px;width:952px;display:flex;justify-content:space-between;font:600 22px Inter;color:#8A8A94;z-index:9"><span>@shadabdoai</span><span class="m" style="font-size:20px;letter-spacing:2px">{i+1:02d} / 07</span><span style="font:700 22px Inter;color:{INK}">{"keep swiping →" if i<6 else ""}</span></div>'
html=page(b).replace('width:1080px;height:1350px',f'width:{W}px;height:1350px')
os.makedirs('out/pano',exist_ok=True); open('out/pano/full.html','w').write(html)
