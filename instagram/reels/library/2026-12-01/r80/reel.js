const DUR=44.574, STAR_SRC='as/star.png';
const ST=[0.03, 4.343, 7.621, 11.227, 14.614, 19.328, 20.323, 25.812, 28.803, 32.571, 37.462, 40.012];
const EN=[4.043, 7.321, 10.927, 14.414, 19.028, 20.023, 25.512, 28.503, 32.271, 37.162, 39.712, 42.774];
const WT=[[0.03, 0.219, 0.455, 0.691, 0.974, 1.116, 1.352, 1.682, 2.013, 2.343, 2.532, 2.674, 2.957, 3.193, 3.524, 3.713], [4.343, 4.624, 5.017, 5.298, 5.635, 5.86, 6.029, 6.254, 6.535, 6.928], [7.621, 8.016, 8.164, 8.411, 8.608, 8.805, 9.249, 9.496, 9.743, 10.187, 10.384, 10.631], [11.227, 11.411, 11.84, 12.33, 13.004, 13.494, 13.74, 14.046], [14.614, 14.804, 15.184, 15.374, 15.564, 15.69, 16.07, 16.45, 16.64, 17.084, 17.274, 17.654, 17.907, 18.268, 18.458], [19.328, 19.475, 19.621, 19.803], [20.323, 20.467, 21.091, 21.332, 21.668, 21.956, 22.244, 22.485, 22.677, 22.917, 23.157, 23.301, 23.686, 24.07, 24.31, 24.455, 24.647, 24.839, 25.031], [25.812, 25.985, 26.332, 26.506, 26.94, 27.157, 27.287, 27.548, 27.721, 27.982, 28.156], [28.803, 29.088, 29.373, 29.515, 29.895, 30.18, 30.323, 30.893, 31.32, 31.701, 31.891], [32.571, 32.789, 33.518, 34.247, 34.465, 34.975, 35.486, 35.777, 36.142, 36.506, 36.797], [37.462, 37.671, 37.828, 38.142, 38.404, 38.927], [40.012, 40.201, 40.39, 40.504, 40.655, 40.92, 41.071, 41.336, 41.526, 41.79, 42.055, 42.245, 42.358, 42.472]];
const SCN=[0, 4.343, 7.621, 11.227, 19.328, 28.803, 32.571, 37.462, 40.012];
const CAPS=[];
// Reel 80: Qwen Code, open source coding agent. Kinetic Type.
const Y=1380;
const KK=[KT("s:The Qwen team built an|M:*open* *source*|M:coding agent,|s:and it works with|B:almost any model.",Y,0),
KT("s:It's called|B:*Qwen* *Code,*|s:and it has over|B:30,000 stars.",Y,1),
KT("s:Install it with|M:one npm command,|s:open your project,|B:and type *qwen.*",Y,2),
KT("s:It speaks|M:OpenAI, Anthropic,|M:Gemini, and Qwen|s:APIs.",Y,3),
KT("s:Or point it at a|M:*local* model|s:in Ollama or vLLM,|B:and switch at runtime.",Y,4),
KT("s:Now the|B:wild *part.*",Y,5),
KT("s:An experimental mode called|B:*Agent* *Arena*|s:runs the same task on|M:several models,|s:each in its own git worktree.",Y,6),
KT("s:You compare the solutions|M:side by side,|s:and merge|B:the *winner.*",Y,7),
KT("B:*/goal*|s:keeps it working until an|M:independent verifier|s:accepts the result.",Y,8),
KT("s:On SWE-bench Verified,|s:it scores around|B:*77%*|s:with Qwen 3.7 Max.",Y,9),
KT("s:And it reads your|M:*AGENTS.md*|s:automatically.",Y,10),
KT("s:Send this to the friend who thinks|M:good coding agents|B:have to be *closed.*",Y,11)];
const T0=CODE('qwen',['<span class="pm">&gt;</span> Explain this repository and','  show me where to start.'],'t0');
const MD=['Qwen','GPT','Gemini','local'].map(s=>PILL(s,'a'));
const OG=SH('og_QwenLM_qwen-code.png',900);const STAR=add(`<div class="xhero" style="font-size:150px">0</div>`);
const T2=CODE('Terminal',['$ npm install -g @qwen-code/qwen-code@latest','$ cd my-project','$ qwen'],'t2','sm');
const PR=['OpenAI','Anthropic','Gemini','Qwen'].map(s=>PILL(s));
const LOC=[PILL('Ollama','gn'),PILL('vLLM','gn')];const SH1=SH('qw_proto.png',920);
const LN=['model A','model B','model C'].map((m,k)=>add(`<div class="xlane"><span>${m}</span><div class="bar"><i id="ln${k}"></i></div></div>`,'card'));
const WT2=PILL('git worktree x3');const MRG=BTN('Merge winner');const SH2=SH('qw_arena.png',920);
const ND=[['agent','works'],['verifier','checks']].map((n,k)=>add(`<div class="xnode">${n[0]}<small>${n[1]}</small></div>`,'card'));
const OK=PILL('&#10003; accepted','gn');const SH3=SH('qw_arena.png',900);
const HE=add(`<div class="xhero">77%</div>`);const SH4=SH('qw_bench_c.png',920);
const AM=add(`<div class="xk g" style="font-size:64px;padding:0 44px">AGENTS.md</div>`,'card');
const SD=BTN('Send'),CU=CURS();
function scenes(t){const E=DUR+1;
 KK.forEach((k,i)=>kt(k,t,S(i),i<11?S(i+1):E));
 setT(T0,cardV(t,0.05,S(1),520));lines('t0',2,t,[0.15,0.5]);
 MD.forEach((e,k)=>pop2(e,t,W(0,13)+k*0.15,S(1),180+k*240,800,1.2));
 shotIn(OG,t,S(1),S(2),540,560,-12);{const p=eo3(prog(t,W(1,7),0.9));STAR.textContent=fmt(30861*p);pop2(STAR,t,W(1,7),S(2),540,930,0.6)}
 setT(T2,cardV(t,S(2),S(3),600));lines('t2',3,t,[S(2)+0.1,W(2,6),W(2,10)]);
 PR.forEach((e,k)=>pop2(e,t,W(3,[1,2,3,5][k]),S(5),300+(k%2)*480,450+Math.floor(k/2)*140,1.2));
 LOC.forEach((e,k)=>pop2(e,t,W(4,[8,10][k]),S(5),300+k*480,760,1.2));shotIn(SH1,t,W(4,1),S(5),540,960,10);
 {const a=S(5),b=S(8);LN.forEach((e,k)=>{pop2(e,t,a+0.15+k*0.12,b,540,470+k*150,0.8);
   const sp=[0.62,0.9,0.75][k];const p=clamp((t-W(6,6))/(3.2/sp))*(k==1?1:0.9);document.getElementById('ln'+k).style.width=(p*100)+'%';e.classList.toggle('win',k==1&&t>W(7,9))});
  pop2(WT2,t,W(6,17),S(7),540,920,1.0);pop2(MRG,t,W(7,8),b,540,940,1.2);MRG.classList.toggle('dn',t>W(7,9)+0.2);shotIn(SH2,t,S(7)+0.2,b,540,1090,-8)}
 ND.forEach((e,k)=>{const ang=(t-S(8))*1.6+k*Math.PI;pop2(e,t,S(8)+k*0.2,S(9),540+230*Math.cos(ang),620+120*Math.sin(ang),1.0)});
 pop2(OK,t,W(8,8),S(9),540,860,1.3);setT(SH3,{x:0,y:0,o:0});
 pop2(HE,t,W(9,6),S(10),540,560,1.2);shotIn(SH4,t,S(9)+0.1,S(10),540,900,-10);
 pop2(AM,t,W(10,3),S(11),540,700,1.3);
 cta(SD,CU,t,S(11),540,760,'Send','Sent');
}
