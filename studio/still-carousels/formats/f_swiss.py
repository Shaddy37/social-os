from st import *
from PIL import Image
AVD='/home/user/work/shs/av/'
def av(o,s=120): return f'<img src="file://{AVD}{o}.png" style="width:{s}px;height:{s}px;border-radius:{int(s*.24)}px;box-shadow:inset 0 0 0 2px {LN};flex:none">'
R=[('codecrafters-io','build-your-own-x','565,172','565k','Rebuild Git, Redis, Docker or a database from scratch. The fastest way to really understand tools.'),
('public-apis','public-apis','501,144','501k','A giant list of free APIs. Weather, money, movies, AI. Perfect for weekend projects.'),
('freeCodeCamp','freeCodeCamp','459,557','460k','The free coding school that runs on this repo. Thousands of lessons, zero cost.'),
('yt-dlp','yt-dlp','210,355','210k','Download audio and video from almost any site with one command.'),
('Shubhamsaboo','awesome-llm-apps','145,569','146k','Working AI apps with full code: agents, RAG and chat apps you can copy.')]
N=len(R)+2; P=[]
P.append(page(f'''<div class="a" style="left:0;top:0;width:1080px;height:14px;background:{GR}"></div>
<div class="a" style="left:64px;top:90px;font:800 24px JBM;letter-spacing:3px;color:{G1}">GITHUB · STARS · NOV 2026</div>
<div class="a" style="left:50px;top:150px;font:900 400px/0.8 Inter;letter-spacing:-26px">1.9M</div>
<div class="a" style="left:64px;top:600px;width:952px;height:4px;background:{INK}"></div>
<div class="a" style="left:64px;top:650px;width:600px;font:900 84px/0.98 Inter;letter-spacing:-3.5px">stars across<br>5 free repos<br>{gw("worth knowing.")}</div>
<div class="a" style="left:720px;top:660px;width:296px;font:600 28px/1.4 Inter;color:{G1}">I pulled the live counts today. Each one teaches you something real.</div>
<div class="a" style="left:64px;top:1080px;display:flex;gap:14px">{"".join(av(o,92) for o,*_ in R)}</div>'''+foot(1,N)))
lay=['left','right','dark','left','right']
for i,(o,nm,full,short,why) in enumerate(R):
    L=lay[i]; dark=L=='dark'; bg=INK if dark else '#fff'; fg='#fff' if dark else INK; sub='#A3A3AD' if dark else G1
    num_pos='left:40px' if L!='right' else 'right:40px;text-align:right'
    body=f'''<div class="a" style="left:64px;top:80px;right:64px;display:flex;justify-content:space-between;font:800 24px JBM;letter-spacing:3px;color:{sub}"><span>NO. {i+1}</span><span>{full} STARS</span></div>
<div class="a" style="{num_pos};top:170px;font:900 330px/0.82 Inter;letter-spacing:-20px;color:{fg}">{short}</div>
<div class="a" style="left:64px;top:560px;width:952px;height:4px;background:{fg if not dark else "#fff"}"></div>
<div class="a" style="{"left:64px" if L!="right" else "left:64px"};top:620px;display:flex;align-items:center;gap:26px">{av(o,130)}<div><div style="font:800 24px JBM;color:{sub}">{o}/</div><div style="font:900 72px/1 Inter;letter-spacing:-3px;color:{fg}">{nm}</div></div></div>
<div class="a" style="left:64px;width:{620 if L!="right" else 952}px;top:840px;font:600 40px/1.32 Inter;letter-spacing:-.5px;color:{fg}">{why}</div>
{"" if L=="right" else f'<div class="a" style="left:740px;top:840px;width:276px;height:276px;border-radius:50%;background:{GR};opacity:{.9 if dark else 1}"></div><div class="a" style="left:740px;top:930px;width:276px;text-align:center;font:900 64px Inter;color:#fff">#{i+1}</div>'}'''
    P.append(page(body+foot(i+2,N,dark),bg))
P.append(page(f'''<div class="a" style="left:0;top:0;width:1080px;height:14px;background:{GR}"></div>
<div class="a" style="left:64px;right:64px;top:150px;font:900 110px/0.95 Inter;letter-spacing:-5px">All 5 links,<br>one message.</div>
<div class="a" style="left:64px;top:460px;width:952px;height:4px;background:{INK}"></div>
<div class="a" style="left:64px;right:64px;top:520px;font:600 36px/1.4 Inter;color:{G1}">Plus the 1 project I’d build first with each.</div>
<div class="a" style="left:40px;top:700px;font:900 330px/0.8 Inter;letter-spacing:-22px">{gw("STAR")}</div>
<div class="a" style="left:64px;top:1020px;font:800 40px Inter">Comment the word above.</div>'''+foot(N,N,swipe=False)))
save('swiss',P)
