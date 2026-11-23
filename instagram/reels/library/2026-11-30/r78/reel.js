const DUR=35.853, STAR_SRC='as/claude.svg';
const ST=[0.03, 3.892, 6.576, 9.422, 12.329, 16.868, 19.878, 25.55, 29.032, 31.866];
const EN=[3.592, 6.276, 9.222, 12.029, 16.568, 19.678, 25.25, 28.732, 31.566, 34.054];
const WT=[[0.03, 0.408, 0.678, 0.894, 1.163, 1.433, 1.865, 2.081, 2.351, 2.567, 2.783, 2.945, 3.214], [3.892, 4.354, 4.584, 4.969, 5.507], [6.576, 6.691, 6.883, 7.036, 7.305, 7.42, 7.688, 8.11, 8.263, 8.532, 8.724, 8.954], [9.422, 9.572, 9.723, 9.923, 10.174, 10.375, 10.625, 10.976, 11.377, 11.728], [12.329, 12.544, 12.705, 12.866, 13.134, 13.724, 14.1, 14.314, 14.583, 14.851, 15.066, 15.388, 15.602, 15.924, 16.139], [16.868, 16.985, 17.219, 17.376, 17.727, 17.961, 18.117, 18.312, 18.468, 18.703, 18.859, 19.054, 19.249, 19.522], [19.878, 20.082, 20.145, 20.37, 20.777, 21.116, 21.251, 21.59, 21.929, 22.268, 22.607, 22.743, 23.149, 23.488, 23.963, 24.098, 24.369, 24.573, 24.844], [25.55, 25.732, 25.823, 26.096, 26.323, 26.459, 26.55, 26.959, 27.141, 27.277, 27.55, 27.732, 28.005, 28.141, 28.368, 28.505], [29.032, 29.311, 29.758, 30.205, 30.372, 30.708, 30.931], [31.866, 32.081, 32.295, 32.596, 32.767, 32.981, 33.196, 33.41, 33.539, 33.753]];
const SCN=[0, 3.892, 6.576, 12.329, 16.868, 19.878, 25.55, 29.032, 31.866];
const CAPS=[];
// Reel 78: Claude Code + Chrome. Kinetic Type.
const Y=1380;
const K0=KT("s:Claude Code can open|M:your *browser*|s:and test the app|B:it just built.",Y,0);
const K1=KT("s:Start it with|B:*claude* *--chrome.*",Y,1);
const K2=KT("s:It uses the|M:Claude in Chrome|s:extension, and shares|B:your *login* state.",Y,2);
const K3=KT("s:So it can open|M:any site|s:you're already|B:signed *into.*",Y,3);
const K4=KT("s:Ask it to open|M:*localhost,*|s:submit the form with bad data,|M:and check the errors.",Y,4);
const K5=KT("s:It reads the|M:*console,*|s:finds the bug,|B:and *fixes* the code|s:that caused it.",Y,5);
const K6=KT("s:It can fill forms from a CSV,|s:pull data into a file,|M:even record a *GIF*|s:of the flow.",Y,6);
const K7=KT("s:Hit a login page or a|M:*CAPTCHA,*|s:and it stops and|B:hands it back to you.",Y,7);
const K8=KT("s:Type|B:*/chrome*|s:anytime to check the connection.",Y,8);
const K9=KT("s:Save this before you|M:test that form|B:by *hand* again.",Y,9);
const BRW=add(`<div class="xbrw"><div class="u"><i></i><i></i><i></i><em>localhost:3000/signup</em></div><div class="xform"><div style="font:800 46px IT">Create account</div><div class="f" id="fe"></div><div class="er" id="fer"></div><div class="f">&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;</div><div class="sb" id="fsb">Sign up</div></div></div>`,'card');
const CL=add(`<div class="xtoast" style="width:520px"><img src="as/claudecode.svg"><div><b>Claude</b><span>testing the form</span></div></div>`,'card');
const T1=CODE('Terminal',['$ claude --chrome','<span style="color:#4ADE80">Status: Enabled</span>','<span style="color:#4ADE80">Extension: Installed</span>'],'t1l');
const SH1=SH('ch_login.png',920);const SITES=['Google Docs','Gmail','Notion'].map(s=>PILL('<span style="display:inline-block;width:18px;height:18px;border-radius:50%;background:#22C55E;margin-right:14px"></span>'+s));
const CON=add(`<div class="xcon"><div class="r" style="color:#8B8B97">Console</div><div class="r e" id="ce">TypeError: Cannot read properties of undefined (reading 'email')</div><div class="r ok" id="cf">&#10003; fixed in src/signup.ts, form works</div></div>`,'card');
const SH2=SH('ch_live.png',920);
const DO=['CSV &#8594; form','page &#8594; data.csv','flow &#8594; demo.gif'].map(s=>PILL(s));const SH3=SH('ch_gif.png',920);
const CAP=add(`<div class="xcard" style="display:flex;align-items:center;gap:26px"><i style="width:70px;height:70px;border:4px solid #C9C9D3;border-radius:10px;display:block"></i><div class="h" style="font-family:IT">I'm not a robot</div></div>`,'card');
const PA=PILL('paused: your turn','a');
const T8=CODE('Terminal',['<span class="pm">&gt;</span> /chrome','<span style="color:#4ADE80">Status: Enabled</span>','<span style="color:#4ADE80">Extension: Installed</span>'],'t8l');
const SV=BTN('Save'),CU=CURS(),CU2=CURS(),CU3=CURS();
function scenes(t){
 const E=DUR+1;
 kt(K0,t,0,S(1));setT(BRW,cardV(t,0.05,S(1),620));pop2(CL,t,W(0,7),S(1),700,330,1.2);
 {const c=K(t,[[0,{x:900,y:1000}],[1.2,{x:520,y:560}],[2.0,{x:540,y:860}],[3.0,{x:540,y:860}]]);setT(CU2,{x:c.x,y:c.y,o:eo3(prog(t,0.4,0.3))*(1-eo3(prog(t,S(1),0.2)))})}
 kt(K1,t,S(1),S(2));setT(T1,cardV(t,S(1),S(2),640));lines('t1l',3,t,[S(1)+0.1,W(1,4),W(1,4)+0.25]);
 kt(K2,t,S(2),S(3));kt(K3,t,S(3),S(4));shotIn(SH1,t,S(2)+0.05,S(4),540,520,-12);
 SITES.forEach((e,k)=>pop2(e,t,W(3,4)+k*0.2,S(4),540,800+k*130));
 // form test
 kt(K4,t,S(4),S(5));
 if(t>=S(4)-0.3&&t<S(5)+0.3){setT(BRW,cardV(t,S(4)-0.2,S(5),620));const s='not-an-email';const p=clamp((t-W(4,6))/0.8);document.getElementById('fe').textContent=s.slice(0,Math.round(s.length*p));
  const bad=t>W(4,10);document.getElementById('fe').classList.toggle('bad',bad);document.getElementById('fer').textContent=bad?'Enter a valid email':'';
  document.getElementById('fsb').style.transform=t>W(4,9)&&t<W(4,9)+0.2?'scale(.96)':'';
  const c=K(t,[[S(4),{x:900,y:1100}],[W(4,6),{x:560,y:600}],[W(4,9),{x:560,y:900}],[S(5),{x:560,y:900}]]);setT(CU,{x:c.x,y:c.y,o:eo3(prog(t,S(4),0.3))*(1-eo3(prog(t,S(5),0.2)))})} else setT(CU,{x:0,y:0,o:0});
 kt(K5,t,S(5),S(6));setT(CON,cardV(t,S(5),S(6),500));op('ce',eo3(prog(t,W(5,3),0.3)));op('cf',eo3(prog(t,W(5,8),0.3)));shotIn(SH2,t,W(5,4),S(6),540,1000,10);
 kt(K6,t,S(6),S(7));DO.forEach((e,k)=>pop2(e,t,W(6,[1,9,14][k]),S(7),540,420+k*150,1.2));setT(SH3,{x:0,y:0,o:0});
 kt(K7,t,S(7),S(8));setT(CAP,cardV(t,S(7),S(8),620));pop2(PA,t,W(7,9),S(8),540,860,1.3);
 kt(K8,t,S(8),S(9));setT(T8,cardV(t,S(8),S(9),640));lines('t8l',3,t,[S(8)+0.1,W(8,3),W(8,4)]);
 kt(K9,t,S(9),E);cta(SV,CU3,t,S(9),540,760,'Save','Saved');
}
