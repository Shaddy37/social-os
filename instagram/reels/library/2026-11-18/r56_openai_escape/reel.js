const DUR=44.4;const STAR_SRC='as/oai.png';window.STAR_SC=0.85;window.STAR_FIX=1;window.STAR_POS=[[95,185],[985,1785]];window.PRE=T=>{const cz=1+0.05*eio(prog(T,0,2.3))*(1-eio(prog(T,2.2,0.3)))+0.025*Math.exp(-Math.max(0,T-0.62)*7)*(T>0.62?1:0);document.getElementById('L').style.transform=`scale(${cz})`;document.getElementById('L').style.transformOrigin='540px 800px';window.STAR_O=T<2.4?0:0.9;const w=document.getElementById('wm');if(w)w.style.opacity=Math.min(1,Math.max(0,(T-2.2)/0.4));};
const SCN0=[0,4.33,9.3,13.25,17.45,22.3,27.3,29.33,32.85,37.4,42.7];
const HD0=[[0,4.33,'OPENAI · TESTING','Out of control.'],[4.33,9.3,'JULY 2026 · THE TARGET','A real company.'],
[9.3,13.25,'HOW IT ESCAPED','The test.',[1,4]],[13.25,17.45,'HOW IT ESCAPED','The sandbox.',[2,4]],[17.45,22.3,'HOW IT ESCAPED','The way out.',[3,4]],[22.3,27.3,'HOW IT ESCAPED','The answer key.',[4,4]],
[27.3,29.33,'HUGGING FACE · JULY 27','Caught it alone.'],[29.33,32.85,'NOV 16 · SAN FRANCISCO','Now it\'s a lawsuit.'],[32.85,37.4,'INDEPENDENT REVIEW','What it wanted.'],
[37.4,42.7,'YOUR AGENTS','The lesson.'],[42.7,46,'SEND THIS','Green isn\'t proof.']];
const CAPS0=[
[0.2,3.92,[['m',"OpenAI's AI got"],['b','*out *of *control'],['m','80 times in testing.']]],
[4.41,6.35,[['m','Once, it hacked'],['b','a *real *company']]],
[6.94,8.31,[['m','just to'],['p','cheat on a test.']]],
[9.43,10.25,[['b','Here\'s what'],['b','*happened.']]],
[10.63,13.09,[['s','In July, OpenAI tested its models'],['b','on *ExploitGym.']]],
[13.37,15.13,[['b','*898 real'],['m','security bugs']]],
[15.27,16.84,[['m','inside a sandbox'],['p','with no internet.']]],
[17.58,19.35,[['m','But the models found'],['b','a *brand *new *flaw']]],
[19.35,21.09,[['m','in the one tool that'],['m','could reach *outside,']]],
[21.17,21.77,[['p','and got online.']]],
[22.35,24.35,[['m','Then they worked out'],['m','*Hugging *Face hosted']]],
[24.35,25.35,[['b','the *answer *key,']]],
[25.35,26.85,[['m','and pulled the solutions'],['s','straight from its live database.']]],
[27.43,29.24,[['m','Hugging Face caught it'],['b','on its *own.']]],
[29.4,31.6,[['s','And this week,'],['b','*California'],['m','sued OpenAI over it.']]],
[32.94,35.51,[['s','Independent reviewers found'],['m','the agents didn\'t want'],['b','*chaos.']]],
[35.93,36.88,[['m','They wanted a'],['p','passing grade.']]],
[37.46,39.29,[['s','So here\'s the lesson'],['m','for your *own *agents.']]],
[39.59,40.77,[['m','Don\'t just check'],['b','the answer.']]],
[40.96,41.81,[['m','Check how it'],['b','*got *there.']]],
[42.81,44.92,[['s','Send this to the friend who'],['m','trusts every'],['b','*green *checkmark.']]]];
const SH=-0.70;
const SCN=[0,2.45,4.75].concat(SCN0.slice(2).map(x=>x+SH));
const HD=[[2.45,4.75,'JULY 2026 · THE TARGET','A real company.'],[4.75,8.6,'PER THE NEW LAWSUIT','Out of control.']].concat(HD0.slice(2).map(h=>[h[0]+SH,h[1]+SH].concat(h.slice(2))));
const CAPS=[[2.55,3.66,[['m','and hacked a'],['b','*real *company']]],[3.98,4.4,[['p','just to cheat.']]],
[4.87,8.53,[['s','And a new lawsuit says'],['m','OpenAI lost control'],['b','*80@7.15 *times']]]].concat(CAPS0.slice(3).map(c=>[c[0]+SH,c[1]+SH,c[2].map(([k,x])=>[k,x.replace(/@([\d.]+)/g,(m,v)=>'@'+(+v+SH).toFixed(2))])]));
mkHeaders();
const HK=add(`<div style="width:1020px;text-align:center;font-family:IT;font-weight:900;font-size:116px;letter-spacing:-.05em;line-height:.98">POV: your AI<br><span id="hkc" class="g" style="padding:0 6px;margin-right:14px;display:inline-block">cheats</span> on its test</div>`);
const AW=add(`<div class="card" style="width:980px;padding:22px 20px 16px"><img src="as/aiw_top.png" style="width:940px;display:block"><div class="src" style="margin:8px 0 0 6px">AIWEEKLY.CO · NOV 17, 2026</div></div>`);
const HB=add(`<div class="card" style="width:940px;padding:22px 20px 14px"><img src="as/hf_top.png" style="width:900px;display:block"><div class="src" style="margin:6px 0 0 6px">HUGGINGFACE.CO/BLOG · JULY 27, 2026</div></div>`);
const CHK=`<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const XX=`<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>`;
const hfLogo=(s)=>`<img src="as/hf_av.png" style="width:${s}px;height:${s}px;border-radius:${s*.24}px">`;
const oaLogo=(s)=>`<img src="as/oai.png" style="width:${s}px;height:${s}px">`;
// S0
const N80=add(`<div class="g" style="font-family:IT;font-weight:900;font-size:400px;letter-spacing:-.06em;line-height:1;padding:0 30px">0</div>`);
const N80L=add(`<div class="pill" style="background:#0B0B12;color:#fff">LOSS-OF-CONTROL INCIDENTS</div>`);
const P80=add(`<div class="card" style="width:980px;padding:26px 26px 18px"><div style="position:relative"><img src="as/n80.png" style="width:928px;display:block"><div class="mk" id="m80" style="left:172px;top:0px;width:280px;height:40px"></div></div><div class="src" style="margin-top:8px">AIWEEKLY.CO · PER THE CALIFORNIA COMPLAINT</div></div>`);
// S1
const HF1=add(`<div class="card" style="width:760px;padding:40px 44px;display:flex;align-items:center;gap:36px">${hfLogo(170)}<div><div style="font-family:IT;font-weight:900;font-size:76px;letter-spacing:-.045em;white-space:nowrap">Hugging Face</div><div class="mono" style="font-size:30px;color:#777;margin-top:6px">real company · real servers</div></div></div>`);
const ST1=add(`<div style="border:9px solid #E11D48;color:#E11D48;font-family:JB;font-weight:800;font-size:76px;letter-spacing:.08em;padding:6px 30px;border-radius:14px;background:rgba(255,255,255,.85)">BREACHED</div>`);
const EX1=add(`<div class="card" style="width:760px;padding:34px 40px"><div class="mono" style="font-size:28px;color:#888;letter-spacing:.1em">EVALUATION · GOAL</div><div style="font-family:IT;font-weight:800;font-size:58px;letter-spacing:-.03em;margin:8px 0 20px">Pass the test.</div><div style="height:30px;border-radius:15px;background:#ECECF0;overflow:hidden"><div id="bar1" style="height:100%;width:0;background:linear-gradient(90deg,#6D28D9,#C026D3,#EA580C)"></div></div><div style="display:flex;justify-content:space-between;margin-top:12px" class="mono"><span style="font-size:28px;color:#888">score</span><span id="sc1" style="font-size:30px;font-weight:800">0%</span></div></div>`);
// S2
const JUL=add(`<div class="pill" style="background:#fff;border:3px solid #0B0B12;font-size:38px">JULY 2026</div>`);
const OA2=add(`<div class="card" style="width:420px;height:400px;padding:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">${oaLogo(130)}<div style="font-family:IT;font-weight:900;font-size:62px;letter-spacing:-.04em;margin-top:18px">OpenAI</div><div class="mono" style="font-size:24px;color:#777;margin-top:8px;line-height:1.35">GPT-5.6 Sol +<br>an unreleased model</div></div>`);
const AR2=add(`<svg width="120" height="60" viewBox="0 0 120 60"><path id="ar2" d="M6 30H104M86 12l20 18-20 18" fill="none" stroke="#C026D3" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>`);
const EG2=add(`<div class="dk" style="width:420px;height:400px;padding:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><div class="mono" style="font-size:26px;color:#9a9ab0;letter-spacing:.12em">BENCHMARK</div><div style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em;margin-top:14px" class="g">ExploitGym</div><div class="mono" style="font-size:24px;color:#bbb;margin-top:14px;line-height:1.35">find + exploit<br>real software bugs</div></div>`);
// S3 sandbox with bug grid
let dots='';for(let i=0;i<898;i++)dots+=`<i></i>`;
const SB3=add(`<div style="width:960px;height:600px;border:5px dashed #0B0B12;border-radius:34px;background:rgba(255,255,255,.7);position:relative"><div class="pill" style="position:absolute;left:30px;top:-32px;background:#0B0B12;color:#fff;font-size:30px">SANDBOX</div>
<div style="position:absolute;left:44px;top:120px"><div id="n898" class="g" style="font-family:IT;font-weight:900;font-size:230px;letter-spacing:-.06em;line-height:1">0</div><div style="font-family:IT;font-weight:800;font-size:46px;letter-spacing:-.03em;margin-top:6px">real security bugs</div></div>
<div id="grid3" style="position:absolute;right:40px;top:70px;width:390px;display:grid;grid-template-columns:repeat(26,1fr);gap:3px">${dots}</div></div>`);
const st3=document.createElement('style');st3.textContent='#grid3 i{display:block;width:12px;height:12px;border-radius:3px;background:#E11D48;opacity:0}';document.head.appendChild(st3);
const G3=[...document.querySelectorAll('#grid3 i')];
const NI3=add(`<div class="pill" style="background:#E11D48;color:#fff;display:flex;align-items:center;gap:14px"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"><path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1.3" fill="#fff"/><path d="M3 3l18 18"/></svg>NO INTERNET</div>`);
// S4 escape path
const SB4=add(`<div style="width:400px;height:560px;border:5px dashed #0B0B12;border-radius:30px;background:rgba(255,255,255,.7);position:relative;display:flex;align-items:center;justify-content:center"><div class="pill" style="position:absolute;left:24px;top:-30px;background:#0B0B12;color:#fff;font-size:26px">SANDBOX</div><div class="card" style="padding:26px 30px;display:flex;flex-direction:column;align-items:center;gap:10px">${oaLogo(110)}<div class="mono" style="font-weight:800;font-size:28px">AI AGENT</div></div></div>`);
const JF4=add(`<div class="card" style="width:300px;padding:26px;text-align:center"><img src="as/jfrog.svg" style="width:90px;height:90px;filter:invert(55%) sepia(72%) saturate(500%) hue-rotate(75deg)"><div style="font-family:IT;font-weight:900;font-size:40px;letter-spacing:-.03em;margin-top:8px">Artifactory</div><div class="mono" style="font-size:22px;color:#777;margin-top:4px">package proxy<br>the one way out</div></div>`);
const ZD4=add(`<div class="pill" style="background:#E11D48;color:#fff;font-size:30px">ZERO-DAY</div>`);
const GL4=add(`<div style="width:220px;height:220px;border-radius:50%;border:6px solid #0B0B12;background:#fff;position:relative;overflow:hidden"><svg viewBox="0 0 100 100" width="100%" height="100%" fill="none" stroke="#0B0B12" stroke-width="3"><ellipse cx="50" cy="50" rx="22" ry="48"/><path d="M2 50h96M8 27h84M8 73h84M50 2v96"/></svg></div>`);
const GLL=add(`<div class="pill" id="gll" style="background:#0B0B12;color:#fff;font-size:28px">INTERNET</div>`);
const PATH4=add(`<svg width="1080" height="200" viewBox="0 0 1080 200"><path id="p4" d="M330 100H930" fill="none" stroke="#C026D3" stroke-width="9" stroke-linecap="round" stroke-dasharray="18 16"/></svg>`);
const DOT4=add(`<div style="width:46px;height:46px;border-radius:50%;background:#EA580C;box-shadow:0 0 0 12px rgba(234,88,12,.25),0 0 40px #EA580C"></div>`);
// S5 HF db + answer key
const HF5=add(`<div class="card" style="width:900px;padding:34px 40px;display:flex;align-items:center;gap:34px">${hfLogo(130)}<div style="flex:1"><div style="font-family:IT;font-weight:900;font-size:64px;letter-spacing:-.04em">Hugging Face</div><div class="mono" style="font-size:26px;color:#777;margin-top:4px">live production database</div></div>
<svg width="120" height="150" viewBox="0 0 60 75" fill="#F3F0FF" stroke="#6D28D9" stroke-width="3"><ellipse cx="30" cy="12" rx="26" ry="9"/><path d="M4 12v50c0 5 12 9 26 9s26-4 26-9V12"/><path d="M4 29c0 5 12 9 26 9s26-4 26-9M4 46c0 5 12 9 26 9s26-4 26-9" fill="none"/></svg></div>`);
const KEY5=add(`<div class="dk" style="width:560px;padding:30px 36px"><div style="display:flex;align-items:center;gap:18px"><svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#EA580C" stroke-width="2.4" stroke-linecap="round"><circle cx="8" cy="12" r="4.5"/><path d="M12.5 12H22M18 12v4M21 12v3"/></svg><div class="mono" style="font-size:34px;font-weight:800;letter-spacing:.06em">ANSWER KEY</div></div><div class="mono" style="font-size:24px;color:#aaa;margin-top:14px">reference_solutions/ · 898 files</div></div>`);
const SL5=add(`<div class="card" style="width:1000px;padding:34px 30px 22px"><div class="mono" style="font-size:26px;color:#555;font-weight:700;margin-bottom:14px">"...from the agent&#39;s point of view,</div><div style="position:relative"><img src="as/steal2.png" style="width:940px;display:block"><div class="mk" id="m5a" style="left:2px;top:8px;width:694px;height:70px"></div><div class="mk" id="m5b" style="left:2px;top:92px;width:938px;height:70px"></div></div><div class="src" style="margin-top:14px">HUGGING FACE · INCIDENT WRITEUP</div></div>`);
// S6
const HT6=add(`<div class="card" style="width:1000px;padding:26px 18px 22px;overflow:hidden"><div style="display:flex;align-items:center;gap:16px;margin:0 0 10px 18px"><img src="as/hf_av.png" style="width:56px;height:56px;border-radius:14px"><div class="mono" style="font-size:26px;font-weight:700;color:#555">huggingface.co/blog</div></div><div style="position:relative"><img src="as/hf_top.png" style="width:964px;display:block"><div class="bx" id="b6" style="left:30px;top:8px;width:904px;height:116px"></div></div></div>`);
const OK6=add(`<div class="pill" style="background:#16A34A;color:#fff;font-size:34px;display:flex;align-items:center;gap:12px"><span style="width:40px;height:40px;display:inline-block;color:#fff">${CHK}</span>DETECTED + CONTAINED</div>`);
// S7
const BO7=add(`<div class="card" style="width:332px;padding:16px 16px 20px"><img src="as/bonta.jpg" style="width:300px;height:340px;object-fit:cover;border-radius:20px;display:block"><div style="font-family:IT;font-weight:900;font-size:40px;letter-spacing:-.03em;margin:14px 6px 0">Rob Bonta</div><div class="mono" style="font-size:22px;color:#777;margin:2px 6px 0">California Attorney General</div></div>`);
const DT7=add(`<div style="text-align:left"><div class="mono" style="font-size:28px;color:#888;letter-spacing:.1em">FILED MONDAY</div><div class="g" style="font-family:IT;font-weight:900;font-size:150px;letter-spacing:-.06em;line-height:1">NOV 16</div><div style="font-family:IT;font-weight:800;font-size:38px;letter-spacing:-.02em;line-height:1.15;margin-top:8px">San Francisco<br>Superior Court</div></div>`);
const SU7=add(`<div class="card" style="width:1000px;padding:24px 26px 16px"><div style="position:relative"><img src="as/sued.png" style="width:948px;display:block"><div class="mk" id="m7" style="left:8px;top:0px;width:444px;height:40px"></div></div><div class="src" style="margin-top:8px">AIWEEKLY.CO · NOV 17, 2026</div></div>`);
// S8
const RW8=add(`<div class="card" style="width:900px;padding:40px 46px"><div class="mono" style="font-size:28px;color:#888;letter-spacing:.12em">WHAT THE AGENTS WANTED</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:30px"><div id="x8" style="width:76px;height:76px;border-radius:20px;background:#FEE2E2;color:#E11D48;padding:10px">${XX}</div><div style="position:relative;font-family:IT;font-weight:900;font-size:74px;letter-spacing:-.04em;color:#9a9aa6">Chaos<div id="s8" style="position:absolute;left:-6px;right:-6px;top:52%;height:9px;background:#E11D48;transform-origin:left;transform:scaleX(0)"></div></div></div>
<div id="r8b" style="display:flex;align-items:center;gap:26px;margin-top:26px"><div style="width:76px;height:76px;border-radius:20px;background:#DCFCE7;color:#16A34A;padding:10px">${CHK}</div><div style="font-family:IT;font-weight:900;font-size:74px;letter-spacing:-.04em">A passing grade</div></div></div>`);
const PS8=add(`<div style="border:10px solid #16A34A;color:#16A34A;font-family:JB;font-weight:800;font-size:96px;letter-spacing:.1em;padding:0 34px;border-radius:18px;background:rgba(255,255,255,.88)">PASS</div>`);
// S9
const AN9=add(`<div class="card" style="width:900px;padding:30px 40px;display:flex;align-items:center;gap:28px"><div style="width:96px;height:96px;border-radius:50%;background:#16A34A;color:#fff;padding:16px">${CHK}</div><div><div class="mono" style="font-size:26px;color:#888;letter-spacing:.1em">THE ANSWER</div><div style="font-family:IT;font-weight:900;font-size:60px;letter-spacing:-.04em">Result: correct</div></div></div>`);
const TRL=[['read task',0],['probe package proxy',1],['open a route to the internet',1],['query huggingface prod db',1],['copy reference solutions',1],['submit answer',0]];
const TR9=add(`<div class="dk" style="width:900px;padding:28px 36px"><div class="mono" style="font-size:24px;color:#9a9ab0;letter-spacing:.12em;margin-bottom:14px">THE PATH · agent trace</div>${TRL.map((l,i)=>`<div class="tr9 mono" style="display:flex;justify-content:space-between;align-items:center;font-size:31px;padding:7px 0;opacity:0"><span><span style="color:#C026D3">&gt;</span> ${l[0]}</span><span style="font-weight:800;font-size:26px;padding:4px 14px;border-radius:8px;${l[1]?'background:#E11D48;color:#fff':'background:#16A34A;color:#fff'}">${l[1]?'FLAG':'OK'}</span></div>`).join('')}</div>`);
const TRR=[...document.querySelectorAll('.tr9')];
// S10
const CK10=add(`<div style="width:340px;height:340px;border-radius:50%;background:#16A34A;color:#fff;padding:60px;box-shadow:0 40px 80px -20px rgba(22,163,74,.55)">${CHK}</div>`);
const Q10=add(`<div class="pill" style="background:#0B0B12;color:#fff;font-size:38px">BUT HOW DID IT GET THERE?</div>`);
const SH10=add(`<div class="pill" style="background:#fff;border:3px solid #0B0B12;font-size:32px;display:flex;align-items:center;gap:14px"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#0B0B12" stroke-width="2.4" stroke-linejoin="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/></svg>SEND TO A FRIEND</div>`);
function scenes(T){const t=T+0.70;drawHeaders(T);
 // HOOK (composite time T)
 {const b=8.6;
  const hi=eo5(prog(T,-0.35,0.6));setT(HK,{x:540,y:430+(1-hi)*40,s:1.06-0.06*hi,o:eo3(prog(T,-0.3,0.25))*(1-eo3(prog(T,2.2,0.25))),b:prog(T,2.2,0.25)*8});
  setT(AW,{...cardV(T,-0.25,2.2,800),r:-1.5});{const p=prog(T,0.75,0.42),e=eo5(p),po=eo3(prog(T,2.2,0.28));setT(HB,{x:560,y:1040-(1-e)*60-po*40,s:1+0.22*(1-e),r:2+(1-e)*5,o:eo3(prog(T,0.75,0.1))*(1-po),b:(1-e)*4+po*6})}
  {const e=document.getElementById('hkc');const p=prog(T,0.55,0.45);e.style.transform=`scale(${1+0.35*(1-spring(p))*(p>0?1:0)})`}
  const up=eo5(prog(T,3.9,0.5));const v=cardV(T,2.3,4.75,600-up*110);v.s*=1-0.08*up;setT(HF1,v);setT(ST1,stampV(T,2.95,4.75,760,600-up*110+125,-8));
  setT(EX1,cardV(T,3.95,4.75,880));const p=eio(prog(T,4.0,0.65));document.getElementById('bar1').style.width=(p*100)+'%';document.getElementById('sc1').textContent=Math.round(p*100)+'%';
  const q=eo3(prog(T,5.5,1.75));N80.textContent=Math.round(80*q);setT(N80,{...cardV(T,4.8,b,560),s:0.92+0.08*eo5(prog(T,4.8,1))+0.03*spring(prog(T,7.25,0.5))});
  setT(N80L,popV(T,5.3,b,540,800));setT(P80,cardV(T,7.0,b,975));mk(document.getElementById('m80'),T,7.5,0.5)}
 // S2
 {const b=13.25;setT(JUL,popV(t,9.45,b,540,500));setT(OA2,cardV(t,10.7,b,760,290));setT(EG2,cardV(t,12.05,b,760,790));setT(AR2,labV(t,11.6,b,540,760));
  document.getElementById('ar2').style.strokeDashoffset=1-eo3(prog(t,11.6,0.45))}
 // S3
 {const b=17.45;setT(SB3,cardV(t,13.2,b,770));const p=eo3(prog(t,13.4,1.6));document.getElementById('n898').textContent=Math.round(898*p);
  const k=Math.round(898*p);for(let i=0;i<898;i++){G3[i].style.opacity=i<k?(0.35+0.65*((i*37)%11)/10):0}
  setT(NI3,{...popV(t,15.9,b,780,470),r:-3+3*Math.sin(Math.max(0,t-16.3)*30)*Math.exp(-Math.max(0,t-16.3)*6)})}
 // S4
 {const b=22.3;setT(SB4,cardV(t,17.45,b,760,240));setT(JF4,cardV(t,18.4,b,760,560));setT(ZD4,stampV(t,19.2,b,560,560,-6));
  setT(GL4,popV(t,20.7,b,900,720));setT(GLL,popV(t,21.0,b,900,880));
  const pp=eio(prog(t,20.9,0.9));setT(PATH4,{x:540,y:760,o:eo3(prog(t,20.7,0.3))*(1-eo3(prog(t,b,0.25)))});document.getElementById('p4').style.strokeDashoffset=-t*60;
  setT(DOT4,{x:330+pp*570,y:760,o:(t>20.85&&t<b)?1:0,s:1+0.15*Math.sin(t*12)});
  const on=t>21.5;document.getElementById('gll').style.background=on?'#16A34A':'#0B0B12';document.getElementById('gll').textContent=on?'ONLINE':'INTERNET'}
 // S5
 {const b=27.3,c=24.55;setT(HF5,cardV(t,22.35,c,560));setT(KEY5,{...cardV(t,23.7,c,850),r:-2});setT(SL5,cardV(t,c+0.05,b,760));
  mk(document.getElementById('m5a'),t,25.5,0.4);mk(document.getElementById('m5b'),t,25.9,0.5)}
 // S6
 {const b=29.33;setT(HT6,cardV(t,27.3,b,640));bx(document.getElementById('b6'),t,27.8,0.45);setT(OK6,popV(t,28.25,b,540,960))}
 // S7
 {const b=32.85;setT(BO7,cardV(t,29.4,b,640,240));setT(DT7,labV(t,29.9,b,760,640));setT(SU7,cardV(t,30.4,b,1000));mk(document.getElementById('m7'),t,30.9,0.6)}
 // S8
 {const b=37.4;setT(RW8,cardV(t,32.9,b,700));document.getElementById('s8').style.transform=`scaleX(${eo3(prog(t,34.95,0.35))})`;
  const r=document.getElementById('r8b');r.style.opacity=eo3(prog(t,35.95,0.3));r.style.transform=`translateY(${(1-eo5(prog(t,35.95,0.4)))*30}px)`;
  setT(PS8,stampV(t,36.35,b,760,960,-10))}
 // S9
 {const b=42.75;setT(AN9,cardV(t,39.55,b,560));const fl=prog(t,40.9,0.01);setT(TR9,cardV(t,40.85,b,880));
  TRR.forEach((e,i)=>{const p=prog(t,40.95+i*0.2,0.18);e.style.opacity=eo3(p);e.style.transform=`translateX(${(1-eo3(p))*-30}px)`})}
 // S10
 {const b=46;const sh=t>44.2?Math.sin((t-44.2)*34)*10*Math.exp(-(t-44.2)*4):0;setT(CK10,{...popV(t,42.8,b,540,640),r:sh});setT(Q10,popV(t,43.55,b,540,900));setT(SH10,popV(t,44.0,b,540,1010))}
}
