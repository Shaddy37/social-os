window.DURATION=10;window.FINAL=8.8;
const full=document.getElementById('full'),TOT=full.getTotalLength();
const segs=[...document.querySelectorAll('.sg')].map(p=>{const l=p.getTotalLength();p.style.strokeDasharray=l+' '+l;return {p,l}});
let acc=0;segs.forEach(s=>{s.s0=acc;acc+=s.l});
const SD=[];{const pts=[[90,70],[496,70],[902,70],[902,330],[496,330],[90,330],[496,590]];
 // find distance along path for each station by sampling
 const N=2400;const samp=[];for(let i=0;i<=N;i++){const d=TOT*i/N,q=full.getPointAtLength(d);samp.push([d,q.x,q.y])}
 pts.forEach(([x,y])=>{let b=1e9,bd=0;samp.forEach(([d,qx,qy])=>{const e=(qx-x)**2+(qy-y)**2;if(e<b){b=e;bd=d}});SD.push(bd)});SD[0]=0;SD[6]=TOT;}
// timeline: arrive station k at T[k]
const T=[0.25,1.35,2.45,3.65,4.75,5.85,7.15];const LEAVE=0.42; // dwell after arrival
const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
function dist(t){if(t<=T[0])return 0;for(let k=0;k<6;k++){const a=T[k]+LEAVE*(k>0?1:0.0),b=T[k+1];
  if(t<T[k+1]){if(t<a)return SD[k];return SD[k]+(SD[k+1]-SD[k])*ease((t-a)/(b-a))}}return TOT}
const train=document.getElementById('train'),now=document.getElementById('now');
const MT=46;
window.at=function(t){
 const d=dist(t),q=full.getPointAtLength(Math.min(d,TOT-0.01));
 train.style.transform=`translate(${q.x.toFixed(1)}px,${(q.y+MT).toFixed(1)}px)`;
 segs.forEach(s=>{const r=cl(d-s.s0,0,s.l);s.p.style.strokeDashoffset=(s.l-r).toFixed(1)});
 let cur=0;
 for(let k=0;k<7;k++){const on=t>=T[k];const g=document.getElementById('s'+k);
  g.classList.toggle('on',on);g.style.setProperty('--c',['#6D28D9','#6D28D9','#6D28D9','#C026D3','#C026D3','#C026D3','#EA580C'][k]);
  if(on)cur=k;
  const pl=g.querySelector('.pl');const u=t-T[k];pl.setAttribute('opacity',(u>0&&u<0.9)?(0.55*(1-u/0.9)).toFixed(2):(k==6&&t>=T[6]?0.35:0));
  const c=document.getElementById('c'+k),p=cl((t-T[k]+0.05)/0.38);const e=1-Math.pow(1-p,3);
  c.style.opacity=e.toFixed(3);c.style.transform=`translateY(${(12*(1-e)).toFixed(1)}px)`;}
 now.textContent=t>=T[6]?'ARRIVED 7/7':'STOP '+(cur+1)+'/7';
 const v=document.getElementById('vd'),pv=cl((t-7.75)/0.45),ev=1-Math.pow(1-pv,3);
 v.style.opacity=ev.toFixed(3);v.style.transform=`translateY(${(14*(1-ev)).toFixed(1)}px)`;
};
window.at(0);
