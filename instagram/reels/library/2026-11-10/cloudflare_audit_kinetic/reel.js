// F11 kinetic, light: Cloudflare security-audit skill (read Nov 9, 2026). Voice: Puck take 42.8s + CTA v2 spliced at 39.71 (43.0s).
const DUR=43.0, STAR_SRC='as/cloudflare.svg';
const SCN=[0,4.1,7.35,11.15,20.6,25.8,30.25,35.2,39.45];
const HK=add(`<div class="card blog"><div class="bh"><img src="as/cloudflare.svg"><span>The Cloudflare Blog</span><i>Jun 18, 2026</i></div><b>Build your own vulnerability harness</b><span class="by">Dan Jones, Alexandra Godoi, Grant Bourzikas</span>
<div class="bt"><div><em id="bt1">0</em>line skill</div><div><em id="bt2">0</em>repos, ~6 weeks</div><div><em id="bt3">0</em>findings</div></div></div>`,'card');
const FC=add(`<div class="fchip">security-audit / SKILL.md</div>`,'card');
const HO=[['Claude Code','claudecode'],['Codex','codex'],['OpenCode','opencode']].map(([n,f])=>add(`<div class="card host"><img src="as/${f}.svg"><b>${n}</b></div>`,'card'));
const AR=add(`<div class="arrow">&darr;</div>`,'prop');
const AU=add(`<div class="card aud"><span style="font-size:60px">&#128737;</span>Security auditor</div>`,'card');
const SRC2=add(`<div class="src">Any coding agent with tools + sub-agents, per the README</div>`);
const RP=add(`<div class="card repo"><div class="rh"><img class="cl" src="as/cloudflare.svg"><span><span class="o">cloudflare /</span> security-audit-skill</span></div>
<div class="rd">A coding-agent skill that turns your agent into a security auditor.</div>
<div class="rs"><div class="tile hi"><small>&#9733; Stars</small><b id="stars">0</b></div><div class="tile"><small>Forks</small><b>4,370</b></div><div class="tile"><small>License</small><b>MIT</b></div></div>
<div class="rf">created Jun 18, 2026 \u00b7 read Nov 9, 2026</div></div>`,'card');
const LB4=add(`<div class="lab"><span class="n">THE 6 PHASES, FROM THE README</span><span class="t">A real audit</span></div>`,'lab');
const PH=[['1','Reconnaissance','map the code',14.39],['2','Hunting','hunt for bugs',15.25],['3','Validation','try to disprove it',16.0],['4','Structured output','findings.json',17.6],['5','Verification','fresh agents check',18.77],['6','Reporting','REPORT.md',19.7]];
const PC=PH.map(([n,b,s])=>add(`<div class="card ph"><em>PHASE ${n}</em><b>${b}</b><span>${s}</span></div>`,'card'));
const AG1=add(`<div class="card ag"><div class="ic" style="background:#6D28D9">A</div><b>finds the bug</b></div>`,'card');
const AG2=add(`<div class="card ag"><div class="ic" style="background:#EA580C">B</div><b>checks it</b></div>`,'card');
const QT=add(`<div class="card qt"><q>\u201cThe agent that checks a finding is <i>never</i> the agent that found it.\u201d</q><span>Design principles, security-audit README</span></div>`,'card');
const LB6=add(`<div class="lab"><span class="n">EVERY FINDING GETS A VERDICT</span><span class="t">findings.json</span></div>`,'lab');
const VD=[['confirmed','v1',27.6],['needs_validation','v2',28.35],['rejected','v3',29.15]].map(([n,c,a])=>[add(`<div class="vd ${c}">${n}</div>`,'card'),a]);
const LB7=add(`<div class="lab"><span class="n">IN CLOUDFLARE\u2019S TEST RUNS</span><span class="t">Run it more than once</span></div>`,'lab');
const BR=add(`<div class="card bars"><div class="br"><div class="bl">One run<span>about half</span></div><div class="tr2"><div class="fl" id="f1" style="width:0%"></div></div></div>
<div class="br"><div class="bl">Repeated runs<span>all found</span></div><div class="tr2"><div class="fl g" id="f2" style="width:0%"></div></div></div></div>`,'card');
const SRC7=add(`<div class="src">\u201ca single run found roughly half\u201d \u00b7 security-audit README</div>`);
const LB8=add(`<div class="lab"><span class="n">INSTALL, ONE LINE</span><span class="t">Then just ask</span></div>`,'lab');
const CM=add(`<div class="card cmd"><pre><b>npx skills add</b> \\
  https://github.com/cloudflare/security-audit-skill \\
  --skill security-audit</pre></div>`,'card');
const AS=add(`<div class="card term" style="width:920px"><div class="tr" style="height:130px;border:0"><div class="c"><em>&gt;</em><span id="ty0"></span></div></div></div>`,'card');
const STS=add(`<div class="sts"><div class="card st"><b id="s1">0</b><span>repos audited in ~6 weeks</span></div><div class="card st"><b id="s2">0</b><span>findings across 145 repos</span></div></div>`,'card');
const SRCB=add(`<div class="src">blog.cloudflare.com \u00b7 June 18, 2026</div>`);
const FACE=add(`<div class="face"><img src="as/face.png"></div>`,'prop');
const NAME=add(`<div style="font:800 64px IT;letter-spacing:-.035em;white-space:nowrap">Shadab Shams</div>`,'lab');
const HAND=add(`<div style="font:600 38px JB;color:#6B6B76;white-space:nowrap">@shadabdoai</div>`,'lab');
const CAPS=[
[0.05,3.92,[['s','Cloudflare *open-sourced'],['s','the skill behind its own@1.9'],['m','bug-hunting system.@2.9']]],
[4.24,6.93,[['s','It turns your coding agent'],['m','into a *security *auditor.@5.6']]],
[7.56,10.86,[['b','*66,000@7.56'],['s','GitHub stars.@8.7'],['p','MIT license.@10.03']]],
[11.39,13.80,[['s','It runs a real audit,'],['m','in *six *phases.@12.9']]],
[14.39,16.9,[['m','Map the code.@14.39'],['s','Hunt for bugs.@15.25'],['s','Try to disprove every finding.@16.0']]],
[17.6,20.38,[['s','Write it all down.@17.6'],['s','Verify it again.@18.77'],['m','Then *report.@19.7']]],
[20.84,22.21,[['m','And here\u2019s the'],['b','best rule in it.@21.4']]],
[22.58,25.48,[['s','The agent that checks a bug is'],['b','*never@24.0'],['s','the agent that found it.@24.4']]],
[26.03,29.73,[['s','Every finding ends up'],['m','confirmed,@27.6 needs validation,@28.35'],['m','or rejected.@29.15']]],
[30.51,31.28,[['b','Run it *more *than *once.']]],
[31.59,34.41,[['s','In Cloudflare\u2019s tests, one run found'],['m','only about *half@33.4'],['m','the bugs.@33.9']]],
[35.50,36.54,[['s','Install it with'],['m','one line.@36.0']]],
[36.83,38.98,[['s','Then just say,'],['m','security audit@37.68'],['m','this *codebase.@38.4']]],
[39.90,41.95,[['s','Save this, and run it'],['m','before your *next *launch.@40.9']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.35+0.65*eo3(prog(t,11.2,0.5))*(1-eo3(prog(t,20.5,0.5)));
  setT(HK,cardV(t,0.05,4.0,600));setT(FC,popV(t,1.6,4.0,540,935));
  [[450,'bt1',0.6,'~'],[128,'bt2',0.8,''],[13841,'bt3',1.0,'']].forEach(([v,id,a,p])=>document.getElementById(id).textContent=p+fmt(v*eo3(prog(t,a,1.0))));
  HO.forEach((e,i)=>setT(e,popV(t,4.25+i*0.2,7.25,540+(i-1)*240,480)));
  setT(AR,popV(t,5.3,7.25,540,680));setT(AU,cardV(t,5.55,7.25,850));setT(SRC2,{x:540,y:980,o:eo3(prog(t,5.9,0.4))*(1-eo3(prog(t,7.25,0.25)))});
  setT(RP,cardV(t,7.45,11.05,640));document.getElementById('stars').textContent=fmt(66945*eo3(prog(t,7.6,1.6)));
  setT(LB4,labV(t,11.3,20.5,540,330));
  PC.forEach((e,i)=>{const x=i%2?780:300,y=520+Math.floor(i/2)*205;setT(e,popV(t,11.5+i*0.12,20.5,x,y));const a=PH[i][3];const on=t>=a-0.05;
    e.style.borderColor=on&&(i===5||t<PH[i+1][3]-0.05)?'#C026D3':'#E8E8EE';e.style.opacity=(on?1:0.45)*parseFloat(e.style.opacity||1)});
  setT(AG1,popV(t,22.6,25.7,300,470));setT(AG2,popV(t,23.2,25.7,780,470));setT(QT,cardV(t,23.9,25.7,800));
  setT(LB6,labV(t,26.0,30.15,540,330));VD.forEach(([e,a],i)=>setT(e,popV(t,a-0.05,30.15,540,540+i*150)));
  setT(LB7,labV(t,30.4,35.1,540,330));setT(BR,cardV(t,30.6,35.1,640));
  document.getElementById('f1').style.width=(50*eo3(prog(t,32.4,1.0)))+'%';document.getElementById('f2').style.width=(100*eo3(prog(t,31.9,1.0)))+'%';
  setT(STS,cardV(t,32.0,35.1,990));document.getElementById('s1').textContent=fmt(128*eo3(prog(t,32.1,1.0)));document.getElementById('s2').textContent=fmt(13841*eo3(prog(t,32.3,1.2)));
  setT(SRCB,{x:540,y:1105,o:eo3(prog(t,32.6,0.4))*(1-eo3(prog(t,35.1,0.25)))});
  setT(SRC7,{x:540,y:860,o:eo3(prog(t,33.0,0.4))*(1-eo3(prog(t,35.1,0.25)))});
  setT(LB8,labV(t,35.3,39.35,540,330));setT(CM,cardV(t,35.5,39.35,580));setT(AS,cardV(t,36.9,39.35,830));
  const c='security audit this codebase',a=37.6;const n=Math.round(c.length*clamp((t-a)/1.2));document.getElementById('ty0').textContent=c.slice(0,n)+(t>=a&&n<c.length&&Math.floor(t*6)%2?'\u258C':'');
  const fi=prog(t,39.5,0.6);setT(FACE,{x:540,y:600,s:0.6+0.4*spring(fi),o:eo3(prog(t,39.5,0.25))});
  setT(NAME,{x:540,y:850+(1-eo5(prog(t,39.8,0.4)))*30,o:eo3(prog(t,39.8,0.3))});
  setT(HAND,{x:540,y:925+(1-eo5(prog(t,39.95,0.4)))*30,o:eo3(prog(t,39.95,0.3))});
}
