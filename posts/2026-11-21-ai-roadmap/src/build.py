import re, base64, json
K='kit/'
def svg(path, color=None):
    s=open(K+path).read()
    s=re.sub(r'<title>.*?</title>','',s)
    if color:
        s=s.replace('<svg ','<svg fill="%s" '%color,1)
    return 'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
def png(path):
    return 'data:image/png;base64,'+base64.b64encode(open(K+path,'rb').read()).decode()
L={
 'nvidia':svg('si/nvidia.svg','#76B900'),'meta':svg('si/meta.svg','#0467DF'),
 'yt':svg('si/youtube.svg','#FF0000'),'anth':svg('certlogos/anthropic-k.svg'),
 'oai':svg('certlogos/openai-k.svg'),'gem':svg('si/googlegemini.svg','#8E75B2'),
 'ds':svg('si/deepseek.svg','#4D6BFE'),'claude':svg('si/claude.svg','#D97757'),
 'cc':svg('certlogos/claudecode.svg'),'hf':svg('si/huggingface.svg','#FFB000'),
 'kar':png('img/av-karpathy.png'),'b1b':png('img/av-3b1b.png'),'head':png('img/headc.png'),
}
G1,G2,G3='#6D28D9','#C026D3','#EA580C'
# stations in svg coords (svg sits 46px below map top)
ST=[(90,70,G1),(496,70,G1),(902,70,G1),(902,330,G2),(496,330,G2),(90,330,G2),(496,590,G3)]
def chip(logos,label,note=''):
    im=''.join('<img src="%s">'%L[k] for k in logos)
    n=' <em>%s</em>'%note if note else ''
    return '<div class="rs">%s<span>%s%s</span></div>'%(im,label,n)
STOPS=[
 dict(d='DAY 1',t='How we got here',p='Neurons in 1958, the Transformer in 2017. Learn why <b>scale beat clever</b>.',
      r=chip(['b1b'],'Neural networks','19 min')+chip([],'The Bitter Lesson','1 essay')),
 dict(d='DAY 2',t='How LLMs work',p='Tokens, next-word prediction, context windows, <b>why it makes things up</b>.',
      r=chip(['kar'],'Intro to LLMs','1 hr')),
 dict(d='DAY 3',t='Go one level deeper',p='Pre-training, fine-tuning, reasoning. <b>Watch it twice</b>, take notes.',
      r=chip(['kar'],'Deep Dive into LLMs','3.5 hrs')),
 dict(d='DAY 4',t='Map the AI stack',p='Chips, cloud, labs, apps. Know <b>who sells to who</b>.',
      r=chip(['nvidia'],'chips &rarr; cloud &rarr; labs &rarr; apps')),
 dict(d='DAY 5',t='Know the big labs',p='Read one model card from each. <b>Primary sources only</b>.',
      r=chip(['anth','oai','gem','ds','meta'],'model cards')),
 dict(d='DAY 6',t='Learn to prompt',p='Clear task, examples, a format. <b>Most of the skill</b> is here.',
      r=chip(['anth'],'Prompt engineering guide','free')),
 dict(d='DAY 7',t='Build one real thing',p='Pick a tool you use every week. <b>Ship your own version</b> with an agent.',
      r=chip(['cc','oai'],'Claude Code or Codex')),
]
COLX={90:66,496:362,902:664}
cards=''
for i,(s,(x,y,c)) in enumerate(zip(STOPS,ST)):
    if i==6: left,top=540,46+y-58
    else: left,top=COLX[x],46+y+32
    cards+='<div class="st" id="c%d" style="left:%dpx;top:%dpx"><span class="dy" style="background:%s">%s</span><h3>%s</h3><p>%s</p>%s</div>'%(i,left,top,c,s['d'],s['t'],s['p'],s['r'])
PATH='M90,70 H902 C972,70 972,330 902,330 H90 C20,330 20,590 90,590 H496'
SEG=[('M90,70 H902',G1),('M902,70 C972,70 972,330 902,330','url(#gA)'),('M902,330 H90',G2),('M90,330 C20,330 20,590 90,590','url(#gB)'),('M90,590 H496',G3)]
segs=''.join('<path class="sg" d="%s" stroke="%s"/>'%(d,c) for d,c in SEG)
stn=''.join('<g class="sn" id="s%d"><circle class="pl" cx="%d" cy="%d" r="26" fill="none" stroke="%s" stroke-width="3" opacity="0"/><circle class="ou" cx="%d" cy="%d" r="17" fill="#fff" stroke="#C9CFDB" stroke-width="5"/><text x="%d" y="%d" text-anchor="middle" dominant-baseline="central">%d</text></g>'%(i,x,y,c,x,y,x,y+1,i+1) for i,(x,y,c) in enumerate(ST))
svgm='''<svg id="tr" width="992" height="800" viewBox="0 0 992 800">
<defs><linearGradient id="gA" gradientUnits="userSpaceOnUse" x1="0" y1="70" x2="0" y2="330"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>
<linearGradient id="gB" gradientUnits="userSpaceOnUse" x1="0" y1="330" x2="0" y2="590"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>
<path id="full" d="%s" fill="none" stroke="#E6E9F0" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<path d="%s" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="2 14" opacity=".9"/>
%s%s</svg>'''%(G1,G2,G2,G3,PATH,PATH,segs,stn)
ticket='''<div class="tk" id="tk"><div class="tl"><span class="k">SINGLE JOURNEY</span><b>Zero &rarr; Builder</b>
<div class="tr2"><span>LINE<br><b>A</b></span><span>STOPS<br><b>7</b></span><span>DAYS<br><b>7</b></span><span>FARE<br><b class="o">$0.00</b></span></div></div>
<div class="bc"></div></div>'''
css=open('metro.css').read()
html='''<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><div class="b" id="b">
<div class="bg"></div><div class="grid"></div>
<div class="hd"><div class="eye"><i></i>THE WHOLE AI ROADMAP, 7 STOPS</div>
<h1>Learn AI in 7 days.<br><span class="grad">Every stop is free.</span></h1>
<div class="sub"><p>From <b>&ldquo;what&rsquo;s a token?&rdquo;</b> to shipping your own tool. One week, zero course fees.</p>
<div class="by"><img src="%s">Muhammad Shadab Shams</div></div></div>
<div id="map"><div class="mt"><span class="ln">A</span><b>AI Line</b><span>ZERO &rarr; BUILDER</span>
<div class="rt"><span id="now">STOP 1/7</span><span><i></i>ON TIME</span></div></div>
%s%s%s<div id="train"><i></i><i></i><i></i></div></div>
<div class="vd" id="vd"><span class="kk">MY TAKE</span><div class="v">Don&rsquo;t skip Day 2. <span>Every other stop builds on it.</span></div><div class="r">LINE A &middot; 7 STOPS<br>FARE $0</div></div>
<div class="ft"><div class="s"><b>Save this</b> before you buy another AI course.</div><div class="cta">Follow for more</div></div>
</div><script>%s</script></body></html>'''
js=open('metro.js').read()
open('metro.html','w').write(html%(css,L['head'],svgm,cards,ticket,js))
print('built',len(html))
