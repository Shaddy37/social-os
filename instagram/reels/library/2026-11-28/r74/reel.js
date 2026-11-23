const DUR=63.573, STAR_SRC='as/claude.svg';
const ST=[0.0, 4.0, 6.529, 10.138, 14.092, 16.009, 19.498, 23.306, 25.365, 28.798, 32.759, 35.07, 36.69, 40.874, 44.359, 47.896, 49.569, 51.163, 53.342, 56.637, 59.859];
const EN=[3.8, 6.229, 9.838, 13.892, 15.709, 19.198, 23.006, 25.165, 28.498, 32.459, 34.87, 36.39, 40.574, 44.059, 47.696, 49.269, 50.863, 53.042, 56.337, 59.559, 61.773];
const WT=[[0.0, 0.227, 0.454, 0.681, 1.021, 1.418, 1.701, 1.985, 2.382, 2.609, 2.779, 3.29, 3.573], [4.0, 4.229, 4.457, 4.8, 4.971, 5.714], [6.529, 6.877, 7.283, 7.748, 8.154, 8.503, 8.735, 8.909, 9.316, 9.49], [10.138, 10.473, 10.538, 10.874, 11.008, 11.544, 11.745, 12.416, 12.751, 13.355, 13.489, 13.69], [14.092, 14.294, 14.375, 14.9, 15.102, 15.264, 15.507], [16.009, 16.274, 16.381, 16.54, 16.7, 16.965, 17.125, 17.337, 17.603, 17.975, 18.188, 18.454, 18.613], [19.498, 19.832, 19.927, 20.529, 20.931, 21.132, 21.467, 21.868, 22.27, 22.538], [23.306, 23.425, 23.623, 23.82, 23.979, 24.216, 24.453, 24.611, 24.809, 24.927], [25.365, 25.613, 26.061, 26.21, 26.459, 26.857, 27.056, 27.404, 27.802, 28.001, 28.299], [28.798, 29.19, 29.33, 29.677, 30.164, 30.442, 31.207, 31.763, 32.111], [32.759, 32.981, 33.166, 33.425, 33.61, 33.981, 34.24, 34.425, 34.573, 34.647], [35.07, 35.216, 35.363, 35.657, 36.048], [36.69, 37.068, 37.425, 37.866, 38.181, 38.433, 38.621, 38.936, 39.125, 39.566, 39.755, 40.133, 40.259], [40.874, 41.212, 41.453, 41.743, 41.936, 42.273, 42.611, 42.756, 43.142, 43.287, 43.528, 43.721], [44.359, 44.767, 45.248, 45.588, 45.928, 46.676, 46.948, 47.424], [47.896, 48.145, 48.27, 48.52, 48.686, 48.894, 49.019], [49.569, 49.753, 49.938, 50.17, 50.632], [51.163, 51.41, 51.756, 51.855, 52.053, 52.201, 52.548, 52.745], [53.342, 53.614, 53.841, 54.068, 54.477, 54.703, 54.976, 55.157, 55.248, 55.384, 55.475, 55.747, 55.929], [56.637, 57.02, 57.356, 57.547, 57.787, 58.026, 58.218, 58.409, 58.553, 58.792, 58.936, 59.032], [59.859, 60.156, 60.454, 60.624, 60.752, 60.965, 61.177, 61.305]];
const SCN=[0, 6.529, 10.138, 19.498, 28.798, 36.69, 44.359, 49.569, 56.637];
const CAPS=[];
// Reel 74: Boris Cherny's Claude Code setup. gstack-style kinetic type over Kinetic engine (Nov 21).
document.getElementById('cap').style.display='none';
const W=(i,j)=>{const w=WT[i];return w[Math.min(j,w.length-1)]};
const S=i=>ST[i];
function setT3(e,v){setT(e,v);e.style.transform=`translate(${v.x}px,${v.y}px) translate(-50%,-50%) perspective(1600px) rotateX(${v.rx||0}deg) rotateY(${v.ry||0}deg) scale(${v.s??1}) rotate(${v.r??0}deg)`}
function KT(spec,y,li,k0=0){const el=add(`<div class="kt"></div>`,'lab');const sp=[];let k=k0;
  spec.split('|').forEach(r=>{const row=document.createElement('div');row.className='ktr '+r[0];r.slice(2).split(' ').forEach(w=>{const s=document.createElement('span');const g=w.includes('*');s.textContent=w.replace(/\*/g,'');if(g)s.className='g';row.appendChild(s);sp.push([s,k++])});el.appendChild(row)});
  if(k-k0>WT[li].length-k0+0&&k>WT[li].length)console.log('KT word mismatch line',li,k,WT[li].length);
  return {el,sp,y,li}}
function kt(o,t,a,b){const out=eo3(prog(t,b,0.22));setT(o.el,{x:540,y:o.y-out*30,o:(t>=a-0.05?1:0)*(1-out),b:out*6});
  o.sp.forEach(([s,k])=>{const tw=W(o.li,k);const p=eo5(prog(t,tw-0.05,0.3));s.style.opacity=p;s.style.filter=p<0.99?`blur(${(1-p)*10}px)`:'';s.style.transform=`translateY(${(1-p)*30}px) scale(${0.9+0.1*p})`})}
const SH=(img,w)=>add(`<div class="xshot" style="width:${w}px"><img src="as/${img}"></div>`,'card');
function shotIn(e,t,a,b,x,y,ry=-14){const pi=eo5(prog(t,a,0.6)),po=eo3(prog(t,b,0.3));setT3(e,{x:x+(1-pi)*160,y:y+(1-pi)*60-po*40,o:pi*(1-po),b:po*6,s:0.92+0.08*pi,ry:ry*(1-pi)+ry*0.25,rx:4*(1-pi)})}
const fl=(t,a=0)=>Math.sin((t-a)*1.6)*8;
// ---------- elements
const BU1=add(`<div class="xburst"></div>`),BU2=add(`<div class="xburst"></div>`);
const LG=add(`<div class="xlogo"><img src="as/claudecode.svg"></div>`);
const K0=KT('s:The guy who|M:built *Claude* *Code*|s:just showed how he|B:actually uses it,',1060,0);
const K1=KT('s:and his setup is|B:surprisingly|B:*vanilla.*',1060,1);
const BB=add(`<div class="xburst"></div>`),CUT=add(`<div class="xcut"><img src="as/k_boris.png"></div>`);
const K2a=KT('B:Boris Cherny',250,2,0);
const K2b=KT('s:created *Claude* *Code,*|s:and he shared|B:*13* tips.',1380,2,2);
const SI=SH('k_bc_intro.png',600);
const TB=add(`<div class="xtabs">${[1,2,3,4,5].map(n=>`<div class="xtab" id="tb${n}"><img src="as/claude.svg">${n}</div>`).join('')}</div>`,'card');
const SPA=SH('k_bc_par.png',960);
const K3=KT('B:*1.*|s:He runs|B:5 Claudes|s:in parallel, tabs numbered|M:1 to 5,',1330,3);
const TO=add(`<div class="xtoast"><img src="as/claudecode.svg"><div><b>Claude Code</b><span>Claude needs your input in tab 3</span></div></div>`,'card');
const K4=KT('s:with a|M:*notification*|s:when one needs him,',1330,4);
const BR=add(`<div class="xbrw"><div class="u"><i></i><i></i><i></i><em>claude.ai/code</em></div>${['fix flaky login test','update API docs','refactor auth module','add dark mode','bump dependencies','write release notes'].map((s,k)=>`<div class="xrow" id="br${k}"><span class="d ${k%3==1?'w':''}"></span>${s}</div>`).join('')}</div>`,'card');
const AMP=add(`<div class="xk g">&amp;</div>`,'card');
const K5=KT('s:plus|B:5 to 10|s:more on the web, handed|s:off with an|M:*ampersand.*',1380,5);
const SPL=SH('k_bc_plan.png',960);
const KS=add(`<div class="xk">Shift</div>`,'card'),KTB=add(`<div class="xk">Tab</div>`,'card');
const K6=KT('B:*2.*|s:Most sessions start in|M:*plan* *mode,*|s:Shift Tab twice.',1380,6);
const BU=[add(`<div class="xbub u">here's my plan</div>`),add(`<div class="xbub c">what about edge cases?</div>`),add(`<div class="xbub u">add them, then go</div>`)];
const K7=KT('s:He goes|M:back and forth|s:until the plan|B:is good,',1380,7);
const PA=add(`<div class="xpill a">&#9205;&#9205; accept edits on</div>`,'card');
const K8=KT('s:then switches to|M:auto accept,|s:and Claude usually|B:*one* *shots* it.',1380,8);
const SMD=SH('k_bc_md.png',900);
const GIT=add(`<div class="xpill gn">checked into git</div>`,'card'),ADD=add(`<div class="xpill">+ Always use bun, not npm</div>`,'card');
const K9=KT('B:*3.*|s:His team shares|M:one *CLAUDE.md,*|s:checked into git.',1380,9);
const K10=KT('s:Every time Claude gets|M:something *wrong,*|s:they add|B:a line,',1380,10);
const K11=KT('s:so it|B:*never*|s:happens again.',1380,11);
const SC=SH('k_bc_cmd.png',960);
const TK=add(`<div class="xtks">${[...Array(14)].map((_,k)=>`<div class="xtk" id="tk${k}"></div>`).join('')}</div>`,'card');
const K12=KT('B:*4.*|M:Slash commit push PR.|s:He runs it|B:dozens|s:of times a day.',1380,12);
const GS=add(`<div class="xpill a" style="font-size:54px">!\`git status\`</div>`,'card');
const K13=KT('s:Inline bash grabs|M:*git* *status* first,|s:so there\'s no|B:back and forth.',1380,13);
const SS=SH('k_bc_sub.png',720);
const AG1=add(`<div class="xpill">code-simplifier</div>`,'card'),AG2=add(`<div class="xpill">verify-app</div>`,'card');
const K14=KT('B:*5.*|M:Subagents|s:like code simplifier|s:and verify app',1380,14);
const K15=KT('s:clean up after|B:the work|s:is done.',1380,15);
const K16=KT('s:And the|B:most|B:*important*|s:one.',900,16);
const RG=add(`<div class="xring"></div>`),DOT=add(`<div class="xdot"></div>`);
const ND=[['Claude','writes code'],['Tests','run'],['Claude','fixes it']].map((n,k)=>add(`<div class="xnode" id="nd${k}">${n[0]}<small>${n[1]}</small></div>`,'card'));
const K17=KT('s:Give Claude a way to|B:*verify*|s:its work.',1380,17);
const HE=add(`<div class="xhero">2-3x</div>`),SV=SH('k_bc_ver.png',900);
const K18=KT('s:Boris says that|M:feedback loop|s:gives you|B:2 to 3|s:times the quality.',1380,18);
const DOCC=add(`<div class="xdoc"><h3>Boris Cherny's Claude Code setup</h3><h4>13 tips, as a checklist</h4>${['5 Claudes in parallel','Plan mode first','One shared CLAUDE.md','/commit-push-pr','Subagents after every task','A PostToolUse format hook','Pre-allow safe commands','Verify every change'].map((s,k)=>`<div class="r"><i id="dc${k}"></i>${s}</div>`).join('')}</div>`,'card');
const K19=KT('s:Comment|B:*SETUP,*|s:and I\'ll send you all|M:13 tips|s:as a checklist.',1380,19);
const FO=add(`<div class="xfol">Follow</div>`,'card'),CU=CURS();
const K20=KT('s:Follow first,|s:the DM only goes to|B:*followers.*',1250,20);
// ---------- timeline
function scenes(t){
 const E=DUR-0.3;
 // hook
 const sp=t*24;
 setT(BU1,{x:60,y:250,s:0.5*spring(prog(t,0.05,0.6)),r:sp,o:1-eo3(prog(t,S(2),0.3))});
 setT(BU2,{x:1010,y:1500,s:0.42*spring(prog(t,0.25,0.6)),r:-sp,o:1-eo3(prog(t,S(2),0.3))});
 {const pi=spring(prog(t,0.0,0.55)),po=eo3(prog(t,S(2)-0.2,0.3));setT(LG,{x:540,y:560+fl(t)-po*60,s:(0.5+0.5*pi)*(1-0.3*eo3(prog(t,S(1),0.4))),o:eo3(prog(t,0,0.15))*(1-po),r:(1-pi)*-20})}
 kt(K0,t,0,S(1));kt(K1,t,S(1),S(2));
 // Boris
 {const a=S(2),b=S(3);setT(BB,{x:540,y:700,s:0.9*spring(prog(t,a,0.7)),r:t*10,o:eo3(prog(t,a,0.3))*(1-eo3(prog(t,b,0.3)))});
  const pi=eo5(prog(t,a+0.1,0.6)),po=eo3(prog(t,b,0.3));setT(CUT,{x:540,y:720+(1-pi)*120,s:0.9+0.1*pi,o:pi*(1-po),b:po*6});
  kt(K2a,t,a,b);kt(K2b,t,a,b);shotIn(SI,t,W(2,6),b,700,1080,-16)}
 // tip 1
 {const a=S(3),b=S(6);setT(TB,cardV(t,a+0.1,b,300));
  for(let n=1;n<=5;n++)document.getElementById('tb'+n).classList.toggle('on',t>=W(3,7+Math.min(n-1,4)*0.6|0)&&t>=a+0.4+(n-1)*0.25);
  shotIn(SPA,t,a+0.2,S(5),540,720,-12);kt(K3,t,a,S(4));
  {const pi=eo5(prog(t,S(4)+0.1,0.45)),po=eo3(prog(t,S(5),0.25));setT(TO,{x:540+(1-pi)*500,y:560,o:pi*(1-po),s:1+0.05*Math.exp(-(t-S(4)-0.4)*6)*(t>S(4)+0.4)})}
  kt(K4,t,S(4),S(5));
  setT(BR,cardV(t,S(5),b,690));for(let k=0;k<6;k++){const e=document.getElementById('br'+k);const p=eo3(prog(t,S(5)+0.3+k*0.22,0.3));e.style.opacity=p;e.style.transform=`translateX(${(1-p)*-30}px)`}
  pop2(AMP,t,W(5,12)-0.1,b,880,1020,1.4);kt(K5,t,S(5),b)}
 // tip 2
 {const a=S(6),b=S(9);shotIn(SPL,t,a+0.1,S(7),540,600,12);
  pop2(KS,t,W(6,7)-0.3,S(7),360,1010);pop2(KTB,t,W(6,7)-0.2,S(7),700,1010);
  const p1=W(6,8),p2=W(6,9);KTB.classList.toggle('dn',(t>p1&&t<p1+0.16)||(t>p2&&t<p2+0.16));KS.classList.toggle('dn',t>p1-0.05&&t<p2+0.2);
  kt(K6,t,a,S(7));
  BU.forEach((e,k)=>{const at=S(7)+0.15+k*0.55;const v=popV(t,at,S(8),k%2?640:430,560+k*170);setT(e,v)});kt(K7,t,S(7),S(8));
  pop2(PA,t,W(8,2),b,540,700,1.2);kt(K8,t,S(8),b)}
 // tip 3
 {const a=S(9),b=S(12);shotIn(SMD,t,a+0.1,b,540,620,-12);pop2(GIT,t,W(9,6),S(10),540,950);
  pop2(ADD,t,W(10,7),b,540,950,1.2);kt(K9,t,a,S(10));kt(K10,t,S(10),S(11));kt(K11,t,S(11),b)}
 // tip 4
 {const a=S(12),b=S(14);shotIn(SC,t,a+0.1,b,540,560,12);
  setT(TK,cardV(t,W(12,8)-0.2,S(13),860));for(let k=0;k<14;k++){const e=document.getElementById('tk'+k);const p=spring(prog(t,W(12,8)+k*0.07,0.35));e.style.transform=`scaleY(${p})`;e.style.opacity=clamp(p*2)}
  pop2(GS,t,W(13,3),b,540,880,1.2);kt(K12,t,a,S(13));kt(K13,t,S(13),b)}
 // tip 5
 {const a=S(14),b=S(16);shotIn(SS,t,a+0.1,b,540,600,-12);pop2(AG1,t,W(14,3),b,330,960);pop2(AG2,t,W(14,6),b,770,960);
  kt(K14,t,a,S(15));kt(K15,t,S(15),b)}
 // most important
 {const a=S(16),b=S(17);kt(K16,t,a,b);setT(BU1,{x:180,y:430,s:0.36*spring(prog(t,a,0.6)),r:t*30,o:eo3(prog(t,a,0.2))*(1-eo3(prog(t,b,0.25)))});
  if(t>=a&&t<b+0.3)setT(BU2,{x:900,y:1370,s:0.3*spring(prog(t,a+0.15,0.6)),r:-t*30,o:eo3(prog(t,a,0.2))*(1-eo3(prog(t,b,0.25)))})}
 // verify loop
 {const a=S(17),b=S(18);setT(RG,{x:540,y:700,s:spring(prog(t,a,0.6)),o:eo3(prog(t,a,0.2))*(1-eo3(prog(t,b,0.25))),r:t*20});
  const ang=(t-a)*2.2;setT(DOT,{x:540+280*Math.cos(ang-1.57),y:700+280*Math.sin(ang-1.57),o:eo3(prog(t,a+0.4,0.2))*(1-eo3(prog(t,b,0.25)))});
  ND.forEach((e,k)=>{const th=-1.57+k*2.094;const v=popV(t,a+0.2+k*0.25,b,540+280*Math.cos(th),700+280*Math.sin(th));setT(e,v);const cur=((ang/2.094)|0)%3;e.classList.toggle('on',t>a+0.6&&cur===k)});
  kt(K17,t,a,b)}
 {const a=S(18),b=S(19);pop2(HE,t,W(18,9)-0.1,b,540,560,1.3);shotIn(SV,t,a+0.1,b,540,900,10);kt(K18,t,a,b)}
 // CTA
 {const a=S(19),b=S(20);const pi=eo5(prog(t,a,0.7)),po=eo3(prog(t,b,0.3));setT3(DOCC,{x:540,y:650+(1-pi)*140-po*40,o:pi*(1-po),ry:-22*(1-pi)+Math.sin(t*1.3)*5,rx:10*(1-pi)+3,s:0.9+0.1*pi,b:po*6});
  for(let k=0;k<8;k++)document.getElementById('dc'+k).classList.toggle('on',t>a+0.6+k*0.28);
  kt(K19,t,a,b)}
 {const a=S(20);pop2(FO,t,a+0.1,E+1,540,760,1.2);const c=K(t,[[a,{x:900,y:1100}],[a+0.9,{x:600,y:800}],[a+1.4,{x:600,y:800}],[a+2.4,{x:860,y:980}]]);setT(CU,{x:c.x,y:c.y,o:eo3(prog(t,a+0.3,0.3)),s:t>a+1.1&&t<a+1.3?0.86:1});
  FO.classList.toggle('dn',t>a+1.2);FO.textContent=t>a+1.2?'Following':'Follow';kt(K20,t,a,E+1)}
}
