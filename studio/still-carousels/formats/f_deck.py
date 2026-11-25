from st import *
D=[('open-webui','Open WebUI','159,398','159k','CHAT · SELF-HOST','#0B0B0F','#E5E7EB','Your own ChatGPT-style app for any model, local or cloud.','Install takes Docker or Python.','LEGENDARY',5),
('excalidraw','Excalidraw','136,219','136k','DRAW · WHITEBOARD','#6965DB','#EDEBFF','Hand-drawn diagrams in the browser. No account needed.','Not for pixel-perfect design.','EPIC',4),
('browser-use','Browser Use','121,908','122k','AGENT · BROWSER','#111827','#FDE68A','Lets an AI click, type and fill forms in a real browser.','Needs a model key and some Python.','EPIC',4),
('openai','Whisper','113,379','113k','VOICE · TO TEXT','#10A37F','#D1FAE5','Turns any audio into text, in about 100 languages.','Slow on CPU for long files.','RARE',3),
('infiniflow','RAGFlow','94,634','95k','FILES · CHAT','#1F6FEB','#DBEAFE','Chat with your PDFs and docs, with sources for every answer.','Heavy. Wants 16 GB of RAM.','RARE',3),
('unslothai','Unsloth','80,128','80k','TRAIN · LLM','#16A34A','#DCFCE7','Fine-tune open models faster on one GPU.','Best on NVIDIA, or a free Colab.','RARE',3)]
N=len(D)+2; P=[]
HOLO='conic-gradient(from 210deg,#6D28D9,#C026D3,#EA580C,#F59E0B,#10B981,#3B82F6,#6D28D9)'
def avi(o,s): return f'<img src="file://{AV}{o}.png" style="width:{s}px;height:{s}px;border-radius:{int(s*.22)}px;box-shadow:0 18px 40px rgba(0,0,0,.25);flex:none">'
def card(k,d,w=760,scale=1):
    o,nm,full,short,typ,c1,c2,abil,weak,rar,st=d
    stars=''.join(f'<span style="display:inline-block;width:22px;height:22px;margin-right:6px;background:{"#F5A524" if i<st else "#D4D4DA"};clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)"></span>' for i in range(5))
    return f'''<div style="width:{w}px;padding:16px;border-radius:44px;background:{HOLO};box-shadow:0 40px 80px rgba(15,15,30,.28)"><div style="border-radius:32px;background:#FBFBFD;padding:30px 30px 26px;overflow:hidden;position:relative">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font:900 54px/1 Inter;letter-spacing:-2px">{nm}</span><span style="font:900 40px Inter;color:{c1}"><span style="font:800 20px JBM;color:#8A8A94;margin-right:8px">★</span>{short}</span></div>
<div style="margin-top:20px;height:420px;border-radius:24px;background:radial-gradient(circle at 50% 45%,#fff 0,{c2} 55%,{c2} 100%);position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:inset 0 0 0 3px rgba(0,0,0,.06)">
<div style="position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.0) 0 26px,rgba(255,255,255,.55) 26px 30px)"></div>
<div style="position:absolute;width:330px;height:330px;border-radius:50%;border:3px dashed {c1}33"></div>{avi(o,200)}</div>
<div style="margin-top:20px;display:flex;justify-content:space-between;align-items:center"><span style="font:800 20px JBM;letter-spacing:2px;color:#fff;background:{c1};padding:8px 14px;border-radius:10px">{typ}</span><span class="m" style="font:700 20px JBM;color:#8A8A94">{full} GitHub stars</span></div>
<div style="margin-top:22px;border-top:2px solid #EDEDF2;padding-top:18px"><div style="font:800 20px JBM;letter-spacing:2px;color:#8A8A94">ABILITY</div><div style="font:700 32px/1.28 Inter;letter-spacing:-.5px;margin-top:6px">{abil}</div></div>
<div style="margin-top:18px;border-top:2px solid #EDEDF2;padding-top:18px"><div style="font:800 20px JBM;letter-spacing:2px;color:#DB2777">WEAKNESS</div><div style="font:600 28px/1.3 Inter;color:#55555F;margin-top:6px">{weak}</div></div>
<div style="margin-top:20px;display:flex;justify-content:space-between;align-items:center"><span>{stars}</span><span style="font:800 20px JBM;letter-spacing:2px">{rar} · {k+1:03d}/{len(D):03d}</span></div></div></div>'''
# cover: fan of cards
fan=''
angs=[-22,-13,-4,4,13,22]
for i,d in enumerate(D):
    a_=angs[i]; dx=(i-2.5)*100; dy=abs(i-2.5)*22
    fan+=f'<div class="a" style="left:160px;top:{120+dy:.0f}px;transform:translateX({dx:.0f}px) rotate({a_}deg) scale(.43);transform-origin:50% 100%;z-index:{i}">{card(i,d)}</div>'
P.append(page(f'''<div class="a" style="left:0;right:0;top:0;bottom:0;background:#F6F5FA"></div>
<div class="a" style="left:64px;right:64px;top:80px;text-align:center"><div style="font:800 24px JBM;letter-spacing:4px;color:{G1}">THE OPEN-SOURCE STARTER DECK</div><div style="font:900 112px/0.92 Inter;letter-spacing:-6px;margin-top:20px">6 cards every<br>builder should {gw("collect.")}</div></div>
{fan}
<div class="a" style="left:0;right:0;bottom:100px;text-align:center;font:700 26px Inter;color:{G1};z-index:9">Real star counts. Honest weaknesses. Swipe to open the pack.</div>'''+foot(1,N),'#F6F5FA'))
# each card slide, different tint + layout
for i,d in enumerate(D):
    o,nm,full,short,typ,c1,c2,*_=d
    rot=[-3,2.5,-1.5,3,-2.5,1.5][i]; left=[160,150,170,140,165,155][i]
    bgnum=f'<div class="a" style="{"right:-40px" if i%2==0 else "left:-40px"};top:{[60,700,120,640,80,720][i]}px;font:900 520px/0.8 Inter;letter-spacing:-30px;color:{c1};opacity:.08">{k if (k:=i+1) else ""}</div>'
    P.append(page(f'''<div class="a" style="left:0;right:0;top:0;bottom:0;background:{c2}"></div>{bgnum}
<div class="a" style="left:{left}px;top:120px;transform:rotate({rot}deg)">{card(i,d)}</div>'''+foot(i+2,N),c2))
# end slide
P.append(page(f'''<div class="a" style="left:0;right:0;top:0;bottom:0;background:#F6F5FA"></div>
<div class="a" style="left:64px;right:64px;top:110px;font:900 104px/0.95 Inter;letter-spacing:-5px">Want the<br>{gw("full deck?")}</div>
<div class="a" style="left:64px;right:64px;top:370px;font:500 34px/1.4 Inter;color:{G1}">24 cards. Every link, install command and honest weakness. Free.</div>
<div class="a" style="left:110px;top:560px;transform:rotate(-8deg) scale(.42);transform-origin:0 0">{card(0,D[0])}</div>
<div class="a" style="left:420px;top:540px;transform:rotate(4deg) scale(.42);transform-origin:0 0">{card(1,D[1])}</div>
<div class="a" style="left:720px;top:570px;transform:rotate(11deg) scale(.42);transform-origin:0 0">{card(2,D[2])}</div>
<div class="a" style="left:64px;right:64px;top:1060px;border-radius:28px;border:3px solid {INK};background:#fff;padding:26px 34px;box-shadow:0 10px 0 {INK};font:900 64px/1 Inter;letter-spacing:-2.5px">Comment {gw("DECK")}</div>'''+foot(N,N,swipe=False),'#F6F5FA'))
save('deck',P)
