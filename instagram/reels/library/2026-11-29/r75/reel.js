const DUR=40.144, STAR_SRC='as/claude.svg';
const ST=[0.0, 5.004, 5.977, 10.534, 13.115, 16.214, 18.665, 21.263, 24.188, 25.308, 30.54, 32.74, 34.485];
const EN=[4.704, 5.677, 10.234, 12.815, 15.914, 18.365, 21.001, 24.188, 25.013, 30.344, 32.443, 34.185, 38.345];
const WT=[[0.0, 0.545, 1.023, 1.5, 1.977, 2.318, 2.795, 3.477, 3.818, 4.09], [5.004, 5.157, 5.371, 5.432], [5.977, 6.231, 6.676, 6.993, 7.502, 8.01, 8.709, 9.154, 9.408, 9.662], [10.534, 10.812, 11.313, 11.535, 11.813, 12.036, 12.537], [13.115, 13.684, 14.111, 14.68, 14.823, 15.202, 15.487, 15.677], [16.214, 16.458, 16.703, 16.947, 17.045, 17.387, 17.583, 17.827], [18.665, 18.908, 19.2, 19.492, 19.784, 20.174, 20.32, 20.563], [21.263, 21.653, 21.945, 22.238, 22.384, 22.53, 22.725, 22.969, 23.262, 23.554, 23.944], [24.188, 24.39], [25.308, 25.644, 26.092, 26.483, 26.763, 26.987, 27.323, 27.658, 27.882, 28.609, 28.777, 29.281, 29.617, 30.008], [30.54, 30.69, 30.84, 31.041, 31.291, 31.591, 31.842, 32.242], [32.74, 32.941, 33.262, 33.543, 33.744, 33.984], [34.485, 34.726, 34.968, 35.112, 35.305, 35.643, 35.836, 36.27, 36.56, 36.849, 37.09, 37.476, 37.621, 37.91]];
const SCN=[0, 5.977, 10.534, 18.665, 24.188, 34.485];
const CAPS=[];
// Reel 75: Claude Code plugins. Kinetic Type.
const Y=1380;
const K0=KT("s:Someone else's entire|M:*Claude* *Code* setup,|s:installed with|B:one command.",Y,0);
const K1=KT("s:It's called a|B:*plugin.*",Y,1);
const K2=KT("s:One folder that bundles|M:skills, subagents,|M:hooks, and MCP|s:servers.",Y,2);
const K3=KT("s:Type|B:*/plugin,*|s:and open the Discover tab.",Y,3);
const K4=KT("M:Anthropic's official|M:*marketplace*|s:is already added for you.",Y,4);
const K5=KT("s:Pick one,|s:pick a scope,|B:and it's *installed.*",Y,5);
const K6=KT("M:*User* scope|s:means every project|s:on your machine.",Y,6);
const K7=KT("M:*Project* scope|s:turns it on for|B:your whole team,|s:through git.",Y,7);
const K8=KT("B:One *catch.*",Y,8);
const K9=KT("s:Every enabled plugin puts its|M:skill names and descriptions|s:in context,|B:every single *turn.*",Y,9);
const K10=KT("s:So if you stop using one,|B:*disable* it.",Y,10);
const K11=KT("s:Your|M:context window|s:will thank you.",Y,11);
const K12=KT("s:Send this to the friend who|M:rebuilds their setup|s:from scratch on every project.",Y,12);
const T0=CODE('Terminal',['<span class="pm">&gt;</span> /plugin install','  commit-commands@claude-plugins-official','<span style="color:#4ADE80">&#10003; installed: skills, hooks, agents</span>'],'t0l','sm');
const PG=add(`<div class="xk g" style="font-size:96px">plugin</div>`,'card');
const FD=ROWS('my-plugin/',['.claude-plugin/plugin.json','skills/','agents/','hooks/','.mcp.json'],'fd');
const SH1=SH('pl_what.png',900);
const PM=ROWS('/plugin',['<b style="color:#C026D3">Discover</b>&nbsp;&nbsp;Installed&nbsp;&nbsp;Marketplaces','<span class="d"></span>commit-commands','<span class="d w"></span>code review tools','<span class="d"></span>format on save'],'pm');
const MK=PILL('claude-plugins-official','a');
const SC3=[PILL('User'),PILL('Project'),PILL('Local')];const OKP=PILL('&#10003; installed','gn');
const US=PILL('User scope','a');const PR3=['app-1','api','blog'].map(s=>PILL(s));
const PS=PILL('Project scope','a');const SJ=PILL('.claude/settings.json','gn');
const AV=add(`<div class="xav">${['#6D28D9','#C026D3','#EA580C','#0EA5E9','#22C55E'].map((c,k)=>`<i id="av${k}" style="background:${c}">${'ABCDE'[k]}</i>`).join('')}</div>`,'card');
const SH2=SH('pl_scope.png',900);
const SH3=SH('pl_try.png',920);
const MT=meterEl('m75','context');
const DIS=PILL('claude plugin disable','a');
const SB=BTN('Send this'),CU=CURS();
function scenes(t){
 const E=DUR+1;
 kt(K0,t,0,S(1));kt(K1,t,S(1),S(2));
 setT(T0,cardV(t,0.05,S(2),620));lines('t0l',3,t,[0.25,0.9,W(0,7)]);
 pop2(PG,t,S(1)+0.05,S(2),540,960,1.3);
 // folder
 kt(K2,t,S(2),S(3));setT(FD,cardV(t,S(2),S(3),640));rowsIn('fd',5,t,[S(2)+0.15,W(2,4),W(2,5),W(2,6),W(2,8)]);shotIn(SH1,t,W(2,3),S(3),540,1060,-10);
 // /plugin
 kt(K3,t,S(3),S(4));kt(K4,t,S(4),S(5));kt(K5,t,S(5),S(6));
 setT(PM,cardV(t,S(3),S(6),560));rowsIn('pm',4,t,[S(3)+0.1,W(3,5),W(3,5)+0.15,W(3,5)+0.3]);
 pop2(MK,t,W(4,2),S(5),540,880,1.2);
 SC3.forEach((e,k)=>{pop2(e,t,W(5,3)+k*0.12,S(6),270+k*270,900);e.classList.toggle('a',t>W(5,4)&&k==0)});
 pop2(OKP,t,W(5,7),S(6),540,1040,1.3);
 // scopes
 kt(K6,t,S(6),S(7));pop2(US,t,S(6)+0.05,S(7),540,480);PR3.forEach((e,k)=>{pop2(e,t,W(6,3)+k*0.15,S(7),270+k*270,640);e.classList.toggle('gn',t>W(6,4)+k*0.15)});
 shotIn(SH2,t,W(6,5),S(8),540,900,-10);
 kt(K7,t,S(7),S(8));pop2(PS,t,S(7)+0.05,S(8),540,480);pop2(SJ,t,W(7,9),S(8),540,640,1.2);
 pop2(AV,t,W(7,5),S(8),540,820);
 for(let k=0;k<5;k++){const e=document.getElementById('av'+k);const p=spring(prog(t,W(7,6)+k*0.1,0.45));e.style.transform=`scale(${p})`}
 // catch
 kt(K8,t,S(8),S(9));kt(K9,t,S(9),S(10));kt(K10,t,S(10),S(11));kt(K11,t,S(11),S(12));
 shotIn(SH3,t,W(3,1),S(4),540,1060,10);
 setT(MT,cardV(t,S(9),S(12),940));
 {let v=12;if(t>S(9))v=12+70*eo3(prog(t,W(9,6),2.2));if(t>W(10,6))v=82-56*eo3(prog(t,W(10,6),0.9));meterSet('m75',v)}
 pop2(DIS,t,W(10,6)-0.2,S(12),540,640,1.2);
 kt(K12,t,S(12),E);cta(SB,CU,t,S(12),540,760,'Send this','Sent');
}
