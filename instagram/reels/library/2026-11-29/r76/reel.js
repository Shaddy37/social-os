const DUR=38.523, STAR_SRC='as/claude.svg';
const ST=[0.03, 2.96, 4.912, 7.569, 12.481, 15.625, 17.912, 20.846, 23.845, 24.685, 28.496, 29.319, 31.319, 34.247];
const EN=[2.76, 4.612, 7.337, 12.181, 15.325, 17.678, 20.546, 23.545, 24.421, 28.196, 29.119, 31.119, 33.947, 36.723];
const WT=[[0.03, 0.343, 0.567, 0.746, 0.925, 1.149, 1.417, 1.82, 2.133, 2.223, 2.536], [2.96, 3.511], [4.912, 5.126, 5.554, 5.768, 6.125, 6.624, 6.909], [7.569, 7.788, 8.118, 8.557, 8.941, 9.216, 9.436, 9.71, 10.039, 10.424, 10.698, 11.138, 11.357, 11.467, 11.742], [12.481, 12.688, 12.843, 13.153, 13.257, 13.515, 13.67, 13.929, 14.188, 14.601, 14.808, 14.963], [15.625, 15.804, 16.161, 16.473, 16.696, 16.919, 17.276], [17.912, 18.076, 18.323, 18.529, 18.611, 18.941, 19.188, 19.27, 19.434, 19.64, 19.928, 20.134, 20.34], [20.846, 21.023, 21.244, 21.421, 21.864, 22.173, 22.616, 22.882, 23.059, 23.236], [23.845, 24.029, 24.133, 24.264], [24.685, 24.922, 25.159, 25.444, 25.728, 25.918, 26.393, 26.82, 27.01, 27.389, 27.484, 27.816], [28.496, 28.722], [29.319, 29.503, 29.873, 30.103, 30.38, 30.657], [31.319, 31.577, 31.937, 32.143, 32.607, 32.814, 33.123, 33.329, 33.741], [34.247, 34.435, 34.623, 34.773, 34.923, 35.11, 35.298, 35.448, 35.673, 35.898, 36.236]];
const SCN=[0, 2.96, 7.569, 15.625, 20.846, 23.845, 28.496, 34.247];
const CAPS=[];
// Reel 76: Claude Code sandbox. Kinetic Type.
const Y=1380;
const K0=KT("s:Claude Code can run your|M:shell commands|s:inside a|B:*locked* *box.*",Y,0);
const K1=KT("s:Type|B:*/sandbox.*",Y,1);
const K2=KT("s:It works on|M:Mac, Linux, and WSL2.",Y,2);
const K3=KT("s:Now every command Claude runs|M:can only write|s:inside your project|s:and a temp folder.",Y,3);
const K4=KT("s:Try to touch a file|s:in your home folder,|B:and it *fails.*",Y,4);
const K5=KT("s:The network starts with|B:*zero*|M:allowed domains.",Y,5);
const K6=KT("s:The first time a command|s:needs a new one,|M:Claude Code *asks* you.",Y,6);
const K7=KT("s:And it's the|M:*operating* *system*|s:enforcing this,|B:not the model.",Y,7);
const K8=KT("s:Here's the|B:best *part.*",Y,8);
const K9=KT("s:Pick|M:*auto* *allow* mode,|s:and sandboxed commands run|B:without a single prompt.",Y,9);
const K10=KT("B:One *catch.*",Y,10);
const K11=KT("s:The sandbox only wraps|M:*shell* commands.",Y,11);
const K12=KT("M:File edits, MCP servers,|s:and hooks|B:run *outside* it.",Y,12);
const K13=KT("s:Save this for the next time|s:you think about|M:skipping *permissions.*",Y,13);
const BX=add(`<div class="xbox"></div>`,'card');const LK=add(`<div class="xlock"></div>`,'card');
const CM=['npm test','git status','curl api.example.com','rm -rf build'].map(s=>PILL(s));
const T1=CODE('Terminal',['<span class="pm">&gt;</span> /sandbox','<b style="color:#E9A6FF">Mode</b>   Overrides   Config','( ) regular permissions','(o) auto-allow'],'t1l','sm');
const OS=['macOS','Linux','WSL2'].map(s=>PILL('&#10003; '+s,'gn'));
const WR=ROWS('write access',['<span class="d"></span>~/my-app &nbsp;<b style="color:#16A34A">writable</b>','<span class="d"></span>temp folder &nbsp;<b style="color:#16A34A">writable</b>','<span class="d" style="background:#EF4444;box-shadow:0 0 0 6px rgba(239,68,68,.15)"></span>~/ (home) &nbsp;<b style="color:#DC2626">blocked</b>'],'wr');
const T4=CODE('Terminal',['$ touch ~/sandbox-probe','<span style="color:#F87171">Operation not permitted</span>'],'t4l');
const NET=ROWS('allowed domains',['<span style="color:#A0A0AC;font-family:JB">[ ]  empty</span>'],'nt');
const ASK=add(`<div class="xtoast"><img src="as/claudecode.svg"><div><b>Allow network access?</b><span>registry.npmjs.org</span></div></div>`,'card');
const SH1=SH('sb_what.png',920);
const OSB=PILL('enforced by the OS','a');
const MODE=[PILL('regular permissions'),PILL('auto-allow')];
const PR=[0,1,2,3].map(k=>add(`<div class="xtoast" style="width:640px"><img src="as/claudecode.svg"><div><b>Allow this command?</b><span>npm run build</span></div></div>`,'card'));
const SH2=SH('sb_auto.png',920);
const SH3=SH('sb_out.png',920);
const IN=PILL('&#10003; shell commands','gn');const OUT=['file edits','MCP servers','hooks'].map(s=>PILL(s));
const SV=BTN('Save'),CU=CURS();
function scenes(t){
 const E=DUR+1;
 kt(K0,t,0,S(1));
 {const a=0,b=S(1);setT(BX,{x:540,y:640,s:0.9+0.1*spring(prog(t,0,0.6)),o:eo3(prog(t,0,0.2))*(1-eo3(prog(t,b,0.25)))});
  CM.forEach((e,k)=>{const ph=t*1.7+k*1.6;setT(e,{x:540+250*Math.sin(ph),y:640+190*Math.cos(ph*0.8+k),o:eo3(prog(t,0.2+k*0.2,0.3))*(1-eo3(prog(t,b,0.25))),s:0.85})});
  pop2(LK,t,W(0,8),b,540,640,1.4)}
 kt(K1,t,S(1),S(2));kt(K2,t,S(2),S(3));setT(T1,cardV(t,S(1),S(3),600));lines('t1l',4,t,[S(1)+0.2,S(1)+0.7,S(1)+0.9,S(1)+1.0]);
 OS.forEach((e,k)=>pop2(e,t,W(2,3)+k*0.25,S(3),250+k*290,960));
 kt(K3,t,S(3),S(4));setT(WR,cardV(t,S(3),S(5),560));rowsIn('wr',3,t,[W(3,6),W(3,11),W(3,13)]);
 kt(K4,t,S(4),S(5));setT(T4,cardV(t,S(4)+0.05,S(5),900));lines('t4l',2,t,[S(4)+0.2,W(4,11)]);T4.style.marginLeft=shake(t,W(4,11),18)+'px';
 kt(K5,t,S(5),S(6));kt(K6,t,S(6),S(7));setT(NET,cardV(t,S(5),S(7),600));rowsIn('nt',1,t,[W(5,4)]);
 {const pi=eo5(prog(t,W(6,6),0.45)),po=eo3(prog(t,S(7),0.25));setT(ASK,{x:540+(1-pi)*500,y:820,o:pi*(1-po)})}
 kt(K7,t,S(7),S(8));shotIn(SH1,t,S(7)+0.05,S(8),540,600,-12);pop2(OSB,t,W(7,4),S(8),540,900,1.2);
 kt(K8,t,S(8),S(9));kt(K9,t,S(9),S(10));
 MODE.forEach((e,k)=>{pop2(e,t,S(8)+0.1+k*0.15,S(10),540,430+k*150);e.classList.toggle('a',k==1&&t>W(9,2))});
 PR.forEach((e,k)=>{const a=S(8)+0.4+k*0.18;const fly=eo3(prog(t,W(9,9)+k*0.08,0.5));setT(e,{x:540+fly*900,y:740+k*70,o:eo3(prog(t,a,0.25))*(1-fly)*(1-eo3(prog(t,S(10),0.2))),r:fly*12})});
 shotIn(SH2,t,W(9,10),S(10),540,1010,10);
 kt(K10,t,S(10),S(11));kt(K11,t,S(11),S(12));kt(K12,t,S(12),S(13));shotIn(SH3,t,S(10)+0.05,S(13),540,520,-10);
 pop2(IN,t,W(11,4),S(13),540,760,1.2);OUT.forEach((e,k)=>{pop2(e,t,W(12,[0,2,5][k]),S(13),540,880+k*112);e.style.color='#DC2626'});
 kt(K13,t,S(13),E);cta(SV,CU,t,S(13),540,760,'Save','Saved');
}
