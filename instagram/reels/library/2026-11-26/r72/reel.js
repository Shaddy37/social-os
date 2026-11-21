const DUR=37.262, STAR_SRC='as/claude.svg';
const ST=[0.03, 4.981, 6.68, 8.691, 10.579, 12.902, 15.659, 18.674, 20.673, 25.465, 28.706, 31.405, 33.917];
const EN=[4.681, 6.38, 8.391, 10.279, 13.136, 15.359, 18.374, 20.373, 25.165, 28.406, 31.205, 33.617, 35.462];
const WT=[[0.03, 0.202, 0.605, 0.892, 1.237, 1.639, 2.271, 2.501, 2.731, 3.018, 3.536, 3.88, 3.995, 4.336], [4.981, 5.272, 5.622], [6.68, 7.001, 7.322, 7.536, 7.963], [8.691, 8.884, 9.172, 9.509, 9.798, 10.038], [10.579, 10.861, 11.214, 11.637, 12.051, 12.289, 12.713], [12.902, 13.078, 13.604, 13.838, 14.189, 14.365, 14.716, 15.008], [15.659, 16.335, 16.917, 17.306, 17.792], [18.674, 18.887, 19.205, 19.418, 19.789, 20.055], [20.673, 20.941, 21.344, 21.746, 22.014, 22.416, 22.819, 23.087, 23.556, 23.958, 24.294, 24.83], [25.465, 25.743, 26.131, 26.464, 26.742, 26.908, 27.075, 27.407, 27.685, 28.129], [28.706, 28.895, 29.225, 29.46, 29.885, 30.12, 30.498, 30.686, 30.875], [31.405, 31.567, 31.728, 32.106, 32.322, 32.592, 32.808, 33.024, 33.401], [33.917, 34.121, 34.324, 34.608, 34.771, 35.015, 35.178]];
const SCN=[0, 4.981, 12.902, 25.465, 28.706, 33.917];
const CAPS=[[0.03, 4.96, [["s", "If Claude Code keeps"], ["s", "asking@1.24 permission for"], ["m", "the@2.50 same command, write a rule, once."]]], [4.98, 6.66, [["m", "Type *slash"], ["s", "*permissions.@5.62"]]], [6.68, 8.67, [["m", "*Allow rules run"], ["s", "without@7.54 asking."]]], [8.69, 10.56, [["m", "*Ask rules always check"], ["s", "with@9.80 you."]]], [10.58, 12.88, [["m", "And *deny rules block"], ["s", "it,@12.05 every time."]]], [12.9, 15.64, [["s", "In settings dot json,"], ["m", "it@14.19 looks like *this."]]], [15.66, 18.65, [["m", "*Allow: Bash, npm run,"], ["s", "star.@17.79"]]], [18.67, 20.65, [["s", "Now every npm script"], ["m", "just@19.79 *runs."]]], [20.67, 25.45, [["m", "Add *deny: Bash, git"], ["s", "push,@22.01 star, and Claude"], ["s", "can't@23.56 push without you."]]], [25.47, 28.69, [["m", "Deny *always *wins, even"], ["s", "if@26.74 an allow rule"], ["s", "matches@27.68 too."]]], [28.71, 31.38, [["s", "And Claude Code"], ["m", "*enforces@29.46 this itself,"], ["s", "not@30.50 the model."]]], [31.4, 33.9, [["m", "So no prompt can *talk"], ["s", "its@32.59 way around it."]]], [33.92, 35.64, [["s", "Save this before you"], ["m", "click@34.77 *Yes again."]]]];
// Reel 72 KINETIC: Claude Code permissions. Facts: code.claude.com/docs/en/permissions (read Nov 21, 2026).
const W=(i,j)=>WT[i][Math.min(j,WT[i].length-1)];
const HDS=[[0,'CLAUDE CODE','Stop clicking Yes'],[1,'/permissions','3 kinds of rules'],[5,'SETTINGS.JSON','Write it once'],[9,'THE ORDER','Deny always wins'],[10,'WHO ENFORCES IT','Claude Code itself'],[12,'PERMISSIONS','Save this']];
const HE=HDS.map(h=>HDR(h[1],h[2],h[3],h[4]));
const CMDS=['npm run test','npm run lint','npm run build','npm run dev'];
const PR=add(`<div class="card prm"><div class="h">Bash command</div><div class="c" id="pc">npm run test</div><div class="q">Do you want to proceed?</div><div class="op on" id="py">1. Yes</div><div class="op">2. Yes, and don't ask again</div><div class="op">3. No</div></div>`,'card');
const CU0=CURS();const CNT=add(`<div class="chip k" id="cn">Yes #1</div>`,'card');
const T1=add(`<div class="card win" style="width:620px">${WH('claude')}<div class="ln2"><span class="pm">&gt;</span><span id="q1"></span></div></div>`,'card');
const TL=[['Allow','\u2713','#16A34A','runs, no prompt'],['Ask','?','#D97706','always checks'],['Deny','\u2715','#DC2626','blocked']].map(([b,i,c,s])=>add(`<div class="tile"><i style="background:${c}">${i}</i><b>${b}</b><span>${s}</span></div>`,'card'));
const SJ=CODE('.claude/settings.json',['{','  <span class="k">"permissions"</span>: {','    <span class="k">"allow"</span>: [<span class="s">"Bash(npm run *)"</span>],','    <span class="k">"deny"</span>:  [<span class="s">"Bash(git push *)"</span>]','  }','}'],'sj');
const RUN=['npm run build \u2713','npm run test \u2713'].map(s=>add(`<div class="chip gn">${s}</div>`,'card'));const GP=add(`<div class="chip r">git push \u2715</div>`,'card');
const OR=[['1','deny','#DC2626'],['2','ask','#D97706'],['3','allow','#16A34A']].map(([n,s,c])=>add(`<div class="card ord"><em style="background:${c}">${n}</em>${s}</div>`,'card'));
const SCN2=add(`<div class="arw" style="color:#C026D3;font-size:90px">\u2192</div>`);const DW=add(`<div class="stamp rd">DENY WINS</div>`,'card');
const D4=DOC('pm_enf.png','code.claude.com/docs/en/permissions \u00b7 real page');
const BUB=add(`<div class="bub">pretty please, push to main</div>`,'card');const WL=add(`<div class="wall"></div>`);const XX=add(`<div class="pct" style="color:#DC2626;font-size:110px">\u2715</div>`);
const PR2=add(`<div class="card prm" style="width:820px"><div class="h">Bash command</div><div class="c">npm run test</div><div class="op on">1. Yes</div></div>`,'card');const SV=add(`<div class="here" style="height:110px;font-size:54px;padding:0 54px">Save this</div>`,'card');const CU=CURS();
function scenes(t){
  HE.forEach((e,i)=>{const a=i?ST[HDS[i][0]]:-0.4,b=i<HE.length-1?ST[HDS[i+1][0]]-0.05:DUR+1;setT(e,labV(t,a,b,540,290))});
  const ck=[0.9,1.9,2.9,3.9];const n=ck.filter(c=>t>=c).length;
  {const v=cardV(t,-0.3,ST[1]-0.05,640);const last=ck.filter(c=>t>=c).pop();if(last!=null)v.s*=1-0.04*Math.exp(-(t-last-0.15)*10)*(t>last+0.15?1:0);setT(PR,v);document.getElementById('pc').textContent=CMDS[Math.min(3,n)];document.getElementById('py').style.background=ck.some(c=>t>=c&&t<c+0.15)?'rgba(109,40,217,.22)':''}
  {const p=(t%1.0);setT(CU0,{x:800-90*eio(clamp(p/0.6)),y:900-60*eio(clamp(p/0.6)),o:hide(t,0.4,ST[1]-0.05)?0:1,s:ck.some(c=>t>=c&&t<c+0.12)?0.85:1})}
  {const v=popV(t,0.9,ST[1]-0.05,540,1050);setT(CNT,v);document.getElementById('cn').textContent='Yes #'+Math.max(1,n)}
  setT(T1,cardV(t,ST[1],ST[5]-0.05,470));typ('q1',' /permissions',t,ST[1]+0.1,0.6);
  [ST[2],ST[3],ST[4]].forEach((a,k)=>{const v=popV(t,a,ST[5]-0.05,[220,540,860][k],800);if(k==2)v.x+=shake(t,W(4,3),10);setT(TL[k],v)});
  setT(SJ,cardV(t,ST[5],ST[9]-0.05,600));lines('sj',6,t,[ST[5]+0.1,ST[5]+0.3,ST[6],ST[8],ST[8]+0.2,ST[8]+0.3]);mark('sj2',t,W(6,1));mark('sj3',t,W(8,2));
  RUN.forEach((e,k)=>pop2(e,t,W(7,1)+k*0.3,ST[9]-0.05,[300,780][k],920));{const v=popV(t,W(8,9),ST[9]-0.05,540,1040);v.x+=shake(t,W(8,9),12);setT(GP,v)}
  OR.forEach((e,k)=>setT(e,cardV(t,ST[9]+k*0.08,ST[10]-0.05,500+k*150)));{const p=prog(t,ST[9]+0.3,0.5);setT(SCN2,{x:110,y:800-300*eio(p),o:hide(t,ST[9]+0.3,ST[10]-0.05)?0:1})}
  {const v=popV(t,W(9,1),ST[10]-0.05,540,990);v.r=-6;if(t>=W(9,1)&&t<W(9,1)+0.25)v.s*=1.25-(t-W(9,1));setT(DW,v)}
  showDoc(D4,t,ST[10],ST[12]-0.05,500);
  {const a=ST[11],tt=t-a;const x=tt<0.5?lerp(330,560,eio(clamp(tt/0.5))):560-160*eo3(clamp((tt-0.5)/0.4));setT(BUB,{x,y:860,o:hide(t,a,ST[12]-0.05)?0:1,r:tt>0.5?-6*Math.exp(-(tt-0.5)*4):0})}
  setT(WL,{x:860,y:860,o:hide(t,ST[11]-0.2,ST[12]-0.05)?0:1});pop2(XX,t,ST[11]+0.5,ST[12]-0.05,860,640);
  setT(PR2,cardV(t,ST[12],DUR+1,580));pop2(SV,t,ST[12]+0.3,DUR+1,540,880);
  {const p=eio(prog(t,ST[12]+0.5,0.5));setT(CU,{x:880-220*p,y:1060-140*p,o:hide(t,ST[12]+0.4,DUR+1)?0:1,s:(t>=ST[12]+1.05&&t<ST[12]+1.15)?0.85:1})}
}
