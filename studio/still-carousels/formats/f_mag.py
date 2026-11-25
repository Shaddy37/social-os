from st import *
N=7; P=[]
CR='#F4EFE6'  # paper
def obj(n,x,y,w,rot=0,z=1): return f'<img src="file://{RL}{n}.png" class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};filter:drop-shadow(0 30px 40px rgba(20,20,40,.22))">'
def folio(i,sec): return f'<div class="a" style="left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font:700 20px JBM;letter-spacing:2px;color:#8A8A94"><span>@shadabdoai · NO. 01</span><span>{sec}</span><span>{i:02d}</span></div>'
bars=''.join(f'<span style="display:inline-block;width:{w}px;height:110px;background:{INK};margin-right:{g}px"></span>' for w,g in [(4,3),(2,5),(6,2),(3,4),(2,2),(5,5),(3,2),(2,4),(6,3),(2,2),(4,5),(3,3),(2,2),(5,4),(2,3),(4,2),(3,5),(6,2),(2,3),(3,4)])
# 1 COVER
P.append(page(f'''<div class="a" style="left:0;top:0;right:0;bottom:0;background:{CR}"></div>
<div class="a" style="left:50px;top:40px;font:900 196px/0.85 Inter;letter-spacing:-12px">SHADAB<br>DO AI</div>
<div class="a" style="right:60px;top:56px;text-align:right;font:800 22px JBM;letter-spacing:2px;line-height:1.6">NO. 01<br>DEC 2026<br>FREE</div>
<div class="a" style="left:0;right:0;top:400px;height:10px;background:{GR}"></div>
{obj("keyboard",300,520,900,-14,2)}
<div class="a" style="left:60px;top:450px;width:420px;z-index:3"><div style="font:800 22px JBM;letter-spacing:3px;color:#DB2777">THE PROMPT ISSUE</div><div style="font:900 76px/0.95 Inter;letter-spacing:-3.5px;margin-top:14px">7 lines<br>that make<br>any AI<br>smarter</div></div>
<div class="a" style="left:60px;top:1010px;width:420px;font:700 28px/1.35 Inter;z-index:3;border-top:3px solid {INK};padding-top:18px">Plus: the one question I ask before every big task <span style="color:#DB2777">→ p.4</span></div>
<div class="a" style="right:60px;bottom:60px;background:#fff;padding:18px 20px 12px;z-index:3"><div style="display:flex;align-items:flex-end">{bars}</div><div class="m" style="font:600 16px JBM;letter-spacing:4px;margin-top:6px">0 12026 01 7</div></div>''',CR))
# 2 CONTENTS
items=[('Ask me first','04'),('Two levels','04'),('The harsh critic','05'),('Pick and defend','05'),('Plan, then wait','06'),('The blind spot','06'),('Half the words','06')]
P.append(page(f'''<div class="a" style="left:0;top:0;right:0;bottom:0;background:#fff"></div>
<div class="a" style="left:64px;top:80px;font:900 150px/0.85 Inter;letter-spacing:-9px">Con-<br>tents</div>
<div class="a" style="left:560px;top:96px;width:456px;font:500 28px/1.45 Inter;color:{G1}">Short prompts I paste every day. They work in ChatGPT, Claude, Gemini and any coding agent.</div>
<div class="a" style="left:64px;right:64px;top:420px;border-top:4px solid {INK}">{"".join(f'<div style="display:flex;align-items:baseline;gap:26px;padding:22px 0;border-bottom:1.5px solid {LN}"><span class="m" style="font:800 26px JBM;color:#DB2777;width:60px">0{k+1}</span><span style="font:800 46px Inter;letter-spacing:-1.5px">{t}</span><span style="flex:1;border-bottom:3px dotted #D4D4DA;margin:0 10px;transform:translateY(-10px)"></span><span class="m" style="font:800 28px JBM">p.{p}</span></div>' for k,(t,p) in enumerate(items))}</div>'''+folio(2,'CONTENTS')))
# 3 FEATURE OPENER (pull quote)
P.append(page(f'''<div class="a" style="left:0;top:0;width:1080px;height:760px;background:{INK}"></div>
<div class="a" style="left:40px;top:-60px;font:900 520px/1 Inter;color:#26262E">“</div>
<div class="a" style="left:64px;top:210px;right:64px;font:900 104px/0.98 Inter;letter-spacing:-5px;color:#fff">Give it context,<br>not {gw("compliments.")}</div>
<div class="a" style="left:64px;top:560px;font:700 26px JBM;letter-spacing:2px;color:#A3A3AD">THE WHOLE ISSUE IN ONE LINE</div>
<div class="a" style="left:64px;top:830px;width:450px;font:500 29px/1.5 Inter;color:#2A2A33"><span style="float:left;font:900 150px/0.8 Inter;margin:8px 16px 0 0;color:#DB2777">M</span>ost bad answers are not the model’s fault. We type 4 words and expect it to read our mind.</div>
<div class="a" style="left:566px;top:830px;width:450px;font:500 29px/1.5 Inter;color:#2A2A33">These 7 lines fix that. Each one makes the AI ask, check or cut, before it guesses. Save the issue. Use one today.</div>'''+folio(3,'FEATURE')))
# 4 two prompts spread
def pr(n,t,use,x,y,w,rot,bg):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:{bg};padding:40px 40px 34px;box-shadow:0 24px 50px rgba(15,15,30,.14)"><div style="display:flex;justify-content:space-between;font:800 22px JBM;letter-spacing:2px;color:#8A8A94"><span>PROMPT</span><span>0{n}</span></div><div style="font:800 44px/1.2 Inter;letter-spacing:-1.2px;margin-top:22px">“{t}”</div><div style="font:600 25px/1.4 Inter;color:{G1};margin-top:22px;border-top:2px solid rgba(0,0,0,.08);padding-top:16px"><b style="color:{INK}">Use it when:</b> {use}</div></div>'
P.append(page(f'''<div class="a" style="left:0;top:0;right:0;bottom:0;background:{CR}"></div>
<div class="a" style="left:64px;top:70px;font:900 260px/0.8 Inter;letter-spacing:-16px;color:{INK}">01<span style="color:#DB2777">/</span>02</div>
{pr(1,"Before you start, ask me 5 questions you need answered.","the task is big and you are still fuzzy on it.",64,370,600,-2,"#fff")}
{pr(2,"Explain it like I’m new. Then again like I’m an expert.","you are learning something and want both levels.",420,780,600,2.5,"#FFF7D6")}'''+folio(4,'PROMPTS'),CR))
# 5 anatomy diagram for prompt 3+4
P.append(page(f'''<div class="a" style="left:64px;top:70px;font:800 24px JBM;letter-spacing:3px;color:#DB2777">03 + 04 · ANATOMY</div>
<div class="a" style="left:64px;right:64px;top:130px;font:900 84px/0.98 Inter;letter-spacing:-4px">Make it argue<br>with itself.</div>
<div class="a" style="left:64px;right:64px;top:420px;border:4px solid {INK};padding:44px;font:800 50px/1.35 Inter;letter-spacing:-1.5px">What would a <span style="background:#FCE7F3;padding:0 8px">harsh critic</span> say about this? Then give me <span style="background:#EDE9FE;padding:0 8px">3 options</span>, <span style="background:#FFEDD5;padding:0 8px">pick one</span> and defend it.</div>
<svg class="a" style="left:0;top:0" width="1080" height="1350"><path d="M330 760 C330 850, 200 860, 180 930" fill="none" stroke="{INK}" stroke-width="3"/><path d="M620 830 C620 900, 560 900, 540 960" fill="none" stroke="{INK}" stroke-width="3"/><path d="M800 830 C800 900, 880 920, 890 960" fill="none" stroke="{INK}" stroke-width="3"/></svg>
<div class="a" style="left:64px;top:940px;width:300px;font:600 27px/1.35 Inter"><b style="font-weight:900;color:#DB2777">The critic</b><br>finds the holes you can’t see in your own work.</div>
<div class="a" style="left:400px;top:970px;width:290px;font:600 27px/1.35 Inter"><b style="font-weight:900;color:#6D28D9">3 options</b><br>stops it from handing you the first idea.</div>
<div class="a" style="left:730px;top:970px;width:290px;font:600 27px/1.35 Inter"><b style="font-weight:900;color:#EA580C">Defend it</b><br>makes it show its reasons, so you can judge.</div>'''+folio(5,'ANATOMY')))
# 6 rapid fire grid
blk=lambda n,t,c,fg='#fff',span='': f'<div style="background:{c};color:{fg};padding:34px;display:flex;flex-direction:column;justify-content:space-between;{span}"><div class="m" style="font:800 24px JBM;opacity:.7">0{n}</div><div style="font:900 44px/1.08 Inter;letter-spacing:-1.5px">“{t}”</div></div>'
P.append(page(f'''<div class="a" style="left:64px;top:70px;font:900 120px/0.9 Inter;letter-spacing:-7px">Rapid<br>fire.</div>
<div class="a" style="left:560px;top:90px;width:456px;font:600 30px/1.4 Inter;color:{G1}">The last 3. Shortest ones, biggest change.</div>
<div class="a" style="left:64px;right:64px;top:360px;height:860px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px">
{blk(5,"Show me your plan. Wait for my OK.",INK,"#fff","grid-row:span 2")}{blk(6,"What am I not asking that I should?","#DB2777")}{blk(7,"Rewrite this in half the words.","#FFF7D6",INK)}</div>'''+folio(6,'RAPID FIRE')))
# 7 back cover
P.append(page(f'''<div class="a" style="left:0;top:0;right:0;bottom:0;background:{CR}"></div>
<div class="a" style="left:64px;top:80px;font:800 24px JBM;letter-spacing:3px">NEXT ISSUE · NO. 02</div>
<div class="a" style="left:64px;top:140px;right:64px;font:900 110px/0.92 Inter;letter-spacing:-6px">The agent<br>issue.</div>
<div class="a" style="left:64px;top:390px;width:600px;font:600 32px/1.4 Inter;color:{G1}">How I run 3 coding agents at once without losing a day of work.</div>
{obj("notebook",470,420,620,12,1)}
<div class="a" style="left:64px;right:64px;top:930px;background:#fff;padding:40px;box-shadow:0 24px 60px rgba(15,15,30,.14);z-index:3"><div style="font:700 30px Inter;color:{G1}">Get all 7 prompts as one printable page</div><div style="font:900 96px/1 Inter;letter-spacing:-4px;margin-top:14px">Comment {gw("ISSUE")}</div></div>''',CR))
save('mag',P)
