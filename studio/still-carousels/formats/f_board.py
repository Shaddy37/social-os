from st import *
NS=6; W=1080*NS; BG='#FAFAF7'
def note(x,y,w,txt,c='#FFF1A8',rot=-2,fs=34,z=4,h=None):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;{f"height:{h}px;" if h else ""}transform:rotate({rot}deg);background:{c};padding:26px 28px;font:800 {fs}px/1.22 Inter;letter-spacing:-.6px;box-shadow:0 14px 28px rgba(60,50,0,.14);z-index:{z}">{txt}<div style="position:absolute;left:50%;top:-14px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a8a,#d22 70%);box-shadow:0 4px 6px rgba(0,0,0,.25)"></div></div>'
def mk(x,y,t,size=80,col=INK,w=900): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;font:900 {size}px/0.98 Inter;letter-spacing:-{size*.045:.1f}px;color:{col};z-index:3">{t}</div>'
def step(x,n,t): return f'<div class="a" style="left:{x}px;top:90px;z-index:3;display:flex;align-items:center;gap:22px"><span style="width:84px;height:84px;border-radius:50%;border:6px solid {INK};display:inline-flex;align-items:center;justify-content:center;font:900 46px Inter">{n}</span><span style="font:900 76px/0.98 Inter;letter-spacing:-3.5px;width:820px">{t}</span></div>'
def chip(t,c='#fff',bd=INK,fs=48): return f'<span style="display:inline-block;background:{c};border:4px solid {bd};border-radius:18px;padding:14px 22px;font:800 {fs}px JBM;margin:0 8px 14px 0;white-space:pre">{t}</span>'
svg=[]  # marker strokes across whole board
def arrow(d,col=INK,w=9,head=True):
    svg.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {"marker-end=\"url(#ah)\"" if head else ""}/>')
b=f'<div class="a" style="left:0;top:0;width:{W}px;height:1350px;background:{BG};background-image:linear-gradient(#EEEDE6 2px,transparent 2px),linear-gradient(90deg,#EEEDE6 2px,transparent 2px);background-size:90px 90px"></div>'
b+=f'<div class="a" style="left:0;top:0;width:{W}px;height:26px;background:#C9CBD1"></div><div class="a" style="left:0;bottom:0;width:{W}px;height:26px;background:#C9CBD1"></div>'
# S1
b+=f'<div class="a" style="left:64px;top:96px;font:800 26px JBM;letter-spacing:3px;color:#6D28D9;z-index:3">AI FOR TOTAL BEGINNERS</div>'
b+=mk(64,150,f'How ChatGPT<br>actually<br>{gw("answers you.")}',124)
b+=note(80,720,430,'Explained on one whiteboard. No maths, promise.','#FFF1A8',-3,40)
b+=note(560,820,400,f'<div style="display:flex;align-items:center;gap:14px">{ico("openai",54)}{ico("claude",54)}{ico("gemini",54)}</div><div style="margin-top:14px">Works the same for all of them.</div>','#FFD6E8',3,32)
arrow('M760 760 C 900 640, 1000 600, 1180 640','#6D28D9')
# S2 tokens
X=1080
b+=step(X+64,1,'Your words get chopped into tokens.')
b+=f'<div class="a" style="left:{X+70}px;top:430px;z-index:3;font:800 56px Inter;color:{G1}">“I love pizza”</div>'
b+=f'<div class="a" style="left:{X+70}px;top:640px;width:950px;z-index:3">{chip("I","#EDE9FE","#6D28D9")}{chip(" love","#FCE7F3","#DB2777")}{chip(" pizza","#FFEDD5","#EA580C")}</div>'
arrow(f'M{X+330} 520 C {X+330} 570, {X+300} 590, {X+300} 625')
b+=note(X+90,860,520,'A token is a chunk of text. In English, about 4 characters.','#FFF1A8',-2,36)
b+=note(X+640,900,370,'That’s why long chats “cost” more.','#D9F99D',4,32)
arrow(f'M{X+880} 1120 C {X+1000} 1180, {X+1100} 1160, {X+1200} 1080','#DB2777')
# S3 next token guess
X=2160
b+=step(X+64,2,'Then it guesses the next token.')
b+=f'<div class="a" style="left:{X+70}px;top:420px;font:800 54px Inter;z-index:3">The sky is <span style="border-bottom:6px dashed {INK}">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span></div>'
bars=[('blue',86,'#6D28D9'),('clear',44,'#C026D3'),('falling',14,'#EA580C'),('pizza',3,'#A3A3AD')]
bb=''.join(f'<div style="display:flex;align-items:center;gap:20px;margin-bottom:22px"><span style="width:190px;font:800 40px JBM">{w}</span><span style="height:58px;width:{p*5}px;background:{c};border-radius:10px"></span></div>' for w,p,c in bars)
b+=f'<div class="a" style="left:{X+70}px;top:560px;z-index:3">{bb}</div>'
b+=note(X+600,860,400,'It picks a likely word. Not the “true” one.','#FFF1A8',3,36)
b+=f'<div class="a" style="left:{X+70}px;top:1010px;font:700 26px JBM;color:{G1};z-index:3">bar lengths = example odds</div>'
arrow(f'M{X+820} 1120 C {X+900} 1180, {X+1000} 1150, {X+1180} 1000','#C026D3')
# S4 one at a time
X=3240
b+=step(X+64,3,'Again and again. One token at a time.')
seq=['The','The sky','The sky is','The sky is blue','The sky is blue.']
b+=''.join(f'<div class="a" style="left:{X+70+i*24}px;top:{430+i*118}px;z-index:3">{chip(s,["#fff","#EDE9FE","#FCE7F3","#FFEDD5","#D9F99D"][i],INK,44)}</div>' for i,s in enumerate(seq))
arrow(f'M{X+870} 470 C {X+1010} 560, {X+1010} 820, {X+870} 900','#EA580C')
b+=note(X+620,1000,400,'That’s why you see it “type”. It really is writing word by word.','#FFD6E8',-3,32)
# S5 context window
X=4320
b+=step(X+64,4,'It only sees what’s in this chat.')
b+=f'<div class="a" style="left:{X+90}px;top:420px;width:560px;height:520px;border:7px dashed #6D28D9;border-radius:30px;z-index:3;padding:34px;font:700 32px/1.45 Inter"><div style="font:800 24px JBM;color:#6D28D9;letter-spacing:2px">THE CHAT WINDOW</div><div style="margin-top:20px;background:#fff;border-radius:18px;padding:16px 20px;border:3px solid {INK}">You: plan my trip</div><div style="margin-top:16px;background:#fff;border-radius:18px;padding:16px 20px;border:3px solid {INK}">AI: sure, where to?</div><div style="margin-top:16px;background:#fff;border-radius:18px;padding:16px 20px;border:3px solid {INK}">You: Lisbon, 4 days</div></div>'
b+=note(X+700,450,330,'Last week’s chat? It can’t see it.','#E5E7EB',4,32)
b+=f'<div class="a" style="left:{X+760}px;top:640px;z-index:6;transform:rotate(-8deg);border:6px solid #DB2777;color:#DB2777;font:900 34px JBM;letter-spacing:3px;padding:8px 16px;border-radius:10px;background:rgba(255,255,255,.7)">NOT SEEN</div>'
b+=note(X+690,780,340,'Unless you turned Memory on.','#D9F99D',-3,32)
b+=note(X+110,1010,560,'Long chat getting weird? Start a new one.','#FFF1A8',2,36)
arrow(f'M{X+760} 1120 C {X+900} 1190, {X+1000} 1150, {X+1180} 1060','#6D28D9')
# S6 why it makes stuff up + CTA
X=5400
b+=step(X+64,5,'Why it makes things up.')
b+=mk(X+70,420,f'It predicts what<br>sounds right,<br>not what {gw("is")} right.',78)
b+=note(X+80,780,430,'Fix: ask “show me your sources”.','#FFF1A8',-3,36)
b+=f'<div class="a" style="left:{X+560}px;top:790px;z-index:4;display:flex;align-items:center;gap:14px;background:#fff;border:4px solid {INK};border-radius:22px;padding:20px 24px">{ico("perplexity",56)}<span style="font:800 30px/1.2 Inter">Or use a tool<br>that cites them</span></div>'
b+=f'<div class="a" style="left:{X+64}px;top:1030px;width:952px;z-index:6;border-radius:28px;border:4px solid {INK};background:#fff;padding:26px 34px;box-shadow:0 10px 0 {INK};display:flex;align-items:center"><div><div style="font:700 26px Inter;color:{G1}">Want the 1-page beginner guide?</div><div style="font:900 62px/1 Inter;letter-spacing:-2.5px;margin-top:6px">Comment {gw("BOARD")}</div></div><div style="margin-left:auto;font:900 60px Inter">→</div></div>'
b+=f'<svg class="a" style="left:0;top:0;z-index:5" width="{W}" height="1350"><defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="context-stroke"/></marker></defs>{"".join(svg)}</svg>'
for i in range(NS): b+=f'<div class="a" style="left:{i*1080+64}px;bottom:46px;width:952px;display:flex;justify-content:space-between;font:600 22px Inter;color:#8A8A94;z-index:9"><span>@shadabdoai</span><span class="m" style="font-size:20px;letter-spacing:2px">{i+1:02d} / {NS:02d}</span><span style="font:700 22px Inter;color:{INK}">{"keep swiping →" if i<NS-1 else ""}</span></div>'
html=page(b,BG).replace('width:1080px;height:1350px',f'width:{W}px;height:1350px')
os.makedirs('out/board',exist_ok=True); open('out/board/full.html','w').write(html)
