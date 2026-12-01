from pathlib import Path
cards=[('whiteboard','Whiteboard Explainer','Einstein in Your Pocket','1:51','Sketch'),
('watercolor','Watercolor Brush','Follow the Rain','1:54','Painting'),
('ukiyoe','Ukiyo-e','Toward the Mountain','0:44','Crafts'),
('risograph','Risograph Print','Sunday Ride','0:40','Print'),
('swiss-motion','Swiss Motion Graphics','Five Rules for a Poster','0:44','Graphic'),
('blueprint','Blueprint','The Cloud Catcher','0:47','Line diagram'),
('cel-anime-80s','80s Cel Anime','City Lights, 1987','0:59','Cartoon'),
('pixel-rpg','16-bit Pixel RPG','The Last Save Point','0:55','Games'),
('ascii-crt','CRT ASCII Terminal','Tranquility.log','1:00','Film and tape'),
('spreadsheet','Spreadsheet Film','The Hidden Column','0:52','Screens'),
('neon-tubes','Neon Tubes','Midnight Snack','0:48','Light'),
('brick-toy','Brick Toy','Rocket from Spare Parts','0:54','3D'),
('lidar-survey','LiDAR Survey','The Fields Under the Forest','0:40','Instruments'),
('transit-map','Transit Map','6 Kilometres','0:47','Maps')]
def card(i,c):
    s,n,d,t,cat=c
    return f'<div class="v" data-i="{i}"><div class="th"><img src="p/{s}-poster.webp"><span class="dur">{t}</span></div><b>{n}</b><p>{d}</p></div>'
grid=''.join(card(i,c) for i,c in enumerate(cards))+'<div class="v more"><div class="th mo"><b>+85</b><span>more styles</span></div><b>All 99 in the gallery</b><p>15 categories</p></div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
<div class="page">
<header><h1>99 video styles for Claude Code, <span class="acc">free on GitHub</span></h1>
<div class="subrow"><p class="sub">Pick a style, type one sentence. <b>Claude codes the whole film.</b></p>
<div class="me"><div class="bub">Comment <b>STYLES</b><br>and I will send you the link</div><div class="stk"><div class="ring"></div><img src="face.png"></div><span class="nm">Muhammad<br>Shadab Shams</span></div></div></header>
<section class="win">
<div class="top"><div class="brand"><img src="logos/youtube.svg"><b>YouTube</b></div><div class="search"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>lemo-opuscar styles</div></div>
<div class="chan"><div class="cav">LO</div><div class="ci"><h2>Lemo-Opuscar <span>by Lemomo</span></h2><p>@lemomo_ai · 99 styles · 15 categories · no video model, no stock footage</p></div>
<div class="star"><img src="logos/github.svg">Star<span>23K+</span></div></div>
<div class="tabs"><span>Home</span><span class="on">Videos</span><span>Styles</span><span>Make your own</span></div>
<div class="grid">{grid}</div></section>
<section class="low">
<div class="how"><h3>How it works</h3>
<div class="st"><i>1</i><div><b>Pick a style</b><span>Browse 99 demo films in the free gallery</span></div></div>
<div class="st"><i>2</i><div><b>Add the plugin to Claude Code</b><span>2 install lines, copied from the repo page</span></div></div>
<div class="st"><i>3</i><div><b>Type one sentence</b><span class="q">"Make a 45 second film in the Watercolor style about my coffee farm."</span></div></div>
<div class="st"><i>4</i><div><b>Claude does the rest</b><span>Script, drawing, voice, music and the final cut, all in code</span></div></div>
</div>
<div class="need"><h3>Before you start</h3>
<div class="li"><img src="logos/claudecode.svg"><span><b>Claude Code</b> with Opus or Sonnet</span></div>
<div class="li"><i class="k">N</i><span><b>Node 20+</b>, <b>Python 3.11+</b></span></div>
<div class="li"><i class="k f">FF</i><span><b>ffmpeg 7+</b> (renders the film)</span></div>
<div class="li"><i class="k t"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></i><span><b>30 to 60 min</b> per film, your agent works alone</span></div>
<div class="li"><i class="k s">*</i><span>Make <b>your own style</b>: brand colours, logo</span></div>
</div></section>
<div class="cred">Films you make are yours, client work included. Free repo by Lemomo. Demo stills CC BY 4.0, Lemo-Opuscar by Lemomo (LemoLab).</div><footer class="sub-cta"><img src="logos/substack.svg"><div><b>Get one free AI build guide every week</b><span>shadabdoai.substack.com</span></div><em>Subscribe free</em></footer>
</div>
<script>
document.fonts.ready.then(()=>{{const h=document.querySelector('h1');let f=62;while((h.offsetHeight>f*2.3||h.scrollWidth>995)&&f>40){{f--;h.style.fontSize=f+'px'}}document.body.dataset.fit='1'}});
window.seek=function(t){{document.querySelectorAll('.v').forEach((e,i)=>{{const s=.15+i*.09;const o=Math.max(0,Math.min(1,(t-s)/.3));e.style.setProperty('--o',(1-Math.pow(1-o,3)).toFixed(3))}});
const f=Math.max(0,Math.min(1,(t-1.75)/.4));document.querySelector('.low').style.setProperty('--fo',f.toFixed(3));const g=Math.max(0,Math.min(1,(t-2.1)/.35));document.querySelector('.sub-cta').style.setProperty('--go',g.toFixed(3));const u=Math.max(0,Math.min(1,(t-2.4)/.3));document.querySelector('.bub').style.setProperty('--bo',u.toFixed(3))}}
</script></body></html>'''
Path('v1.html').write_text(html)
