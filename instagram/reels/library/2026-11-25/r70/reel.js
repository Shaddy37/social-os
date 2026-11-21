const DUR=37.718, STAR_SRC='as/claude.svg';
const ST=[0.03, 4.071, 5.563, 8.541, 12.239, 13.739, 15.497, 17.2, 19.46, 23.541, 25.808, 29.48, 32.455];
const EN=[3.795, 5.263, 8.241, 11.939, 13.439, 15.258, 16.9, 19.16, 23.241, 25.508, 29.18, 32.155, 35.918];
const WT=[[0.03, 0.432, 0.532, 0.733, 0.883, 1.084, 1.436, 1.586, 1.938, 2.189, 2.44, 2.691, 3.042, 3.344, 3.595], [4.071, 4.276, 4.564, 4.728, 5.016], [5.563, 5.86, 6.217, 6.932, 7.17, 7.467, 8.003], [8.541, 8.829, 9.002, 9.405, 9.578, 9.808, 10.269, 10.499, 10.73, 11.017, 11.248, 11.709], [12.239, 12.486, 12.733, 12.874, 13.122, 13.263], [13.739, 14.007, 14.186, 14.454, 14.677, 14.856], [15.497, 15.992, 16.364, 16.488, 16.57], [17.2, 17.535, 17.774, 18.061, 18.3, 18.634, 18.873], [19.46, 19.708, 20.142, 20.452, 20.948, 21.444, 21.816, 22.125, 22.373, 22.869], [23.541, 23.895, 24.092, 24.367, 24.682, 24.918, 25.036, 25.154, 25.312], [25.808, 26.019, 26.177, 26.44, 26.598, 26.862, 27.336, 27.494, 27.652, 28.073, 28.337, 28.442, 28.811], [29.48, 29.682, 29.883, 30.085, 30.287, 30.691, 31.095, 31.297, 31.651, 31.802], [32.455, 32.718, 32.98, 33.137, 33.347, 33.557, 33.767, 34.082, 34.291, 34.501, 34.921, 35.078, 35.393, 35.603]];
const SCN=[0, 4.071, 5.563, 13.739, 17.2, 23.541, 25.808, 29.48, 32.455];
const CAPS=[[0.03, 4.05, [["s", "There's a bar at the"], ["s", "bottom@1.08 of Claude Code"], ["m", "that@2.19 most people never turn on."]]], [4.07, 5.54, [["m", "It's called the *status"], ["s", "*line.@5.02"]]], [5.56, 8.52, [["m", "Type *slash *statusline,"], ["s", "and@6.93 just describe it."]]], [8.54, 12.22, [["m", "Show my *model, my git"], ["s", "*branch,@9.81 and how full"], ["s", "the@11.02 *context is."]]], [12.24, 13.72, [["m", "Claude *writes the"], ["s", "script@12.87 for you."]]], [13.74, 15.48, [["s", "Under the hood, it's"], ["m", "*one@14.68 *setting,"]]], [15.5, 17.18, [["m", "*statusLine, pointing"], ["s", "at@16.36 a script."]]], [17.2, 19.44, [["s", "Claude Code sends that"], ["m", "script@18.30 *live *data."]]], [19.46, 23.52, [["s", "The model, your"], ["s", "folder,@20.45 context used,"], ["m", "even@21.82 the *session *cost."]]], [23.54, 25.79, [["s", "Whatever your script"], ["s", "prints,@24.37 shows up on"], ["m", "the@25.15 *bar."]]], [25.81, 29.46, [["s", "And it runs on your"], ["s", "machine,@26.86 so it doesn't"], ["m", "cost@28.07 a *single *token."]]], [29.48, 32.44, [["s", "Now you see the"], ["m", "context@30.29 *filling *up,"], ["s", "before@31.30 it bites."]]], [32.46, 36.1, [["s", "Send this to the dev"], ["s", "who@33.56 finds out the"], ["m", "context@34.50 is full, *too *late."]]]];
// Reel 70 KINETIC: Claude Code status line. Facts: code.claude.com/docs/en/statusline (read Nov 21, 2026).
const W=(i,j)=>WT[i][Math.min(j,WT[i].length-1)];
const HDS=[[0,'CLAUDE CODE','The hidden bar'],[1,'STATUS LINE','Meet the bar'],[2,'SET IT UP','Just describe it'],[5,'UNDER THE HOOD','One setting'],[7,'LIVE DATA','What the script gets'],[9,'THE BAR','Prints anything'],[10,'THE COST','Zero tokens'],[11,'WHY IT MATTERS','See it coming'],[12,'STATUS LINE','Send this']];
const HE=HDS.map(h=>HDR(h[1],h[2],h[3],h[4]));
const T0=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}<div class="bb" style="width:460px;margin-left:auto"></div><div class="gb" style="width:640px"></div><div class="gb" style="width:560px"></div><div class="gb" style="width:600px"></div><div class="foot">? for shortcuts</div></div>`,'card');
const SL=add(`<div class="slot">?</div>`,'card');const NV=add(`<div class="chip r">most people never turn it on</div>`,'card');
const B1=SBAR('sa');const C1=add(`<div class="chip v">your own bar, always on</div>`,'card');
const T2=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}<div class="ln2" style="font-size:38px"><span class="pm">&gt;</span><span id="c2"></span></div><div class="out" id="o2">\u2713 wrote ~/.claude/statusline.sh<br>\u2713 updated settings.json</div></div>`,'card');
const CH2=['model','git branch','context %'].map(s=>add(`<div class="chip">${s}</div>`,'card'));
const SJ=CODE('~/.claude/settings.json',['{','  <span class="k">"statusLine"</span>: {','    <span class="k">"type"</span>: <span class="s">"command"</span>,','    <span class="k">"command"</span>:','      <span class="s">"~/.claude/statusline.sh"</span>','  }','}'],'sj');
const CCD=add(`<div class="disc2"><img src="as/claudecode.svg"></div>`,'card');const SCR=add(`<div class="fchip">statusline.sh</div>`,'card');
const LINE=add(`<div style="width:300px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,#C9C9D4 0 14px,transparent 14px 26px)"></div>`);
const JS=add(`<div class="chip k">JSON on stdin</div>`,'card');
const FL=['model','folder','context used','session cost'].map(s=>add(`<div class="fchip" style="height:90px;font-size:38px">${s}</div>`,'card'));
const B5=SBAR('sb');const D5=DOC('st_json.png','code.claude.com/docs/en/statusline \u00b7 real page');
const H6=add(`<div class="hero"><b>0 tokens</b><span>runs on your machine</span></div>`,'card');const D6=DOC('st_tok.png','code.claude.com/docs/en/statusline \u00b7 real page');
const B7=SBAR('sc');const BT=add(`<div class="chip r">before it bites</div>`,'card');
const B8=SBAR('sd');const SV=add(`<div class="here" style="height:110px;font-size:54px;padding:0 54px">Send this</div>`,'card');const CU=CURS();
function scenes(t){
  HE.forEach((e,i)=>{const a=i?ST[HDS[i][0]]:-0.4,b=i<HE.length-1?ST[HDS[i+1][0]]-0.05:DUR+1;setT(e,labV(t,a,b,540,290))});
  setT(T0,cardV(t,-0.3,ST[1]-0.05,600));{const v=popV(t,1.2,ST[1]-0.05,540,940);v.s*=1+0.04*Math.sin(t*9);setT(SL,v)}pop2(NV,t,W(0,12),ST[1]-0.05,540,1060);
  {const v=popV(t,ST[1],ST[2]-0.05,540,640);setT(B1,v);sbarSeg('sa',t,[ST[1]+0.1,ST[1]+0.3,ST[1]+0.5,ST[1]+0.7,ST[1]+0.9]);meter('sa',34)}pop2(C1,t,W(1,3),ST[2]-0.05,540,840);
  setT(T2,cardV(t,ST[2],ST[5]-0.05,560));typ('c2',' /statusline model, branch, ctx %',t,W(2,1),1.2);op('o2',eo3(prog(t,ST[4]+0.2,0.3)));
  [W(3,2),W(3,5),W(3,10)].forEach((a,k)=>pop2(CH2[k],t,a,ST[5]-0.05,[230,540,850][k],900));
  setT(SJ,cardV(t,ST[5],ST[7]-0.05,640));lines('sj',7,t,[ST[5]+0.1,ST[5]+0.3,ST[5]+0.5,W(6,2),W(6,3),W(6,4),W(6,4)]);mark('sj1',t,W(6,0));mark('sj4',t,W(6,4));
  pop2(CCD,t,ST[7],ST[9]-0.05,190,560);pop2(SCR,t,ST[7]+0.15,ST[9]-0.05,790,560);setT(LINE,{x:470,y:560,o:eo3(prog(t,ST[7]+0.2,0.3))*(1-eo3(prog(t,ST[9]-0.05,0.2)))});pop2(JS,t,W(7,4),ST[9]-0.05,470,680);
  const fa=[W(8,1),W(8,3),W(8,5),W(8,9)],fp=[[300,860],[780,860],[300,990],[780,990]];
  FL.forEach((e,k)=>{const a=fa[k],p=eio(prog(t,a,0.45));setT(e,{x:lerp(190,fp[k][0],p),y:lerp(560,fp[k][1],p)-Math.sin(p*Math.PI)*120,s:0.5+0.5*p,o:hide(t,a,ST[9]-0.05)?0:1})});
  {const v=cardV(t,ST[9],ST[10]-0.05,500);setT(B5,v);sbarSeg('sb',t,[W(9,0),W(9,1),W(9,2),W(9,3),W(9,5)]);meter('sb',34)}showDoc(D5,t,ST[9]+0.3,ST[10]-0.05,780);
  pop2(H6,t,ST[10],ST[11]-0.05,540,500);showDoc(D6,t,W(10,4),ST[11]-0.05,780);
  {const v=cardV(t,ST[11],ST[12]-0.05,620);const p=eio(prog(t,W(11,3),1.4));v.x+=shake(t,W(11,3)+1.4,8);setT(B7,v);sbarSeg('sc',t,[ST[11],ST[11],ST[11],ST[11],ST[11]]);meter('sc',34+57*p)}pop2(BT,t,W(11,7),ST[12]-0.05,540,860);
  {const v=cardV(t,ST[12],DUR+1,560);setT(B8,v);sbarSeg('sd',t,[ST[12],ST[12],ST[12],ST[12],ST[12]]);meter('sd',91)}pop2(SV,t,ST[12]+0.3,DUR+1,540,880);
  {const p=eio(prog(t,ST[12]+0.5,0.5));setT(CU,{x:880-220*p,y:1080-140*p,o:hide(t,ST[12]+0.4,DUR+1)?0:1,s:(t>=ST[12]+1.05&&t<ST[12]+1.15)?0.85:1})}
}
