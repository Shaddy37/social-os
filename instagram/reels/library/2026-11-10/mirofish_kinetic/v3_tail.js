const CAPS=[
[-0.25,3.95,[['s','Test your launch on'],['m','~thousands of ~fake ~people@1.3'],['p','first.@3.54']]],
[4.6,6.6,[['s','A student built this'],['m','in ~ten ~days.@5.7']]],
[7.1,9.1,[['s','A billionaire backed it@7.4'],['m','within ~a ~day.@8.4']]],
[9.66,10.85,[['s','It\u2019s called'],['m','~MiroFish.@10.2']]],
[10.96,13.0,[['s','Almost'],['b','*85,000@11.4'],['s','GitHub stars.@12.2']]],
[13.84,15.68,[['s','You drop in'],['m','a ~news ~story,@14.8']]],
[15.72,17.15,[['s','a report,'],['m','or your ~launch ~post.@16.3']]],
[17.36,18.75,[['s','It builds a'],['m','~fake ~internet:@17.9']]],
[18.98,21.15,[['s','a Twitter and a Reddit'],['m','full of ~AI ~people,@20.14']]],
[21.34,23.4,[['s','each with a personality'],['m','and a ~memory.@22.6']]],
[23.9,24.95,[['m','Then they ~react.@24.4']]],
[25.16,27.3,[['m','They ~post, ~reply,@25.9 ~like@26.4'],['s','and repost,@26.8']]],
[27.38,28.65,[['m','round after ~round.@27.9']]],
[29.22,31.75,[['s','At the end, a report agent@29.8'],['m','tells you ~what ~happened,@30.9']]],
[32.06,33.4,[['s','and you can'],['m','~chat with ~any of them.@32.5']]],
[34.06,35.3,[['m','It\u2019s ~free'],['s','and open source.@34.7']]],
[35.58,38.7,[['s','You need Python, Node,'],['m','an ~LLM ~key, and a free ~Zep ~key.@37.0']]],
[39.08,40.45,[['s','Start under'],['m','~forty ~rounds.@39.8']]],
[40.64,42.0,[['m','It ~burns ~tokens ~fast.']]],
[43.08,45.0,[['s','And it\u2019s a ~rehearsal,@43.3'],['m','not a crystal ball.@44.06']]],
[46.1,48.2,[['s','Send this to the friend'],['m','who ~launches without ~testing.@47.2']]]];
function scenes(t){
  document.getElementById('grid').style.opacity=0.2;
  const g0=1-eo3(prog(t,4.25,0.3));
  setT(GW,{x:540,y:600,o:g0,s:1-0.03*eo3(prog(t,4.25,0.3)),b:eo3(prog(t,4.25,0.3))*6});
  document.getElementById('g6').style.transform=`scale(${1.06+0.18*clamp(t/4.3)}) translate(${-12*clamp(t/4.3)}px,${10*clamp(t/4.3)}px)`;
  M.pingRun('pg',t,[0.05,0.5,0.95,1.4,1.85,2.3,2.75]);
  setT(POST,popV(t,-0.5,4.25,540,600));RX.forEach(([e,a,x,y])=>setT(e,popV(t,a,4.25,x,y)));
  setT(D0,labV(t,-0.3,4.25,540,1010));
  setT(WHO,cardV(t,4.45,6.95,430));setT(TEN,popV(t,5.6,6.95,540,660));
  setT(INV,cardV(t,7.05,9.45,520));setT(SRC1,{x:540,y:745,o:eo3(prog(t,7.4,0.3))*(1-eo3(prog(t,9.45,0.25)))});
  setT(LOGO,cardV(t,9.55,10.85,520));
  setT(FLW,cardV(t,10.9,13.65,470));M.flapTo('fl','84,956',t,11.1,1.0);setT(REPO,cardV(t,12.0,13.65,760));
  setT(BW1,cardV(t,13.75,17.2,560));M.scrollZoom('b1',t,[[13.8,0,1,.5,.5],[14.6,0,1.15,.6,.7],[15.6,0,2.0,.74,.8],[17.2,0,2.1,.74,.8]]);
  FILES.forEach(([e,a,x,y])=>{M.dropAt(e,t,a,x,y,-900,a>15?-4:3);if(t>=17.15)e.style.opacity=1-eo3(prog(t,17.15,0.25))});
  setT(SRC3,{x:540,y:905,o:eo3(prog(t,14.1,0.3))*(1-eo3(prog(t,17.15,0.25)))});
  if(t<24)M.cursorTo(CUR,t,[[16.45,900,1000],[16.85,600,680],[17.0,600,680,1]],[16.45,17.2]);
  setT(PL1,cardV(t,17.3,21.2,520,290));setT(PL2,cardV(t,17.55,21.2,520,790));
  [PL1,PL2].forEach((p,k)=>p.querySelectorAll('.prow').forEach((r,i)=>{const a=17.9+i*0.5+k*0.25;r.style.opacity=eo3(prog(t,a,0.3));r.style.transform=`translateY(${(1-eo5(prog(t,a,0.4)))*30}px)`}));
  setT(SRC4,{x:540,y:860,o:eo3(prog(t,18.0,0.3))*(1-eo3(prog(t,21.2,0.25)))});
  setT(BW2,cardV(t,21.3,23.7,520));M.scrollZoom('b2',t,[[21.3,0,1,.5,.5],[21.9,0,1.9,.72,.42],[23.7,0,2.15,.74,.45]]);
  TR.forEach(([e,a,x,y])=>setT(e,popV(t,a,23.7,x,y)));
  setT(BW3,cardV(t,23.8,29.05,410));M.scrollZoom('b3',t,[[23.8,0,1,.5,.5],[25,0,1.5,.75,.55],[29,0,1.9,.78,.62]]);
  ACT.forEach(([e,a,x])=>setT(e,popV(t,a,29.05,x,780)));
  setT(RDW,cardV(t,27.3,29.05,935));document.getElementById('rdn').textContent=Math.max(1,Math.round(lerp(1,12,clamp((t-25.2)/3.4))));
  setT(BW4,cardV(t,29.15,31.85,540));M.scrollZoom('b4',t,[[29.2,0,1,.3,.3],[30,0,1.6,.25,.32],[31.8,0,1.75,.25,.55]]);
  setT(BW5,cardV(t,32.0,33.85,540));M.scrollZoom('b5',t,[[32.0,0,1.3,.75,.6],[33.8,0,1.6,.78,.62]]);
  if(t>=24)M.cursorTo(CUR,t,[[32.05,950,1000],[32.6,760,820],[32.75,760,820,1],[33.5,780,830]],[32.05,33.8]);
  setT(FREE,popV(t,34.1,38.9,330,250));setT(OSS,popV(t,34.6,38.9,700,250));
  setT(DF,cardV(t,35.5,38.9,600));M.diffReveal('df',t,36.4,0.55);
  setT(PY,popV(t,35.7,38.9,330,950));setT(ND,popV(t,36.3,38.9,760,950));setT(ZQ,popV(t,38.15,38.9,540,1040));
  setT(QT,cardV(t,39.0,42.25,400));setT(MT,cardV(t,40.55,42.25,760));M.meterTo('mt',t,[[40.6,1],[41.9,.08]]);
  setT(BIG,cardV(t,42.35,45.85,430));setT(BALL,cardV(t,43.9,45.85,700));M.sweep('mk1',t,43.3);M.sweep('mk2',t,44.5,0.35);
  setT(END,{x:540,y:520+(1-eo5(prog(t,46.0,0.45)))*30,o:eo3(prog(t,46.0,0.3))});
  setT(URL,labV(t,46.5,DUR+1,540,720));
}
