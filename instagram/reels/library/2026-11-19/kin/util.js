// headers: HD=[[t0,t1,label,title,step]] ; step like [n,N]
const HDE=[];
function mkHeaders(){HD.forEach(h=>{const l=add(`<div class="hl g">${h[2]}</div>`),ti=add(`<div class="ht">${h[3]}</div>`);let dots=null;
 if(h[4]){dots=add(`<div style="display:flex;gap:12px">${Array.from({length:h[4][1]},(_,i)=>`<div style="width:${i==h[4][0]-1?44:14}px;height:14px;border-radius:7px;background:${i<h[4][0]?'#C026D3':'#D6D6DC'}"></div>`).join('')}</div>`)}
 HDE.push({h,l,ti,dots})})}
function drawHeaders(t){HDE.forEach(({h,l,ti,dots})=>{setT(l,labV(t,h[0],h[1],540,250));setT(ti,labV(t,h[0]+0.06,h[1],540,322));if(dots)setT(dots,labV(t,h[0]+0.1,h[1],540,392))})}
function mk(e,t,a,d=0.35){e.style.transform=`scaleX(${eo3(prog(t,a,d))})`}
function bx(e,t,a,d=0.4){const p=eo3(prog(t,a,d));e.style.clipPath=`inset(0 ${(1-p)*100}% 0 0)`;e.style.opacity=p>0?1:0}
function stampV(t,a,b,x,y,r=-8){const p=prog(t,a,0.35),po=eo3(prog(t,b,0.25));return {x,y,s:1+(1-eo5(p))*1.6,r,o:eo3(prog(t,a,0.12))*(1-po),b:po*5}}
const C=(t,a,b,x,y)=>cardV(t,a,b,y,x);
