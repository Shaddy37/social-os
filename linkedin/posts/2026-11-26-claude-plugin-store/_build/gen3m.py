from pathlib import Path
G={'search':'<circle cx="11" cy="11" r="7.5"/><path d="M21 21l-4.4-4.4"/>','shield':'<path d="M12 2.5 5 5.2v5c0 4.4 3 7.7 7 9.3 4-1.6 7-4.9 7-9.3v-5L12 2.5Z"/><path d="m9 11.5 2.2 2.2 4-4.2"/>',
'palette':'<path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.9 0 1.6-.7 1.6-1.7 0-.9-.8-1.3-.8-2.2 0-.9.7-1.7 1.7-1.7H16c3.1 0 5.6-2.5 5.6-5.6C22 6 17.5 2 12 2z"/><circle cx="8" cy="9" r="1"/><circle cx="12" cy="6.5" r="1"/><circle cx="16" cy="9" r="1"/>',
'code':'<path d="m8 7-5 5 5 5"/><path d="m16 7 5 5-5 5"/>','db':'<ellipse cx="12" cy="5.5" rx="8" ry="2.5"/><path d="M4 5.5v13c0 1.4 3.6 2.5 8 2.5s8-1.1 8-2.5v-13"/><path d="M4 12c0 1.4 3.6 2.5 8 2.5s8-1.1 8-2.5"/>',
'factory':'<path d="M3 21V10l6 3.5V10l6 3.5V5h6v16H3Z"/>','store':'<path d="M4 10v10h16V10"/><path d="M3 5h18l1 4H2l1-4Z"/><path d="M9 20v-5h6v5"/>',
'mega':'<path d="M4 10v4l11 5V5L4 10Z"/><path d="M7 15.5V19a1.6 1.6 0 0 0 3.2 0v-2"/>','pen':'<path d="M17 3l4 4L8 20H4v-4z"/>','trend':'<path d="M3 17 9 11l4 4 8-8"/><path d="M15 7h6v6"/>',
'dollar':'<circle cx="12" cy="12" r="9"/><path d="M12 7v10M14.8 9H10.6a1.9 1.9 0 0 0 0 3.8h2.8a1.9 1.9 0 0 1 0 3.8H9"/>','check':'<rect x="4" y="3.5" width="16" height="17" rx="2.5"/><path d="m8.5 12 2.4 2.4 4.8-4.8"/>','scale':'<path d="M12 4v16M7 20h10M4 8h16"/><path d="m4 8-2.5 5h5L4 8ZM20 8l-2.5 5h5L20 8Z"/>'}
bands=[('var(--c3)',"Anthropic's own",[("Build and review",[('g:search:c5','Code Review','agents review PRs'),('g:shield:c5','Claude Security','finds and patches'),('g:palette:c2','Frontend Design','sharper UI'),('g:code:c1','Engineering','review, debug, ship'),('g:db:c6','Data','query and chart'),('g:factory:c4','Manufacturing','17 skills')]),
 ("Run the business",[('g:store:c4','Small Business','44 skills, 35 apps'),('g:mega:c5','Marketing','8 skills, 13 apps'),('g:pen:c2','Brand Voice','3 skills, 5 agents'),('g:trend:c1','Sales','calls and pipeline'),('g:dollar:c3','Finance','close and reconcile'),('g:scale:c6','Legal','contracts and NDAs')])]),
('var(--c1)',"Build with",[("Code and cloud",[('github','GitHub','repos and PRs'),('cloudflare','Cloudflare','Workers and DNS'),('apple','Xcode','Apple app builds'),('chrome','Chrome DevTools','debug the browser'),('azure','Azure','Microsoft cloud'),('stripe','Stripe','payments')]),
 ("Models and apps",[('hf','Hugging Face','models, datasets'),('nvidia','NVIDIA','GPU skills'),('lovable','Lovable','build and deploy'),('linear','Linear','issues and cycles'),('atlassian','Atlassian','Jira, Confluence'),('m:H:#673DE6','Hostinger','hosting')])]),
('var(--c2)',"Create and talk",[("Design and publish",[('figma','Figma','design files'),('canva','Canva','designs, resizes'),('adobe','Adobe','Creative Cloud'),('wordpress','WordPress','publish posts'),('airtable','Airtable','bases, records'),('asana','Asana','projects, tasks')]),
 ("Chat and work",[('slack','Slack','team channels'),('discord','Discord','server chat'),('telegram','Telegram','bot messages'),('spotify','Spotify','A/B tests'),('g:check:c3','Productivity','tasks and memory'),('g:search:c6','Enterprise Search','find across tools')])])]
def tile(t):
    k,n,d=t
    if k.startswith('g:'):
        _,g,c=k.split(':');ic=f'<span class="ic gl" style="--c:var(--{c})"><svg viewBox="0 0 24 24">{G[g]}</svg></span>'
    elif k.startswith('m:'):
        _,l,c=k.split(':');ic=f'<span class="ic gl" style="--c:{c}"><b style="color:#fff;font-size:30px;font-weight:800;margin:0">{l}</b></span>'
    else: ic=f'<span class="ic"><img src="logos/{k}.svg" alt=""></span>'
    return f'<div class="t">{ic}<b>{n}</b><p>{d}</p></div>'
body=''
for c,name,folders in bands:
    body+=f'<div class="band" style="--c:{c}"><div class="bh"><i></i><b>{name}</b><span class="k">12</span></div>'
    for fn,ts in folders:
        body+=f'<div class="row"><div class="fc"><svg class="fold" viewBox="0 0 92 72"><use href="#g-folder"/></svg><span>{fn}</span></div><div class="ts">{"".join(tile(t) for t in ts)}</div></div>'
    body+='</div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="roster.css"><link rel="stylesheet" href="{{CSS}}"></head><body class="fx-page">
<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="g-sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:#fff;stop-opacity:.34"/><stop offset="1" style="stop-color:#fff;stop-opacity:0"/></linearGradient>
<symbol id="g-folder" viewBox="0 0 92 72"><path d="M6 4h26c2 0 3.6.8 4.8 2.4L41 12h45c3 0 5 2 5 5v47c0 3-2 5-5 5H6c-3 0-5-2-5-5V9c0-3 2-5 5-5z" style="fill:color-mix(in srgb,var(--c) 72%,#fff)"/><path d="M1 21c0-3 2-5 5-5h80c3 0 5 2 5 5v43c0 3-2 5-5 5H6c-3 0-5-2-5-5z" style="fill:color-mix(in srgb,var(--c) 58%,#fff)"/><path d="M1 21c0-3 2-5 5-5h80c3 0 5 2 5 5v43c0 3-2 5-5 5H6c-3 0-5-2-5-5z" style="fill:url(#g-sheen)"/></symbol></defs></svg>
<div class="page"><header><h1 class="title">36 Plugins from <span class="acc">Claude's new store</span></h1>
<div class="subrow"><p class="sub"><b>10,000+ live, 28 categories.</b> Start with these.</p><div class="byline"><img src="headshot.jpg" alt=""><span class="n">Muhammad Shadab Shams</span></div></div></header>
<section class="win"><div class="bar"><span class="tl3"><i></i><i></i><i></i></span><span class="duo"><img class="f" src="headshot.jpg" alt=""><span class="a"><img src="logos/claude.svg" alt=""></span></span><span class="me">Me + Claude Plugins</span><span class="pr">Free, Pro and Max. No extra cost.</span></div>
<div class="bars">{body}</div></section>
<section class="fh"><h3>My first hour <span>(one plugin, not 36)</span></h3><div class="steps">
<div class="st"><b>1</b><p>Pick one job you repeat every week</p></div>
<div class="st"><b>2</b><p>Add one Verified plugin for that job</p></div>
<div class="st"><b>3</b><p>Sync to Code: <code>/reload-plugins</code></p></div>
<div class="st"><b>4</b><p>Read the hooks and agents it runs</p></div>
<div class="st"><b>5</b><p>Uninstall? Disconnect its connector too</p></div>
</div></section></div>
<script>document.fonts.ready.then(()=>{{const h=document.querySelector('h1');let f=72;while(h.scrollWidth>1000&&f>44){{f--;h.style.fontSize=f+'px'}}document.body.dataset.fit='1'}})</script></body></html>'''
import sys
Path('v3.html').write_text(html.replace('{CSS}','none.css'))
anim='''<style>.t>*,.t::before{opacity:var(--o,1)}.t>.ic{transform:translateY(calc((1 - var(--o,1))*16px)) scale(calc(.85 + var(--o,1)*.15))}.fh{opacity:var(--fo,1)}</style>
<script>window.seek=function(t){const T=[...document.querySelectorAll('.t')];T.forEach((e,i)=>{const s=.15+i*.045;const o=Math.max(0,Math.min(1,(t-s)/.25));e.style.setProperty('--o',(1-Math.pow(1-o,3)).toFixed(3))});document.querySelector('.fh').style.setProperty('--fo',Math.max(0,Math.min(1,(t-1.9)/.35)).toFixed(3))}</script>'''
Path('v3-mine.html').write_text(html.replace('{CSS}','mine.css').replace('</body>',anim+'</body>'))
