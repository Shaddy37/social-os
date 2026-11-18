const DUR=43.0;const STAR_SRC='as/paper.jpg';window.STAR_O=0;
const SCN=[0,5.35,11.3,15.1,17.7,20.8,26.3,31.5,35.0,40.1];
const DARK=t=>t>=26.3&&t<35.0;
window.CAPF=t=>DARK(t)?[80,246]:[150,14];
window.PRE=t=>{document.body.classList.toggle('dark',DARK(t))};
const HD=[[5.35,11.3,'NASDAQ · IPO WEEK','Two dates.'],[11.3,15.1,'THE OFFER','Shares x price.'],[15.1,17.7,'THE RAISE','The math.'],[17.7,20.8,'DEMAND','Oversubscribed.'],[20.8,26.3,'EVERYDAY INVESTORS','A bigger slice.'],[26.3,31.5,'THE FINE PRINT','What $1.4T counts.'],[31.5,35.0,'THE FINE PRINT','The real number.'],[35.0,40.1,'ASK ONE THING','Which number?']];
const CAPS=[
[3.95,5.15,[['p',"That's not the full story."]]],
[6.0,8.2,[['s','Anthropic prices its IPO'],['m','on *Wednesday,']]],
[8.2,9.85,[['s','and trades on the Nasdaq'],['m','on *Thursday,']]],
[10.0,10.96,[['s','as'],['b','*A *N *T']]],
[11.5,13.3,[['b','*825 *million'],['m','shares']]],
[13.3,14.98,[['m','at'],['b','*$70 to *$78 each.']]],
[15.23,17.46,[['m',"That's up to"],['b','*$64@16.36 *billion raised.']]],
[17.91,20.46,[['s','Orders came in at more than'],['m','*six *times the shares on offer.']]],
[21.07,23.45,[['s','And everyday investors get'],['b','up to *20%.']]],
[23.84,25.76,[['s','A normal IPO gives them'],['b','5 to 10.']]],
[26.47,27.29,[['p','Now the fine print.']]],
[27.66,29.99,[['s','That 1.4 trillion counts'],['b','*every *share,']]],
[30.25,31.35,[['s','even'],['b','*employee *options.']]],
[31.87,34.44,[['s',"Count only the shares that exist, and it's"],['b','closer to *$1@33.5 *trillion.']]],
[35.21,37.6,[['s','So when you see a giant number,'],['m','ask *one *thing.']]],
[38.03,39.87,[['b','*Fully *diluted,'],['m','or@39.12 *outstanding?']]],
[40.31,42.31,[['s','Send this to the friend who'],['m','believes every *headline.']]]];

const DK=add(`<div style="width:1080px;height:1920px;background:url(as/floor.jpg) center/cover"></div>`);
mkHeaders();
function OCT(src,w,h,inner=''){return add(`<div class="octw" style="width:${w}px;height:${h}px"><div class="octi"><div class="octp">${src?`<img src="as/${src}" class="octimg">`:''}${inner}</div></div></div>`)}
function SLIP(src,iw,w,marks,cap){const s=w/iw;let m='';(marks||[]).forEach(([id,x0,y0,x1,y1])=>{m+=`<div class="mk2" id="${id}" style="left:${x0*s-8}px;top:${y0*s-5}px;width:${(x1-x0)*s+16}px;height:${(y1-y0)*s+10}px"></div>`});
 return add(`<div class="slip" style="width:${w+36}px"><div style="position:relative"><img src="as/${src}" style="width:${w}px;display:block">${m}</div>${cap?`<div class="src2">${cap}</div>`:''}</div>`)}
function dropV(t,a,b,x,y,r){const p=prog(t,a,0.42),e=eo5(p),po=eio(prog(t,b,0.35));return {x:x-po*1150,y:y-(1-e)*60,s:1+0.22*(1-e),r:r*(1+(1-e)*2.5)-po*10,o:eo3(prog(t,a,0.1)),b:(1-e)*4}}
const M=(id,t,a,d=0.4)=>{const e=document.getElementById(id);if(e)e.style.transform=`scaleX(${eo3(prog(t,a,d))})`};
const RS=(txt,cls='')=>add(`<div class="rstamp ${cls}">${txt}</div>`);
// HOOK
const HK=add(`<div style="width:1020px;text-align:center;line-height:.98"><div class="g" style="font-family:IT;font-weight:900;font-size:150px;letter-spacing:-.055em;padding:0 10px">$1.4 trillion?</div><div style="font-family:IT;font-weight:900;font-size:92px;letter-spacing:-.045em;margin-top:6px">Read the fine print.</div></div>`);
const O0=OCT('ht_claude.png',660,440,`<div class="octcap mono">CLAUDE'S MAKER · ANTHROPIC</div>`);
const SL0=SLIP('tnw_head.png',2120,880,[['mh1',800,150,2040,250]],'THENEXTWEB.COM · NOV 11');
const ST0=RS('NOT THE FULL STORY');
const SEAL=add(`<div class="seal"><div class="mono" style="font-size:24px;font-weight:800;letter-spacing:.14em">THE REAL NUMBER</div><div id="sealv" style="font-family:IT;font-weight:900;font-size:96px;letter-spacing:-.05em;line-height:1;margin-top:6px">$?.??T</div><div id="sealn" class="mono" style="font-size:20px;font-weight:700;letter-spacing:.12em;margin-top:6px">SEALED · OPENS AT THE END</div><div id="wax" class="wax"></div></div>`);
// SL1
const O1=OCT('ht_board.png',780,380,`<div class="octcap mono" style="background:#16161A;color:#E7E3DC">NASDAQ</div>`);
function FLIP(f1,f2,b1,b2){return add(`<div class="flip"><div class="fa"><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.14em;color:#777">${f1}</div><div style="font-family:IT;font-weight:900;font-size:110px;line-height:1">${f2}</div></div><div class="fb"><div style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em;line-height:1">${b1}</div><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.1em;margin-top:10px">${b2}</div></div></div>`)}
const F1=FLIP('DAY 1','?','WED · NOV 18','PRICE IS SET'),F2=FLIP('DAY 2','?','THU · NOV 19','FIRST TRADE');
const ST1=RS('TICKER: ANT','big');
function flipDraw(e,t,a,x,y,b){const v=popV(t,a-0.9,b,x,y);setT(e,v);const p=prog(t,a,0.36);const fa=e.querySelector('.fa'),fb=e.querySelector('.fb');const sx=p<0.5?1-2*p:2*p-1;e.style.transform+=` scaleX(${Math.max(0.02,sx)})`;fa.style.display=p<0.5?'flex':'none';fb.style.display=p<0.5?'none':'flex'}
// SL2
const N2=add(`<div style="text-align:center"><div id="n2" style="font-family:IT;font-weight:900;font-size:136px;letter-spacing:-.05em;line-height:1">0</div><div class="mono" style="font-size:28px;font-weight:800;letter-spacing:.14em;margin-top:6px">CLASS A SHARES OFFERED</div></div>`);
let tk='';for(let i=0;i<=8;i++)tk+=`<div style="position:absolute;left:${i*112.5}px;top:-14px;width:3px;height:${i%4?28:44}px;background:#16161A"></div><div class="mono" style="position:absolute;left:${i*112.5-28}px;top:40px;width:60px;text-align:center;font-size:26px;font-weight:800">$${70+i}</div>`;
const R2=add(`<div style="position:relative;width:900px;height:110px"><div style="position:absolute;left:0;top:0;width:900px;height:3px;background:#16161A"></div>${tk}<div id="rb2" style="position:absolute;left:0;top:-8px;height:19px;width:0;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C);border-radius:4px"></div><div id="rm2" style="position:absolute;top:-58px;left:0;margin-left:-22px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:34px solid #C026D3"></div></div>`);
const SL2=SLIP('facts_l45.png',1040,900,[['f4',4,10,976,41],['f5',37,57,543,86]],'CNBC · NOV 16');
// SL3
const E3=add(`<div style="font-family:IT;font-weight:900;font-size:104px;letter-spacing:-.045em;white-space:nowrap">825M <span style="color:#999">x</span> $78</div>`);
const G3=add(`<svg width="700" height="150" viewBox="0 0 700 150"><path id="g3a" d="M120 10 L300 140" fill="none" stroke="#16161A" stroke-width="3" stroke-dasharray="10 8"/><path id="g3b" d="M580 10 L400 140" fill="none" stroke="#16161A" stroke-width="3" stroke-dasharray="10 8"/><circle cx="350" cy="142" r="7" fill="#C026D3"/></svg>`);
const R3=add(`<div id="r3" class="g" style="font-family:IT;font-weight:900;font-size:200px;letter-spacing:-.06em;line-height:1;padding:0 14px">$0B</div>`);
const SL3=SLIP('dil_l01.png',1040,900,[['d0',0,10,977,46],['d1',1,70,330,106]],'CNBC · NOV 10');
// SL4
const N4=add(`<div class="g" id="n4" style="font-family:IT;font-weight:900;font-size:240px;letter-spacing:-.06em;line-height:1;padding:0 14px">0x</div>`);
const MT4=add(`<div style="position:relative;width:900px;height:120px"><div class="htbar" style="position:absolute;inset:0 0 50px 0;border:4px solid #16161A"></div><div id="mf4" style="position:absolute;left:4px;top:4px;height:62px;width:0;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)"></div>
<div style="position:absolute;left:${900/7}px;top:-16px;width:4px;height:102px;background:#16161A"></div><div class="mono" style="position:absolute;left:${900/7-80}px;top:86px;width:160px;text-align:center;font-size:24px;font-weight:800">1x ON OFFER</div>
<div style="position:absolute;left:${900*6/7}px;top:-16px;width:4px;height:102px;background:#16161A"></div><div class="mono" style="position:absolute;left:${900*6/7-110}px;top:86px;width:220px;text-align:center;font-size:24px;font-weight:800">6x ASKED FOR</div></div>`);
const SL4=SLIP('b64.png',1616,900,[['b1',1,142,1202,230]],'64BIT.CO.UK · NOV 16');
// SL5
const P5=add(`<div style="display:flex;gap:80px;align-items:flex-start"><div style="text-align:center"><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.12em;margin-bottom:14px">NORMAL IPO</div><div class="pie" id="pa"></div><div style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em;margin-top:10px">5-10%</div></div>
<div style="text-align:center"><div class="mono" style="font-size:26px;font-weight:800;letter-spacing:.12em;margin-bottom:14px">ANTHROPIC</div><div class="pie" id="pb"></div><div class="g" style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em;margin-top:10px;padding:0 6px">up to 20%</div></div></div>`);
const SL5=SLIP('typ_l35.png',1040,900,[['t3',1,10,961,46],['t5',1,130,957,166]],'CNBC · NOV 10');
// SL6 dark radar room
const RING=add(`<svg width="640" height="640" viewBox="0 0 640 640"><defs><path id="rp" d="M320,320 m-280,0 a280,280 0 1,1 560,0 a280,280 0 1,1 -560,0"/><linearGradient id="rg"><stop offset="0" stop-color="#8B5CF6"/><stop offset=".6" stop-color="#D946EF"/><stop offset="1" stop-color="#F97316"/></linearGradient></defs>
<circle cx="320" cy="320" r="280" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="2"/><g id="ringt"><text font-family="JB" font-weight="800" font-size="31" letter-spacing="5" fill="rgba(255,255,255,.9)"><textPath href="#rp">EVERY SHARE · <tspan id="eo" fill="rgba(255,255,255,.9)">EMPLOYEE OPTIONS</tspan> · RSUs · SHARES FOR EMPLOYEE PLANS · FULLY DILUTED ·</textPath></text></g></svg>`);
const BEAM=add(`<div style="width:900px;height:900px;border-radius:50%"></div>`);
const DISC=add(`<div class="disc"><div style="font-family:IT;font-weight:900;font-size:140px;letter-spacing:-.06em;line-height:1;color:#fff">$1.4T</div><div class="mono" style="font-size:24px;font-weight:800;letter-spacing:.14em;color:#c9c9d6;margin-top:6px">COUNTS EVERY SHARE</div></div>`);
const SL6=SLIP('sa.png',1328,860,[['s1',880,67,1241,101],['s2',2,123,1279,157]],'STOCKANALYSIS.COM · NOV 11');
// SL7
const SL7=SLIP('tnw_l34.png',992,900,[['n3',2,8,917,43],['n4',1,70,116,98]],'THENEXTWEB.COM · NOV 11');
const BR7=add(`<div style="display:flex;gap:120px;align-items:flex-end;height:430px;filter:url(#chalk)"><div style="text-align:center;width:230px"><div id="v7a" style="font-family:IT;font-weight:900;font-size:62px;color:#fff;letter-spacing:-.04em">$1.4T</div><div id="b7a" class="cbar" style="height:0"></div></div><div style="text-align:center;width:230px"><div id="v7b" class="g" style="font-family:IT;font-weight:900;font-size:62px;letter-spacing:-.04em">~$1.02T</div><div id="b7b" class="cbar g7" style="height:0"></div></div></div>`);
const BL7=add(`<div style="display:flex;gap:120px;filter:url(#chalk)"><div class="mono" style="width:230px;text-align:center;color:#e5e5ee;font-size:24px;font-weight:800;letter-spacing:.08em">FULLY DILUTED</div><div class="mono" style="width:230px;text-align:center;color:#e5e5ee;font-size:24px;font-weight:800;letter-spacing:.08em">SHARES THAT EXIST</div></div>`);
const BASE7=add(`<div style="width:820px;height:5px;background:rgba(255,255,255,.85);filter:url(#chalk)"></div>`);
// SL8
const Q8=OCT(null,240,240,`<div class="g" style="font-family:IT;font-weight:900;font-size:170px;line-height:240px;text-align:center;width:100%">?</div>`);
const L8=add(`<svg width="1080" height="420" viewBox="0 0 1080 420"><path id="l8a" d="M540 20 L290 330" fill="none" stroke="#16161A" stroke-width="4" stroke-dasharray="12 10"/><path id="l8b" d="M540 20 L790 330" fill="none" stroke="#16161A" stroke-width="4" stroke-dasharray="12 10"/><circle id="d8a" r="10" fill="#C026D3"/><circle id="d8b" r="10" fill="#EA580C"/></svg>`);
const A8=OCT(null,440,320,`<div class="optc"><div class="mono" style="font-size:22px;font-weight:800;letter-spacing:.12em;color:#666">OPTION A</div><div style="font-family:IT;font-weight:900;font-size:50px;letter-spacing:-.04em">Fully diluted</div><div class="g" style="font-family:IT;font-weight:900;font-size:96px;letter-spacing:-.05em;line-height:1;padding:0 6px">$1.4T</div></div>`);
const B8=OCT(null,440,320,`<div class="optc"><div class="mono" style="font-size:22px;font-weight:800;letter-spacing:.12em;color:#666">OPTION B</div><div style="font-family:IT;font-weight:900;font-size:50px;letter-spacing:-.04em">Outstanding</div><div class="g" style="font-family:IT;font-weight:900;font-size:96px;letter-spacing:-.05em;line-height:1;padding:0 6px">~$1T</div></div>`);
// SL9
const SL9=SLIP('tnw_head.png',2120,880,[],'THENEXTWEB.COM · NOV 11');
const ST9=RS('READ THE FINE PRINT','big');
const NFA=add(`<div class="mono" style="font-size:26px;font-weight:800;color:#444;letter-spacing:.12em">NOT FINANCIAL ADVICE · SOURCES IN CAPTION</div>`);
const FL=add(`<div style="width:1080px;height:1920px;background:#fff"></div>`);
function scenes(t){drawHeaders(t);
 const dk=DARK(t);DK.style.opacity=dk?1:0;DK.style.visibility=dk?'visible':'hidden';setT(DK,{x:540,y:960,o:dk?1:0});
 const fl=Math.max(Math.exp(-Math.max(0,t-26.3)*9)*(t>=26.3?1:0),Math.exp(-Math.max(0,t-35.0)*9)*(t>=35.0?1:0));setT(FL,{x:540,y:960,o:fl*0.95});
 // hook
 {const b=5.3;const hi=eo5(prog(t,-0.35,0.55));setT(HK,{x:540,y:300+(1-hi)*40,s:1.08-0.08*hi,o:eo3(prog(t,-0.3,0.2))*(1-eo3(prog(t,b-0.1,0.25)))});
  const v=cardV(t,-0.4,b,690);v.s*=1+0.03*Math.sin(Math.min(t,5)*0.6);setT(O0,v);O0.querySelector('.octimg').style.transform=`scale(${1+0.12*eio(prog(t,0,5))})`;
  setT(SL0,dropV(t,0.55,b,540,1010,-2));M('mh1',t,2.0,0.5);setT(ST0,stampV(t,3.95,b,540,690,-9))}
 // seal (curiosity)
 {const ap=prog(t,4.45,0.4),fly=eio(prog(t,5.1,0.6)),back=eio(prog(t,31.6,0.6)),out=eo3(prog(t,34.9,0.3));let x,y,s;
  x=lerp(lerp(760,905,fly),540,back);y=lerp(lerp(540,132,fly),455,back);s=lerp(lerp(1,0.45,fly),1,back)*(0.7+0.3*spring(ap));
  setT(SEAL,{x,y,s:s*(1+0.02*Math.sin(t*2.2)),r:lerp(lerp(4,6,fly),-2,back),o:eo3(prog(t,4.45,0.15))*(1-out)});
  const op=t>=33.45;document.getElementById('sealv').textContent=op?'~$1.02T':'$?.??T';document.getElementById('sealv').className=op?'g':'';document.getElementById('sealn').textContent=op?'SHARES THAT EXIST, AT $78':'SEALED · OPENS AT THE END';
  document.getElementById('wax').style.transform=`scale(${op?Math.max(0,1-prog(t,33.45,0.25)*1.2):1})`}
 // SL1
 {const b=11.3;setT(O1,cardV(t,5.4,b,575));O1.querySelector('.octimg').style.transform=`translateX(${-60+40*Math.sin(t*0.4)}px) scale(1.1)`;
  flipDraw(F1,t,6.3,295,905,b);flipDraw(F2,t,8.4,785,905,b);setT(ST1,stampV(t,10.0,b,540,575,-6))}
 // SL2
 {const b=15.1;setT(N2,cardV(t,11.35,b,500));document.getElementById('n2').textContent=fmt(825e6*eo3(prog(t,11.5,1.5)));
  setT(R2,labV(t,12.6,b,540,740));const p=eio(prog(t,13.4,1.2));document.getElementById('rb2').style.width=(p*900)+'%'.replace('%','px');document.getElementById('rm2').style.left=(p*900)+'px';
  setT(SL2,dropV(t,11.9,b,540,960,-1.5));M('f4',t,12.2,0.5);M('f5',t,13.4,0.45)}
 // SL3
 {const b=17.7;setT(E3,cardV(t,15.15,b,470));setT(G3,labV(t,15.4,b,540,600));['g3a','g3b'].forEach(id=>document.getElementById(id).style.strokeDashoffset=-t*30);
  const p=eo3(prog(t,15.6,1.0));document.getElementById('r3').textContent='$'+(64.35*p).toFixed(2)+'B';setT(R3,{...popV(t,15.5,b,540,760),s:1+0.04*spring(prog(t,16.6,0.5))});
  setT(SL3,dropV(t,15.3,b,540,985,1.5));M('d0',t,15.7,0.5);M('d1',t,16.4,0.3)}
 // SL4
 {const b=20.8;const p=eio(prog(t,18.4,1.4));const xv=6.3*p;document.getElementById('n4').textContent=xv>=6.0?'6x+':Math.floor(xv)+'x';setT(N4,{...popV(t,17.75,b,540,500),s:1+0.05*spring(prog(t,19.7,0.5))});
  setT(MT4,labV(t,18.0,b,540,720));document.getElementById('mf4').style.width=(p*6.3/7*892)+'px';setT(SL4,dropV(t,17.9,b,540,960,-1.5));M('b1',t,19.0,0.6)}
 // SL5
 {const b=26.3;setT(P5,cardV(t,20.9,b,600));const pb=eo3(prog(t,21.9,0.8))*20,pa=eo3(prog(t,24.1,0.8));
  document.getElementById('pb').style.background=`conic-gradient(#C026D3 0 ${pb*0.5}%, #EA580C ${pb*0.5}% ${pb}%, transparent ${pb}% 100%), radial-gradient(circle,#16161A 2.2px,transparent 2.6px) 0 0/12px 12px, #E7E3DC`;
  document.getElementById('pa').style.background=`conic-gradient(#16161A 0 ${5*pa}%, #8A8A94 ${5*pa}% ${10*pa}%, transparent ${10*pa}% 100%), radial-gradient(circle,#16161A 2.2px,transparent 2.6px) 0 0/12px 12px, #E7E3DC`;
  setT(SL5,dropV(t,21.2,b,540,985,1.2));M('t3',t,21.6,0.6);M('t5',t,24.0,0.6)}
 // SL6 dark
 {const b=31.5;const on=t>=26.3&&t<b+0.3;const sw=eio(prog(t,26.6,2.6))*360;setT(RING,{x:540,y:640,o:on?eo3(prog(t,26.4,0.3))*(1-eo3(prog(t,b,0.3))):0,r:-90});
  RING.style.webkitMask=RING.style.mask=`conic-gradient(from 0deg,#000 0deg ${sw}deg,rgba(0,0,0,.12) ${sw}deg 360deg)`;
  BEAM.style.background=`conic-gradient(from ${sw-40}deg,transparent 0deg,rgba(255,255,255,.0) 0deg,rgba(255,240,220,.22) 40deg,transparent 41deg)`;setT(BEAM,{x:540,y:640,o:on&&sw<359?1:0,r:-90});
  setT(DISC,{...popV(t,26.45,b,540,640)});document.getElementById('eo').setAttribute('fill',t>30.25?'url(#rg)':'rgba(255,255,255,.9)');
  setT(SL6,dropV(t,28.4,b,540,1030,-1.5));M('s1',t,28.7,0.4);M('s2',t,29.2,0.8)}
 // SL7 dark
 {const b=35.0;setT(SL7,dropV(t,31.6,32.95,540,760,1.5));M('n3',t,31.95,0.9);M('n4',t,32.85,0.15);
  setT(BR7,labV(t,32.95,b,540,800));setT(BL7,labV(t,33.0,b,540,1045));setT(BASE7,labV(t,32.95,b,540,1018));
  const pa=eo3(prog(t,33.05,0.6)),pb=eo3(prog(t,33.25,0.6));document.getElementById('b7a').style.height=(pa*330)+'px';document.getElementById('b7b').style.height=(pb*240)+'px'}
 // SL8
 {const b=40.1;setT(Q8,popV(t,35.3,b,540,500));setT(L8,{x:540,y:830,o:eo3(prog(t,37.9,0.3))*(1-eo3(prog(t,b,0.25)))});
  const pa=eio(prog(t,37.95,0.6)),pb=eio(prog(t,39.05,0.6));const da=document.getElementById('d8a'),db=document.getElementById('d8b');da.setAttribute('cx',540-250*pa);da.setAttribute('cy',20+310*pa);db.setAttribute('cx',540+250*pb);db.setAttribute('cy',20+310*pb);db.style.opacity=t>39.05?1:0;
  setT(A8,popV(t,38.1,b,290,1000-0));setT(B8,popV(t,39.2,b,790,1000))}
 // SL9
 {const b=46;setT(SL9,dropV(t,40.15,b,540,620,-2));setT(ST9,stampV(t,40.6,b,540,640,-8));setT(NFA,labV(t,41.0,b,540,880))}
}
