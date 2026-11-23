const DUR=34.879, STAR_SRC='as/star.png';
const ST=[0.03, 3.796, 5.631, 10.145, 12.902, 15.228, 16.948, 19.815, 21.601, 24.024, 24.794, 27.438, 30.791];
const EN=[3.504, 5.631, 9.845, 12.602, 14.928, 16.748, 19.515, 21.401, 23.724, 24.594, 27.138, 30.491, 33.079];
const WT=[[0.03, 0.328, 0.626, 0.725, 0.973, 1.32, 1.618, 1.916, 2.114, 2.362, 2.71, 3.007, 3.305], [3.796, 4.195, 4.754], [5.631, 5.86, 6.109, 6.295, 6.607, 6.918, 7.354, 7.852, 8.101, 8.475, 8.786, 9.097, 9.409], [10.145, 10.424, 10.815, 11.038, 11.261, 11.652, 11.876, 12.267], [12.902, 13.104, 13.266, 13.429, 13.55, 13.753, 14.077, 14.28, 14.442, 14.645], [15.228, 15.434, 15.844, 16.091, 16.255, 16.419], [16.948, 17.285, 17.488, 18.772, 19.245], [19.815, 20.066, 20.358, 20.567, 20.775, 20.942, 21.151], [21.601, 21.79, 22.12, 22.356, 22.639, 23.016, 23.158, 23.441], [24.024, 24.231], [24.794, 25.023, 25.537, 25.88, 26.166, 26.338, 26.509], [27.438, 27.567, 27.825, 28.04, 28.384, 28.556, 28.814, 28.943, 29.373, 29.545, 29.889], [30.791, 30.995, 31.199, 31.485, 31.649, 31.975, 32.18, 32.425, 32.548, 32.793]];
const SCN=[0, 3.796, 5.631, 12.902, 19.815, 24.024, 27.438, 30.791];
const CAPS=[];
// Reel 81: Codex AGENTS.md. Kinetic Type.
const Y=1380;
const KK=[KT("M:*Codex* reads a file|s:before every task,|s:and most people|B:never write it.",Y,0),
KT("s:It's called|B:*AGENTS.md.*",Y,1),
KT("s:Put one in your home|M:*.codex* folder,|s:and every repo|B:gets your rules.",Y,2),
KT("s:Like always|M:run the tests,|s:and prefer|B:*pnpm.*",Y,3),
KT("s:Then add one at your|M:*project* root|s:for team rules.",Y,4),
KT("s:Need different rules|B:for one *folder?*",Y,5),
KT("s:Drop an|M:*AGENTS.override.md*|s:inside it.",Y,6),
KT("s:Codex merges them|B:from the *root*|B:down.",Y,7),
KT("s:The|B:closer file *wins,*|s:because it comes last.",Y,8),
KT("B:One *limit.*",Y,9),
KT("s:The combined files|s:stop at|B:*32* kilobytes.",Y,10),
KT("s:To check what loaded,|s:ask Codex to|M:*summarize* the current|B:instructions.",Y,11),
KT("s:Save this before you|M:explain your stack|s:to Codex again.",Y,12)];
const LG=add(`<div class="xlogo"><img src="as/lg_openai.png"></div>`,'card');
const MISS=add(`<div class="xk" style="font-size:60px;padding:0 40px;opacity:.5;border-style:dashed">AGENTS.md ?</div>`,'card');
const AM=add(`<div class="xk g" style="font-size:72px;padding:0 48px">AGENTS.md</div>`,'card');
const C2=CODE('~/.codex/AGENTS.md',['# ~/.codex/AGENTS.md','## Working agreements','- Always run `npm test` after','  modifying JavaScript files.','- Prefer `pnpm` when installing','  dependencies.'],'c2');
const RP=['repo-1','repo-2','repo-3'].map(s=>PILL(s));const SH1=SH('cx_global.png',900);
const TR=ROWS('instruction chain',['<span class="d"></span>~/.codex/AGENTS.md &nbsp;<b style="color:#8A8A96">global</b>','<span class="d"></span>AGENTS.md &nbsp;<b style="color:#8A8A96">project root</b>','<span class="d"></span>services/payments/AGENTS.override.md'],'tr',900);
const ST3=['global','project','payments override'].map((s,k)=>add(`<div class="xlane" style="width:760px"><span>${k+1}. ${s}</span></div>`,'card'));
const WIN=PILL('last one wins','a');const SH2=SH('cx_merge.png',920);
const MT=meterEl('m1','combined size');const SH3=SH('cx_limit.png',900);
const T5=CODE('Terminal',['$ codex --ask-for-approval never','  "Summarize the current instructions."'],'t5','sm');const SH4=SH('cx_verify.png',900);
const SV=BTN('Save'),CU=CURS();
function scenes(t){const E=DUR+1;
 KK.forEach((k,i)=>kt(k,t,S(i),i<12?S(i+1):E));
 pop2(LG,t,0.05,S(1),540,480,1.2);LG.style.marginTop=fl(t)+'px';pop2(MISS,t,W(0,4),S(1),540,850,0.8);MISS.style.marginLeft=shake(t,W(0,11),12)+'px';
 pop2(AM,t,S(1),S(2),540,640,1.4);
 setT(C2,cardV(t,S(2),S(4),540));lines('c2',6,t,[S(2)+0.1,S(2)+0.3,S(3),S(3)+0.3,W(3,6),W(3,6)+0.3]);mark('c22',t,W(3,2));mark('c24',t,W(3,6));
 RP.forEach((e,k)=>pop2(e,t,W(2,9)+k*0.18,S(3),250+k*290,890,1.1));shotIn(SH1,t,W(2,10),S(3),540,1060,10);
 setT(TR,cardV(t,S(4),S(7),560));rowsIn('tr',3,t,[S(4)+0.1,W(4,6),W(6,2)]);
 ST3.forEach((e,k)=>{pop2(e,t,S(7)+0.1+k*0.3,S(9),540,450+k*140,0.8);e.classList.toggle('win',k==2&&t>W(8,3))});
 pop2(WIN,t,W(8,3),S(9),540,880,1.3);shotIn(SH2,t,W(7,4),S(9),540,1060,-10);
 setT(MT,cardV(t,S(9),S(11),560));{const v=100*eo3(prog(t,W(10,3),1.2));meterSet('m1',v,Math.round(v*0.32)+' KiB')}
 shotIn(SH3,t,W(10,5),S(11),540,820,10);
 setT(T5,cardV(t,S(11),S(12),560));lines('t5',2,t,[W(11,4),W(11,8)]);shotIn(SH4,t,W(11,9),S(12),540,880,-10);
 cta(SV,CU,t,S(12),540,760,'Save','Saved');
}
