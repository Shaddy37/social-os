// F11 Kinetic (default voiceover style): model vs harness. Facts read Nov 9, 2026:
// code.claude.com/docs/en/how-claude-code-works (agentic loop, "agentic harness", "Without tools, Claude can only respond with text", permission modes)
// arXiv 2610.04433 "What Does a Harness Buy? Tokens, Mostly." Yangze Liu, Zhongyi Han, Shandong University. github.com/YangzeLiu/what-does-a-harness-buy
// (5 models, 3 harnesses, 8,032 trials, up to 3x cost; Fig. 1a). VentureBeat Oct 23, 2026. Voice: the Puck take from the Classic version (54.8s).
const DUR=54.8, STAR_SRC='as/claude.svg';
const SCN=[0,6.75,11.85,19.55,24.5,29.05,34.2,39.1,42.35,47.25,50.55];
const DOCS='<div class="h"><img src="as/claudecode.svg">code.claude.com/docs \u00b7 How Claude Code works</div>';
// S1 model vs harness
const MC=add(`<div class="card lg"><img src="as/claude.svg"></div>`,'card'),HC=add(`<div class="card lg"><img src="as/claudecode.svg"></div>`,'card');
const MT=add(`<div class="tg">MODEL</div>`,'lab'),HT=add(`<div class="tg">HARNESS</div>`,'lab');
const PRICE=add(`<div class="chip v">$ sets the bill</div>`,'card');
// S2 model alone
const MID=add(`<div class="card mid"><img src="as/claude.svg"></div>`,'card');
const BI=add(`<div class="bub a">Text in</div>`,'card'),BO=add(`<div class="bub b">Text out</div>`,'card');
const A1=add(`<div class="arw">\u2192</div>`),A2=add(`<div class="arw">\u2192</div>`);
const STOP=add(`<div class="chip r">then it stops</div>`,'card');
const DQ1=add(`<div class="card dq">${DOCS}<p>\u201c<mark>Without tools, Claude can only respond with text.</mark>\u201d</p></div>`,'card');
// S3 the harness around it
const HUB=add(`<div class="disc2"><img src="as/claude.svg"></div>`,'prop');
const HP=[['1','Context',14.42,290,420],['2','Tools',15.79,790,420],['3','Runs them',17.10,290,820],['4','Results back',17.80,790,820]];
const HCS=HP.map(([n,b])=>add(`<div class="card hc"><i>${n}</i><b>${b}</b></div>`,'card'));
const DQ2=add(`<div class="card dq">${DOCS}<p>\u201cClaude Code is the layer around the model \u2026 This surrounding layer is what the term <mark>agentic harness</mark> refers to.\u201d</p></div>`,'card');
// S4 the loop
const LB4=add(`<div class="lab"><span class="n">CODE.CLAUDE.COM/DOCS</span><span class="t">The agentic loop</span></div>`,'lab');
const RING=add(`<svg class="ring" viewBox="0 0 540 540"><circle cx="270" cy="270" r="250" fill="none" stroke="#DCDCE4" stroke-width="4" stroke-dasharray="14 14"/></svg>`);
const DOT=add(`<div class="dot"></div>`);const LC=add(`<img src="as/claudecode.svg" style="width:120px;height:120px">`);
const ND=[['Gather context',21.88,540,450],['Take action',22.85,757,825],['Verify results',23.80,323,825]].map(([n,a,x,y],i)=>[add(`<div class="card nd"><em>0${i+1}</em>${n}</div>`,'card'),a,x,y]);
const SRC4=add(`<div class="src">\u201cgather context, take action, and verify results\u201d \u00b7 the docs</div>`);
// S5 permission modes
const LB5=add(`<div class="lab"><span class="n">PERMISSION MODES, FROM THE DOCS</span><span class="t">What it can touch</span></div>`,'lab');
const MODES=[['Auto','blocks the risky ones'],['Manual','asks before edits + commands'],['Accept edits','edits without asking'],['Plan','explores, edits nothing']];
const CC=add(`<div class="card cc"><div class="ch"><img src="as/claudecode.svg">claude \u00b7 ~/my-app</div>${MODES.map(([b,s],i)=>`<div class="mr" id="mr${i}"><i></i><b>${b}</b><span>${s}</span></div>`).join('')}</div>`,'card');
const KC=add(`<div class="kc"><kbd>Shift</kbd>+<kbd>Tab</kbd>cycles the modes</div>`,'lab');
// S6 the study
const LB6=add(`<div class="lab"><span class="n">THE STUDY, OCT 2026</span><span class="t">Same models, 3 harnesses</span></div>`,'lab');
const PP=add(`<div class="card pp"><div class="ax"><span>arXiv:2610.04433</span><small>cs.AI \u00b7 code + data on GitHub</small></div><b>What Does a Harness Buy? Tokens, Mostly.</b><span class="au">Yangze Liu, Zhongyi Han \u00b7 Shandong University</span>
<div class="tl"><div><em id="p1">0</em>models</div><div><em id="p2">0</em>harnesses</div><div><em id="p3">0</em>trials</div></div></div>`,'card');
const BARS=[['Claude Code','claudecode',16581,34.29],['OpenCode','opencode',7025,34.9],['mini-SWE-agent',null,829,35.4]];
const BC=add(`<div class="card bars"><div class="bt">TOKENS SENT BEFORE ANY WORK</div>${BARS.map(([n,l],i)=>`<div class="brw" id="bw${i}"><div class="t">${l?`<img src="as/${l}.svg">`:'<div class="m">m</div>'}${n}<span id="bn${i}">0</span></div><div class="tk"><div id="bf${i}" style="width:0%"></div></div></div>`).join('')}</div>`,'card');
const EQ=add(`<div class="chip k">Pass rate: about the same</div>`,'card');
const H6=add(`<div class="card hero"><b>up to 3x</b><span>the cost per task, same model</span></div>`,'card');
const FG=add(`<div class="card fg"><img src="as/fig1a.png"></div>`,'card');
const FGS=add(`<div class="src">Fig. 1a \u00b7 github.com/YangzeLiu/what-does-a-harness-buy</div>`);
const PR=add(`<div class="card pr"><em>VB</em><span>VentureBeat, Oct 23: a coding agent\u2019s harness can triple its cost without making it more accurate</span></div>`,'card');
// S7 all harnesses
const HL=[['claudecode','Claude Code',42.70],['codex','Codex',43.55],['opencode','OpenCode',44.25],['deepseek','DeepSeek Harness',45.0]].map(([l,n,a])=>[add(`<div class="card hl"><img src="as/${l}.svg"><b>${n}</b></div>`,'card'),a]);
const ALLH=add(`<div class="chip k">All harnesses</div>`,'card');
// S8 check both
const LB8=add(`<div class="lab"><span class="n">BEFORE YOU PICK</span><span class="t">Picking an AI agent?</span></div>`,'lab');
const CK=[['The model',48.0],['The harness',49.3]].map(([n,a])=>[add(`<div class="card ckr"><span>${n}</span><i>\u2713</i></div>`,'card'),a]);
// S9 end
const QQ=add(`<div class="card qq"><b>\u201cjust use a better model\u201d</b><s id="strk"></s></div>`,'card');
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const CAPS=[
[0.25,1.36,[['s','Claude is'],['b','the *model.@0.8']]],
[1.64,3.15,[['s','Claude Code is'],['b','the *harness.@2.5']]],
[3.40,6.51,[['s','And the harness decides'],['m','how much your AI agent@4.9'],['p','costs.@6.0']]],
[7.07,8.64,[['s','A model on its own'],['m','can\u2019t do *anything.@7.9']]],
[8.94,11.60,[['m','Text goes in,@8.94'],['m','text comes *out.@9.98'],['p','Then it stops.@10.98']]],
[12.14,14.02,[['s','The harness is'],['m','*everything around it.@13.0']]],
[14.42,16.95,[['m','It builds the *context,@14.42'],['s','hands the model tools,@15.79']]],
[17.10,19.21,[['m','runs them,@17.10'],['s','and feeds the results *back.@17.80']]],
[19.93,21.55,[['s','Claude Code\u2019s docs'],['m','call it a *loop.@20.9']]],
[21.88,24.25,[['m','Gather context.@21.88'],['m','Take *action.@22.85'],['p','Verify.@23.80']]],
[24.76,26.95,[['s','It also decides'],['m','what the agent can *touch.@25.9']]],
[27.25,28.59,[['m','Ask *first,@27.25'],['p','or just run.@27.9']]],
[29.39,30.37,[['m','Here\u2019s why that'],['b','*matters.@29.9']]],
[30.60,33.93,[['s','A Shandong University study'],['m','ran the *same *models@32.2'],['s','through@33.4']]],
[34.29,35.95,[['m','Claude Code,@34.29 OpenCode,@34.9'],['s','and a third harness.@35.3']]],
[36.37,38.94,[['m','Same pass rate.@36.37'],['b','Up to *3x@37.41'],['s','the cost.@38.4']]],
[39.40,42.01,[['m','Same brain.@39.40'],['m','Different harness.@40.46'],['b','Different *bill.@41.53']]],
[42.70,46.13,[['m','Claude Code,@42.70 Codex,@43.55'],['m','OpenCode,@44.25 DeepSeek *Harness.@45.0']]],
[46.39,47.20,[['b','All *harnesses.']]],
[47.40,50.31,[['s','So when you pick an AI agent,'],['m','check the *harness *too.@49.2']]],
[50.82,53.65,[['s','Save this for the next time'],['s','someone says,@52.0'],['m','just use a *better *model.@52.6']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.35+0.65*eo3(prog(t,11.9,0.5))*(1-eo3(prog(t,24.4,0.5)));
  setT(MC,popV(t,0.2,6.6,300,560));setT(MT,labV(t,0.5,6.6,300,770));setT(HC,popV(t,1.6,6.6,780,560));setT(HT,labV(t,1.9,6.6,780,770));setT(PRICE,popV(t,4.6,6.6,780,900));
  setT(MID,popV(t,6.95,11.7,540,560));setT(BI,popV(t,8.9,11.7,205,560));setT(A1,popV(t,9.0,11.7,375,560));setT(A2,popV(t,9.95,11.7,705,560));setT(BO,popV(t,9.95,11.7,870,560));
  setT(STOP,popV(t,10.95,11.7,540,780));setT(DQ1,cardV(t,7.6,11.7,960));
  setT(HUB,popV(t,12.1,19.4,540,620));HP.forEach(([n,b,a,x,y],i)=>{const e=HCS[i];setT(e,popV(t,a-0.05,19.4,x,y));e.style.borderColor=(t>=a&&(i===3||t<HP[i+1][2]))?'#C026D3':'#E8E8EE'});
  setT(DQ2,cardV(t,12.3,19.4,1010));
  setT(LB4,labV(t,19.7,24.4,540,290));const rv=eo3(prog(t,19.8,0.5))*(1-eo3(prog(t,24.4,0.25)));setT(RING,{x:540,y:700,o:rv,s:0.9+0.1*rv,r:t*6});setT(LC,{x:540,y:700,o:rv});
  const ang=-Math.PI/2+(t-21.88)*(2*Math.PI/2.85);setT(DOT,{x:540+250*Math.cos(ang),y:700+250*Math.sin(ang),o:t>=21.6?rv:0});
  ND.forEach(([e,a,x,y],i)=>{setT(e,popV(t,20.2+i*0.15,24.4,x,y));e.style.borderColor=(t>=a-0.05&&(i===2||t<ND[i+1][1]-0.05))?'#C026D3':'#E8E8EE'});
  setT(SRC4,{x:540,y:1040,o:eo3(prog(t,21.0,0.4))*(1-eo3(prog(t,24.4,0.25)))});
  setT(LB5,labV(t,24.65,28.9,540,290));setT(CC,cardV(t,24.8,28.9,620));
  const presses=[25.2,25.8,26.4,27.0];let m=0;presses.forEach(p=>{if(t>=p)m++});let cur=m%4;if(t>=27.25)cur=1;if(t>=27.9)cur=0;
  MODES.forEach((_,i)=>document.getElementById('mr'+i).classList.toggle('on',i===cur&&t>=24.9));
  const kv=labV(t,25.0,28.9,540,960);const pr=presses.some(p=>t>=p&&t<p+0.16);setT(KC,{...kv,s:pr?0.96:1});
  setT(LB6,labV(t,29.2,39.0,540,290));setT(PP,cardV(t,30.6,34.1,640));
  [[5,'p1',31.0],[3,'p2',31.2],[8032,'p3',31.4]].forEach(([v,id,a])=>document.getElementById(id).textContent=fmt(v*eo3(prog(t,a,1.0))));
  setT(BC,cardV(t,34.2,39.0,590));BARS.forEach(([n,l,v,a],i)=>{const p=eo3(prog(t,a,0.9));document.getElementById('bn'+i).textContent=fmt(v*p);document.getElementById('bf'+i).style.width=(100*v/16581*p)+'%';document.getElementById('bw'+i).style.opacity=t>=a-0.1?1:0.25});
  setT(EQ,popV(t,36.35,39.0,540,870));setT(H6,cardV(t,37.4,39.0,1010));
  setT(FG,cardV(t,39.15,42.25,610));setT(FGS,{x:540,y:950,o:eo3(prog(t,39.5,0.4))*(1-eo3(prog(t,42.25,0.25)))});setT(PR,cardV(t,40.4,42.25,1050));
  HL.forEach(([e,a],i)=>setT(e,popV(t,a-0.05,47.1,i%2?780:300,470+Math.floor(i/2)*260)));setT(ALLH,popV(t,46.35,47.1,540,1010));
  setT(LB8,labV(t,47.35,50.4,540,330));CK.forEach(([e,a],i)=>{setT(e,cardV(t,47.6+i*0.2,50.4,600+i*200));e.classList.toggle('on',t>=a)});
  setT(QQ,cardV(t,50.7,DUR+1,560));document.getElementById('strk').style.width=(780*eo3(prog(t,53.3,0.45)))+'px';
  setT(END,{x:540,y:860+(1-eo5(prog(t,51.4,0.45)))*30,o:eo3(prog(t,51.4,0.3))});
}
