const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const E={lin:t=>t,out2:t=>1-(1-t)*(1-t),out3:t=>1-Math.pow(1-t,3),out5:t=>1-Math.pow(1-t,5),in3:t=>t*t*t,in2:t=>t*t,
inout:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
expo:t=>t>=1?1:1-Math.pow(2,-10*t),inexpo:t=>t<=0?0:Math.pow(2,10*t-10),
ioexpo:t=>t<=0?0:t>=1?1:t<.5?Math.pow(2,20*t-10)/2:(2-Math.pow(2,-20*t+10))/2,
back:t=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2);},
back2:t=>{const c1=1.3,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2);}};
const P=(t,t0,t1,e)=>(e||E.out3)(clamp((t-t0)/(t1-t0)));
function K(t,kf){if(t<=kf[0][0])return kf[0][1];for(let i=1;i<kf.length;i++){if(t<=kf[i][0]){const a=kf[i-1][0],va=kf[i-1][1],b=kf[i][0],vb=kf[i][1],e=kf[i][2]||E.inout;return lerp(va,vb,e(clamp((t-a)/(b-a))));}}return kf[kf.length-1][1];}
const $=s=>document.querySelector(s);const $$=s=>[...document.querySelectorAll(s)];
function S(el,p){if(typeof el==='string')el=$(el);if(!el)return;for(const k in p)el.style[k]=p[k];}
// split words: element innerHTML with [b]word[/b] markers kept via data
function split(el){if(typeof el==='string')el=$(el);const nodes=[...el.childNodes];el.innerHTML='';nodes.forEach(n=>{if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){el.appendChild(document.createTextNode(' '));}else{const s=document.createElement('span');s.className='w';s.textContent=p;el.appendChild(s);}});}else{n.classList.add('w');el.appendChild(n);}});return [...el.querySelectorAll('.w')];}
// word pop: rise + blur resolve
function pop(ws,t,t0,st=.07,d=.32,dy=34,bl=10){ws.forEach((w,i)=>{const p=P(t,t0+i*st,t0+i*st+d,E.out3);w.style.opacity=p;w.style.transform=`translateY(${(1-p)*dy}px)`;w.style.filter=p<1?`blur(${(1-p)*bl}px)`:'none';});}
function out(el,t,t0,d=.25,dy=-20){if(typeof el==='string')el=$(el);const p=P(t,t0,t0+d,E.in2);if(t>=t0){el.style.opacity=1-p;el.style.transform=`translateY(${p*dy}px)`;el.style.filter=`blur(${p*8}px)`;}else{el.style.opacity='';el.style.filter='';el.style.transform='';}}
async function boot(){await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));window.seek(0);await new Promise(r=>setTimeout(r,300));window.READY=true;}
