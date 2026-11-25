from st import *
B=[('Think or write something long','claude','Claude','Best at long, careful writing and reasoning. Paste the whole messy draft.','Here is my rough draft. Keep my voice, cut 30%, and list what you removed.'),
('Answers with sources','perplexity','Perplexity','Every answer comes with links you can click and check.','What changed in the EU AI Act this year? Only cite official sources.'),
('Learn from my own files','notebooklm','NotebookLM','Answers only from what you upload, with citations. Can turn it into a podcast.','Upload 5 PDFs: “Make a study guide and quiz me on the weak parts.”'),
('Make or edit an image','openai','ChatGPT','Edit images by just describing the change in plain words.','Keep this photo, change the background to a sunny office, nothing else.'),
('Write code in a real project','cursor','Cursor','An editor that reads your whole repo and edits across files.','@src/api Find why login fails on Safari. Plan first, then fix.'),
('Keep it private and offline','ollama','Ollama','Runs open models on your own laptop. Nothing leaves your machine.','Pull one model once. Then ask it anything, even with the wifi off.')]
N=len(B)+2; P=[]
def pill(t,on=False,s=30): return f'<span style="display:inline-block;font:800 {s}px Inter;padding:18px 28px;border-radius:999px;{"background:"+INK+";color:#fff" if on else "background:#fff;border:2.5px solid "+INK}">{t}</span>'
# cover tree
xs=[200,540,880]; ys=[700,1010]
lines=''
for r,y in enumerate(ys):
    for c,x in enumerate(xs): lines+=f'<path d="M540 470 C540 {560+r*60}, {x} {560+r*60}, {x} {y-90}" fill="none" stroke="#C9C9D2" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>'
nodes=''
for k,(q,lg,nm,_,_) in enumerate(B):
    x=xs[k%3]; y=ys[k//3]
    nodes+=f'<div class="a" style="left:{x-150}px;top:{y-90}px;width:300px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">{tile(lg,110)}<div style="font:800 24px/1.2 Inter;color:{G1};height:60px">{q}</div><div style="font:900 32px Inter;letter-spacing:-.5px">{nm}</div></div>'
P.append(page(f'''<div class="a" style="left:64px;right:64px;top:70px;font:900 100px/0.96 Inter;letter-spacing:-4.5px">Which AI should<br>you {gw("open?")}</div>
<svg class="a" style="left:0;top:0" width="1080" height="1350">{lines}</svg>
<div class="a" style="left:0;right:0;top:400px;text-align:center">{pill("What do you need?",True,34)}</div>{nodes}'''+foot(1,N)))
for i,(q,lg,nm,why,tr) in enumerate(B):
    P.append(page(f'''<div class="a" style="left:64px;top:70px;display:flex;flex-direction:column;align-items:flex-start;gap:0">{pill("What do you need?",False,26)}<svg width="60" height="70"><path d="M36 0 V60" stroke="{INK}" stroke-width="4"/><path d="M24 50 L36 64 L48 50" fill="none" stroke="{INK}" stroke-width="4"/></svg>{pill(q,True,30)}</div>
<div class="a" style="right:64px;top:84px;font:900 220px/1 Inter;letter-spacing:-10px;color:#F1F1F5">{i+1}</div>
<div class="a" style="left:64px;top:420px;display:flex;align-items:center;gap:34px">{tile(lg,200,52)}<div><div style="font:800 24px JBM;letter-spacing:3px;color:{G1}">OPEN</div><div style="font:900 108px/1 Inter;letter-spacing:-5px">{nm}</div></div></div>
<div class="a" style="left:64px;right:64px;top:700px;font:600 40px/1.35 Inter;letter-spacing:-.5px">{why}</div>
<div class="a" style="left:64px;right:64px;top:940px;border-radius:28px;background:#F4F4F7;padding:34px 36px"><div style="font:800 22px JBM;letter-spacing:3px;color:{G1}">TRY THIS</div><div style="font:600 34px/1.4 Inter;margin-top:14px">“{e(tr)}”</div></div>'''+foot(i+2,N)))
P.append(page(f'''<div class="a" style="left:64px;right:64px;top:150px;font:900 100px/0.98 Inter;letter-spacing:-4.5px">Save this.<br>Open the {gw("right one.")}</div>
<div class="a" style="left:64px;right:64px;top:450px;display:flex;flex-wrap:wrap;gap:20px">{"".join(f'<div style="display:flex;align-items:center;gap:16px;padding:16px 26px 16px 16px;border-radius:999px;border:2px solid {LN};font:800 28px Inter">{tile(lg,60)}{nm}</div>' for _,lg,nm,_,_ in B)}</div>
<div class="a" style="left:64px;right:64px;top:800px;border-radius:32px;border:3px solid {INK};padding:40px;box-shadow:0 12px 0 {INK}"><div style="font:700 30px Inter;color:{G1}">Want the printable version?</div><div style="font:900 84px/1 Inter;letter-spacing:-3px;margin-top:14px">Comment {gw("PICK")}</div><div style="font:600 28px Inter;color:{G2};margin-top:16px">One page, with 3 prompts for each tool.</div></div>'''+foot(N,N,swipe=False)))
save('flow',P)
