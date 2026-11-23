const DUR=39.089, STAR_SRC='as/star.png';
const ST=[0.03, 4.885, 10.093, 13.041, 15.318, 18.232, 20.214, 23.241, 24.875, 28.431, 30.839, 35.148];
const EN=[4.585, 9.803, 12.741, 15.023, 17.932, 19.914, 22.941, 24.675, 28.216, 30.539, 34.848, 37.289];
const WT=[[0.03, 0.244, 0.459, 0.673, 0.941, 1.316, 1.584, 2.12, 2.441, 2.656, 2.977, 3.138, 3.406, 3.62, 4.049, 4.263], [4.885, 5.166, 5.517, 5.728, 6.22, 6.782, 7.063, 7.274, 7.555, 8.047, 8.609, 9.03, 9.241], [10.093, 10.313, 10.589, 11.086, 11.251, 11.417, 11.693, 12.189, 12.355], [13.041, 13.289, 13.537, 13.884, 14.131, 14.33, 14.429, 14.726], [15.318, 15.436, 15.833, 15.991, 16.229, 16.387, 16.664, 16.743, 16.981, 17.219, 17.338, 17.536], [18.232, 18.412, 18.652, 18.953, 19.133, 19.554], [20.214, 20.387, 20.604, 20.69, 20.95, 21.253, 21.469, 21.816, 22.075, 22.335, 22.551], [23.241, 23.528, 23.692, 23.938, 24.142, 24.429], [24.875, 25.255, 25.786, 26.394, 26.773, 27.229, 27.457], [28.431, 28.666, 28.993, 29.274, 29.462, 29.696, 29.836, 29.977, 30.211], [30.839, 31.153, 31.625, 31.939, 32.332, 32.49, 32.883, 33.354, 33.669, 33.905, 34.298], [35.148, 35.38, 35.613, 35.939, 36.125, 36.311, 36.497, 36.87, 37.056]];
const SCN=[0, 4.885, 10.093, 13.041, 18.232, 23.241, 30.839, 35.148];
const CAPS=[];
// Reel 79: Ollama, run open models locally. Kinetic Type.
const Y=1380;
const KK=[KT("s:You can run open models like|M:DeepSeek, Qwen, and Gemma|s:on your own laptop,|B:for *free.*",Y,0),
KT("s:The tool is called|B:*Ollama,*|s:and it has almost|B:188,000|s:stars on GitHub.",Y,1),
KT("B:*One* line|s:installs it on|M:Mac, Windows, or Linux.",Y,2),
KT("s:Then type|B:*ollama* *run,*|s:and a model name.",Y,3),
KT("s:It downloads the model|M:and starts a chat,|s:right in your|B:*terminal.*",Y,4),
KT("B:No *API* key.|B:No credit *card.*",Y,5),
KT("s:And with a local model,|M:your prompts|B:*never* leave|s:your machine.",Y,6),
KT("s:Here's the|B:*trick*|s:most people miss.",Y,7),
KT("s:Type|B:*ollama* *launch,*|M:then codex or opencode.",Y,8),
KT("s:Your coding agent|s:now runs on|B:an *open* model.",Y,9),
KT("s:And every app gets|M:a *free* local API|s:on port|B:11434.",Y,10),
KT("s:Save this before you|M:pay for another|B:API *key.*",Y,11)];
const LS=CODE('Terminal',['$ ollama list','deepseek-r1','qwen3','gemma4'],'ls');
const ZERO=add(`<div class="xhero">$0</div>`);
const LG=add(`<div class="xlogo"><img src="as/lg_ollama.png"></div>`,'card');
const OG=SH('og_ollama_ollama.png',860);
const STAR=add(`<div class="xhero" style="font-size:150px">0</div>`);
const T2=CODE('Terminal',['$ curl -fsSL https://ollama.com/install.sh | sh'],'t2','sm');
const OS=['macOS','Windows','Linux'].map(s=>PILL('&#10003; '+s,'gn'));
const T3=CODE('Terminal',['$ ollama run gemma4','pulling manifest','<span id="pgb">pulling 100%</span>','<span style="color:#A0A0AC">&gt;&gt;&gt; Send a message (/? for help)</span>','<span style="color:#fff">&gt;&gt;&gt; explain recursion like I am 5</span>'],'t3');
const NO=[PILL('API key','x'),PILL('credit card','x')];
const LOC=PILL('stays on your machine','gn');const SH1=SH('ol_run_c.png',900);
const T5=CODE('Terminal',['$ ollama launch codex','$ ollama launch opencode'],'t5');
const SH2=SH('ol_launch_c.png',920);
const AG=[PILL('codex','a'),PILL('opencode','a')];
const T6=CODE('Terminal',['$ curl http://localhost:11434/api/chat'],'t6','sm');
const SH3=SH('ol_api_c.png',900);const PORT=add(`<div class="xhero" style="font-size:190px">11434</div>`);
const SV=BTN('Save'),CU=CURS();
function scenes(t){const E=DUR+1;
 KK.forEach((k,i)=>kt(k,t,S(i),i<11?S(i+1):E));
 setT(LS,cardV(t,0.05,S(1),560));lines('ls',4,t,[0.1,W(0,6),W(0,7),W(0,9)]);pop2(ZERO,t,W(0,14),S(1),540,960,1.4);
 pop2(LG,t,S(1),S(2),540,420,1.2);LG.style.marginTop=fl(t)+'px';shotIn(OG,t,S(1)+0.2,S(2),540,790,-12);
 {const p=eo3(prog(t,W(1,8),0.9));STAR.textContent=fmt(187837*p);pop2(STAR,t,W(1,8),S(2),540,1110,0.6)}
 setT(T2,cardV(t,S(2),S(3),560));lines('t2',1,t,[S(2)+0.1]);OS.forEach((e,k)=>pop2(e,t,W(2,5)+k*0.25,S(3),250+k*290,800));
 setT(T3,cardV(t,S(3),S(5),620));lines('t3',5,t,[S(3)+0.1,W(4,1),W(4,2),W(4,5),W(4,8)]);
 {const p=clamp((t-W(4,2))/1.2);const e=document.getElementById('pgb');e.textContent='pulling '+Math.round(p*100)+'%'}
 NO.forEach((e,k)=>{pop2(e,t,W(5,k?3:0),S(7),540,520+k*150,1.3);e.style.marginLeft=shake(t,W(5,k?5:2))+'px'});
 pop2(LOC,t,W(6,4),S(7),540,830,1.2);shotIn(SH1,t,W(6,1),S(7),540,1030,10);
 setT(T5,cardV(t,S(7)+0.1,S(10),520));lines('t5',2,t,[W(8,1),W(8,4)]);
 AG.forEach((e,k)=>pop2(e,t,W(8,4+k*2),S(10),330+k*420,700,1.2));shotIn(SH2,t,S(9),S(10),540,930,-10);
 setT(T6,cardV(t,S(10),S(11),470));lines('t6',1,t,[S(10)+0.1]);pop2(PORT,t,W(10,10),S(11),540,700,1.0);shotIn(SH3,t,W(10,4),S(11),540,1000,10);
 cta(SV,CU,t,S(11),540,760,'Save','Saved');
}
