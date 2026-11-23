// Kinetic Type kit (from reel 74, gstack-style reference): kinetic words + 3D screenshot cards.
document.getElementById('cap').style.display='none';
const W=(i,j)=>{const w=WT[i];return w[Math.min(j,w.length-1)]};
const S=i=>ST[i];
function setT3(e,v){setT(e,v);e.style.transform=`translate(${v.x}px,${v.y}px) translate(-50%,-50%) perspective(1600px) rotateX(${v.rx||0}deg) rotateY(${v.ry||0}deg) scale(${v.s??1}) rotate(${v.r??0}deg)`}
function KT(spec,y,li,k0=0){const el=add(`<div class="kt"></div>`,'lab');const sp=[];let k=k0;
  spec.split('|').forEach(r=>{const row=document.createElement('div');row.className='ktr '+r[0];r.slice(2).split(' ').forEach(w=>{const s=document.createElement('span');const g=w.includes('*');s.textContent=w.replace(/\*/g,'');if(g)s.className='g';row.appendChild(s);sp.push([s,k++])});el.appendChild(row)});
  if(k-k0>WT[li].length-k0+0&&k>WT[li].length)console.log('KT word mismatch line',li,k,WT[li].length);
  return {el,sp,y,li}}
function kt(o,t,a,b){const out=eo3(prog(t,b,0.22));setT(o.el,{x:540,y:o.y-out*30,o:(t>=a-0.05?1:0)*(1-out),b:out*6});
  o.sp.forEach(([s,k])=>{const tw=W(o.li,k);const p=eo5(prog(t,tw-0.05,0.3));s.style.opacity=p;s.style.filter=p<0.99?`blur(${(1-p)*10}px)`:'';s.style.transform=`translateY(${(1-p)*30}px) scale(${0.9+0.1*p})`})}
const SH=(img,w)=>add(`<div class="xshot" style="width:${w}px"><img src="as/${img}"></div>`,'card');
function shotIn(e,t,a,b,x,y,ry=-14){const pi=eo5(prog(t,a,0.6)),po=eo3(prog(t,b,0.3));setT3(e,{x:x+(1-pi)*160,y:y+(1-pi)*60-po*40,o:pi*(1-po),b:po*6,s:0.92+0.08*pi,ry:ry*(1-pi)+ry*0.25,rx:4*(1-pi)})}
const fl=(t,a=0)=>Math.sin((t-a)*1.6)*8;

const ROWS=(title,rows,id,w=860)=>add(`<div class="xbrw" style="width:${w}px"><div class="u"><i></i><i></i><i></i><em>${title}</em></div>${rows.map((r,k)=>`<div class="xrow" id="${id}${k}">${r}</div>`).join('')}</div>`,'card');
function rowsIn(id,n,t,ts){for(let k=0;k<n;k++){const e=document.getElementById(id+k);if(!e)continue;const a=ts[Math.min(k,ts.length-1)]+(k>=ts.length?(k-ts.length+1)*0.2:0);const p=eo3(prog(t,a,0.3));e.style.opacity=p;e.style.transform=`translateX(${(1-p)*-30}px)`}}
const PILL=(txt,c='')=>add(`<div class="xpill ${c}">${txt}</div>`,'card');
const BTN=(txt)=>add(`<div class="xfol">${txt}</div>`,'card');
function cta(B,C,t,a,x,y,t1,t2){pop2(B,t,a+0.1,DUR+1,x,y,1.2);const c=K(t,[[a,{x:900,y:y+340}],[a+0.9,{x:x+60,y:y+40}],[a+1.4,{x:x+60,y:y+40}],[a+2.4,{x:860,y:y+220}]]);setT(C,{x:c.x,y:c.y,o:eo3(prog(t,a+0.3,0.3)),s:t>a+1.1&&t<a+1.3?0.86:1});B.classList.toggle('dn',t>a+1.2);B.textContent=t>a+1.2?t2:t1}
function meterEl(id,label){return add(`<div class="xmeter"><div class="lb">${label}</div><div class="bar"><div id="${id}"></div></div><b id="${id}p">0%</b></div>`,'card')}
function meterSet(id,v,txt){const m=document.getElementById(id);m.style.width=clamp(v/100)*100+'%';m.style.background=v>85?'#EF4444':(v>60?'#F97316':'linear-gradient(90deg,#6D28D9,#C026D3)');document.getElementById(id+'p').textContent=txt??(Math.round(v)+'%')}
