const DUR=43.601, STAR_SRC='as/claude.svg';
const ST=[0.03, 4.434, 8.087, 13.141, 16.858, 17.948, 21.222, 22.716, 24.479, 27.992, 31.419, 32.092, 35.618, 38.491];
const EN=[4.134, 7.787, 12.841, 16.658, 17.648, 20.922, 22.516, 24.179, 27.692, 31.119, 31.942, 35.318, 38.191, 41.801];
const WT=[[0.03, 0.394, 0.653, 0.965, 1.225, 1.744, 2.108, 2.472, 2.679, 2.939, 3.303, 3.563, 3.874], [4.434, 4.714, 5.161, 5.72, 5.887, 6.278, 6.558, 6.781, 7.061, 7.508], [8.087, 8.404, 8.721, 9.038, 9.228, 9.482, 9.799, 10.306, 10.813, 11.32, 11.573, 11.89, 12.27], [13.141, 14.244, 14.451, 14.796, 15.072, 15.416, 15.623, 15.968, 16.244], [16.858, 17.055, 17.174, 17.332, 17.451], [17.948, 18.113, 18.32, 18.65, 18.816, 19.022, 19.105, 19.435, 19.6, 19.807, 20.013, 20.137, 20.302, 20.426], [21.222, 21.424, 21.667, 22.03, 22.233], [22.716, 22.968, 23.17, 23.473, 23.725], [24.479, 24.722, 25.086, 25.445, 25.809, 26.113, 26.295, 26.477, 26.842, 27.145], [27.992, 28.257, 28.522, 28.787, 29.105, 29.317, 29.688, 29.847, 30.218, 30.642, 30.801], [31.419, 31.665], [32.092, 32.356, 32.673, 32.938, 33.731, 33.943, 34.26, 34.524, 34.683, 34.947], [35.618, 35.847, 36.077, 36.307, 36.537, 36.766, 37.088, 37.456, 37.869], [38.491, 38.754, 39.016, 39.174, 39.384, 39.594, 39.91, 40.435, 40.592, 40.697, 41.17, 41.485]];
const SCN=[0, 4.434, 8.087, 13.141, 17.948, 21.222, 24.479, 27.992, 32.092, 38.491];
const CAPS=[];
// Reel 77: the 4 CLAUDE.md memory files. Kinetic Type.
const Y=1380;
const K0=KT("s:Claude Code reads|B:*four*|M:different memory files,|s:and most people|M:only write *one.*",Y,0);
const K1=KT("s:Your project|M:*CLAUDE.md*|s:is shared with the team|M:through git.",Y,1);
const K2=KT("s:Your user one,|s:in the home .claude folder,|M:follows you into|B:every *project.*",Y,2);
const K3=KT("M:*CLAUDE.local.md*|s:is just for you,|s:in this one repo.",Y,3);
const K4=KT("s:Keep it|B:*out* of git.",Y,4);
const K5=KT("s:And your company can ship|M:a *managed* one|s:that sits on|B:top of everything.",Y,5);
const K6=KT("s:They don't|B:*override*|s:each other.",Y,6);
const K7=KT("s:They all|B:*stack*|s:into context.",Y,7);
const K8=KT("s:Pro move:|M:import files|s:with an at sign, like|B:*@README.*",Y,8);
const K9=KT("s:Keep each file|B:under *200* lines,|s:or Claude follows it less.",Y,9);
const K10=KT("B:Too *long?*",Y,10);
const K11=KT("s:Move rules into|M:*.claude/rules,*|s:and scope them|M:to file paths.",Y,11);
const K12=KT("s:Then they only load|M:when Claude touches|B:matching *files.*",Y,12);
const K13=KT("s:Send this to the dev whose|M:CLAUDE.md is|B:a *thousand* lines long.",Y,13);
const F=[['Managed','/etc/claude-code/CLAUDE.md','your company'],['User','~/.claude/CLAUDE.md','you, every project'],['Project','./CLAUDE.md','the team, via git'],['Local','./CLAUDE.local.md','just you, this repo']].map(([a,b,c],k)=>add(`<div class="xcard" id="fc${k}"><div class="h"><span style="font:800 30px IT;color:#C026D3;letter-spacing:.04em">${a.toUpperCase()}</span><br>${b}</div><div class="p">${c}</div></div>`,'card'));
const CNT=add(`<div class="xhero" style="font-size:200px">1/4</div>`);
const GIT=PILL('checked into git','gn');const AV=add(`<div class="xav">${['#6D28D9','#C026D3','#EA580C','#0EA5E9'].map((c,k)=>`<i id="v7${k}" style="background:${c}">${'ABCD'[k]}</i>`).join('')}</div>`,'card');
const PJ=['app-1','api','blog'].map(s=>PILL(s));
const GI=CODE('.gitignore',['node_modules/','.env','<span style="color:#4ADE80">CLAUDE.local.md</span>'],'gil');
const CO=PILL('managed by your company','a');
const SH1=SH('me_stack.png',920);
const CTX=add(`<div class="xpill a" style="font-size:40px">context</div>`,'card');
const IM=CODE('CLAUDE.md',['See <span style="color:#F0ABFC">@README</span> for the overview','and <span style="color:#F0ABFC">@package.json</span> for commands','','# Git workflow <span style="color:#F0ABFC">@docs/git.md</span>'],'iml');
const H200=add(`<div class="xhero">200</div>`);const SH2=SH('me_size.png',920);const MT=meterEl('m77','lines');
const RU=ROWS('.claude/rules/',['code-style.md','testing.md','security.md','api.md &nbsp;<b style="color:#C026D3">paths: src/api/**</b>'],'ru');
const OPEN=PILL('opens src/api/users.ts');const LD=PILL('&#10003; api.md loaded','gn');
const SB=BTN('Send this'),CU=CURS();
function card(k,t,a,b,x,y,s=1,dim=false){const e=F[k];const v=cardV(t,a,b,y,x);v.s*=s;setT(e,v);e.classList.toggle('dim',dim)}
function scenes(t){
 const E=DUR+1;
 kt(K0,t,0,S(1));kt(K1,t,S(1),S(2));kt(K2,t,S(2),S(3));kt(K3,t,S(3),S(4));kt(K4,t,S(4),S(5));kt(K5,t,S(5),S(6));
 for(let k=0;k<4;k++){const a=0.1+k*0.22;const v=cardV(t,a,S(1),420+k*150,540+(k-1.5)*26);v.r=(k-1.5)*-3;setT(F[k],v);F[k].classList.toggle('dim',t>W(0,9)&&k!=2)}
 pop2(CNT,t,W(0,11),S(1),540,1050,1.3);
 if(t>=S(1)&&t<S(6)){
  const cur=t<S(2)?2:t<S(3)?1:t<S(5)?3:0;
  for(let k=0;k<4;k++){const on=k==cur;setT(F[k],{x:540,y:on?470:-400,o:on?eo5(prog(t,[S(5),S(2),S(1),S(3)][k],0.4)):0,s:1})}
 } else if(t>=S(6)) for(let k=0;k<4;k++){const a=S(6)+k*0.15,b=S(8);const st=eo5(prog(t,W(7,2),0.6));const v=cardV(t,a,b,380+k*150);v.s=0.8;v.y=lerp(380+k*150,300+k*118,st);setT(F[k],v);F[k].classList.remove('dim')}
 pop2(GIT,t,W(1,9),S(2),540,700,1.2);pop2(AV,t,W(1,6),S(2),540,880);for(let k=0;k<4;k++)document.getElementById('v7'+k).style.transform=`scale(${spring(prog(t,W(1,6)+k*0.1,0.45))})`;
 PJ.forEach((e,k)=>{pop2(e,t,W(2,10)+k*0.15,S(3),260+k*280,760);e.classList.toggle('gn',t>W(2,11)+k*0.15)});
 setT(GI,cardV(t,S(4)-0.4,S(5),800));lines('gil',3,t,[S(4)-0.3,S(4)-0.2,W(4,2)]);
 pop2(CO,t,W(5,4),S(6),540,720,1.2);
 kt(K6,t,S(6),S(7));kt(K7,t,S(7),S(8));pop2(CTX,t,W(7,2),S(8),540,860,1.2);shotIn(SH1,t,W(7,3),S(8),540,1060,8);
 kt(K8,t,S(8),S(9));setT(IM,cardV(t,S(8),S(9),620));lines('iml',4,t,[W(8,2),W(8,6),W(8,9),W(8,9)+0.2]);
 kt(K9,t,S(9),S(10));pop2(H200,t,W(9,4)-0.1,S(10),540,470,1.3);shotIn(SH2,t,S(9)+0.1,S(10),540,860,-10);
 kt(K10,t,S(10),S(11));setT(MT,cardV(t,S(10)-0.05,S(11),620));meterSet('m77',t<S(10)?20:20+80*eo3(prog(t,S(10),0.6)),t<S(10)?'200':(t<S(10)+0.6?'600':'1,000'));
 kt(K11,t,S(11),S(12));kt(K12,t,S(12),S(13));setT(RU,cardV(t,S(11),S(13),560));rowsIn('ru',4,t,[W(11,3),W(11,3)+0.15,W(11,3)+0.3,W(11,7)]);
 pop2(OPEN,t,W(12,5),S(13),540,880);pop2(LD,t,W(12,7),S(13),540,1030,1.2);
 kt(K13,t,S(13),E);cta(SB,CU,t,S(13),540,760,'Send this','Sent');
}
