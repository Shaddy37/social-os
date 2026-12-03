const N=__N__,cl=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-x,3);
const P=[...document.querySelectorAll('.pr')],F=[...document.querySelectorAll('.fr')],A=[...document.querySelectorAll('.ar')];
const S=[...document.querySelectorAll('.fr .sv')].map(e=>({e,v:parseFloat(e.dataset.v)}));
const tot=document.querySelector('.rt'),hr=document.querySelector('.hr'),hl=document.querySelector('.hl');
const step=4.6/N;
function seek(t){
 hl.style.opacity=cl(t/0.3);
 P.forEach((p,i)=>{const a=ease(cl((t-0.1-i*0.05)/0.35));const k=cl((t-1.5-i*step)/0.3);
  const jig=(1-k)*Math.sin(t*10+i*1.9)*1.4;
  p.style.opacity=(a*(1-0.45*k)).toFixed(3);p.style.transform=`translateY(${(1-a)*-24}px) rotate(${jig}deg)`;
  p.style.setProperty('--xo',k.toFixed(3));p.style.setProperty('--lo',k.toFixed(3));p.style.setProperty('--gs',k.toFixed(3));});
 hr.style.opacity=cl((t-1.2)/0.3);
 F.forEach((r,i)=>{const a=ease(cl((t-1.5-i*step)/0.35));r.style.opacity=a;r.style.transform=`translateX(${(1-a)*36}px)`;});
 A.forEach((r,i)=>{const a=cl((t-1.5-i*step)/0.25);r.style.color=a>0.5?'#C026D3':'#CBD5E1';});
 S.forEach((s,i)=>{const a=ease(cl((t-1.55-i*step)/0.7));s.e.textContent=(s.v*a).toFixed(1)+'k';});
 const z=ease(cl((t-6.4)/0.4));tot.style.opacity=z;tot.style.transform=`scale(${0.95+0.05*z})`;
}
window.seek=seek;seek(99);
