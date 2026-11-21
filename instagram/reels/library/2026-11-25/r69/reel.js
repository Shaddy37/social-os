const DUR=34.499, STAR_SRC='as/claude.svg';
const ST=[0.03, 2.803, 4.729, 9.335, 11.185, 12.843, 14.934, 16.933, 17.87, 20.462, 21.296, 25.167, 27.266, 30.782];
const EN=[2.503, 4.429, 9.035, 10.929, 12.543, 14.634, 16.651, 17.67, 20.162, 20.996, 24.967, 26.966, 30.482, 32.699];
const WT=[[0.03, 0.204, 0.42, 0.768, 0.941, 1.158, 1.722, 1.939, 2.243], [2.803, 3.074, 3.345, 3.616, 3.724, 4.104], [4.729, 5.002, 5.111, 5.492, 5.656, 5.874, 6.31, 6.637, 7.073, 7.291, 7.509, 7.618, 7.891, 8.272, 8.599, 8.817], [9.335, 9.48, 9.673, 9.915, 10.011, 10.301], [11.185, 11.417, 11.55, 11.782, 11.98, 12.146, 12.245, 12.411], [12.843, 13.134, 13.327, 13.521, 13.811, 14.005, 14.344], [14.934, 15.098, 15.302, 15.506, 15.793, 15.956, 16.12, 16.406], [16.933, 17.154], [17.87, 18.057, 18.291, 18.712, 18.899, 19.227, 19.507, 19.648, 19.788], [20.462, 20.67, 20.789], [21.296, 21.385, 21.606, 21.827, 21.96, 22.49, 22.711, 22.888, 23.331, 23.552, 23.64, 23.994, 24.304, 24.525, 24.702], [25.167, 25.322, 25.681, 25.99, 26.247, 26.504], [27.266, 27.467, 27.719, 27.919, 28.12, 28.522, 28.824, 29.276, 29.628, 29.879, 30.18], [30.782, 30.977, 31.173, 31.447, 31.603, 31.838, 32.034, 32.425]];
const SCN=[0, 2.803, 9.335, 14.934, 20.462, 27.266, 30.782];
const CAPS=[[0.03, 2.78, [["s", "You keep pasting the"], ["s", "same@0.94 instructions into"], ["m", "Claude@1.94 Code."]]], [2.8, 4.71, [["s", "Turn them into a"], ["m", "*skill,@3.72 once."]]], [4.73, 9.32, [["s", "Make a folder in dot"], ["s", "claude,@5.87 slash skills,"], ["m", "and@7.07 add a file called *SKILL *dot *md."]]], [9.34, 11.17, [["s", "At the top, a short"], ["m", "*description.@10.30"]]], [11.19, 12.82, [["s", "That's how Claude"], ["m", "knows@11.78 *when to load it."]]], [12.84, 14.91, [["m", "Below it, the *steps"], ["s", "you@13.81 always type."]]], [14.93, 16.91, [["m", "Now just type *slash,"], ["s", "and@15.79 the folder name."]]], [16.93, 17.85, [["b", "Or *don't."]]], [17.87, 20.44, [["s", "Ask what changed, and"], ["m", "Claude@18.90 loads it *by"], ["s", "*itself.@19.79"]]], [20.46, 21.28, [["m", "Here's the *trick."]]], [21.3, 25.15, [["s", "A line with an exclamation mark and"], ["s", "backticks@22.89 runs a"], ["m", "*command@23.64 *first, like git diff,"]]], [25.17, 27.25, [["s", "so Claude reads your"], ["m", "*real@26.25 *changes."]]], [27.27, 30.76, [["s", "And your old dot"], ["s", "claude,@28.12 slash commands"], ["m", "files?@29.28 They *still *work."]]], [30.78, 32.88, [["m", "*Save *this before you"], ["s", "paste@31.60 that checklist"], ["s", "again.@32.42"]]]];
// Reel 69 KINETIC: Claude Code skills. Facts: code.claude.com/docs/en/skills (read Nov 21, 2026).
const W=(i,j)=>WT[i][Math.min(j,WT[i].length-1)];
const HDS=[[0,'CLAUDE CODE','Stop pasting prompts'],[1,'STEP 1 OF 3','Make the folder',0,3],[3,'STEP 2 OF 3','Write SKILL.md',1,3],[6,'STEP 3 OF 3','Run it',2,3],[9,'THE TRICK','Live context'],[12,'OLD COMMANDS','Still work'],[13,'SKILLS','Save this',2,3]];
const HE=HDS.map(h=>HDR(h[1],h[2],h[3],h[4]));
// S0: same prompt pasted again and again
const CH=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}${[0,1,2].map(k=>`<div class="pst" id="p${k}"><span>Review my diff. Check errors, hardcoded values, missing tests.</span><em>${k?'again':'paste'}</em></div>`).join('')}</div>`,'card');
const AG=add(`<div class="pct g2">again?!</div>`);
// S1: path chips
const K1=key('skill','gr md');
const PATH=['.claude/','skills/','summarize-changes/','SKILL.md'].map((s,k)=>add(`<div class="fchip ${k==3?'gr':''}">${s}</div>`,'card'));
const AR=[0,1,2].map(()=>add(`<div class="arw">\u2193</div>`));
// S2: SKILL.md typed
const SK=CODE('SKILL.md',['<span class="c">---</span>','<span class="k">description:</span> Summarize my','  changes, flag anything risky.','<span class="c">---</span>','<span class="o">1.</span> Summarize in 3 bullets.','<span class="o">2.</span> List risks + missing tests.'],'sk');
const WHEN=add(`<div class="chip v">Claude reads this to decide when</div>`,'card');
const STEPS=add(`<div class="chip k">your steps, written once</div>`,'card');
// S3: run it
const KS=key('/');
const T3=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}<div class="ln2" id="r3a"><span class="pm">&gt;</span><span id="c3a"></span><span class="ret" id="rt3">return</span></div><div class="ln2" id="r3b"><span class="pm">&gt;</span><span id="c3b"></span></div><div class="out" id="o3">Skill(summarize-changes)</div></div>`,'card');
const AUTO=add(`<div class="here">loaded by itself</div>`,'card');
// S4: the trick
const TR=CODE('SKILL.md',['<span class="c">## Current changes</span>','<span class="x">!</span><span class="o">`</span>git diff HEAD<span class="o">`</span>'],'tr');
const O4=add(`<div class="card win">${WH('what Claude reads','as/claude.svg')}<div class="out" style="margin-top:22px" id="o4">src/auth.ts  | 12 ++++++--<br>src/api.ts   |  4 ++--</div></div>`,'card');
const D1=DOC('sk_inject.png','code.claude.com/docs/en/skills \u00b7 real page');
// S5: old commands
const D2=DOC('sk_merged.png','code.claude.com/docs/en/skills \u00b7 real page');
const OK5=add(`<div class="card ckr" id="ok5"><span>.claude/commands/</span><i>\u2713</i></div>`,'card');
// S6: CTA
const FIC=add(`<div class="fic"><div class="ln3"><i></i><i style="width:70%"></i><i style="width:85%"></i></div><b>SKILL.md</b><div class="bar"></div></div>`,'card');
const SV=add(`<div class="here" style="height:110px;font-size:54px;padding:0 54px">Save this</div>`,'card');const CU=CURS();
function scenes(t){
  HE.forEach((e,i)=>{const a=i?ST[HDS[i][0]]:-0.4,b=i<HE.length-1?ST[HDS[i+1][0]]-0.05:DUR+1;setT(e,labV(t,a,b,540,290))});
  // S0
  setT(CH,cardV(t,-0.3,ST[1]-0.05,640));for(let k=0;k<3;k++){const p=eo3(prog(t,0.15+k*0.7,0.3));const e=document.getElementById('p'+k);e.style.opacity=p;e.style.transform=`translateY(${(1-p)*30}px)`}
  {const v=popV(t,2.0,ST[1]-0.05,540,1010);v.r=-4+shake(t,2.0,6);setT(AG,v)}
  // S1
  {const v=popV(t,ST[1],ST[2]-0.05,540,640);v.s*=1.15;setT(K1,v);press(K1,t,ST[1]+0.45)}
  const pa=[W(2,4),W(2,6),W(2,9),W(2,13)];PATH.forEach((e,k)=>pop2(e,t,pa[k],ST[3]-0.05,540,440+k*165));AR.forEach((e,k)=>setT(e,{x:540,y:522+k*165,o:eo3(prog(t,pa[k+1]-0.1,0.2))*(1-eo3(prog(t,ST[3]-0.05,0.2)))}));
  // S2
  setT(SK,cardV(t,ST[3],ST[6]-0.05,620));lines('sk',6,t,[ST[3]+0.1,ST[3]+0.35,ST[3]+0.6,ST[3]+0.85,ST[5]+0.1,ST[5]+0.5]);mark('sk1',t,ST[4]);mark('sk2',t,ST[4]+0.25);mark('sk4',t,W(5,3));mark('sk5',t,W(5,3)+0.3);
  pop2(WHEN,t,ST[4]+0.2,ST[5]-0.05,540,1010);pop2(STEPS,t,ST[5]+0.3,ST[6]-0.05,540,1010);
  // S3
  {const v=popV(t,ST[6],ST[7]-0.05,540,450);v.s*=0.8;setT(KS,v);press(KS,t,W(6,3))}
  setT(T3,cardV(t,ST[6]+0.4,ST[9]-0.05,780));typ('c3a',' /summarize-changes',t,W(6,4),0.7);document.getElementById('rt3').style.opacity=t>=W(6,7)?1:0;
  {const r=document.getElementById('r3a');r.style.opacity=t>=ST[7]?0.3:1;r.style.textDecoration=t>=ST[7]?'line-through':'none'}
  typ('c3b',' what did I change?',t,ST[8]+0.1,0.8);op('o3',eo3(prog(t,W(8,5),0.3)));pop2(AUTO,t,W(8,6),ST[9]-0.05,540,1060);
  // S4
  setT(TR,cardV(t,ST[9],ST[11]-0.05,460));lines('tr',2,t,[ST[9]+0.1,ST[9]+0.3]);mark('tr1',t,W(10,4));
  setT(O4,cardV(t,W(10,8),ST[11]-0.05,800));op('o4',eo3(prog(t,W(10,13),0.3)));
  showDoc(D1,t,ST[11],ST[12]-0.05,640);
  // S5
  showDoc(D2,t,ST[12],ST[13]-0.05,560);setT(OK5,cardV(t,ST[12]+0.4,ST[13]-0.05,900));document.getElementById('ok5').classList.toggle('on',t>=W(12,9));
  // S6
  {const v=popV(t,ST[13],DUR+1,540,560);v.r=4*Math.sin(t*3);setT(FIC,v)}pop2(SV,t,ST[13]+0.3,DUR+1,540,900);
  {const p=eio(prog(t,ST[13]+0.5,0.5));setT(CU,{x:880-220*p,y:1080-140*p,o:hide(t,ST[13]+0.4,DUR+1)?0:1,s:(t>=ST[13]+1.05&&t<ST[13]+1.15)?0.85:1})}
  SV.style.transform+=` scale(${t>=ST[13]+1.05&&t<ST[13]+1.2?0.94:1})`;
}
