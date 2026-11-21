const DUR=30.851, STAR_SRC='as/claude.svg';
const ST=[0.03, 3.481, 6.649, 10.149, 11.167, 13.224, 15.852, 19.052, 20.079, 22.686, 23.894, 24.511, 26.723];
const EN=[3.181, 6.349, 9.666, 10.891, 12.956, 15.552, 18.752, 19.826, 22.486, 23.594, 24.159, 26.423, 29.051];
const WT=[[0.03, 0.213, 0.395, 0.578, 0.898, 1.035, 1.126, 1.446, 1.765, 1.948, 2.085, 2.359, 2.542, 2.77], [3.481, 3.702, 4.011, 4.231, 4.364, 4.584, 4.849, 5.026, 5.202, 5.467, 5.82, 6.129], [6.649, 6.947, 7.096, 7.357, 7.543, 7.729, 7.878, 8.288, 8.437, 8.66, 8.809, 8.995, 9.293, 9.405], [10.149, 10.365, 10.489, 10.674], [11.167, 11.38, 11.508, 11.679, 11.934, 12.062, 12.275, 12.658], [13.224, 13.37, 13.758, 13.952, 14.146, 14.388, 14.679, 14.825, 15.019], [15.852, 16.112, 16.335, 16.484, 16.707, 16.967, 17.302, 17.451, 17.748, 17.971, 18.194, 18.306, 18.454], [19.052, 19.22, 19.321, 19.422, 19.489], [20.079, 20.262, 20.408, 20.736, 20.809, 21.064, 21.21, 21.283, 21.502, 21.648, 21.757, 21.939, 22.158], [22.686, 22.83, 23.212], [23.894, 24.0], [24.511, 24.719, 25.01, 25.218, 25.467, 25.758, 25.924, 26.257], [26.723, 26.917, 27.111, 27.227, 27.383, 27.732, 27.887, 28.159, 28.43, 28.624, 28.779]];
const SCN=[0, 3.481, 11.167, 19.052, 23.894, 26.723];
const CAPS=[[0.03, 3.46, [["s", "You can tag Claude in"], ["s", "a@1.03 GitHub issue, and it"], ["m", "opens@2.09 the pull request."]]], [3.48, 6.63, [["s", "Open Claude Code in"], ["s", "your@4.36 repo, and run"], ["m", "*slash@5.20 *install *GitHub *app."]]], [6.65, 10.13, [["s", "Install the Claude app, pick the"], ["m", "workflows,@7.88 and *merge"], ["s", "the@8.66 pull request it makes."]]], [10.15, 11.15, [["m", "That's the *whole"], ["s", "*setup.@10.67"]]], [11.17, 13.2, [["s", "Now, in any issue or"], ["m", "pull@12.06 request, *write:"]]], [13.22, 15.83, [["m", "*at *Claude, fix the"], ["s", "type@14.15 error in the"], ["s", "dashboard.@15.02"]]], [15.85, 19.03, [["s", "Claude reads the code,"], ["s", "pushes@16.71 commits, and"], ["m", "*replies@17.45 right there in the thread."]]], [19.05, 20.06, [["m", "Want it on a *schedule?"]]], [20.08, 22.67, [["s", "Give the workflow a"], ["m", "prompt@20.81 and a *cron, and"], ["s", "it@21.65 runs every morning,"]]], [22.69, 23.87, [["m", "no mention *needed."]]], [23.89, 24.49, [["b", "One *rule."]]], [24.51, 26.7, [["m", "Only people with *write"], ["s", "*access@25.47 can trigger it."]]], [26.72, 29.23, [["s", "Send this to the"], ["s", "teammate@27.38 who leaves"], ["m", "issues@28.16 open for *weeks."]]]];
// Reel 73 KINETIC: Claude Code GitHub Actions. Facts: code.claude.com/docs/en/github-actions (read Nov 21, 2026).
const W=(i,j)=>WT[i][Math.min(j,WT[i].length-1)];
const HDS=[[0,'GITHUB + CLAUDE CODE','Tag @claude'],[1,'SETUP','One command'],[4,'USE IT','Mention @claude'],[7,'ON A SCHEDULE','No mention needed'],[10,'ONE RULE','Write access only'],[12,'@CLAUDE','Send this']];
const HE=HDS.map(h=>HDR(h[1],h[2],h[3],h[4]));
const IS=add(`<div class="card gh"><div class="tt">Dashboard crashes on empty list</div><div class="mt2"><span class="bd">Open</span>issue \u00b7 opened by you</div></div>`,'card');
const CM0=add(`<div class="card cm"><div class="av">Y</div><div class="bx"><div class="nm">you</div><div class="tx" id="x0"></div></div></div>`,'card');
const PRC=add(`<div class="card gh"><div class="mt2" style="margin-top:0"><span class="bd pr">Pull request</span>opened by claude</div><div class="tt" style="margin-top:14px">Fix crash on empty list</div></div>`,'card');
const T1=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}<div class="ln2"><span class="pm">&gt;</span><span id="q1"></span></div></div>`,'card');
const CK=['Install the Claude app','Pick the workflows','Merge the setup PR'].map((s,k)=>add(`<div class="card ckr" id="ck${k}"><span>${s}</span><i>\u2713</i></div>`,'card'));
const SD=add(`<div class="stamp">SETUP DONE</div>`,'card');
const CM1=add(`<div class="card cm"><div class="av">Y</div><div class="bx"><div class="nm">you <em>comment</em></div><div class="tx" id="x1"></div></div></div>`,'card');
const CM2=add(`<div class="card cm"><div class="av cl2"><img src="as/claude.svg"></div><div class="bx"><div class="nm">claude <em>bot</em></div><div class="tx">Read the code, pushed a fix and opened a pull request.</div></div></div>`,'card');
const CP=['reads the code','pushes commits'].map(s=>add(`<div class="chip v">${s}</div>`,'card'));
const YM=CODE('.github/workflows/daily.yml',['<span class="k">on:</span>','  <span class="k">schedule:</span>','    - <span class="k">cron:</span> <span class="s">"0 9 * * *"</span>','<span class="k">steps:</span>','  - <span class="k">uses:</span> anthropics/claude-code-action@v1','    <span class="k">with:</span>','      <span class="k">prompt:</span> <span class="s">"Summarize yesterday\'s commits"</span>'],'ym','sm');
const NM=add(`<div class="chip k"><s>@claude</s> not needed</div>`,'card');
const D4=DOC('gh_write.png','code.claude.com/docs/en/github-actions \u00b7 real page');
const WA=[['write access \u2713','gn'],['no write access \u2715','r']].map(([s,c])=>add(`<div class="chip ${c}">${s}</div>`,'card'));
const IS2=add(`<div class="card gh"><div class="tt">Fix the login redirect</div><div class="mt2"><span class="bd">Open</span>opened 3 weeks ago</div></div>`,'card');const SV=add(`<div class="here" style="height:110px;font-size:54px;padding:0 54px">Send this</div>`,'card');const CU=CURS();
function scenes(t){
  HE.forEach((e,i)=>{const a=i?ST[HDS[i][0]]:-0.4,b=i<HE.length-1?ST[HDS[i+1][0]]-0.05:DUR+1;setT(e,labV(t,a,b,540,290))});
  setT(IS,cardV(t,-0.3,ST[1]-0.05,470));setT(CM0,cardV(t,0.5,ST[1]-0.05,680));{const s='@claude fix this',n=Math.round(s.length*clamp((t-W(0,2))/0.6));document.getElementById('x0').innerHTML=s.slice(0,n).replace('@claude','<b>@claude</b>')}
  setT(PRC,cardV(t,W(0,10),ST[1]-0.05,900));
  setT(T1,cardV(t,ST[1],ST[4]-0.05,430));typ('q1',' /install-github-app',t,W(1,8),0.8);
  const ca=[W(2,1),W(2,5),W(2,9)];CK.forEach((e,k)=>{setT(e,cardV(t,ST[1]+0.6+k*0.1,ST[4]-0.05,620+k*150));document.getElementById('ck'+k).classList.toggle('on',t>=ca[k])});
  {const v=popV(t,ST[3],ST[4]-0.05,540,1060);v.r=-5;setT(SD,v)}
  setT(CM1,cardV(t,ST[4],ST[7]-0.05,500));{const s='@claude fix the type error in the dashboard',n=Math.round(s.length*clamp((t-ST[5])/1.4));document.getElementById('x1').innerHTML=s.slice(0,n).replace('@claude','<b>@claude</b>')}
  setT(CM2,cardV(t,W(6,6),ST[7]-0.05,760));CP.forEach((e,k)=>pop2(e,t,[W(6,1),W(6,4)][k],ST[7]-0.05,[300,780][k],980));
  setT(YM,cardV(t,ST[7],ST[10]-0.05,600));lines('ym',7,t,[ST[7]+0.1,ST[7]+0.25,W(8,7),ST[8],ST[8]+0.15,ST[8]+0.3,W(8,4)]);mark('ym2',t,W(8,7));mark('ym6',t,W(8,4));pop2(NM,t,ST[9],ST[10]-0.05,540,1010);
  showDoc(D4,t,ST[10],ST[12]-0.05,520);WA.forEach((e,k)=>{const v=popV(t,[W(11,3),W(11,6)][k],ST[12]-0.05,540,[800,930][k]);if(k)v.x+=shake(t,W(11,6),12);setT(e,v)});
  setT(IS2,cardV(t,ST[12],DUR+1,560));pop2(SV,t,ST[12]+0.3,DUR+1,540,860);
  {const p=eio(prog(t,ST[12]+0.5,0.5));setT(CU,{x:880-220*p,y:1040-140*p,o:hide(t,ST[12]+0.4,DUR+1)?0:1,s:(t>=ST[12]+1.05&&t<ST[12]+1.15)?0.85:1})}
}
