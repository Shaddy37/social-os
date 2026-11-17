// Reel 54 KINETIC: Craft Anything (storytold/craft-anything). Facts: README + GitHub API, read Nov 16, 2026 (34,431 stars, 6,948 forks, created Oct 31, 2026, MIT or Apache-2.0).
const DUR=45, STAR_SRC='as/raven.png';
const SCN=[0,9.8,15.2,16.6,20.15,23.35,27.4,30.25,37.3,42.1];
const WH=(t,ic='as/raven.png')=>`<div class="ch"><span class="dt"><b style="background:#FF5F57"></b><b style="background:#FEBC2E"></b><b style="background:#28C840"></b></span><img src="${ic}" style="border-radius:8px">${t}</div>`;
const hide=(t,a,b)=>t<a||t>=b;
const typ=(id,s,t,a,d)=>{document.getElementById(id).textContent=s.slice(0,Math.round(s.length*clamp((t-a)/d)))};
const dots=(i)=>`<div class="dots">${[0,1,2,3].map(j=>`<i class="${j<=i?'on':''}"></i>`).join('')}</div>`;
// headers
const HDS=[['FREE · OPEN SOURCE','Any app. Your version.'],['STORYTOLD / CRAFT-ANYTHING','Craft Anything'],['HOW IT WORKS','4 steps'],['STEP 1/4','Study',0],['STEP 2/4','Build',1],['STEP 3/4','Check',2],['STEP 4/4','Ready',3],['UNDER THE HOOD','320 tools'],['THE ONE RULE','Clean room mode'],['BEFORE YOU SCROLL','Save this']];
const HD=HDS.map(([n,t,d])=>add(`<div class="lab hd"><span class="n">${n}</span><span class="t">${t}</span>${d!==undefined?dots(d):''}</div>`,'lab'));
// S0 hook
const TG=[['t_web',1.55],['t_app',2.15],['t_game',2.65]].map(([i,a])=>({e:add(`<div class="rt"><img src="as/${i}.png" style="width:660px"><div class="gl"></div></div>`,'card'),a}));
const ARW0=add(`<div class="arw">↓</div>`);
const YV=add(`<div class="card yv"><img src="as/raven.png"><div><b>Your version</b><small>BUILT BY AI · CHECKED</small></div></div>`,'card');
const HERO0=add(`<div class="card hero"><b id="sc0">0</b><span>GITHUB STARS</span></div>`,'card');
const CAL=add(`<div class="card cal">OCT 31 <em>→</em> NOV 16</div>`,'card');
const D16=add(`<div class="chip v">16 days</div>`,'card');
// S1 repo + make
const RAV=add(`<img src="as/raven.png" style="width:260px;height:260px;border-radius:60px;box-shadow:0 30px 60px rgba(30,60,160,.3)">`);
const REPO=add(`<div class="card repo"><div class="top"><img src="as/artcraft.png"><div class="nm">storytold /<b>craft-anything</b></div></div><div class="ds">See how any website, app or game works, then have AI build your own version.</div><div class="st"><div><em id="rs">0</em>stars</div><div><em>6,948</em>forks</div><div><em>Free</em>MIT / Apache-2.0</div></div></div>`,'card');
const C_OS=add(`<div class="chip lg2"><img src="as/logo_github.svg">Open source</div>`,'card');const C_RS=add(`<div class="chip lg2"><img src="as/logo_rust.svg">Pure Rust</div>`,'card');
const MAKE=add(`<div class="card fg2" style="width:660px"><img src="as/make.png"><div class="bxx" id="bxU" style="left:28%;top:41%;width:18%;height:6%"></div><div class="ring" id="rgS" style="left:81.5%;top:81%;width:8.5%;height:7%"></div></div>`,'card');
const MKS=add(`<div class="src">github.com/storytold/craft-anything · real app screenshot</div>`);
const TY=add(`<div class="card typ"><div class="r"><span>LINK</span><b id="t1" style="font-weight:600"></b></div><div class="r"><span>WANT</span><b id="t2" style="font-weight:600"></b></div><div class="bt"><div class="go" id="go">Start ▸</div></div></div>`,'card');
// S2 four steps
const ST=[['🔍','Study'],['🛠️','Build'],['✅','Check'],['🚀','Ready']].map(([i,b],k)=>add(`<div class="card step"><em>STEP</em><span class="nb">0${k+1}</span><b>${b}</b></div>`,'card'));
const SA=[0,1,2].map(()=>add(`<div class="arw" style="font-size:48px">→</div>`));
// S3 study: 3 devices + scan
const DV=[['dPh',150,290],['dTb',300,400],['dDk',480,320]].map(([id,w,h])=>add(`<div><div class="dev" id="${id}" style="width:${w}px;height:${h}px"><div class="pg"><b class="h" style="height:${h*.12}px"></b><b style="height:${h*.22}px"></b><b style="height:${h*.08}px;width:70%"></b><b style="height:${h*.08}px;width:85%"></b><b style="height:${h*.16}px"></b></div><div class="scan" id="${id}s"></div></div><div class="dl" style="text-align:center;margin-top:14px">${id==='dPh'?'PHONE':id==='dTb'?'TABLET':'DESKTOP'}</div></div>`));
const DSC=add(`<div class="card fg2" style="width:900px"><img src="as/desc.png"></div>`,'card');
// S4 build
const BLD=add(`<div class="card win">${WH('claude · new project','as/claude.png')}<div class="ln2"><span class="pm">&gt;</span><span id="bq"></span><span class="cur" id="bc"></span></div>${['app/index.html','app/styles.css','app/main.js','checks/'].map((n,k)=>`<div class="fr" id="bf${k}">${n}<span class="nw">NEW</span></div>`).join('')}</div>`,'card');
// S5 check: real project screen
const CHK=add(`<div class="card fg2" style="width:900px"><img src="as/website.png"><div class="bxx" id="bxC" style="left:80.5%;top:22%;width:17.5%;height:33%"></div><div class="bxx" id="bxD" style="left:7.5%;top:11%;width:47%;height:10%"></div></div>`,'card');
const CKS=add(`<div class="src">real project page · how alike, what doesn't match yet</div>`);
// S6 ready
const RDY=add(`<div class="card fg2" style="width:800px"><img src="as/game.png"><div class="ring" id="rgP" style="left:57%;top:12.5%;width:14.5%;height:6%"></div></div>`,'card');
const RC=[['Open it',28.15],['Play it',28.66],['Ask for changes',29.1]].map(([l,a])=>({e:add(`<div class="chip">${l}</div>`,'card'),a}));
// S7 320 tools
const H320=add(`<div class="card hero"><b id="n320">0</b><span>TOOLS · EACH ONE A CLI + MCP TOOL</span></div>`,'card');
const T7=add(`<div class="card win">${WH('~/craft')}<div class="ln2"><span class="pm">$</span><span id="t7"></span></div><div class="fr" id="t7o" style="color:#16A34A;font-weight:700">✓ serving 320 tools over MCP</div></div>`,'card');
const AGS=[['as/claude.png','Claude Code'],['as/logo_githubcopilot.svg','Copilot CLI'],['as/logo_googlegemini.svg','Gemini CLI']].map(([i,l])=>add(`<div class="chip lg2"><img src="${i}">${l}</div>`,'card'));
// S8 clean room
const CR=add(`<div class="rt"><img src="as/m_clean.png" style="width:920px"><div class="gl"></div></div>`,'card');const DP=add(`<div class="rt"><img src="as/m_deep.png" style="width:920px"><div class="xs"></div></div>`,'card');
const RD1=add(`<div class="card rd ok"><i>✓</i><b>What a visitor can see</b></div>`,'card');
const RD2=add(`<div class="card rd no"><i>✕</i><b>Its code, files, page source<s id="rds"></s></b></div>`,'card');
const CLN=add(`<div class="card fg2" style="width:880px"><img src="as/clean.png"></div>`,'card');
// S9 CTA
const BW=add(`<div class="card bw"><div class="ch" style="height:72px;display:flex;align-items:center;gap:14px;padding:0 30px;border-bottom:2px solid #EFEFF3;background:#FBFBFC;font:700 26px JB;color:#3A3A44"><span style="display:flex;gap:10px"><b style="width:16px;height:16px;border-radius:50%;display:block;background:#FF5F57"></b><b style="width:16px;height:16px;border-radius:50%;display:block;background:#FEBC2E"></b><b style="width:16px;height:16px;border-radius:50%;display:block;background:#28C840"></b></span>your next build</div><div class="url" id="url"></div><div class="bd"><img src="as/raven.png"><b>The site you<br>wish you'd built.</b></div></div>`,'card');
const STP=add(`<div class="stamp">SAVE THIS</div>`,'card');
const CAPS=[
[0.25,3.05,[['s','This free tool studies any'],['m','*website, *app@2.15 or *game,@2.65']]],
[3.05,5.4,[['s','and then AI builds you'],['b','your *own version.@4.4']]],
[5.4,9.7,[['m','*34,000 GitHub stars@5.6'],['p','in 16 days.@7.7']]],
[9.8,12.6,[["s","It's called"],['b','*Craft Anything.@10.3'],['s','Open source, pure Rust.@11.3']]],
[12.6,15.15,[['s','Paste a link,@12.7'],['s','say what you want,@13.5'],['m','press *Start.@14.3']]],
[15.15,16.6,[['s','Then it works in'],['b','*4 steps.@15.9']]],
[16.6,20.1,[['b','*Study.@16.7'],['s','It inspects every page@17.6'],['s','at every screen width.@18.9']]],
[20.1,23.3,[['b','*Build.@20.2'],['s','Claude Code writes@21.2'],['m','a brand new project.@22.0']]],
[23.3,27.35,[['b','*Check.@23.4'],['s','It compares your build@24.0'],['m',"and lists what *doesn't *match.@25.7"]]],
[27.35,30.2,[['b','*Ready.@27.45'],['s','Open it, play it,@28.1'],['m','or ask for changes.@29.0']]],
[30.2,34.05,[['s','Under the hood?'],['b','*320 tools.@31.4']]],
[34.05,37.2,[['s','Every one is also'],['m','an *MCP tool@34.5'],['s','your agent can drive.@35.3']]],
[37.3,40.0,[['s','Keep it on'],['b','*Clean room.@37.8'],['s','It never reads the code,@38.7']]],
[40.0,42.0,[['m','only what a *visitor sees.@40.1']]],
[42.1,44.6,[['b','*Save this'],['s',"for the next site you wish you'd built.@42.6"]]]];
function scenes(t){
  HD.forEach((e,i)=>setT(e,labV(t,i?SCN[i]:-0.4,i<SCN.length-1?SCN[i+1]-0.05:DUR+1,540,290)));
  // S0
  TG.forEach(({e,a},i)=>{const Y=[500,700,900][i];const v=popV(t,i===0?-0.25:a-0.3,3.1,540,Y);if(t>=3.1){const p=eio(prog(t,3.1,0.45));v.y=lerp(Y,700,p);v.s*=1-0.6*p;v.o=1-p}setT(e,v);e.querySelector('.gl').style.opacity=(t>=a&&t<3.1)?eo3(prog(t,a,0.2)):0});
  setT(ARW0,{x:540,y:850,o:0});
  {const v=popV(t,3.35,5.35,540,700);if(t>=4.4&&t<4.9)v.s*=1+0.06*Math.sin((t-4.4)*Math.PI/0.5);setT(YV,v)}
  setT(HERO0,popV(t,5.45,9.7,540,640));document.getElementById('sc0').textContent=fmt(34431*eo3(clamp((t-5.55)/1.3)));
  setT(CAL,popV(t,7.4,9.7,540,860));setT(D16,popV(t,7.75,9.7,540,1000));
  // S1
  {const v=popV(t,9.85,12.55,540,620);if(t>=10.3){const p=eio(prog(t,10.3,0.45));v.y=lerp(620,470,p);v.s*=1-0.55*p;v.o*=1-p}setT(RAV,v)}
  setT(REPO,cardV(t,10.35,12.55,690));document.getElementById('rs').textContent=fmt(34431*eo3(clamp((t-10.5)/1.0)));
  setT(C_OS,popV(t,11.2,12.55,330,960));setT(C_RS,popV(t,11.85,12.55,760,960));
  setT(MAKE,cardV(t,12.6,15.1,610));{const b=document.getElementById('bxU');b.style.transform=`scaleX(${eio(prog(t,12.75,0.35))})`;}
  {const r=document.getElementById('rgS');const p=prog(t,14.3,0.6);r.style.opacity=t>=14.3?1-p:0;r.style.transform=`scale(${1+p*0.8})`;}
  setT(MKS,{x:540,y:330+620,o:0});
  setT(TY,cardV(t,12.75,15.1,985));typ('t1','https://example.com',t,12.8,0.5);typ('t2','Recreate this website',t,13.5,0.55);document.getElementById('go').classList.toggle('dn',t>=14.42&&t<14.6);
  // MKS sits under MAKE card
  // S2
  ST.forEach((e,i)=>{const v=popV(t,15.25+i*0.15,16.55,[150,410,670,930][i],650);if(t>=15.9&&t<16.4)v.s*=1+0.05*Math.sin((t-15.9)*Math.PI/0.5);setT(e,v)});
  SA.forEach((e,i)=>setT(e,{x:[280,540,800][i],y:650,o:eo3(prog(t,15.35+i*0.15,0.2))*(1-eo3(prog(t,16.55,0.2)))}));
  // S3
  DV.forEach((e,i)=>{const v=popV(t,16.7+i*0.12,20.1,[125,395,790][i],[640,600,610][i]);setT(e,v);const sc=document.getElementById(['dPh','dTb','dDk'][i]+'s');const H=[290,400,320][i];sc.style.top=(((t-17.6+i*0.3)*0.9%1+1)%1*H)+'px';sc.style.opacity=t>17.5?1:0});
  setT(DSC,{x:540,y:-900,o:0});
  // S4
  setT(BLD,cardV(t,20.2,23.3,680));typ('bq',' Recreate this website',t,20.3,0.55);document.getElementById('bc').style.opacity=Math.floor(t*3)%2?0:1;
  for(let k=0;k<4;k++){const f=document.getElementById('bf'+k);const p=eo3(prog(t,21.2+k*0.3,0.25));f.style.height=(88*p)+'px';f.style.opacity=p;f.style.borderBottomWidth=p>0.02?'2px':'0'}
  // S5
  setT(CHK,cardV(t,23.4,27.35,660));document.getElementById('bxC').style.transform=`scaleX(${eio(prog(t,24.1,0.4))})`;document.getElementById('bxD').style.transform=`scaleX(${eio(prog(t,25.7,0.4))})`;
  setT(CKS,{x:540,y:985,o:eo3(prog(t,23.7,0.3))*(1-eo3(prog(t,27.35,0.2)))});
  // S6
  setT(RDY,cardV(t,27.45,30.2,640));{const r=document.getElementById('rgP');const p=prog(t,28.66,0.6);r.style.opacity=t>=28.66?1-p:0;r.style.transform=`scale(${1+p*0.6})`;}
  RC.forEach(({e,a},i)=>setT(e,popV(t,a-0.1,30.2,[230,540,830][i]+(i==2?-10:0),[1000,1000,1000][i])));
  RC[0].e.style.display='flex';
  // S7
  {const v=popV(t,30.3,37.2,540,600);setT(H320,v);document.getElementById('n320').textContent=fmt(320*eo3(clamp((t-31.35)/0.9)))}
  setT(T7,cardV(t,32.8,37.2,840));typ('t7',' craft-anything-cli mcp',t,32.9,0.7);document.getElementById('t7o').style.opacity=eo3(prog(t,33.8,0.25));
  
  // 4 chips in 2 rows
  {const pos=[[540,1030],[320,1115],[760,1115]];AGS.forEach((e,i)=>{const v=popV(t,35.3+i*0.12,37.2,pos[i][0],pos[i][1]);setT(e,v)})}
  // S8
  {const v=popV(t,37.35,42.05,540,540);if(t>=40.1&&t<40.6)v.s*=1+0.05*Math.sin((t-40.1)*Math.PI/0.5);setT(CR,v);CR.querySelector('.gl').style.opacity=eo3(prog(t,37.8,0.25));}
  {const v=popV(t,38.6,42.05,540,770);v.o*=t>=39.3?1-0.45*eo3(prog(t,39.3,0.3)):1;setT(DP,v);DP.querySelector('.xs').style.transform=`scaleX(${eio(prog(t,39.3,0.4))})`;}
  setT(RD2,{x:540,y:-900,o:0});
  setT(RD1,cardV(t,40.05,42.05,985));
  setT(CLN,{x:540,y:-900,o:0});
  // S9
  setT(BW,cardV(t,42.15,DUR+1,700));typ('url','yoursite.com',t,42.4,0.6);
  {const v=popV(t,43.0,DUR+1,720,960);v.r=-8;if(t>=43.0&&t<43.25)v.s*=1.5-2*(t-43.0);setT(STP,v)}
}
