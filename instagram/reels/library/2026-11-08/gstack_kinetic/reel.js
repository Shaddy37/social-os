const DUR=58.6;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const prog=(t,t0,d)=>d>0?clamp((t-t0)/d):(t>=t0?1:0);
const eo3=p=>1-Math.pow(1-p,3), eo5=p=>1-Math.pow(1-p,5);
const eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const spring=p=>p<=0?0:p>=1?1:1-Math.exp(-6.5*p)*Math.cos(9.5*p);
const lerp=(a,b,p)=>a+(b-a)*p;
const $=(h)=>{const d=document.createElement('div');d.innerHTML=h.trim();return d.firstChild};
const L=document.getElementById('L');
function add(h,chk){const e=$(h);e.classList.add('abs');if(chk)e.dataset.chk=chk;L.appendChild(e);return e}
function K(t,keys,ease=eio){if(t<=keys[0][0])return Object.assign({},keys[0][1]);
  for(let i=0;i<keys.length-1;i++){const [t0,a]=keys[i],[t1,b]=keys[i+1];if(t<t1){const p=ease((t-t0)/(t1-t0));const o={};for(const k in a)o[k]=lerp(a[k],b[k]??a[k],p);return o}}
  return Object.assign({},keys[keys.length-1][1])}
function setT(e,v){const s=v.s??1;e.style.transform=`translate(${v.x}px,${v.y}px) translate(-50%,-50%) scale(${s}) rotate(${v.r??0}deg)`;
  e.style.opacity=clamp(v.o??1);const b=v.b??0;e.style.filter=b>0.05?`blur(${b}px)`:'';e.style.visibility=(v.o??1)<0.005?'hidden':'visible'}
function op(id,v){const e=document.getElementById(id);e.style.opacity=clamp(v);return e}
function cardV(t,a,b,y,x=540){const pi=eo5(prog(t,a,0.45)),po=eo3(prog(t,b,0.28));return {x,y:y+(1-pi)*80-po*40,s:0.96+0.04*pi,o:pi*(1-po),b:(1-pi)*6+po*6}}
function popV(t,a,b,x,y){const pi=prog(t,a,0.5),po=eo3(prog(t,b,0.25));return {x,y:y+(1-eo5(pi))*40,s:0.7+0.3*spring(pi),o:eo3(prog(t,a,0.2))*(1-po),b:po*5}}
function labV(t,a,b,x,y){const pi=eo5(prog(t,a,0.4)),po=eo3(prog(t,b,0.25));return {x,y:y+(1-pi)*30,o:pi*(1-po),b:(1-pi)*5}}
// ---------- Claude logo corner stars ----------
const S1=add(`<img class="star" src="as/claude.svg">`),S2=add(`<img class="star" src="as/claude.svg">`);
const SCN=[0,4.45,9.4,21.8,37.8,46.8,52.7,55.1];
const SP=[[[40,180,1],[1070,1830,.85]],[[1050,170,.95],[20,1840,.85]],[[30,170,1],[1060,1840,.8]],[[1060,160,.9],[20,1830,.85]],
 [[30,160,.95],[1070,1840,.8]],[[1050,170,1],[20,1840,.85]],[[40,180,.9],[1060,1830,.8]],[[50,190,1.1],[1040,1810,1]]];
function sceneOf(t){let s=0;for(let i=0;i<SCN.length;i++)if(t>=SCN[i])s=i;return s}
function drawStars(t){const s=sceneOf(t);[S1,S2].forEach((e,k)=>{let [x,y,sc]=SP[s][k];let m=1;
  if(s>0){const p=prog(t,SCN[s]-0.05,0.5);const [px,py,ps]=SP[s-1][k];if(p<0.4){x=px;y=py;sc=ps;m=1-eo3(p/0.4)}else m=eo3((p-0.4)/0.6)}
  if(s===0)m=eo3(prog(t,0,0.6));setT(e,{x,y,s:sc*(0.12+0.88*m)*(1+0.02*Math.sin(t*1.3+k)),o:m,r:t*8*(k?-1:1)+k*20,b:0.6})})}
// ---------- scene 1: Garry ----------
const PH=add(`<div class="photo"><img class="p" src="as/garry.png"><img class="yc" src="as/yc.svg"></div>`,'prop');
const NM=add(`<div class="nm"><b>Garry Tan</b><span>President &amp; CEO, Y Combinator</span></div>`,'lab');
// ---------- scene 2: repo ----------
const RP=add(`<div class="card repo"><div class="rh"><img src="as/garry.png" id="av" style="border-radius:50%"><span><span class="o">garrytan /</span> gstack</span><span class="pub">Public</span></div>
<div class="rd">gstack turns Claude Code (and other coding agents) into a virtual engineering team.</div>
<div class="rs"><div class="tile hi"><small>&#9733; Stars</small><b id="stars">0</b></div><div class="tile"><small>Forks</small><b>20,780</b></div><div class="tile"><small>License</small><b>MIT</b></div></div>
<div class="rf">TypeScript · v1.98.0.0 · read Nov 8, 2026</div></div>`,'card');
// ---------- scene 3: team ----------
const DISC=add(`<div class="disc"><img src="as/claudecode.svg"></div>`,'prop');
const ROLES=[['CEO','/plan-ceo-review',12.47],['Designer','/plan-design-review',13.59],['Staff engineer','/review',14.66],['QA lead','/qa',16.07],['Security officer','/cso',17.11],['Release engineer','/ship',18.37]];
const RC=ROLES.map(([r,c])=>add(`<div class="card role"><b>${r}</b><code>${c}</code></div>`,'card'));
// ---------- scene 4: terminal ----------
const LB4=add(`<div class="lab"><span class="n">QUICK START, FROM THE README</span><span class="t">Start here</span></div>`,'lab');
const CMDS=[['/office-hours','Six forcing questions. Writes a design doc.','\u201cI\u2019m going to push back on the framing.\u201d',23.44],['/review','Finds bugs that pass CI but break in production.','',27.32],['/qa','Opens a real browser, reproduces bugs, fixes them.','',31.38],['/ship','Runs tests, review and the PR.','',35.05]];
const TM=add(`<div class="card term"><div class="tb"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i><span>claude</span></div>
${CMDS.map((c,i)=>`<div class="tr" id="tr${i}"><div class="c"><em>&gt;</em><span id="ty${i}"></span></div><p>${c[1]}</p>${c[2]?`<q>${c[2]}</q>`:''}</div>`).join('')}</div>`,'card');
// ---------- scene 5: GitHub graphs ----------
const LB5=add(`<div class="lab"><span class="n">GARRY\u2019S GITHUB</span><span class="t">Same person.</span></div>`,'lab');
const SRC5=add(`<div class="src">Source: github.com/garrytan/gstack, docs/why-gstack.md</div>`);
const G13=add(`<div class="card gw"><div class="gt">2013, building Bookface at YC<span>772</span></div><img src="as/gh2013.png"></div>`,'card');
const G26=add(`<div class="card gw" id="g26"><div class="gt">2026, and counting<span id="c26" style="font:800 30px IT;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C);-webkit-background-clip:text;color:transparent">1,237</span></div><img src="as/gh2026.png"></div>`,'card');
// ---------- scene 6: hosts ----------
const LB6=add(`<div class="lab"><span class="n">RUNS ON</span><span class="t">All 4 agents I use</span></div>`,'lab');
const HOSTS=[['Claude Code','<img src="as/claudecode.svg">','full',47.18],['Codex','<img src="as/codex.svg">','experimental',48.40],['OpenCode','<img src="as/opencode.svg">','experimental',49.24],['Hermes','<span class="h" style="font:800 26px IT;width:auto;padding:0 14px;height:60px;border-radius:16px">Nous</span>','experimental',49.75]];
const HC=HOSTS.map(([n,ic,tier])=>add(`<div class="card host">${ic}<b>${n}</b><span style="font:600 20px JB;color:${tier==='full'?'#16A34A':'#8A8A95'}">${tier}</span></div>`,'card'));
const BF=add(`<div class="badge b1">Free</div>`,'card'),BM=add(`<div class="badge b2">MIT license</div>`,'card');
const SRC6=add(`<div class="src">Support tiers from the gstack README</div>`);
// ---------- scene 7: install ----------
const LB7=add(`<div class="lab"><span class="n">INSTALL, PASTE IN CLAUDE CODE</span><span class="t">Two pastes</span></div>`,'lab');
const CM=add(`<div class="card cmd"><pre><b>git clone</b> --single-branch --depth 1 \\
  https://github.com/garrytan/gstack.git \\
  ~/.claude/skills/gstack &amp;&amp; \\
<b>cd</b> ~/.claude/skills/gstack &amp;&amp; <b>./setup</b></pre></div>`,'card');
// ---------- scene 8: end ----------
const FACE=add(`<div class="face"><img src="as/face.png"></div>`,'prop');
const NAME=add(`<div style="font:800 64px IT;letter-spacing:-.035em;white-space:nowrap">Shadab Shams</div>`,'lab');
const HAND=add(`<div style="font:600 38px JB;color:#6B6B76;white-space:nowrap">@shadabdoai</div>`,'lab');
// ---------- captions ----------
const CAPS=[
[0.24,4.03,[['s',"Y Combinator\u2019s CEO just"],['b','open-sourced the setup'],['p','he uses every day.@3.39']]],
[4.57,5.71,[['s','It\u2019s called'],['b','*gstack.@5.0']]],
[6.07,9.00,[['s','And it has over'],['b','*140,000+@6.9'],['m','GitHub@7.77 stars.']]],
[9.56,11.82,[['s','It turns Claude Code into'],['m','a whole *engineering *team.']]],
[12.47,15.69,[['s','A CEO.@12.47 A designer.@13.59'],['m','A staff engineer.@14.66']]],
[16.07,19.26,[['s','A QA lead.@16.07 A security officer.@17.11'],['m','And a release engineer.@18.37']]],
[19.94,21.67,[['s','Every one of them is just'],['b','a *slash *command.']]],
[22.32,22.92,[['b','Start with these.']]],
[23.44,26.76,[['m','*/office-hours'],['s','pushes back on your idea,@24.59'],['s','and writes the design doc.']]],
[27.32,30.81,[['m','*/review'],['s','finds the bugs that pass CI,@28.34'],['s','but break in production.']]],
[31.38,34.49,[['m','*/qa'],['s','opens a real browser@32.2'],['s','and clicks through your app.']]],
[35.05,37.55,[['s','And'],['m','*/ship@35.3'],['s','runs the tests and opens the PR.@35.95']]],
[38.30,39.51,[['s','Here\u2019s'],['m','Garry\u2019s own *GitHub.']]],
[39.97,42.82,[['b','772'],['s','contributions in all of 2013.']]],
[43.46,46.48,[['b','*1,237'],['s','in early 2026.@44.6']]],
[47.18,50.44,[['s','It runs on Claude Code,@47.18'],['s','Codex,@48.40 OpenCode@49.24'],['m','and *Hermes.@49.75']]],
[50.82,52.44,[['b','Free.@50.82'],['p','MIT license.@51.69']]],
[53.05,54.68,[['s','Install takes about'],['b','*30 *seconds.']]],
[55.31,57.75,[['s','Send this to the dev'],['m','who still ships@56.35'],['m','without a *review.@57.0']]]];
const CAPEL=document.getElementById('cap');const G=[];
CAPS.forEach(([t0,t1,lines])=>{const grp=document.createElement('div');grp.className='grp';CAPEL.appendChild(grp);const words=[];
  lines.forEach(([cls,txt])=>{const ln=document.createElement('div');ln.className='ln '+(cls==='p'?'b':cls);grp.appendChild(ln);let host=ln;
    if(cls==='p'){host=document.createElement('span');host.className='pillw';ln.appendChild(host)}
    const toks=txt.split(' ');toks.forEach((tk,i)=>{let g=tk.startsWith('*');if(g)tk=tk.slice(1);let at=null;const m=tk.match(/^(.*)@([\d.]+)$/);if(m){tk=m[1];at=+m[2]}
      const sp=document.createElement('span');sp.className='w'+(g?' g':'');sp.textContent=tk+(i<toks.length-1?' ':'');if(cls==='p')sp.style.color='#FFFFFF';host.appendChild(sp);words.push({el:sp,txt:tk,at,g,pill:cls==='p'})});
    ln.dataset.chk='cap'});
  const n=words.length,wts=words.map(w=>w.txt.replace(/[^\w']/g,'').length+1.6);const an=[[0,t0]];words.forEach((w,i)=>{if(w.at!=null&&i>0)an.push([i,w.at])});an.push([n,t1]);
  for(let a=0;a<an.length-1;a++){const [i0,ta]=an[a],[i1,tb]=an[a+1];let tot=0;for(let i=i0;i<i1;i++)tot+=wts[i];let c=0;for(let i=i0;i<i1;i++){words[i].t=ta+(tb-ta)*c/tot;c+=wts[i]}}
  G.push({grp,words,t0,t1,lines:[...grp.children]})});
G.forEach((g,i)=>{g.gs=g.t0-0.1;g.ge=(i<G.length-1)?G[i+1].t0-0.14:DUR+1});
function fitLines(){G.forEach(g=>g.lines.forEach(ln=>{const w=ln.scrollWidth;if(w>990){const cs=parseFloat(getComputedStyle(ln).fontSize);ln.style.fontSize=(cs*990/w)+'px'}}))}
function drawCaps(t){G.forEach(g=>{const vis=t>=g.gs-0.05&&t<g.ge+0.12;g.grp.style.display=vis?'flex':'none';if(!vis)return;
  const out=eo3(prog(t,g.ge,0.11));g.grp.style.opacity=1-out;g.grp.style.transform=`translateY(${-out*16}px)`;
  g.words.forEach(w=>{const p=prog(t,w.t-0.07,0.24),q=prog(t,w.t+0.02,0.26);const e=w.el;e.style.opacity=w.g?(eo3(p)*(0.4+0.6*q)):eo3(p);e.style.transform=`translateY(${(1-eo3(p))*26}px)`;
    const bl=(1-p)*9;e.style.filter=bl>0.05?`blur(${bl}px)`:'';if(!w.g&&!w.pill){const c=Math.round(lerp(196,11,eo3(q)));e.style.color=`rgb(${c},${c},${Math.min(255,c+6)})`}});
  g.grp.querySelectorAll('.pillw').forEach(pw=>{const w0=g.words.find(w=>w.pill);const p=prog(t,w0.t-0.12,0.42);pw.style.transform=`scale(${0.7+0.3*spring(p)})`;pw.style.opacity=eo3(prog(t,w0.t-0.12,0.2))})})}
const fmt=n=>Math.round(n).toLocaleString('en-US');
function R(t){
  drawStars(t);
  document.getElementById('grid').style.opacity=0.5+0.5*eo3(prog(t,9.4,0.5))*(1-eo3(prog(t,21.8,0.5)));
  // scene 1 to 2: the photo flies into the repo card's owner avatar
  const pk=K(t,[[0.05,{x:540,y:740,s:.8,o:0,b:10,r:-8}],[0.75,{x:540,y:600,s:1,o:1,b:0,r:-3}],[4.4,{x:540,y:600,s:1,o:1,b:0,r:-3}],[4.95,{x:144,y:470,s:.12,o:1,b:0,r:0}],[5.05,{x:144,y:470,s:.12,o:0,b:0,r:0}]],eio);
  pk.y+=t<4.4?Math.sin(t*1.6)*6:0;setT(PH,pk);
  setT(NM,labV(t,0.6,4.3,540,905));
  setT(RP,cardV(t,4.5,9.3,640));document.getElementById('av').style.opacity=t>=4.95?1:0;
  document.getElementById('stars').textContent=fmt(140730*eo3(prog(t,6.1,1.5)));
  // scene 3
  setT(DISC,popV(t,9.55,21.7,540,440));
  RC.forEach((e,i)=>{const [x,y]=[[300,620],[780,620],[300,775],[780,775],[300,930],[780,930]][i];const v=popV(t,ROLES[i][2]-0.05,21.7,x,y);
    const act=t>=ROLES[i][2]-0.05&&(i===5||t<ROLES[i+1][2]-0.05);setT(e,v);e.style.borderColor=act&&t<19.9?'#C026D3':'#E8E8EE';
    const cd=e.querySelector('code');const cp=prog(t,19.9+i*0.12,0.3);cd.style.opacity=eo3(cp);cd.style.transform=`translateY(${(1-eo5(cp))*12}px)`});
  // scene 4
  setT(LB4,labV(t,21.9,37.7,540,315));setT(TM,cardV(t,22.2,37.7,768));
  CMDS.forEach((c,i)=>{const a=c[3];const n=Math.round(c[0].length*clamp((t-a+0.05)/0.4));document.getElementById('ty'+i).textContent=c[0].slice(0,n)+(t>=a-0.05&&n<c[0].length&&Math.floor(t*6)%2?'\u258C':'');
    const nxt=i<3?CMDS[i+1][3]:99;const row=document.getElementById('tr'+i);const on=t>=a-0.05;row.style.opacity=on?(t<nxt-0.05?1:0.38):0.12;
    row.querySelectorAll('p,q').forEach((e,k)=>{const p=prog(t,a+0.45+k*0.5,0.35);e.style.opacity=eo3(p);e.style.transform=`translateY(${(1-eo5(p))*10}px)`});
    row.style.background=on&&t<nxt-0.05?'linear-gradient(90deg,rgba(192,38,211,.06),rgba(255,255,255,0))':'transparent'});
  // scene 5
  setT(LB5,labV(t,37.9,46.7,540,320));setT(SRC5,{x:540,y:420,o:eo3(prog(t,38.3,0.4))*(1-eo3(prog(t,46.7,0.25)))});
  setT(G13,cardV(t,39.9,46.7,640));setT(G26,cardV(t,43.4,46.7,995));
  document.getElementById('g26').style.boxShadow=t>43.4?`0 34px 70px rgba(25,25,45,.10), 0 0 0 ${4*eo3(prog(t,43.9,0.4))}px rgba(192,38,211,.35)`:'';
  // scene 6
  setT(LB6,labV(t,46.9,52.6,540,330));
  HC.forEach((e,i)=>setT(e,popV(t,HOSTS[i][3]-0.05,52.6,540+(i-1.5)*226,620)));
  setT(BF,popV(t,50.75,52.6,420,880));setT(BM,popV(t,51.62,52.6,640,880));
  setT(SRC6,{x:540,y:1000,o:eo3(prog(t,48.0,0.4))*(1-eo3(prog(t,52.6,0.25)))});
  // scene 7
  setT(LB7,labV(t,52.8,55.0,540,400));setT(CM,cardV(t,53.0,55.0,640));
  // scene 8
  const fi=prog(t,55.15,0.6);setT(FACE,{x:540,y:600,s:0.6+0.4*spring(fi),o:eo3(prog(t,55.15,0.25))});
  setT(NAME,{x:540,y:850+(1-eo5(prog(t,55.45,0.4)))*30,o:eo3(prog(t,55.45,0.3))});
  setT(HAND,{x:540,y:925+(1-eo5(prog(t,55.6,0.4)))*30,o:eo3(prog(t,55.6,0.3))});
  drawCaps(t);
}
function audit(step=0.2){const issues=[];const vis=e=>{let p=e,a=1;while(p&&p!==document.body){const cs=getComputedStyle(p);if(cs.display==='none'||cs.visibility==='hidden')return 0;a*=+cs.opacity;p=p.parentElement}return a};
  for(let t=0;t<DUR;t+=step){R(t);const rs=[...document.querySelectorAll('[data-chk]')].filter(e=>vis(e)>0.6).map(e=>({e,k:e.dataset.chk,r:e.getBoundingClientRect()}));
    rs.forEach(a=>{const r=a.r;if(r.left<28||r.right>1052||r.top<90||r.bottom>1640)issues.push(`${t.toFixed(1)} OUT ${a.k} ${Math.round(r.left)},${Math.round(r.top)},${Math.round(r.right)},${Math.round(r.bottom)} ${a.e.textContent.trim().slice(0,30)}`)});
    for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){const a=rs[i],b=rs[j];if(a.k==='cap'&&b.k==='cap')continue;
      const ix=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left),iy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
      if(ix>6&&iy>6)issues.push(`${t.toFixed(1)} OVERLAP ${a.k}[${a.e.textContent.trim().slice(0,18)}] x ${b.k}[${b.e.textContent.trim().slice(0,18)}] ${Math.round(ix)}x${Math.round(iy)}`)}
    document.querySelectorAll('.card, .tr, .tile, .role, .host').forEach(e=>{if(vis(e)>0.6&&(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+2))issues.push(`${t.toFixed(1)} CLIP ${e.className} ${e.textContent.trim().slice(0,30)}`)});}
  return [...new Set(issues)]}
window.R=R;window.audit=audit;window.DUR=DUR;document.fonts.ready.then(()=>{fitLines();R(0);window.READY=1});
