// MOTION DEMO (not for posting): every new motion-library piece in one 31 s reel, built on MiroFish's real assets.
// Real: MiroFish graph screenshot (README), 84,956 stars (GitHub, Nov 9, 2026), 666ghj avatar (id 110395318), .env keys and
// "fewer than 40 rounds" (README), the 5 workflow steps (README). Marked DEMO: the posts, the chart and the race (look tests only).
const DUR=31.5, STAR_SRC='as/mfish.png';
const SCN=[0,3.4,7,10.4,13.4,16.4,19.4,22.6,25.4,28.2];
// S0 hook: the swarm is already alive on frame 0, the launch post sits in it, reactions pop, pings ring
const SW=add(M.swarm('sw',170,1000,700,11));
const POST=add(`<div class="card post"><div class="ph"><b></b>your launch post</div><p>We launch tomorrow.<br>Thoughts?</p></div>`,'card');
const RX=[['rx p','Love this',0.9,250,330],['rx n','Too pricey',1.35,830,360],['rx','Works offline?',1.8,260,960],['rx p','Shut up and take my money',2.25,720,990]].map(([c,s,a,x,y])=>[add(`<div class="${c}">${s}</div>`,'card'),a,x,y]);
const PG=add(M.pings('pg',[[120,140],[820,90],[600,520],[180,470],[880,430],[420,60]]));
const D0=add(`<div class="tagd">DEMO POSTS</div>`,'lab');
// S1 browser scroll-zoom + cursor click on the real graph
const BW=add(M.browser('bimg','as/s2.jpg','localhost:3000 \u00b7 MiroFish',920,560),'card');
const SRC1=add(`<div class="src">MiroFish graph view \u00b7 github.com/666ghj/MiroFish README</div>`);
// S2 social stack
const CH=add(M.chat('ch',[{who:'Maya',tag:'@maya_builds',text:'Finally, a tool that does this.'},{who:'Ken',tag:'@kenships',text:'$29 a month? Hard pass.'},{who:'Report agent',side:'r',text:'Mostly positive. Price is the top complaint.'}]),'card');
const D2=add(`<div class="tagd">DEMO POSTS</div>`,'lab');
// S3 split-flap stars + owner
const FLW=add(`<div class="flw">${M.flap('fl',6)}<span class="l">GitHub stars \u00b7 read Nov 9, 2026</span></div>`,'card');
const OWN=add(`<div class="own"><img src="as/ghj.png"><div>666ghj/MiroFish<br><small>Guo Hangjiang \u00b7 built in 10 days</small></div></div>`,'card');
// S4 code diff (the README's real .env)
const DF=add(M.diff('df','.env',[[' ','# any OpenAI-compatible LLM works'],['+','LLM_API_KEY=your_api_key'],['+','LLM_MODEL_NAME=qwen-plus'],['+','ZEP_API_KEY=your_zep_api_key'],['-','# no key, no simulation']]),'card');
// S5 meter
const MT=add(`<div class="card" style="padding:34px 30px">${M.meter('mt','LLM tokens left')}</div>`,'card');
const RND=add(`<div class="chip k">README: start under 40 rounds</div>`,'card');
// S6 steps rail (real workflow)
const ST=add(`<div class="card" style="padding:26px 30px">${M.steps('rail',['Graph building','Environment setup','Simulation','Report','Deep interaction'])}</div>`,'card');
// S7 chart draw + crash (DEMO data)
const CHT=add(`<div class="card" style="padding:10px">${M.chart('cht',[[0,.15],[.15,.3],[.3,.28],[.45,.55],[.6,.72],[.68,.8],[.8,.35],[1,.08]],860,420,5)}</div>`,'card');
const D7=add(`<div class="tagd">DEMO DATA</div>`,'lab');
// S8 race bars (DEMO data)
const RROWS=[{name:'Claude Code',logo:'as/claude.svg',value:.82},{name:'Agent B',value:.64},{name:'Agent C',value:.41}];
const RC=add(M.race('rc','DEMO \u00b7 RACE BARS',RROWS),'card');
// S9 marker sweep + strike, end card
const BIG=add(`<div class="big">a ${M.mark('mk1','rehearsal')},<br>not a ${M.mark('mk2','crystal ball','strike')}</div>`,'card');
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const CUR=add(M.cursor());
const CAPS=[
[-0.25,3.2,[['s','Test your launch on'],['m','~thousands of ~fake ~people@1.0'],['p','first.@2.3']]],
[3.55,6.8,[['s','Every dot is an AI person'],['m','with a ~memory.@5.0']]],
[7.15,10.2,[['m','They ~post,@7.6 reply'],['s','and argue,@8.6 round after round.']]],
[10.55,13.2,[['b','*84,956@10.8'],['s','stars in under a year.@12.0']]],
[13.55,16.2,[['s','You need'],['m','~two keys.@14.6']]],
[16.55,19.2,[['s','And it'],['m','~burns tokens.@17.4']]],
[19.55,22.4,[['b','*5 *steps,'],['s','one run.@21.0']]],
[22.75,25.2,[['s','Charts that draw'],['m','and ~crash.@24.0']]],
[25.55,28.0,[['s','Bars that'],['m','~race.@26.4']]],
[28.35,31.2,[['s','Save this for your'],['m','next ~launch.@29.6']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.2;
  const sv=1-eo3(prog(t,3.25,0.3));setT(SW,{x:540,y:660,o:sv,s:1+0.04*clamp(t/3)});M.swarmStep('sw',t,-1.6,1.4,1,1.4,0);
  setT(POST,{...popV(t,-0.5,3.25,540,640)});RX.forEach(([e,a,x,y])=>setT(e,popV(t,a,3.25,x,y)));
  setT(PG,{x:540,y:660,o:sv});M.pingRun('pg',t,[1.1,1.5,1.9,2.3,2.6,2.9]);setT(D0,labV(t,0.3,3.25,540,1080));
  setT(BW,cardV(t,3.45,6.85,600));M.scrollZoom('bimg',t,[[3.5,0,1,.5,.4],[4.6,40,1,.45,.45],[5.6,40,2.2,.42,.48],[6.8,40,2.4,.42,.48]]);
  setT(SRC1,{x:540,y:910,o:eo3(prog(t,3.8,0.3))*(1-eo3(prog(t,6.85,0.25)))});
  M.cursorTo(CUR,t,[[3.6,900,1000],[4.9,520,640],[5.25,520,640,1],[6.4,560,660]],[3.6,6.85]);
  setT(CH,cardV(t,7.05,10.25,600));M.chatReveal('ch',t,[7.6,8.6,9.5]);setT(D2,labV(t,7.2,10.25,540,1060));
  setT(FLW,cardV(t,10.45,13.25,520));M.flapTo('fl','84,956',t,10.7,1.3);setT(OWN,cardV(t,11.6,13.25,860));
  setT(DF,cardV(t,13.45,16.25,620));M.diffReveal('df',t,13.9,0.3);
  setT(MT,cardV(t,16.45,19.25,560));M.meterTo('mt',t,[[16.6,1],[18.6,.12]]);setT(RND,popV(t,18.0,19.25,540,820));
  setT(ST,cardV(t,19.45,22.45,640));M.stepsRun('rail',t,[19.8,20.3,20.8,21.3,21.8]);
  setT(CHT,cardV(t,22.65,25.25,620));M.drawChart('cht',t,22.9,1.2,24.1,0.6);setT(D7,labV(t,22.8,25.25,540,900));
  setT(RC,cardV(t,25.45,28.05,600));M.raceRun('rc',t,25.8,1.2,RROWS);
  setT(BIG,cardV(t,28.25,DUR+1,560));M.sweep('mk1',t,29.0);M.sweep('mk2',t,29.9,0.35);
  setT(END,{x:540,y:900+(1-eo5(prog(t,30.2,0.45)))*30,o:eo3(prog(t,30.2,0.3))});
}
