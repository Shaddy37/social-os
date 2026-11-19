const S1=add(`<img class="star" src="${STAR_SRC}">`),S2=add(`<img class="star" src="${STAR_SRC}">`);
const _P=window.STAR_POS||[[30,130],[1050,1830]];const _S=(window.STAR_SC||.36);const SP=SCN.map((_,i)=>(i%2&&!window.STAR_FIX)?[[1080-_P[0][0],_P[0][1],_S],[1080-_P[1][0],_P[1][1],_S]]:[[_P[0][0],_P[0][1],_S],[_P[1][0],_P[1][1],_S]]);
function sceneOf(t){let s=0;for(let i=0;i<SCN.length;i++)if(t>=SCN[i])s=i;return s}
function drawStars(t){const s=sceneOf(t);[S1,S2].forEach((e,k)=>{let [x,y,sc]=SP[s][k];let m=1;
  if(s>0){const p=prog(t,SCN[s]-0.05,0.5);const [px,py,ps]=SP[s-1][k];if(p<0.4){x=px;y=py;sc=ps;m=1-eo3(p/0.4)}else m=eo3((p-0.4)/0.6)}
  if(s===0)m=eo3(prog(t,0,0.6));setT(e,{x,y,s:sc*(0.12+0.88*m)*(1+0.02*Math.sin(t*1.3+k)),o:m*(window.STAR_O??1),r:t*8*(k?-1:1)+k*20,b:0.6})})}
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
const C0=window.CAP_DIM||[196,11];
function drawCaps(t){const CC=window.CAPF?window.CAPF(t):C0;G.forEach(g=>{const vis=t>=g.gs-0.05&&t<g.ge+0.12;g.grp.style.display=vis?'flex':'none';if(!vis)return;
  const out=eo3(prog(t,g.ge,0.11));g.grp.style.opacity=1-out;g.grp.style.transform=`translateY(${-out*16}px)`;
  g.words.forEach(w=>{const p=prog(t,w.t-0.07,0.24),q=prog(t,w.t+0.02,0.26);const e=w.el;e.style.opacity=w.g?(eo3(p)*(0.4+0.6*q)):eo3(p);e.style.transform=`translateY(${(1-eo3(p))*26}px)`;
    const bl=(1-p)*9;e.style.filter=bl>0.05?`blur(${bl}px)`:'';if(!w.g&&!w.pill){const c=Math.round(lerp(CC[0],CC[1],eo3(q)));e.style.color=`rgb(${c},${c},${Math.min(255,c+6)})`}});
  g.grp.querySelectorAll('.pillw').forEach(pw=>{const w0=g.words.find(w=>w.pill);const p=prog(t,w0.t-0.12,0.42);pw.style.transform=`scale(${0.7+0.3*spring(p)})`;pw.style.opacity=eo3(prog(t,w0.t-0.12,0.2))})})}
function boot(){window.R=t=>{window.PRE&&window.PRE(t);drawStars(t);scenes(t);drawCaps(t)};window.DUR=DUR;
 document.fonts.ready.then(async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));fitLines();
  window.seek=t=>window.R(window.MAP?mapT(t,window.MAP):t);window.seek(0);setTimeout(()=>{window.READY=true},300)})}
function mapT(t,M){if(t<=M[0][0])return M[0][1]+(t-M[0][0]);for(let i=1;i<M.length;i++){if(t<=M[i][0]){const a=M[i-1],b=M[i];const f=(b[0]-a[0])>1e-6?(t-a[0])/(b[0]-a[0]):1;return a[1]+(b[1]-a[1])*f;}}const L=M[M.length-1];return L[1]+(t-L[0]);}
boot();
