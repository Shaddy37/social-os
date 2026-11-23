const DUR=40.971, STAR_SRC='as/star.png';
const ST=[0.03, 3.288, 7.201, 11.109, 14.061, 17.332, 20.518, 23.397, 24.389, 28.074, 30.842, 32.782, 35.591];
const EN=[3.02, 7.02, 10.809, 14.061, 17.132, 20.218, 23.097, 24.189, 27.774, 30.542, 32.482, 35.291, 39.171];
const WT=[[0.03, 0.213, 0.457, 0.701, 1.128, 1.373, 1.617, 1.983, 2.288, 2.593], [3.288, 3.575, 4.149, 4.379, 4.781, 4.953, 5.183, 5.412, 5.814, 6.159, 6.331, 6.446, 6.676], [7.201, 7.541, 8.018, 8.835, 9.175, 9.448, 9.72, 10.265, 10.469], [11.109, 11.615, 11.976, 12.265, 12.771, 12.987, 13.348, 13.637], [14.061, 14.427, 14.653, 14.822, 15.047, 15.272, 15.836, 16.005, 16.399, 16.681], [17.332, 17.558, 17.728, 18.067, 18.407, 18.633, 19.03, 19.143, 19.539, 19.822], [20.518, 21.021, 21.147, 21.524, 21.776, 22.09, 22.531, 22.782], [23.397, 23.555, 23.682, 23.745, 23.967], [24.389, 24.539, 24.837, 25.086, 25.435, 25.634, 26.032, 26.381, 26.829, 27.028, 27.376], [28.074, 28.327, 28.77, 28.96, 29.087, 29.403, 29.972, 30.225], [30.842, 31.279, 31.771, 32.044], [32.782, 33.409, 33.723, 34.036, 34.35], [35.591, 35.83, 36.068, 36.212, 36.402, 36.737, 37.023, 37.5, 37.787, 38.121, 38.407, 38.646, 38.884]];
const SCN=[0, 3.288, 7.201, 11.109, 14.061, 20.518, 28.074, 35.591];
const CAPS=[];
// Reel 82: Gemini CLI free tier moved to Antigravity CLI. Kinetic Type.
const Y=1380;
const KK=[KT("s:If you use|M:*Gemini* *CLI*|s:for free,|B:read this first.",Y,0),
KT("M:Free accounts,|s:and Google AI Pro and Ultra,|B:moved to a|B:new *tool.*",Y,1),
KT("s:It's called|M:*Antigravity* CLI,|s:and the command is|B:*agy.*",Y,2),
KT("s:Google made the switch on|B:June *18,*|s:2026.",Y,3),
KT("s:Gemini CLI is now|B:for *companies*|s:on Gemini Code Assist.",Y,4),
KT("s:And it|M:isn't *tuned*|s:for Gemini 4 models|B:like Argon.",Y,5),
KT("s:There's a|B:*third*|s:one too:|M:Gemini API CLI.",Y,6),
KT("s:It's|B:*not*|s:a coding agent.",Y,7),
KT("s:It gives your|M:agents and scripts|B:direct *commands*|s:for Gemini models.",Y,8),
KT("s:So, coding on a|M:*free* account?|B:Use agy.",Y,9),
KT("M:Company license?|B:Keep *gemini.*",Y,10),
KT("M:Scripts and CI?|B:Use *gemini-api.*",Y,11),
KT("s:Send this to the friend|s:still wondering where|M:Gemini CLI's|B:free tier *went.*",Y,12)];
const LG=add(`<div class="xlogo"><img src="as/lg_gemini.png"></div>`,'card');const SH0=SH('gm_free.png',920);
const BG=add(`<div class="xk" style="font-size:58px;padding:0 36px">gemini</div>`,'card'),BA=add(`<div class="xk g" style="font-size:58px;padding:0 36px">agy</div>`,'card');
const PL=['Free','AI Pro','AI Ultra'].map(s=>PILL(s,'a'));
const T2=CODE('Terminal',['$ agy'],'t2');const NM=PILL('Antigravity CLI','gn');
const CAL=add(`<div class="xcal"><div class="m">JUN</div><div class="d">18</div><div class="y">2026</div></div>`,'card');
const SH1=SH('gm_ent_c.png',920);const CA=PILL('Gemini Code Assist','a');const AR=PILL('Gemini 4 Argon','x');
const SH2=SH('gm_table.png',940);const GA=add(`<div class="xk" style="font-size:58px;padding:0 36px">gemini-api</div>`,'card');
const NA=PILL('coding agent','x');const US=['agents','scripts','CI'].map(s=>PILL(s,'gn'));
const DC=ROWS('which one?',['<span class="d"></span>Free account &nbsp;&#8594;&nbsp; <b>agy</b>','<span class="d"></span>Company license &nbsp;&#8594;&nbsp; <b>gemini</b>','<span class="d"></span>Scripts and CI &nbsp;&#8594;&nbsp; <b>gemini-api</b>'],'dc',900);
const SD=BTN('Send'),CU=CURS();
function scenes(t){const E=DUR+1;
 KK.forEach((k,i)=>kt(k,t,S(i),i<12?S(i+1):E));
 pop2(LG,t,0.05,S(1),540,500,1.2);LG.style.marginTop=fl(t)+'px';shotIn(SH0,t,W(0,7),S(1),540,880,-10);
 {const a=S(1),b=S(2);pop2(BG,t,a+0.1,b,260,560,1);pop2(BA,t,W(1,9),b,820,560,1.3);
  PL.forEach((e,k)=>{const m=eo5(prog(t,W(1,9)+k*0.15,0.6));const v=popV(t,a+0.2+k*0.12,b,lerp(260,820,m),720+k*110);setT(e,v)})}
 setT(T2,cardV(t,S(2),S(3),620));lines('t2',1,t,[W(2,8)]);pop2(NM,t,W(2,2),S(3),540,880,1.0);
 pop2(CAL,t,S(3),S(4),540,640,1.3);CAL.style.transform+=` rotate(${-4+fl(t)*0.3}deg)`;
 shotIn(SH1,t,S(4),S(6),540,520,-10);pop2(CA,t,W(4,7),S(6),540,780,1.2);pop2(AR,t,W(5,8),S(6),540,920,1.2);AR.style.marginLeft=shake(t,W(5,3))+'px';
 shotIn(SH2,t,S(6),S(9),540,500,10);pop2(GA,t,W(6,5),S(9),540,800,1.2);pop2(NA,t,W(7,1),S(9),540,920,1.2);
 US.forEach((e,k)=>pop2(e,t,W(8,[3,5,7][k]),S(9),250+k*290,1060,1.1));
 setT(DC,cardV(t,S(9),S(12),620));rowsIn('dc',3,t,[W(9,5),S(10)+0.2,S(11)+0.2]);
 cta(SD,CU,t,S(12),540,760,'Send','Sent');
}
