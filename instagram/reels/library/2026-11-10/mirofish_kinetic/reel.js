// MiroFish (Nov 9, 2026) Kinetic reel on Shadab's own voice (cleaned take, 52.15 s). Made fresh, not from a template.
// Real: MiroFish UI screenshots s1-s6 (github.com/666ghj/MiroFish README), logo, 666ghj avatar (GitHub id 110395318),
// 84,956 stars (read Nov 9, 2026), AGPL-3.0, .env keys + "fewer than 40 rounds" quote (README), 30M yuan / ~$4.1M (Dealroom, Gerald Chen blog).
// Drawn (labelled SIMULATED): hook reactions, the two platform mockups.
const DUR=53.2, STAR_SRC='as/mfish.png';
const SCN=[0,3.3,8.0,12.1,17.6,22.6,25.4,31.2,34.7,36.6,42.5,46.0,48.6];
const AV=['#6D28D9','#C026D3','#EA580C','#2563EB','#0EA5E9','#16A34A'];
// S0 HOOK: real graph already zooming on frame 0, launch post sits on it, simulated replies pop, nodes ping
const GW=add(`<div class="gw"><img id="g6" src="as/s6.jpg">${M.pings('pg',[[300,250],[640,180],[760,430],[220,520],[520,600],[860,250],[420,120]])}</div>`);
const POST=add(`<div class="card post"><div class="ph"><b></b>your launch post</div><p>We launch tomorrow.<br>Thoughts?</p></div>`,'lab');
const RX=[['rx p','Instant buy',-0.3,280,300],['rx n','Too expensive',0.8,800,330],['rx','Does it work offline?',1.3,330,900],['rx p','Finally!',1.8,820,920]].map(([c,s,a,x,y])=>[add(`<div class="${c}">${s}</div>`),a,x,y]);
const D0=add(`<div class="tagd">SIMULATED REPLIES</div>`,'lab');
// S1 creator + investor
const WHO=add(`<div class="card who"><img src="as/ghj.png"><div><b>Guo Hangjiang</b><span>github.com/666ghj \u00b7 student</span></div></div>`,'card');
const TEN=add(`<div class="chip v">built in 10 days, with AI coding tools</div>`,'card');
const INV=add(`<div class="card inv"><small>SHANDA FOUNDER CHEN TIANQIAO</small><div class="amt">\u00a530M</div><p>about $4.1M, within 24 hours of the demo</p></div>`,'card');
const SRC1=add(`<div class="src">Dealroom \u00b7 Gerald Chen blog</div>`);
// S2 logo + stars
const LOGO=add(`<div class="card logo"><img src="as/logo.jpg"></div>`,'card');
const FLW=add(`<div class="flw">${M.flap('fl',6)}<span class="l">GitHub stars \u00b7 read Nov 9, 2026</span></div>`,'card');
const REPO=add(`<div class="repo"><img src="as/ghj.png"><div>666ghj/MiroFish<small>AGPL-3.0 \u00b7 open source</small></div></div>`,'card');
// S3 upload screen + seed files
const BW1=add(M.browser('b1','as/s1.jpg','localhost:3000 \u00b7 MiroFish',960,560),'card');
const FILES=[['news-story.pdf',12.9,300,520],['report.pdf',15.75,740,560],['launch-post.md',16.45,520,700]].map(([n,a,x,y])=>[add(`<div class="file"><i></i>${n}</div>`),a,x,y]);
const SRC3=add(`<div class="src">MiroFish upload screen \u00b7 README</div>`);
// S4 the fake internet: two simulated platforms fill with agents
const row=(c,n)=>`<div class="prow"><b style="background:${c}"></b><div><u>${n}</u><s style="width:92%"></s><s style="width:64%"></s></div></div>`;
const NM1=['@maya_ships','@ken.codes','@lina_dev','@omar_pm'],NM2=['u/early_adopter','u/skeptic_42','u/budget_bob','u/devops_dan'];
const PL1=add(`<div class="card plat"><h4>Twitter-like <em>SIM</em></h4>${NM1.map((n,i)=>row(AV[i],n)).join('')}</div>`,'card');
const PL2=add(`<div class="card plat"><h4>Reddit-like <em>SIM</em></h4>${NM2.map((n,i)=>row(AV[5-i],n)).join('')}</div>`,'card');
const SRC4=add(`<div class="src">2 simulated platforms \u00b7 CAMEL-AI OASIS engine</div>`);
const BW2=add(M.browser('b2','as/s2.jpg','MiroFish \u00b7 agent profiles',960,600),'card');
const TR=[['trait','\ud83e\udde0 personality',23.0,300,1010],['trait','\ud83d\uddc2\ufe0f long-term memory',24.75,730,1010]].map(([c,s,a,x,y])=>[add(`<div class="${c}">${s}</div>`,'card'),a,x,y]);
// S5 they react, round after round (real simulation screen)
const BW3=add(M.browser('b3','as/s3.jpg','MiroFish \u00b7 simulation running',960,500),'card');
const ACT=[['post',26.85,'#6D28D9',175],['reply',27.45,'#C026D3',395],['like',28.05,'#EA580C',615],['repost',28.95,'#2563EB',850]].map(([s,a,c,x])=>[add(`<div class="act" style="background:${c}">${s}</div>`,'card'),a,x]);
const RDW=add(`<div class="rdw">round <span class="rdn" id="rdn">1</span></div>`,'card');
// S6 report + chat
const BW4=add(M.browser('b4','as/s4.jpg','MiroFish \u00b7 prediction report',960,640),'card');
const BW5=add(M.browser('b5','as/s5.jpg','MiroFish \u00b7 chat with the report agent',960,640),'card');
// S7 free + keys
const FREE=add(`<div class="chip v">free</div>`,'card');
const OSS=add(`<div class="chip">open source \u00b7 AGPL-3.0</div>`,'card');
const DF=add(M.diff('df','.env',[[' ','# any OpenAI-compatible LLM works'],['+','LLM_API_KEY=your_api_key'],['+','LLM_MODEL_NAME=qwen-plus'],['+','ZEP_API_KEY=your_zep_api_key']]),'card');
const PY=add(`<div class="chip">Python 3.11 or 3.12</div>`,'card');
const ND=add(`<div class="chip">Node 18+</div>`,'card');
const ZQ=add(`<div class="chip k">Zep: free monthly quota</div>`,'card');
// S8 rounds + tokens
const QT=add(`<div class="card quote"><small>FROM THE README</small><p>High consumption. Try simulations with <em>fewer than 40 rounds</em> first.</p></div>`,'card');
const MT=add(`<div class="card" style="padding:34px 30px;width:900px">${M.meter('mt','LLM tokens left')}</div>`,'card');
// S9 rehearsal
const BIG=add(`<div class="biggr" style="font-size:84px">\ud83c\udfad ${M.mark('mk1','rehearsal')}</div>`,'card');
const BALL=add(`<div class="biggr" style="font-size:84px;color:#9A9AA5">\ud83d\udd2e ${M.mark('mk2','crystal ball','strike')}</div>`,'card');
// S10 end
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const URL=add(`<div class="urlchip"><img src="as/mfish.png">github.com/666ghj/MiroFish</div>`,'lab');
const CUR=add(M.cursor());
const CAPS=[
[-0.25,2.95,[['s','Test your launch on'],['m','~thousands of ~fake ~people@1.0'],['p','first.@2.45']]],
[3.47,5.3,[['s','A student built this'],['m','in ~ten ~days.@4.5']]],
[5.6,7.85,[['s','A billionaire backed it'],['m','within ~a ~day.@6.97']]],
[8.12,9.3,[['s','It\u2019s called'],['m','~MiroFish.@8.7']]],
[9.57,12.0,[['s','Almost'],['b','*85,000@10.23'],['s','GitHub stars.@11.29']]],
[12.27,15.25,[['s','You drop in'],['m','a ~news ~story,@13.4']]],
[15.62,17.48,[['s','a report,'],['m','or your ~launch ~post.@16.4']]],
[17.68,19.5,[['s','It builds a'],['m','~fake ~internet:@18.5']]],
[19.54,22.3,[['s','a Twitter and a Reddit'],['m','full of ~AI ~people,@21.1']]],
[22.7,25.25,[['s','each with a personality'],['m','and a ~memory.@24.7']]],
[25.61,26.5,[['m','Then they ~react.']]],
[26.8,28.6,[['m','They ~post, ~reply,@27.45 ~like,@28.05']]],
[28.87,31.0,[['s','and repost,'],['m','round after ~round.@29.9']]],
[31.38,34.5,[['s','At the end, a report agent@31.9'],['m','tells you ~what ~happened,@33.22']]],
[34.8,36.7,[['s','and you can'],['m','~chat with any of them.@35.4']]],
[36.78,38.36,[['m','It\u2019s ~free'],['s','and open source.@37.64']]],
[38.42,40.95,[['s','You need Python, Node,@39.22'],['m','an ~LLM ~key,@39.9']]],
[41.31,42.3,[['m','and a free ~Zep ~key.']]],
[42.66,44.1,[['s','Start under'],['m','~forty ~rounds.@43.3']]],
[44.45,45.85,[['m','It ~burns ~tokens fast.']]],
[46.13,48.5,[['s','And it\u2019s a ~rehearsal,@46.4'],['m','not a crystal ball.@47.3']]],
[48.77,51.45,[['s','Send this to the friend'],['m','who ~launches without ~testing.@50.3']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.2;
  // S0 hook (frame 0 already moving)
  const g0=1-eo3(prog(t,3.15,0.3));
  setT(GW,{x:540,y:600,o:g0,s:1-0.03*eo3(prog(t,3.15,0.3)),b:eo3(prog(t,3.15,0.3))*6});
  document.getElementById('g6').style.transform=`scale(${1.06+0.16*clamp(t/3.2)}) translate(${-10*clamp(t/3.2)}px,${8*clamp(t/3.2)}px)`;
  M.pingRun('pg',t,[0.05,0.45,0.85,1.25,1.65,2.05,2.45]);
  setT(POST,popV(t,-0.5,3.15,540,600));RX.forEach(([e,a,x,y])=>setT(e,popV(t,a,3.15,x,y)));
  setT(D0,labV(t,-0.3,3.15,540,1010));
  // S1
  setT(WHO,cardV(t,3.4,5.45,430));setT(TEN,popV(t,4.45,5.45,540,660));
  setT(INV,cardV(t,5.6,7.95,520));setT(SRC1,{x:540,y:745,o:eo3(prog(t,6.0,0.3))*(1-eo3(prog(t,7.95,0.25)))});
  // S2
  setT(LOGO,cardV(t,8.05,9.5,520));
  setT(FLW,cardV(t,9.6,12.1,470));M.flapTo('fl','84,956',t,10.2,1.1);setT(REPO,cardV(t,10.9,12.1,760));
  // S3
  setT(BW1,cardV(t,12.15,17.55,560));M.scrollZoom('b1',t,[[12.2,0,1,.5,.5],[13.2,0,1.15,.6,.7],[14.6,0,2.0,.74,.8],[17.5,0,2.1,.74,.8]]);
  FILES.forEach(([e,a,x,y])=>{M.dropAt(e,t,a,x,y,-900,a>15?-4:3);if(t>=17.5)e.style.opacity=1-eo3(prog(t,17.5,0.25))});
  setT(SRC3,{x:540,y:905,o:eo3(prog(t,12.6,0.3))*(1-eo3(prog(t,17.5,0.25)))});
  if(t<26)M.cursorTo(CUR,t,[[16.6,900,1000],[17.15,600,680],[17.3,600,680,1]],[16.6,17.55]);
  // S4
  setT(PL1,cardV(t,17.65,22.55,520,290));setT(PL2,cardV(t,17.95,22.55,520,790));
  [PL1,PL2].forEach((p,k)=>p.querySelectorAll('.prow').forEach((r,i)=>{const a=18.3+i*0.6+k*0.3;r.style.opacity=eo3(prog(t,a,0.3));r.style.transform=`translateY(${(1-eo5(prog(t,a,0.4)))*30}px)`}));
  setT(SRC4,{x:540,y:860,o:eo3(prog(t,18.4,0.3))*(1-eo3(prog(t,22.55,0.25)))});
  setT(BW2,cardV(t,22.7,25.35,520));M.scrollZoom('b2',t,[[22.7,0,1,.5,.5],[23.5,0,1.9,.72,.42],[25.3,0,2.15,.74,.45]]);
  TR.forEach(([e,a,x,y])=>setT(e,popV(t,a,25.35,x,y)));
  // S5
  setT(BW3,cardV(t,25.5,31.15,410));M.scrollZoom('b3',t,[[25.5,0,1,.5,.5],[27,0,1.5,.75,.55],[31,0,1.9,.78,.62]]);
  ACT.forEach(([e,a,x])=>setT(e,popV(t,a,31.15,x,780)));
  setT(RDW,cardV(t,28.9,31.15,935));document.getElementById('rdn').textContent=Math.max(1,Math.round(lerp(1,12,clamp((t-26.2)/4.6))));
  // S6
  setT(BW4,cardV(t,31.3,34.5,540));M.scrollZoom('b4',t,[[31.3,0,1,.3,.3],[32.4,0,1.6,.25,.32],[34.4,0,1.75,.25,.55]]);
  setT(BW5,cardV(t,34.8,36.6,540));M.scrollZoom('b5',t,[[34.8,0,1.3,.75,.6],[36.5,0,1.6,.78,.62]]);
  if(t>=26)M.cursorTo(CUR,t,[[34.9,950,1000],[35.6,760,820],[35.75,760,820,1],[36.4,780,830]],[34.9,36.55]);
  // S7
  setT(FREE,popV(t,36.8,42.45,330,250));setT(OSS,popV(t,37.6,42.45,700,250));
  setT(DF,cardV(t,38.4,42.45,600));M.diffReveal('df',t,38.9,0.55);
  setT(PY,popV(t,38.6,42.45,330,950));setT(ND,popV(t,39.25,42.45,760,950));setT(ZQ,popV(t,41.4,42.45,540,1040));
  // S8
  setT(QT,cardV(t,42.6,45.95,400));setT(MT,cardV(t,44.4,45.95,760));M.meterTo('mt',t,[[44.5,1],[45.8,.08]]);
  // S9
  setT(BIG,cardV(t,46.05,48.55,430));setT(BALL,cardV(t,47.2,48.55,700));M.sweep('mk1',t,46.6);M.sweep('mk2',t,47.75,0.35);
  // S10
  setT(END,{x:540,y:520+(1-eo5(prog(t,48.7,0.45)))*30,o:eo3(prog(t,48.7,0.3))});
  setT(URL,labV(t,49.3,DUR+1,540,720));
}
