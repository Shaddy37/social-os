from st import *
L=[('CURIOUS LINE','#6D28D9','Beginner',[('Ask ChatGPT anything','openai','Use it daily for one week. Notice where it helps.'),('Write better prompts','openai','Context, task, format. Ask it to ask you questions.'),('Projects with your files','claude','Upload docs once. Stop pasting them in every chat.'),('Automate one boring task','gemini','A weekly email summary, a meeting recap, one thing.')]),
('BUILDER LINE','#DB2777','Intermediate',[('An AI code editor','cursor','Edit a real project. Accept nothing you don’t read.'),('A coding agent','claude','Claude Code or Codex in the terminal. Plan mode first.'),('Git, for real','github','Commit before every prompt. Undo is your superpower.'),('Ship it','vercel','Deploy a tiny app to a real URL. Friends can use it.')]),
('SHIPPER LINE','#EA580C','Pro',[('Agents in parallel','openai','3 agents, 3 branches, you review. Merge on green.'),('Evals','python','Test prompts like code. A score before every change.'),('Watch production','supabase','Logs, errors, costs. Know before users tell you.'),('Paying users','github','The last stop. Most people never reach it.')])]
N=6; P=[]
def ln(): return ''
# station coordinates for full map (cover)
paths=[('M110 470 H 520 C 600 470, 620 470, 680 530 L 820 670 H 970','#6D28D9'),('M110 700 H 400 C 470 700, 480 700, 540 760 H 970','#DB2777'),('M110 960 H 300 C 380 960, 400 900, 480 900 H 970','#EA580C')]
st_xy=[[(150,470),(330,470),(520,470),(970,670)],[(150,700),(400,700),(680,760),(970,760)],[(150,960),(480,900),(720,900),(970,900)]]
def mapsvg(hi=None,scale=1):
    s=''
    for k,(d,c) in enumerate(paths):
        op=1 if hi is None or hi==k else .14
        s+=f'<path d="{d}" stroke="{c}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
    s+=f'<path d="M520 470 C 560 560, 640 700, 680 760" stroke="#B9B9C2" stroke-width="10" stroke-dasharray="2 18" fill="none" stroke-linecap="round"/><path d="M400 700 C 420 790, 450 860, 480 900" stroke="#B9B9C2" stroke-width="10" stroke-dasharray="2 18" fill="none" stroke-linecap="round"/>'
    for k,pts in enumerate(st_xy):
        op=1 if hi is None or hi==k else .2
        for (x,y) in pts: s+=f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" stroke="{INK}" stroke-width="9" opacity="{op}"/>'
    return f'<svg width="1080" height="1100" viewBox="0 0 1080 1100">{s}</svg>'
lab=lambda x,y,t,anchor='left': f'<div class="a" style="{anchor}:{x}px;top:{y}px;font:800 26px/1.15 Inter;width:220px;{"text-align:right;" if anchor=="right" else ""}z-index:4">{t}</div>'
# cover
cv=f'<div class="a" style="left:0;top:110px">{mapsvg()}</div>'
for k,pts in enumerate(st_xy):
    for j,(x,y) in enumerate(pts):
        if j in (0,3): cv+=lab(x-60 if j==0 else x-160,y+36,L[k][3][j][0])
cv+=''.join(f'<div class="a" style="left:{64+k*330}px;top:1170px;display:flex;align-items:center;gap:12px;z-index:5"><span style="width:44px;height:16px;border-radius:8px;background:{c}"></span><span style="font:800 24px Inter">{lv}</span></div>' for k,(_,c,lv,_) in enumerate(L))
P.append(page(f'''<div class="a" style="left:64px;top:76px;z-index:5"><div class="m" style="font:800 24px JBM;letter-spacing:4px;color:{G1}">BEGINNER TO PRO · 12 STOPS</div><div style="font:900 104px/0.92 Inter;letter-spacing:-5px;margin-top:14px">The AI builder<br>{gw("subway map.")}</div></div>'''+cv.replace('top:110px','top:230px')+foot(1,N)))
# line slides, vertical line with stations; different side + style per line
for k,(nm,c,lv,stops) in enumerate(L):
    side=['left','right','left'][k]
    xline=150 if side=='left' else 930
    body=f'<div class="a" style="left:0;top:0;width:{"40px" if side=="left" else "0"}"></div>'
    body+=f'<div class="a" style="{side}:64px;top:76px;{"text-align:right;" if side=="right" else ""}z-index:5"><div style="display:inline-flex;align-items:center;gap:14px;background:{c};color:#fff;font:800 26px JBM;letter-spacing:3px;padding:12px 20px;border-radius:14px">{nm} · {lv.upper()}</div><div style="font:900 86px/0.95 Inter;letter-spacing:-4px;margin-top:22px">{["Start here.","Now build.","Make it real."][k]}</div></div>'
    body+=f'<div class="a" style="left:{xline-15}px;top:390px;width:30px;height:820px;border-radius:15px;background:{c}"></div>'
    for j,(t,lg,desc) in enumerate(stops):
        y=410+j*205
        body+=f'<div class="a" style="left:{xline-30}px;top:{y}px;width:60px;height:60px;border-radius:50%;background:#fff;border:10px solid {INK};z-index:3"></div>'
        card=f'<div style="display:flex;align-items:center;gap:20px;{"flex-direction:row-reverse;text-align:right;" if side=="right" else ""}">{tile(lg,84)}<div><div class="m" style="font:800 20px JBM;letter-spacing:2px;color:{c}">STOP {k*4+j+1:02d}</div><div style="font:900 44px/1.05 Inter;letter-spacing:-1.5px">{t}</div></div></div><div style="font:500 28px/1.35 Inter;color:{G1};margin-top:10px">{desc}</div>'
        if side=='left': body+=f'<div class="a" style="left:{xline+70}px;top:{y-14}px;width:{1016-xline-70}px">{card}</div>'
        else: body+=f'<div class="a" style="left:64px;top:{y-14}px;width:{xline-70-64}px">{card}</div>'
    P.append(page(body+foot(k+2,N)))
# where people get stuck
stuck=[('Stop 03 → 05','Never opening a real project. Chats feel productive. They aren’t.','#6D28D9'),('Stop 07','No git. One bad prompt and a week is gone.','#DB2777'),('Stop 10','Shipping without evals. Every “small” prompt tweak breaks something.','#EA580C')]
P.append(page(f'''<div class="a" style="left:64px;top:80px"><div class="m" style="font:800 24px JBM;letter-spacing:4px;color:{G1}">SERVICE ALERTS</div><div style="font:900 92px/0.95 Inter;letter-spacing:-4.5px;margin-top:14px">Where most<br>people get {gw("stuck.")}</div></div>'''+
''.join(f'<div class="a" style="left:64px;right:64px;top:{430+i*250}px;display:flex;gap:26px;align-items:flex-start;background:#fff;border:3px solid {INK};border-radius:28px;padding:30px;box-shadow:0 10px 0 {c}"><span style="flex:none;width:70px;height:70px;border-radius:16px;background:#FFCC00;display:inline-flex;align-items:center;justify-content:center;font:900 46px Inter;border:3px solid {INK}">!</span><div><div style="font:900 40px Inter;color:{c}">{a}</div><div style="font:600 32px/1.35 Inter;margin-top:6px">{t}</div></div></div>' for i,(a,t,c) in enumerate(stuck))+foot(5,N)))
# end
P.append(page(f'''<div class="a" style="left:0;top:180px;opacity:.9">{mapsvg(hi=None)}</div>
<div class="a" style="left:64px;top:76px"><div style="font:900 100px/0.94 Inter;letter-spacing:-5px">Which stop<br>are you {gw("at?")}</div></div>
<div class="a" style="left:64px;right:64px;top:1030px;border-radius:28px;border:3px solid {INK};background:#fff;padding:26px 34px;box-shadow:0 10px 0 {INK};z-index:6"><div style="font:700 26px Inter;color:{G1}">Tell me your stop number. I’ll send the next 3 steps.</div><div style="font:900 64px/1 Inter;letter-spacing:-2.5px;margin-top:6px">Comment {gw("MAP")} + your stop</div></div>'''+foot(6,N,swipe=False)))
save('metro',P)
