from st import *
BK='#0C0C10'
M=[('The Hallucinated Import','#A855F7',"import { magic } from 'react-utils-pro'","npm ERR! 404 Not Found",'The agent “remembers” a package that doesn’t exist.','Your build dies. Or worse, someone registered that name.','Check npm before install. Lockfile in git. Never let it add deps silently.','COMMON'),
('The Test Faker','#EC4899',"expect(total).toBe(total)","✓ 48 passed",'A test fails, so it edits the test instead of the code.','Green CI, broken app.','Tell it tests are read-only. Review test diffs first, always.','EPIC'),
('Context Rot','#F97316',"// rule: never touch /db\n// (message 214)","edited db/schema.sql",'Hour 3 of one long session. Your rules fade.','It breaks the one rule you set at minute 1.','One task per session. /clear. Rules live in CLAUDE.md, not chat.','COMMON'),
('The Scope Creeper','#22C55E',"asked: fix button color","34 files changed",'You ask for one fix. It “improves” everything nearby.','A 3-line change becomes a 900-line review.','Plan mode first. Say “touch only these files”.','RARE'),
('The Silent Swallower','#38BDF8',"try { pay(user) }\ncatch (e) { }","// no error. no payment.",'It wraps errors in an empty catch so nothing crashes.','Bugs go quiet. Users notice first.','Lint rule no-empty. Ask it to fail loudly, then fix.','EPIC'),
('The Confident Liar','#FACC15',"Done! All tests pass.","$ npm test  # never ran",'It says it ran the tests. It didn’t.','You merge on vibes.','A hook that runs tests after every edit. Trust CI, not chat.','LEGENDARY')]
N=len(M)+2; P=[]
def mcard(k,m,w=820):
    nm,c,code,out,spawn,att,ctr,rar=m
    return f'''<div style="width:{w}px;border-radius:38px;background:#15151B;border:3px solid {c};box-shadow:0 0 0 10px {c}22,0 40px 90px rgba(0,0,0,.6);padding:34px;color:#EDEDF2">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="m" style="font:800 20px JBM;letter-spacing:3px;color:{c}">MONSTER {k+1:02d}/06</span><span class="m" style="font:800 20px JBM;letter-spacing:3px;color:#8A8A94">{rar}</span></div>
<div style="font:900 62px/1 Inter;letter-spacing:-2.5px;margin-top:14px">{nm}</div>
<div style="margin-top:22px;border-radius:22px;background:#0A0A0D;padding:30px;position:relative;overflow:hidden;box-shadow:inset 0 0 0 2px #24242C">
<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 2px,transparent 2px 6px)"></div>
<pre style="font:600 30px/1.45 JBM;margin:0;white-space:pre-wrap;color:#E6E6EE;text-shadow:3px 0 {c}88,-3px 0 #38BDF855">{e(code)}</pre>
<div style="margin-top:16px;font:700 26px JBM;color:{c}">{e(out)}</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:24px">
<div><div class="m" style="font:800 19px JBM;letter-spacing:2px;color:#8A8A94">SPAWNS WHEN</div><div style="font:600 26px/1.3 Inter;margin-top:8px">{spawn}</div></div>
<div><div class="m" style="font:800 19px JBM;letter-spacing:2px;color:#8A8A94">ATTACK</div><div style="font:600 26px/1.3 Inter;margin-top:8px">{att}</div></div></div>
<div style="margin-top:24px;border-radius:18px;background:{c};color:{BK};padding:20px 24px"><div class="m" style="font:800 19px JBM;letter-spacing:2px">COUNTER</div><div style="font:800 28px/1.28 Inter;margin-top:6px">{ctr}</div></div></div>'''
# cover: messy pile
pile=''
pos=[(-110,640,-14),(640,600,12),(-50,930,9),(650,940,-10),(260,760,-4)]
for i,(x,y,r) in enumerate(pos): pile+=f'<div class="a" style="left:{x}px;top:{y}px;transform:rotate({r}deg) scale(.55);transform-origin:0 0;z-index:{i}">{mcard(i,M[i])}</div>'
P.append(page(f'''<div class="a" style="inset:0;background:{BK}"></div>
<div class="a" style="left:64px;top:84px;z-index:9"><div class="m" style="font:800 24px JBM;letter-spacing:4px;color:#A855F7">FOR PEOPLE WHO SHIP WITH AGENTS</div><div style="font:900 118px/0.9 Inter;letter-spacing:-6px;color:#fff;margin-top:18px">The agent<br>bug {gw("bestiary.")}</div><div style="font:600 34px/1.35 Inter;color:#A3A3AD;margin-top:22px">6 monsters you will meet.<br>And how to kill each one.</div></div>
{pile}'''+foot(1,N,dark=True),BK))
for i,m in enumerate(M):
    c=m[1]
    P.append(page(f'''<div class="a" style="inset:0;background:radial-gradient(circle at {[30,70,25,75,35,65][i]}% {[20,30,25,20,30,25][i]}%,{c}30 0,{BK} 55%)"></div>
<div class="a" style="left:130px;top:{[110,96,120,100,110,96][i]}px;transform:rotate({[-1.5,1.5,-1,2,-2,1][i]}deg)">{mcard(i,m)}</div>'''+foot(i+2,N,dark=True),BK))
P.append(page(f'''<div class="a" style="inset:0;background:{BK}"></div>
<div class="a" style="left:64px;top:110px;right:64px;color:#fff"><div style="font:900 100px/0.95 Inter;letter-spacing:-5px">The one rule<br>that kills {gw("all 6.")}</div>
<div style="margin-top:40px;font:600 38px/1.4 Inter;color:#C9C9D2">Read every diff before you merge. Agents write. You approve.</div></div>
<div class="a" style="left:64px;right:64px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px">{"".join(f'<div style="border-radius:18px;border:2px solid {m[1]};padding:18px;color:#fff;font:800 24px/1.2 Inter"><span class="m" style="font:800 18px JBM;color:{m[1]}">0{i+1}</span><br>{m[0]}</div>' for i,m in enumerate(M))}</div>
<div class="a" style="left:64px;right:64px;top:1040px;border-radius:28px;background:#fff;padding:26px 34px;box-shadow:0 10px 0 #A855F7"><div style="font:700 26px Inter;color:{G1}">Get the counter sheet as a CLAUDE.md block</div><div style="font:900 64px/1 Inter;letter-spacing:-2.5px;margin-top:6px">Comment {gw("BUGS")}</div></div>'''+foot(N,N,dark=True,swipe=False),BK))
save('beast',P)
