const DUR=48.2;const STAR_SRC='as/paper.jpg';window.STAR_O=0;
const SCN=[0,7.9,12.75,17.75,24.1,31.7,39.9,44.55];
const DARK=t=>t>=31.7&&t<44.55;
window.CAPF=t=>DARK(t)?[80,246]:[150,14];
window.PRE=t=>{document.body.classList.toggle('dark',DARK(t))};
const HD=[[7.9,12.75,'THE PLAN','The Nov 10 filing.'],[12.75,17.75,'LAST NIGHT','Bigger. Pricier.'],[17.75,24.1,'THE RECORD','Biggest IPO ever.'],[24.1,31.7,'THE VALUE','Depends what you count.'],[31.7,39.9,'THE SIDE DEAL','Unredacted.'],[39.9,44.55,'WHO PAID','Their own suppliers.']];
const CAPS=[
[4.75,7.55,[['s','But the most interesting money'],['m','came in on the *side.']]],
[8.21,10.6,[['s','The plan was'],['b','*825 *million shares']]],
[10.6,12.59,[['m','at'],['b','*$70 to *$78.']]],
[12.9,14.83,[['s','They sold'],['b','*980 *million']]],
[15.14,16.1,[['m','at'],['b','*$83,']]],
[16.3,17.55,[['m','above the top of the *range.']]],
[17.89,20.13,[['m',"That's"],['b','*$81.3 *billion.']]],
[20.48,22.71,[['s','SpaceX raised'],['b','$75 billion in June,']]],
[23.12,23.67,[['p','Record gone.']]],
[24.23,28.14,[['s','On paper, that values Anthropic at'],['b','*$1.5 *trillion.']]],
[28.64,31.05,[['s','Count only the shares that exist,'],['m',"and it's closer to *1.1."]]],
[32.01,33.08,[['p','Now, the side deal.']]],
[33.48,36.4,[['b','*$26 *billion more'],['m','at the same *$83,']]],
[36.5,39.6,[['s','from investors including'],['m','*Nvidia, *Google and *Microsoft.']]],
[39.98,42.85,[['s','The companies that sell Anthropic'],['m','its *chips and its *cloud']]],
[42.9,43.98,[['b','now own a *piece of it.']]],
[44.63,47.86,[['s','Save this, then check the ticker'],['m','*ANT after the opening *bell.']]]];

const DK=add(`<div style="width:1080px;height:1920px;background:url(as/floor.jpg) center/cover"></div>`);
const SPOT=add(`<div class="spot"></div>`);
mkHeaders();
function OCT(src,w,h,inner=''){return add(`<div class="octw" style="width:${w}px;height:${h}px"><div class="octi"><div class="octp">${src?`<img src="as/${src}" class="octimg">`:''}${inner}</div></div></div>`)}
function SLIP(src,iw,w,marks,cap){const s=w/iw;let m='';(marks||[]).forEach(([id,x0,y0,x1,y1])=>{m+=`<div class="mk2" id="${id}" style="left:${x0*s-8}px;top:${y0*s-5}px;width:${(x1-x0)*s+16}px;height:${(y1-y0)*s+10}px"></div>`});
 return add(`<div class="slip" style="width:${w+36}px"><div style="position:relative"><img src="as/${src}" style="width:${w}px;display:block">${m}</div>${cap?`<div class="src2">${cap}</div>`:''}</div>`)}
function dropV(t,a,b,x,y,r){const p=prog(t,a,0.42),e=eo5(p),po=eio(prog(t,b,0.35));return {x:x-po*1150,y:y-(1-e)*60,s:1+0.22*(1-e),r:r*(1+(1-e)*2.5)-po*10,o:eo3(prog(t,a,0.1)),b:(1-e)*4}}
const M=(id,t,a,d=0.4)=>{const e=document.getElementById(id);if(e)e.style.transform=`scaleX(${eo3(prog(t,a,d))})`};
const SK=(id,t,a,d=0.35)=>{const e=document.getElementById(id);if(e)e.style.transform=`scaleX(${eo3(prog(t,a,d))}) rotate(-2deg)`};
const RS=(txt,cls='')=>add(`<div class="rstamp ${cls}">${txt}</div>`);
const Q=id=>document.getElementById(id);
// HOOK
const HK=add(`<div style="width:1020px;text-align:center;line-height:.98"><div class="g" style="font-family:IT;font-weight:900;font-size:170px;letter-spacing:-.055em;padding:0 10px">$81.3B</div><div style="font-family:IT;font-weight:900;font-size:86px;letter-spacing:-.045em;margin-top:4px">Biggest IPO ever.</div></div>`);
const O0=OCT('ht_phone.png',680,440,`<div class="octcap mono">CLAUDE'S MAKER · ANTHROPIC</div>`);
const LED=add(`<div class="memo" style="width:900px;padding:22px 34px 16px"><div class="mono" style="font-size:24px;font-weight:800;letter-spacing:.16em;color:#666">BIGGEST IPOs EVER · RECORD BOOK</div>
<div class="mrow" id="lnew" style="opacity:0"><div class="mlab" style="color:#16161A">#1 ANTHROPIC · NOV 2026</div><div class="mval g" style="font-size:64px;padding:0 6px">$81.3B</div></div>
<div class="mrow"><div class="mlab" id="lold">#1 SPACEX · JUN 2026</div><div class="mval" style="font-size:64px">$75B<div class="strk" id="lstk"></div></div></div></div>`);
const SL0=SLIP('npr_head.png',1232,880,[['nh1',545,5,1230,70]],'NPR · NOV 18');
const RB=(id,inner)=>`<span class="rbox">${inner}<span class="rbar" id="${id}"></span></span>`;
const RC=add(`<div class="rcpt"><div class="clip"></div><div style="font-family:IT;font-weight:900;font-size:60px;letter-spacing:-.04em;line-height:1">SIDE DEAL</div>
<div class="mono" id="rsub" style="font-size:20px;font-weight:800;letter-spacing:.12em;color:#777;margin-top:8px">FILE 002 · REDACTED</div><div class="cstamp" id="cst">CONFIDENTIAL</div><div class="rdash"></div>
<div class="rl"><span>AMOUNT</span>${RB('b1','<span class="rv g" id="ra">$26B</span>')}</div><div class="rl"><span>PRICE / SHARE</span>${RB('b2','<span class="rv g">$83</span>')}</div><div class="rdash"></div>
<div class="mono" style="font-size:22px;font-weight:800;letter-spacing:.14em;color:#777">FROM</div>
<div class="rlogo" id="rl1">${RB('b3','<img src="as/nvidia.svg"><span>NVIDIA</span>')}</div><div class="rlogo" id="rl2">${RB('b4','<img src="as/google.svg"><span>GOOGLE</span>')}</div><div class="rlogo" id="rl3">${RB('b5','<img src="as/microsoft.svg"><span>MICROSOFT</span>')}</div><div class="rdash"></div>
<div class="mono" id="rft" style="font-size:20px;font-weight:800;letter-spacing:.1em;text-align:center">UNREDACTED AT THE END</div></div>`);
// S1/S2 memo
const MEMO=add(`<div class="memo"><div style="display:flex;justify-content:space-between"><div class="mono" style="font-size:24px;font-weight:800;letter-spacing:.16em;color:#666">IPO TERMS · CLASS A · ANT</div><div class="mono" id="mtag" style="font-size:24px;font-weight:800;letter-spacing:.16em;color:#666">DRAFT</div></div>
<div class="mrow" style="margin-top:16px;height:112px"><div class="mlab">SHARES</div><div class="mval" id="mv1">825,000,000<div class="strk" id="sk1"></div></div></div>
<div class="mrow" style="height:112px"><div class="mlab">PRICE</div><div class="mval" id="mv2">$70 to $78<div class="strk" id="sk2"></div></div></div>
<div class="redfix" id="fx1" style="right:40px;top:122px;font-size:72px">980,000,000</div><div class="redfix" id="fx2" style="right:40px;top:236px;font-size:84px">$83</div>
<div class="circ" id="c19" style="left:-30px;top:60px;width:130px;height:130px;font-size:40px">+19%</div></div>`);
const SL1=SLIP('np_825.png',1362,900,[['p1',870,55,1310,108],['p2',25,110,395,160]],'NPR · NOV 18');
const SL2=SLIP('an_83.png',1310,900,[['a1',0,50,215,98],['a2',640,50,935,98]],'ANTHROPIC.COM · OFFICIAL · NOV 18');
const SL2b=SLIP('gu_83.png',1240,880,[['g1',560,80,1110,160],['g2',0,160,180,232]],'THE GUARDIAN · NOV 18');
const ST2=RS('ABOVE THE RANGE');
// S3 towers
const TW=add(`<div style="display:flex;gap:150px;align-items:flex-end;height:520px">
<div style="text-align:center;width:300px"><img src="as/anthropic.svg" style="width:70px;height:70px"><div id="v3a" class="g" style="font-family:IT;font-weight:900;font-size:84px;letter-spacing:-.05em;line-height:1.05;padding:0 6px">$0B</div><div id="t3a" class="tw g" style="height:0;margin-top:12px"></div></div>
<div style="text-align:center;width:300px;position:relative"><img src="as/spacex.svg" style="width:150px;height:70px"><div id="v3b" style="font-family:IT;font-weight:900;font-size:84px;letter-spacing:-.05em;line-height:1.05">$0B</div><div id="t3b" class="tw" style="height:0;margin-top:12px"></div></div></div>`);
const TL=add(`<div style="display:flex;gap:150px"><div class="mono" style="width:300px;text-align:center;font-size:24px;font-weight:800;letter-spacing:.1em">ANTHROPIC · NOV 2026</div><div class="mono" style="width:300px;text-align:center;font-size:24px;font-weight:800;letter-spacing:.1em">SPACEX · JUN 2026</div></div>`);
const BASE3=add(`<div style="width:900px;height:6px;background:#16161A"></div>`);
const SL3=SLIP('np_spx.png',1406,880,[['x1',165,67,1150,107],['x2',20,230,420,267]],'NPR · NOV 18');
const ST3=RS('RECORD GONE','big');
// S4 lens
const BIG4=add(`<div style="text-align:center"><div id="n4" style="font-family:IT;font-weight:900;font-size:250px;letter-spacing:-.06em;line-height:1">$0T</div><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.14em;margin-top:8px">FULLY DILUTED · ON PAPER</div></div>`);
const CH1=add(`<div class="chip">+ STOCK OPTIONS</div>`),CH2=add(`<div class="chip">+ RESTRICTED STOCK</div>`);
const LENS=add(`<div class="lens"><div class="mono" style="font-size:24px;font-weight:800;letter-spacing:.14em;color:#555">SHARES THAT EXIST</div><div class="g" style="font-family:IT;font-weight:900;font-size:150px;letter-spacing:-.06em;line-height:1.05;padding:0 8px">~$1.1T</div><div class="mono" style="font-size:20px;font-weight:800;letter-spacing:.12em;color:#777">REUTERS · NON-DILUTED</div><div class="handle"></div></div>`);
// S5b diagram
const LG=(f,cls='wh')=>`<img src="as/${f}" class="${cls}">`;
const NA=add(`<div class="node" style="width:240px;height:240px">${LG('anthropic.svg')}<div class="mono">ANTHROPIC</div></div>`);
const NN=add(`<div class="node">${LG('nvidia.svg')}<div class="mono">NVIDIA</div></div>`),NG=add(`<div class="node">${LG('google.svg')}<div class="mono">GOOGLE</div></div>`),NM=add(`<div class="node">${LG('microsoft.svg','')}<div class="mono">MICROSOFT</div></div>`);
const AR=add(`<svg width="1080" height="700" viewBox="0 0 1080 700" style="filter:url(#chalk)"><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#fff"/></marker><marker id="ag" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#D946EF"/></marker><linearGradient id="gg"><stop offset="0" stop-color="#8B5CF6"/><stop offset=".6" stop-color="#D946EF"/><stop offset="1" stop-color="#F97316"/></linearGradient></defs>
<path id="w1" d="M250 470 Q300 300 430 230" fill="none" stroke="#fff" stroke-width="6" marker-end="url(#ah)"/><path id="w2" d="M540 500 L540 300" fill="none" stroke="#fff" stroke-width="6" marker-end="url(#ah)"/><path id="w3" d="M830 470 Q780 300 650 230" fill="none" stroke="#fff" stroke-width="6" marker-end="url(#ah)"/>
<text id="lw1" x="250" y="330" fill="#fff" font-family="JB" font-weight="800" font-size="30" letter-spacing="4" text-anchor="middle">CHIPS</text><text id="lw2" x="600" y="410" fill="#fff" font-family="JB" font-weight="800" font-size="30" letter-spacing="4">CLOUD</text><text id="lw3" x="830" y="330" fill="#fff" font-family="JB" font-weight="800" font-size="30" letter-spacing="4" text-anchor="middle">CLOUD</text>
<path id="r1" d="M420 170 Q200 160 150 450" fill="none" stroke="url(#gg)" stroke-width="7" stroke-dasharray="14 10" marker-end="url(#ag)"/><path id="r3" d="M660 170 Q880 160 930 450" fill="none" stroke="url(#gg)" stroke-width="7" stroke-dasharray="14 10" marker-end="url(#ag)"/>
</svg>`);
const SH=add(`<div class="g" style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em;padding:0 8px;white-space:nowrap">$26B in shares</div>`);
// S6 CTA
const O6=OCT('ht_phone.png',720,440,`<div class="octcap mono">NASDAQ · ANT</div>`);
const TK=add(`<div class="ticket"><div class="stub"><svg id="bell" width="110" height="120" viewBox="0 0 110 120"><path d="M55 8 C30 8 22 30 22 52 L22 78 L10 94 L100 94 L88 78 L88 52 C88 30 80 8 55 8 Z" fill="#16161A"/><circle cx="55" cy="106" r="11" fill="#C026D3"/></svg></div><div style="padding-left:40px"><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.14em;color:#666">NASDAQ · FIRST TRADE · NOV 19</div><div style="font-family:IT;font-weight:900;font-size:100px;letter-spacing:-.05em;line-height:1">Ticker <span class="g" style="padding:0 6px">ANT</span></div></div></div>`);
const NFA=add(`<div class="mono" style="font-size:26px;font-weight:800;color:#444;letter-spacing:.12em">NOT FINANCIAL ADVICE · SOURCES IN CAPTION</div>`);
const FL=add(`<div style="width:1080px;height:1920px;background:#fff"></div>`);
function draw(id,t,a,d){const e=Q(id);const L=e.getTotalLength?e.getTotalLength():600;e.style.strokeDasharray=e.id[0]=='r'?'14 10':L;if(e.id[0]!='r')e.style.strokeDashoffset=L*(1-eo3(prog(t,a,d)));e.style.opacity=prog(t,a,0.05)>0?1:0}
function scenes(t){drawHeaders(t);
 const dk=DARK(t);setT(DK,{x:540,y:960,o:dk?1:0});DK.style.visibility=dk?'visible':'hidden';setT(SPOT,{x:540,y:660,o:dk&&t<39.9?1:0});
 const fl=Math.max(Math.exp(-Math.max(0,t-31.7)*9)*(t>=31.7?1:0),Math.exp(-Math.max(0,t-44.55)*9)*(t>=44.55?1:0));setT(FL,{x:540,y:960,o:fl*0.95});
 // HOOK
 {const b=7.85;const hi=eo5(prog(t,-0.35,0.55));setT(HK,{x:540,y:300+(1-hi)*40,s:1.08-0.08*hi,o:eo3(prog(t,-0.3,0.2))*(1-eo3(prog(t,b-0.1,0.25)))});
  const v=cardV(t,-0.4,b,650);v.s*=1+0.03*Math.sin(Math.min(t,7)*0.6);setT(O0,v);O0.querySelector('.octimg').style.transform=`scale(${1+0.14*eio(prog(t,0,7))})`;
  const lo=eio(prog(t,2.55,0.35));setT(LED,{...dropV(t,0.15,99,540,985,-1),x:540-lo*1150,r:-1-lo*10});SK('lstk',t,0.75,0.35);
  const ln=Q('lnew');ln.style.opacity=eo3(prog(t,1.25,0.15));ln.style.transform=`scale(${1+0.25*(1-eo5(prog(t,1.25,0.35)))})`;Q('lold').style.color=t>0.9?'#999':'#555';
  {const v0=dropV(t,2.6,b,540,985,-2);v0.s*=1+0.05*eio(prog(t,3.0,4.5));v0.r+=1.2*Math.sin(t*1.3);setT(SL0,v0)}M('nh1',t,3.0,0.5)}
 // receipt (open loop)
 {const ap=prog(t,4.75,0.4),fly=eio(prog(t,7.2,0.6)),back=eio(prog(t,31.75,0.6)),out=eio(prog(t,39.85,0.45));
  let x=lerp(lerp(800,912,fly),540,back),y=lerp(lerp(620,168,fly),690,back)-out*1300,s=lerp(lerp(0.56,0.36,fly),1,back)*(0.7+0.3*spring(ap));
  setT(RC,{x,y,s:s*(1+0.015*Math.sin(t*2.1)),r:lerp(lerp(5,7,fly),-1.5,back),o:eo3(prog(t,4.75,0.15))});
  const pa=eo3(prog(t,33.6,0.8));Q('ra').textContent='$'+Math.max(1,Math.round(26*pa))+'B';
  [['b1',33.55],['b2',35.0],['b3',37.2],['b4',37.85],['b5',38.5]].forEach(([id,a2])=>{Q(id).style.transform=`scaleX(${1-eo3(prog(t,a2,0.35))})`});
  Q('rsub').textContent=t<33.5?'FILE 002 · REDACTED':'PRIVATE PLACEMENT · NOV 18';Q('cst').textContent=t<33.5?'CONFIDENTIAL':'UNREDACTED';Q('rft').textContent=t<35.0?'UNREDACTED AT THE END':'SAME PRICE AS THE IPO';
  ['rl1','rl2','rl3'].forEach((id,i)=>{const a2=[37.2,37.85,38.5][i];Q(id).style.background=`rgba(192,38,211,${0.25*Math.exp(-Math.max(0,t-a2)*4)*(t>=a2?1:0)})`})}
 // S1+S2 memo
 {const b=17.75;setT(MEMO,{...cardV(t,7.95,b,560)});Q('mtag').textContent=t<12.9?'DRAFT · NOV 10':'FINAL · NOV 18';
  SK('sk1',t,12.95,0.3);SK('sk2',t,15.15,0.3);
  const f1=Q('fx1'),f2=Q('fx2'),c=Q('c19');const e1=spring(prog(t,13.25,0.45)),e2=spring(prog(t,15.3,0.45)),e3=spring(prog(t,13.9,0.45));
  f1.style.opacity=t>13.25?1:0;f1.style.transform=`rotate(-3deg) scale(${0.6+0.4*e1})`;f2.style.opacity=t>15.3?1:0;f2.style.transform=`rotate(-4deg) scale(${0.6+0.4*e2})`;const s1=eo3(prog(t,13.1,0.3)),s2=eo3(prog(t,15.2,0.3));Q('mv1').style.transform=`translateY(${-34*s1}px) scale(${1-0.45*s1})`;Q('mv1').style.transformOrigin='right top';Q('mv1').style.opacity=1-0.45*s1;Q('mv2').style.transform=`translateY(${-30*s2}px) scale(${1-0.45*s2})`;Q('mv2').style.transformOrigin='right top';Q('mv2').style.opacity=1-0.45*s2;
  c.style.opacity=t>13.9?1:0;c.style.transform=`rotate(-10deg) scale(${0.5+0.5*e3})`;
  setT(SL1,dropV(t,8.4,12.75,540,905,-1.5));M('p1',t,9.1,0.5);M('p2',t,10.7,0.45);
  setT(SL2,dropV(t,12.95,16.2,540,905,1.2));M('a2',t,13.4,0.4);M('a1',t,15.25,0.35);
  setT(SL2b,dropV(t,16.25,b,540,930,-1.5));M('g1',t,16.5,0.5);M('g2',t,16.95,0.2);setT(ST2,stampV(t,16.3,b,400,452,-7))}
 // S3 towers
 {const b=24.1;{const vt=cardV(t,17.8,b,600);vt.s*=1+0.025*eio(prog(t,18,6));setT(TW,vt)}setT(TL,labV(t,17.9,b,540,895));setT(BASE3,labV(t,17.8,b,540,866));
  const pa=eo3(prog(t,17.95,1.3)),pb=eo3(prog(t,20.5,1.1));Q('t3a').style.height=(pa*330)+'px';Q('t3b').style.height=(pb*330*75/81.3)+'px';
  Q('v3a').textContent='$'+(81.3*pa).toFixed(1)+'B';Q('v3b').textContent='$'+Math.round(75*pb)+'B';
  setT(SL3,dropV(t,18.3,b,540,1030,1.2));M('x2',t,18.7,0.45);M('x1',t,20.8,0.8);setT(ST3,stampV(t,23.12,b,765,560,-9))}
 // S4 lens
 {const b=31.7;const p=eo3(prog(t,24.3,2.3));Q('n4').textContent='$'+(1.5*p).toFixed(1)+'T';setT(BIG4,{...cardV(t,24.15,b,560),s:1+0.04*spring(prog(t,26.6,0.5))});
  setT(CH1,popV(t,26.8,b,330,840));setT(CH2,popV(t,27.4,b,720,900));
  const lp=eo5(prog(t,28.6,0.6));setT(LENS,{x:lerp(1500,540,lp),y:lerp(900,560,lp),s:1+0.03*Math.sin(t*1.7),r:lerp(25,0,lp),o:t>28.5&&t<b+0.3?1:0})}
 // S5b diagram (dark)
 {const b=44.55;const on=t>=39.9;setT(NA,popV(t,40.0,b,540,500));setT(NN,popV(t,40.15,b,230,900));setT(NG,popV(t,40.3,b,540,960));setT(NM,popV(t,40.45,b,850,900));
  setT(AR,{x:540,y:620,o:on&&t<b?1:0});['w1','w2','w3'].forEach((id,i)=>draw(id,t,40.7+i*0.35,0.5));['lw1','lw2','lw3'].forEach((id,i)=>Q(id).style.opacity=eo3(prog(t,41.0+i*0.35,0.2)));
  ['r1','r3'].forEach((id,i)=>{const e=Q(id);e.style.opacity=eo3(prog(t,42.9+i*0.2,0.3));e.style.strokeDashoffset=-t*60});setT(SH,popV(t,43.0,b,540,770))}
 // S6 CTA
 {const b=60;setT(O6,cardV(t,44.6,b,560));O6.querySelector('.octimg').style.transform=`scale(${1.05+0.06*eio(prog(t,44.6,3))})`;{const v6=popV(t,44.75,b,540,915);v6.y+=8*Math.sin(t*2.4);v6.r=1.2*Math.sin(t*1.6);setT(TK,v6)}
  const sw=(t>45.0?Math.sin((t-45.0)*9)*8:0)+(t>46.3?Math.sin((t-46.3)*14)*22*Math.exp(-(t-46.3)*2.2):0);Q('bell').style.transform=`rotate(${sw}deg)`;Q('bell').style.transformOrigin='50% 8%';setT(NFA,labV(t,45.2,b,540,1080))}
}
