from st import *
PAPER='#FFFEFA'; RED='#E11D48'; N=7; P=[]
def code(lines,hl=None,fs=30):
    out=''
    for i,l in enumerate(lines):
        bg=f'background:{RED}14;' if hl and i in hl else ''
        out+=f'<div style="display:flex;{bg}"><span style="width:58px;color:#B9B9C2;flex:none;text-align:right;padding-right:18px">{i+1}</span><span style="white-space:pre">{e(l)}</span></div>'
    return f'<div style="font:500 {fs}px/1.6 JBM;color:#2A2A33">{out}</div>'
def sheet(x,y,w,inner,rot=0,z=2,pad=40,marks=(),fs=30,hdr=0):
    lh=fs*1.6; cw=fs*0.6
    sv=''
    for m in marks:
        k,i,c0,c1=m[:4]
        cy=pad+hdr+i*lh+lh/2; x0=pad+58+c0*cw-10; x1=pad+58+c1*cw+10
        if k=='under': sv+=f'<path d="M{x0} {cy+lh*.42} Q {(x0+x1)/2} {cy+lh*.30} {x1} {cy+lh*.40}" stroke-width="7"/>'
        elif k=='strike': sv+=f'<path d="M{x0} {cy+3} Q {(x0+x1)/2} {cy-5} {x1} {cy+1}" stroke-width="7"/>'
        elif k=='circle': sv+=f'<ellipse cx="{(x0+x1)/2}" cy="{cy}" rx="{(x1-x0)/2+14}" ry="{lh*.62}" transform="rotate(-1.5 {(x0+x1)/2} {cy})" stroke-width="7"/>'
        elif k=='box':
            i2=m[4]; y0=pad+hdr+i*lh-8; y1=pad+hdr+(i2+1)*lh+8
            sv+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="26" stroke-width="7"/>'
        elif k=='brace':
            i2=m[4]; y0=pad+hdr+i*lh; y1=pad+hdr+(i2+1)*lh; xx=pad+40
            sv+=f'<path d="M{xx} {y0} C {xx-34} {y0+20}, {xx-34} {y1-20}, {xx} {y1}" stroke-width="7"/>'
    ov=f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="10" height="10" fill="none" stroke="{RED}" stroke-linecap="round" stroke-linejoin="round">{sv}</svg>' if sv else ''
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:{PAPER};padding:{pad}px;box-shadow:0 2px 0 #E8E6DD,0 30px 60px rgba(30,20,10,.16);z-index:{z};background-image:linear-gradient(#F1EFE6 1.5px,transparent 1.5px);background-size:100% 48px">{inner}{ov}</div>'
def ink(svgbody,x=0,y=0,w=1080,h=1350,z=6): return f'<svg class="a" style="left:{x}px;top:{y}px;z-index:{z}" width="{w}" height="{h}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{svgbody}</svg>'
def note(x,y,w,t,fs=40,rot=-2,z=7): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);font:900 {fs}px/1.12 Inter;letter-spacing:-1px;color:{RED};z-index:{z}">{t}</div>'
def head(n,t,sub): return f'<div class="a" style="left:64px;top:80px;right:64px;z-index:8"><div class="m" style="font:800 24px JBM;letter-spacing:3px;color:{RED}">NOTE {n} / 5</div><div style="font:900 80px/0.98 Inter;letter-spacing:-3.5px;margin-top:12px">{t}</div><div style="font:600 32px Inter;color:{G1};margin-top:14px">{sub}</div></div>'
desk=f'<div class="a" style="inset:0;background:#EDEBE4"></div>'
# 1 cover
P.append(page(desk+sheet(90,330,900,f'<div style="display:flex;justify-content:space-between;font:700 24px JBM;color:{G1};margin-bottom:20px"><span>PR #48 · feat: user dashboard</span><span>+412 −18</span></div>'+code(['const API_KEY = "sk-live-9f2c..."','const q = "SELECT * FROM users WHERE id=" + id','for (const u of users) {','  await fetch(`/api/orders/${u.id}`)','}','try { charge(user) } catch (e) {}'],[0,1,3,5],28),-3,marks=[('circle',0,16,31),('under',1,10,45),('under',3,2,36),('circle',5,22,33)],fs=28,hdr=49)+
f'<div class="a" style="right:70px;top:820px;transform:rotate(-12deg);border:8px solid {RED};color:{RED};font:900 56px Inter;letter-spacing:2px;padding:12px 26px;border-radius:14px;z-index:8;background:{PAPER}cc">CHANGES<br>REQUESTED</div>'+
f'<div class="a" style="left:64px;top:76px;z-index:8"><div class="m" style="font:800 24px JBM;letter-spacing:3px;color:{RED}">CODE REVIEW · FOR PROS</div><div style="font:900 96px/0.94 Inter;letter-spacing:-4.5px;margin-top:14px">I red-penned an<br>AI’s pull request.</div></div>'+
f'<div class="a" style="left:64px;top:1130px;font:800 40px Inter;z-index:8">5 notes. Each one ships to prod daily.</div>'+foot(1,N),'#EDEBE4'))
# 2 secret
P.append(page(desk+head(1,'A live key in the code.','Agents copy keys from your .env “to make it work”.')+sheet(64,420,700,code(['// lib/stripe.ts','import Stripe from "stripe"','','const API_KEY = "sk-live-9f2c..."','export const stripe =','  new Stripe(API_KEY)'],[3]),-1.5,marks=[('circle',3,16,32)])+note(780,470,260,'Rotate it today.',46,4)+
sheet(560,940,460,f'<div style="font:600 28px/1.6 JBM"><span style="color:{RED}">+</span> process.env.STRIPE_KEY<br><span style="color:#16A34A">+</span> .env in .gitignore<br><span style="color:#16A34A">+</span> gitleaks in CI</div>',3,4,30)+foot(2,N),'#EDEBE4'))
# 3 sql injection
P.append(page(desk+head(2,'String-built SQL.','One quote mark in the URL and your table is public.')+sheet(80,420,920,code(['app.get("/user", async (req, res) => {','  const q = "SELECT * FROM users',"    WHERE id=\" + req.query.id",'  res.json(await db.query(q))','})'],[1,2]),1,marks=[('under',1,12,32),('circle',2,13,32)])+note(120,880,520,f'Use a parameter:<br><span style="font:700 34px JBM">WHERE id = $1</span>',46,-2)+
sheet(640,960,380,f'<div style="font:900 30px/1.3 Inter;color:{INK}">Try it yourself:</div><div style="font:600 26px/1.5 JBM;margin-top:8px;color:{G1}">?id=1 OR 1=1</div>',4,4,28)+foot(3,N),'#EDEBE4'))
# 4 N+1
P.append(page(desk+head(3,'200 requests for one page.','A loop with await inside. Classic N+1.')+sheet(64,430,640,code(['const users = await getUsers()','for (const u of users) {','  u.orders = await','    fetch(`/api/orders/${u.id}`)','}'],[1,2,3]),-2,marks=[('brace',1,0,0,3),('under',2,11,16)])+f'<div class="a" style="left:740px;top:580px;width:160px;text-align:center;font:900 70px Inter;color:{RED};z-index:7">×200</div>'+
note(640,800,380,'One query with a join. Or batch it.',42,3)+sheet(120,1000,560,f'<div style="font:600 28px/1.6 JBM"><span style="color:#16A34A">+</span> getUsersWithOrders()<br><span style="color:#8A8A94">  // 1 request, not 200</span></div>',-1,4,28)+foot(4,N),'#EDEBE4'))
# 5 swallowed error
P.append(page(desk+head(4,'An empty catch.','The payment fails. Nobody finds out.')+sheet(150,430,780,code(['try {','  await charge(user, amount)','} catch (e) {','  ','}','showSuccess()'],[2,3,4],34),2,marks=[('box',2,0,13,4)],fs=34)+note(560,900,460,'Log it. Rethrow it. Never empty.',44,-3)+
sheet(90,1030,440,f'<div style="font:600 26px/1.6 JBM"><span style="color:#16A34A">+</span> eslint: no-empty</div>',-2,4,26)+foot(5,N),'#EDEBE4'))
# 6 no tests
P.append(page(desk+head(5,'412 lines. 0 tests.','If it isn’t tested, the agent will break it next week.')+sheet(64,440,560,f'<div style="font:700 26px JBM;color:{G1};margin-bottom:14px">Files changed (9)</div>'+code(['src/dashboard.tsx      +188','src/api/orders.ts       +96','src/lib/stripe.ts       +41','src/hooks/useUser.ts    +87','tests/                   0'],[4],28),-1,marks=[('circle',4,0,26)],fs=28,hdr=45)+note(660,450,360,'No test, no merge.',54,5)+
sheet(640,800,380,f'<div style="font:900 30px Inter;color:{INK};margin-bottom:10px">Ask the agent:</div><div style="font:600 27px/1.45 Inter;color:#3A3A44">“Write a failing test for each change first. Then make it pass.”</div>',3,4,30)+foot(6,N),'#EDEBE4'))
# 7 checklist
items=['No secrets in code','No string-built SQL','No await inside loops','No empty catch','A test for every change']
P.append(page(desk+f'<div class="a" style="left:64px;top:80px;z-index:8"><div style="font:900 96px/0.94 Inter;letter-spacing:-4.5px">My 5-line review<br>{gw("checklist.")}</div></div>'+
sheet(64,360,952,''.join(f'<div style="display:flex;align-items:center;gap:24px;padding:16px 0;font:800 42px Inter"><span style="width:54px;height:54px;border:5px solid {INK};border-radius:10px;display:inline-flex;align-items:center;justify-content:center;color:{RED};font:900 44px Inter">✓</span>{t}</div>' for t in items),-1,2,46)+
f'''<div class="a" style="left:64px;right:64px;top:1030px;border-radius:28px;border:3px solid {INK};background:#fff;padding:26px 34px;box-shadow:0 10px 0 {INK};z-index:8"><div style="font:700 26px Inter;color:{G1}">Want it as a review prompt for your agent?</div><div style="font:900 64px/1 Inter;letter-spacing:-2.5px;margin-top:6px">Comment {gw("REVIEW")}</div></div>'''+foot(7,N,swipe=False),'#EDEBE4'))
save('red',P)
