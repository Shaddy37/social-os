// gstack-light engine v2 (shared). Per reel: cfg.js (DUR, SCN, STARIMG, STARO, CAPS, optional HITS, DARK(t)), then eng.js, then reel.js (scenes + R0(t) + boot()).
// v2 (Nov 10): camera punch on every scene cut and hit, shake, dark-hook support, captions readable on dark.
// v2.1 (Nov 10, reel 39): the first caption group stays solid from frame 0 (no flicker between frame 0 and the word reveal). Tag hook words @0, @0.02... to show the whole hook line at once.
const L=document.getElementById('L');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const prog=(t,t0,d)=>d>0?clamp((t-t0)/d):(t>=t0?1:0);
const eo3=p=>1-Math.pow(1-p,3), eo5=p=>1-Math.pow(1-p,5);
const eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const spring=p=>p<=0?0:p>=1?1:1-Math.exp(-6.5*p)*Math.cos(9.5*p);
const lerp=(a,b,p)=>a+(b-a)*p;
const $=(h)=>{const d=document.createElement('div');d.innerHTML=h.trim();return d.firstChild};
function add(h,chk){const e=$(h);e.classList.add('abs');if(chk)e.dataset.chk=chk;L.appendChild(e);return e}
function K(t,keys,ease=eio){if(t<=keys[0][0])return Object.assign({},keys[0][1]);
  for(let i=0;i<keys.length-1;i++){const [t0,a]=keys[i],[t1,b]=keys[i+1];if(t<t1){const p=ease((t-t0)/(t1-t0));const o={};for(const k in a)o[k]=lerp(a[k],b[k]??a[k],p);return o}}
  return Object.assign({},keys[keys.length-1][1])}
function setT(e,v){const s=v.s??1;e.style.transform=`translate(${v.x}px,${v.y}px) translate(-50%,-50%) scale(${s}) rotate(${v.r??0}deg)`;
  e.style.opacity=clamp(v.o??1);const b=v.b??0;e.style.filter=b>0.05?`blur(${b}px)`:'';e.style.visibility=(v.o??1)<0.005?'hidden':'visible'}
function op(id,v){const e=document.getElementById(id);e.style.opacity=clamp(v);return e}
function cardV(t,a,b,y,x=540){const pi=eo5(prog(t,a,0.32)),po=eo3(prog(t,b,0.2));return {x,y:y+(1-pi)*90-po*40,s:0.92+0.08*pi,o:pi*(1-po),b:(1-pi)*6+po*6}}
function popV(t,a,b,x,y){const pi=prog(t,a,0.42),po=eo3(prog(t,b,0.2));return {x,y:y+(1-eo5(pi))*40,s:0.6+0.4*spring(pi),o:eo3(prog(t,a,0.14))*(1-po),b:po*5}}
function labV(t,a,b,x,y){const pi=eo5(prog(t,a,0.3)),po=eo3(prog(t,b,0.2));return {x,y:y+(1-pi)*30,o:pi*(1-po),b:(1-pi)*5}}
const S1=add(`<img class="star" src="${STARIMG}">`),S2=add(`<img class="star" src="${STARIMG}">`);
function sceneOf(t){let s=0;for(let i=0;i<SCN.length;i++)if(t>=SCN[i])s=i;return s}
function drawStars(t){const s=sceneOf(t);[S1,S2].forEach((e,k)=>{let [x,y,sc]=SP[s%SP.length][k];let m=1;
  if(s>0){const p=prog(t,SCN[s]-0.05,0.4);const [px,py,ps]=SP[(s-1)%SP.length][k];if(p<0.4){x=px;y=py;sc=ps;m=1-eo3(p/0.4)}else m=eo3((p-0.4)/0.6)}
  setT(e,{x,y,s:sc*(0.12+0.88*m)*(1+0.03*Math.sin(t*1.6+k)),o:m*STARO*(window.DARK&&DARK(t)>0.5?0.55:1),r:t*10*(k?-1:1)+k*20,b:0.6})})}
const SP=[[[40,180,1],[1070,1830,.95]],[[1050,170,1],[20,1840,.95]],[[30,170,1.05],[1060,1840,.9]],[[1060,160,1],[20,1830,.95]],
 [[30,160,1],[1070,1840,.9]],[[1050,170,1.05],[20,1840,.95]],[[40,180,1],[1060,1830,.9]],[[50,190,1.1],[1040,1810,1]],[[1050,170,1],[30,1840,.95]],[[30,170,1],[1060,1840,.95]]];
// camera: slow push inside each scene + a punch on every cut and hit, optional shake
function cam(t){const s=sceneOf(t);const t0=SCN[s];const push=1+0.035*eo3(prog(t,t0,3.5));let punch=0;
  [...SCN.slice(1),...(window.HITS||[])].forEach(h=>{if(t>=h&&t<h+0.45)punch=Math.max(punch,0.045*(1-eo3((t-h)/0.45)))});
  let sx=0,sy=0;(window.SHAKE||[]).forEach(h=>{if(t>=h&&t<h+0.4){const a=14*(1-(t-h)/0.4);sx+=a*Math.sin(t*90);sy+=a*Math.cos(t*77)}});
  L.style.transform=`translate(${sx}px,${sy}px) scale(${push+punch})`;L.style.transformOrigin='540px 760px'}
function endcard(t,a){const fi=prog(t,a,0.5);setT(FACE,{x:540,y:600,s:0.6+0.4*spring(fi),o:eo3(prog(t,a,0.2))});
  setT(NAME,{x:540,y:850+(1-eo5(prog(t,a+0.2,0.35)))*30,o:eo3(prog(t,a+0.2,0.25))});
  setT(HAND,{x:540,y:925+(1-eo5(prog(t,a+0.3,0.35)))*30,o:eo3(prog(t,a+0.3,0.25))})}
function mkEnd(){window.FACE=add(`<div class="face"><img src="as/face.png"></div>`,'prop');
 window.NAME=add(`<div style="font:800 64px IT;letter-spacing:-.035em;white-space:nowrap">Shadab Shams</div>`,'lab');
 window.HAND=add(`<div style="font:600 38px JB;color:#6B6B76;white-space:nowrap">@shadabdoai</div>`,'lab')}
const fmt=n=>Math.round(n).toLocaleString('en-US');
function typeInto(id,str,a,cps=0.4){const n=Math.round(str.length*clamp((t_now-a+0.05)/cps));const el=document.getElementById(id);el.textContent=str.slice(0,n)+(t_now>=a-0.05&&n<str.length&&Math.floor(t_now*6)%2?'\u258C':'')}
let t_now=0;
function boot(){window.R=t=>{t_now=t;R0(t);cam(t);const d=window.DARK?DARK(t):0;document.getElementById('dk').style.opacity=d;
  const fl=document.getElementById('fl');let f=0;(window.FLASH||[]).forEach(h=>{if(t>=h&&t<h+0.2)f=Math.max(f,1-(t-h)/0.2)});fl.style.opacity=f*0.85};
  window.audit=audit;window.DUR=DUR;document.fonts.ready.then(()=>{fitLines();window.R(0);window.READY=1})}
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
G.forEach((g,i)=>{g.gs=g.t0-0.1;g.ge=(i<G.length-1)?G[i+1].t0-0.1:DUR+1});
function fitLines(){G.forEach(g=>g.lines.forEach(ln=>{const w=ln.scrollWidth;if(w>990){const cs=parseFloat(getComputedStyle(ln).fontSize);ln.style.fontSize=(cs*990/w)+'px'}}))}
function drawCaps(t){const dk=window.DARK?DARK(t)>0.5:false;G.forEach(g=>{const vis=t>=g.gs-0.05&&t<g.ge+0.1;g.grp.style.display=vis?'flex':'none';if(!vis)return;
  const out=eo3(prog(t,g.ge,0.1));g.grp.style.opacity=1-out;g.grp.style.transform=`translateY(${-out*16}px)`;
  g.words.forEach(w=>{const z0=g.gs<0.05&&w.t<0.6&&t<w.t+0.3;const p=z0?1:prog(t,w.t-0.07,0.2),q=z0?1:prog(t,w.t+0.02,0.22);const e=w.el;e.style.opacity=w.g?(eo3(p)*(0.4+0.6*q)):eo3(p);e.style.transform=`translateY(${(1-eo3(p))*26}px) scale(${1+0.06*(1-eo3(q))*(p>0?1:0)})`;
    const bl=(1-p)*9;e.style.filter=bl>0.05?`blur(${bl}px)`:'';if(!w.g&&!w.pill){const c=dk?Math.round(lerp(120,250,eo3(q))):Math.round(lerp(196,11,eo3(q)));e.style.color=`rgb(${c},${c},${Math.min(255,c+6)})`}});
  g.grp.querySelectorAll('.pillw').forEach(pw=>{const w0=g.words.find(w=>w.pill);const p=prog(t,w0.t-0.12,0.42);pw.style.transform=`scale(${0.7+0.3*spring(p)})`;pw.style.opacity=eo3(prog(t,w0.t-0.12,0.2))})})}
function audit(step=0.2){const issues=[];const vis=e=>{let p=e,a=1;while(p&&p!==document.body){const cs=getComputedStyle(p);if(cs.display==='none'||cs.visibility==='hidden')return 0;a*=+cs.opacity;p=p.parentElement}return a};
  for(let t=0;t<DUR;t+=step){window.R(t);const rs=[...document.querySelectorAll('[data-chk]')].filter(e=>vis(e)>0.6).map(e=>({e,k:e.dataset.chk,r:e.getBoundingClientRect()}));
    rs.forEach(a=>{const r=a.r;if(r.left<20||r.right>1060||r.top<80||r.bottom>1650)issues.push(`${t.toFixed(1)} OUT ${a.k} ${Math.round(r.left)},${Math.round(r.top)},${Math.round(r.right)},${Math.round(r.bottom)} ${a.e.textContent.trim().slice(0,30)}`)});
    for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){const a=rs[i],b=rs[j];if(a.k==='cap'&&b.k==='cap')continue;
      const ix=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left),iy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
      if(ix>6&&iy>6)issues.push(`${t.toFixed(1)} OVERLAP ${a.k}[${a.e.textContent.trim().slice(0,18)}] x ${b.k}[${b.e.textContent.trim().slice(0,18)}] ${Math.round(ix)}x${Math.round(iy)}`)}
    document.querySelectorAll('.card, .tr, .tile, .host').forEach(e=>{if(vis(e)>0.6&&(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+2))issues.push(`${t.toFixed(1)} CLIP ${e.className} ${e.textContent.trim().slice(0,30)}`)});}
  return [...new Set(issues)]}
