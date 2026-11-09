// F11 kinetic, light: caveman by Julius Brussee (read Nov 9, 2026). Voice: Puck take 54.6s + CTA v2 spliced at 51.36 (55.4s).
const DUR=55.4, STAR_SRC='as/rock.svg';
const SCN=[0,5.35,8.05,14.15,25.05,35.15,42.4,47.8,51.05];
// S1 hook: the real caveman banner
const BN=add(`<div class="bn"><img src="as/cavbanner.png"></div>`,'prop');
const BNS=add(`<div class="src">github.com/JuliusBrussee/caveman</div>`);
// S2 Julius
const PH=add(`<div class="photo"><img class="p" src="as/julius.png"><img class="rk" src="as/rock.svg"></div>`,'prop');
const NM=add(`<div class="nm"><b>Julius Brussee</b><span>made caveman</span></div>`,'lab');
// S3 repo + real star history
const RP=add(`<div class="card repo"><div class="rh"><img src="as/julius.png" id="av" style="border-radius:50%"><span><span class="o">JuliusBrussee /</span> caveman</span><span class="pub">Public</span></div>
<div class="rd">\u201cwhy use many token when few token do trick\u201d</div>
<div class="rs"><div class="tile hi"><small>&#9733; Stars</small><b id="stars">0</b></div><div class="tile"><small>Forks</small><b>6,893</b></div><div class="tile"><small>License</small><b style="font-size:38px;white-space:nowrap;line-height:60px">Apache-2.0</b></div></div>
<div class="rf">Go \u00b7 v4.1.0 \u00b7 read Nov 9, 2026</div></div>`,'card');
const LB3=add(`<div class="lab"><span class="n">STAR HISTORY, FROM THE REPO</span><span class="t">A joke in April</span></div>`,'lab');
const CH=add(`<div class="card chart"><img src="as/star.png"></div>`,'card');
// S4 normal vs caveman
const LB4=add(`<div class="lab"><span class="n">SAME QUESTION, FROM THE README</span><span class="t">Here\u2019s the trick</span></div>`,'lab');
const R1=add(`<div class="card rep"><div class="hd">Normal agent<b id="t1">0 tokens</b></div><p>The reason your React component is re-rendering is likely because you\u2019re creating a new object reference on each render cycle. When you pass an inline object as a prop, React\u2019s shallow comparison sees it as a different object every time, which triggers a re-render. I\u2019d recommend using <code>useMemo</code> to memoize the object.</p></div>`,'card');
const R2=add(`<div class="card rep cvm"><div class="hd">Caveman agent<b class="cv" id="t2">0 tokens</b></div><p>New object ref each render, so React re-renders. Wrap the prop in <code>useMemo</code>.</p></div>`,'card');
const RK=add(`<img class="rp" src="as/rock.svg">`,'prop');
// S5 read less
const LB5=add(`<div class="lab"><span class="n">READ LESS, FROM THE REPO</span><span class="t">Shrinks what it reads</span></div>`,'lab');
const ROWS=[['Logs','22,810','348',27.98],['JSON','18,837','281',28.62],['Test output','18,806','203',29.3]];
const TB=add(`<div class="card tbl">${ROWS.map((r,i)=>`<div class="row" id="rw${i}"><span class="k">${r[0]}</span><span class="a">${r[1]}</span><span class="b">${r[2]}</span></div>`).join('')}</div>`,'card');
const H5=add(`<div class="card hero"><b id="h5">0%</b><span>fewer input tokens, whole Claude Code sessions</span></div>`,'card');
const SRC5=add(`<div class="src">54 Claude Code runs, 18 of 18 answers right \u00b7 caveman README</div>`);
const DFR=[14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,87,95,102,108,115,122,130,137,144,151,158,165,173,180,185];
const DM=add(`<div class="card demo"><div class="db"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i><span>caveman demo, from the repo</span></div><div class="fw">${DFR.map(i=>`<img id="dm${i}" src="as/dm/${i}.jpg">`).join('')}</div></div>`,'card');
const TOK=add(`<div class="tok">json <s>16,098</s> &rarr; <b>1,091</b> tokens</div>`,'card');
const SRCD=add(`<div class="src">caveman-demo.gif · github.com/JuliusBrussee/caveman</div>`);
// S6 auto
const LB6=add(`<div class="lab"><span class="n">AUTO, 85 CODING TASKS</span><span class="t">Picks the model per ask</span></div>`,'lab');
const CMP=add(`<div class="card cmp"><div class="cr"><span class="n">Opus 5.5, xhigh<small>every ask</small></span><span class="v">44.3%<small>solved</small></span><span class="v">$7.83<small>per try</small></span></div>
<div class="cr" id="cr2"><span class="n">Auto<small>Claude models only</small></span><span class="v">43.7%<small>solved</small></span><span class="v g">$3.59<small>per try</small></span></div></div>`,'card');
const H6=add(`<div class="card hero"><b>54%</b><span>cheaper, about the same score</span></div>`,'card');
const CP6=add(`<div class="chip">Their own test, run half done</div>`,'card');
// S7 proof
const LB7=add(`<div class="lab"><span class="n">OUTSIDE PROOF</span><span class="t">Not just a meme</span></div>`,'lab');
const P1=add(`<div class="card pf"><em>ADOBE RESEARCH</em><b>Cited it</b><span>CAVEWOMAN paper, June 2026</span></div>`,'card');
const P2=add(`<div class="card pf"><em>JETBRAINS</em><b>Tested it</b><span>86 coding tasks, A/B: no measurable quality loss</span></div>`,'card');
// S8 install
const LB8=add(`<div class="lab"><span class="n">INSTALL, ONE LINE</span><span class="t">Then type /caveman</span></div>`,'lab');
const TM=add(`<div class="card term"><div class="tb"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i><span>terminal</span></div>
<div class="tr" id="tr0" style="height:150px"><div class="c"><em>$</em><span id="ty0"></span></div><p id="p0">Finds your agents. Press Enter. Done.</p></div>
<div class="tr" id="tr1"><div class="c"><em>&gt;</em><span id="ty1"></span></div><p id="p1">Claude Code answers short. Code stays exact.</p></div></div>`,'card');
// S9 end: the real Caveman Learn report + who to send it to
const LR=add(`<div class="card lr"><img src="as/learn_cta.png"></div>`,'card');
const LRS=add(`<div class="src">Caveman Learn report \u00b7 from the caveman repo</div>`);
const END=add(`<div class="endrow"><div class="fc"><img src="as/face.png"></div><div><b>Shadab Shams</b><span>@shadabdoai</span></div></div>`,'lab');
const CAPS=[
[0.05,3.07,[['s','This repo makes your AI agent'],['b','talk like a *caveman.@2.0']]],
[3.37,5.06,[['s','And it saves you'],['p','real money.@4.3']]],
[5.62,7.96,[['s','It\u2019s called caveman,'],['m','by Julius Brussee.@6.9']]],
[8.26,11.17,[['b','*118,000@8.3'],['s','GitHub stars.@10.2']]],
[11.38,13.63,[['s','And it started as'],['m','a joke, back in *April.@12.9']]],
[14.39,15.05,[['b','Here\u2019s the trick.']]],
[15.62,19.11,[['s','A normal agent explains'],['s','a React bug in@17.6'],['m','*63 *tokens.@18.3']]],
[19.49,22.22,[['s','Caveman says'],['s','the same fix in@20.7'],['b','*20.@21.6']]],
[22.77,24.90,[['m','Same fix.@22.77'],['p','Brain still big.@23.91']]],
[25.30,27.62,[['s','It also shrinks'],['m','what your agent *reads.@26.9']]],
[27.98,30.26,[['m','Logs,@27.98 JSON,@28.62 test output.@29.3']]],
[30.59,34.88,[['b','*33% *fewer@30.59'],['s','input tokens, across whole@32.1'],['s','Claude Code sessions.@33.6']]],
[35.41,37.25,[['s','And Auto picks the model'],['m','for every ask.@36.5']]],
[37.71,41.75,[['s','In their test,@37.71'],['b','*54% *cheaper@38.74'],['s','than Opus, with the same score.@40.0']]],
[42.77,43.93,[['s','Adobe Research'],['m','*cited *it.@43.3']]],
[44.30,47.50,[['s','JetBrains tested it, and found'],['m','no measurable@45.9'],['m','quality loss.@46.8']]],
[48.02,50.70,[['s','Install is one line.'],['s','Then type@49.56'],['b','*/caveman.@50.0']]],
[51.40,54.25,[['s','Send this to the friend'],['m','whose *Claude *bill@52.5'],['m','keeps going up.@53.35']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.35+0.65*eo3(prog(t,14.2,0.5))*(1-eo3(prog(t,25.0,0.5)));
  setT(BN,cardV(t,0.05,5.25,700));setT(BNS,{x:540,y:940,o:eo3(prog(t,0.5,0.4))*(1-eo3(prog(t,5.25,0.25)))});
  const pk=K(t,[[5.3,{x:540,y:760,s:.8,o:0,b:10,r:-8}],[5.9,{x:540,y:600,s:1,o:1,b:0,r:-3}],[7.95,{x:540,y:600,s:1,o:1,b:0,r:-3}],[8.5,{x:144,y:470,s:.12,o:1,b:0,r:0}],[8.6,{x:144,y:470,s:.12,o:0,b:0,r:0}]],eio);
  pk.y+=t<7.95?Math.sin(t*1.6)*6:0;setT(PH,pk);setT(NM,labV(t,6.0,7.9,540,905));
  setT(RP,cardV(t,8.1,11.25,640));document.getElementById('av').style.opacity=t>=8.5?1:0;
  document.getElementById('stars').textContent=fmt(118397*eo3(prog(t,8.4,1.8)));
  setT(LB3,labV(t,11.35,14.05,540,330));setT(CH,cardV(t,11.5,14.05,770));
  setT(LB4,labV(t,14.3,25.0,540,300));setT(R1,cardV(t,15.6,25.0,560));setT(R2,cardV(t,19.45,25.0,930));
  document.getElementById('t1').textContent=Math.round(63*eo3(prog(t,16.2,2.0)))+' tokens';
  document.getElementById('t2').textContent=Math.round(20*eo3(prog(t,20.4,1.2)))+' tokens';
  const pr=popV(t,23.9,25.0,900,1098);setT(RK,{...pr,r:Math.sin(t*6)*8});
  setT(LB5,labV(t,25.2,35.05,540,300));setT(TB,cardV(t,27.8,35.05,600));
  ROWS.forEach((r,i)=>{const e=document.getElementById('rw'+i);const p=prog(t,r[3]-0.05,0.35);e.style.opacity=0.15+0.85*eo3(p);e.querySelector('.b').style.opacity=eo3(prog(t,r[3]+0.35,0.3))});
  setT(H5,cardV(t,30.5,35.05,980));document.getElementById('h5').textContent=(33.2*eo3(prog(t,30.6,1.2))).toFixed(1)+'%';
  setT(SRC5,{x:540,y:1135,o:eo3(prog(t,31.2,0.4))*(1-eo3(prog(t,35.05,0.25)))});
  setT(LB6,labV(t,35.3,42.3,540,300));setT(CMP,cardV(t,35.6,42.3,560));
  document.getElementById('cr2').style.background=t>36.3?'linear-gradient(90deg,rgba(22,163,74,.07),rgba(255,255,255,0))':'transparent';
  setT(H6,cardV(t,38.7,42.3,900));setT(CP6,popV(t,37.7,42.3,540,1080));
  setT(LB7,labV(t,42.5,47.7,540,330));setT(P1,cardV(t,42.75,47.7,560));setT(P2,cardV(t,44.3,47.7,810));
  setT(LB8,labV(t,47.9,51.0,540,330));setT(TM,cardV(t,48.0,51.0,680));
  [['npx @caveman-ai/cli@latest',48.25],['/caveman',49.95]].forEach(([c,a],i)=>{const n=Math.round(c.length*clamp((t-a)/0.5));document.getElementById('ty'+i).textContent=c.slice(0,n)+(t>=a&&n<c.length&&Math.floor(t*6)%2?'\u258C':'');
    const row=document.getElementById('tr'+i);row.style.opacity=t>=a-0.05?1:0.15;const pp=document.getElementById('p'+i);const q=prog(t,a+0.55,0.35);pp.style.opacity=eo3(q);pp.style.transform=`translateY(${(1-eo5(q))*10}px)`});
  setT(DM,cardV(t,25.3,27.75,640));
  {const f=t<26.6?14+(87-14)*clamp((t-25.5)/1.1):87+(t-26.6)*25;let cur=DFR[0];DFR.forEach(i=>{if(i<=f)cur=i});DFR.forEach(i=>{document.getElementById('dm'+i).style.display=i===cur?'block':'none'})}
  setT(TOK,popV(t,26.65,27.75,540,915));setT(SRCD,{x:540,y:1010,o:eo3(prog(t,25.8,0.4))*(1-eo3(prog(t,27.75,0.25)))});
  setT(LR,cardV(t,51.15,DUR+1,520));setT(LRS,{x:540,y:830,o:eo3(prog(t,51.7,0.4))});
  setT(END,{x:540,y:960+(1-eo5(prog(t,51.9,0.45)))*30,o:eo3(prog(t,51.9,0.3))});
}
