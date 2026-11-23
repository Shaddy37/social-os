// shared Kinetic helpers for reels 69-73 (loads after core_a, before scenes)
const WH=(t,ic='as/claudecode.svg')=>`<div class="ch"><span class="dt"><b style="background:#FF5F57"></b><b style="background:#FEBC2E"></b><b style="background:#28C840"></b></span><img src="${ic}">${t}</div>`;
const key=(l,c='')=>add(`<div class="kk ${c}"><span>${l}</span></div>`,'card');
const press=(e,t,tp,d=0.18)=>e.classList.toggle('dn',t>=tp&&t<tp+d);
const hide=(t,a,b)=>t<a||t>=b;
const typ=(id,s,t,a,d)=>{document.getElementById(id).textContent=s.slice(0,Math.round(s.length*clamp((t-a)/d)))};
const HDR=(n,tt,i,N)=>add(`<div class="lab hd"><span class="n">${n}</span><span class="t">${tt}</span>${N?`<div class="dots">${[...Array(N)].map((_,j)=>`<i class="${j<=i?'on':''}"></i>`).join('')}</div>`:''}</div>`,'lab');
const DOC=(img,src)=>[add(`<div class="card fg2"><img src="as/${img}"></div>`,'card'),add(`<div class="src">${src}</div>`)];
function showDoc(D,t,a,b,y){setT(D[0],cardV(t,a,b,y));const h=D[0].offsetHeight||300;setT(D[1],{x:540,y:y+h/2+34,o:eo3(prog(t,a+0.2,0.3))*(1-eo3(prog(t,b,0.2)))})}
const CODE=(file,lines,id,cc='')=>add(`<div class="card win">${WH(file)}<div class="code ${cc}">${lines.map((l,k)=>`<div class="cl" id="${id}${k}">${l}</div>`).join('')}</div></div>`,'card');
function lines(id,n,t,ts){for(let k=0;k<n;k++){const e=document.getElementById(id+k);const p=eo3(prog(t,ts[k]??ts[ts.length-1],0.25));e.style.opacity=p;e.style.transform=`translateX(${(1-p)*-24}px)`}}
function mark(id,t,a,d=0.45){const e=document.getElementById(id);e.style.backgroundSize=`${100*eo3(prog(t,a,d))}% 100%`}
const CURS=()=>add(`<svg width="64" height="76" viewBox="0 0 42 50"><path d="M4 2 L4 40 L14 30 L21 46 L28 43 L21 28 L36 28 Z" fill="#111" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>`);
function pop2(e,t,a,b,x,y,amp=1.0){const v=popV(t,a,b,x,y);if(t>=a)v.s*=1+0.12*amp*Math.exp(-(t-a)*7)*Math.cos((t-a)*26);setT(e,v)}
function shake(t,a,amt=14){return t<a?0:amt*Math.sin((t-a)*48)*Math.exp(-(t-a)*7)}
const SBAR=p=>add(`<div class="sbar"><span class="sg" id="${p}1" style="color:#E08A6A">[Opus]</span><span class="sg" id="${p}2">my-app</span><span class="sg" id="${p}3" style="color:#4ADE80">git:main</span><span class="sg" id="${p}4">ctx<span class="mt"><div id="${p}m"></div></span><b id="${p}p">34%</b></span><span class="sg" id="${p}5" style="color:#FACC15">$0.01</span></div>`,'card');
function sbarSeg(p,t,ts){for(let k=1;k<=5;k++){const e=document.getElementById(p+k);const a=ts[k-1];const q=a==null?0:eo3(prog(t,a,0.25));e.style.opacity=q;e.style.transform=`translateY(${(1-q)*14}px)`}}
function meter(p,v){const m=document.getElementById(p+'m');m.style.width=v+'%';m.style.background=v>85?'#EF4444':(v>60?'#F97316':'#22C55E');document.getElementById(p+'p').textContent=Math.round(v)+'%'}
