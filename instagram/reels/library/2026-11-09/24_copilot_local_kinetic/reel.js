// Reel 24 · Copilot on your own GPU (Nov 9, 2026). Gemini 3.8 Puck voice (jobs/tts.json "copilot", tightened to 49.9 s: cuts 0-0.62, 7.02-7.38).
// Needs shot.js loaded first. EVERY visual is a REAL screenshot / Microsoft's own published image (SOURCES.md). Corner logo = Microsoft 4 squares
// (stars.js scale .44 for this one). Bed: soundsfromtheworld [lofi beat], Seth_Makes_Sounds, CC0, from 20 s.
const DUR=50.9, STAR_SRC='as/ms_logo.png';
const SCN=[0,3.5,9.55,13.7,24.5,27.6,32.1,34.8,40.05,42.6,46.6];
const PK=add(shot('pk','as/cop_picker.png',1252,277,980,460,[['hlb',200,44,420,170],['hlb',652,158,192,52]]),'card');
const SRC0=src(`${GHI}<b>GitHub Copilot</b> \u00b7 model picker (Microsoft Foundry Blog)`);
const B1=add(shot('b1','as/cop_blog1.png',1280,1500,980,600,[['hl',268,440,109,28],['hl',368,440,169,26],['hlb',168,192,492,110],['hl',166,563,369,28],['hl',644,464,117,28],['hl',166,488,384,26],['hl',167,608,162,28],['hlb',282,1370,124,60],['hlb',406,1370,104,60]]),'card');
const SRC1=src(`<b>Microsoft Foundry Blog</b> \u00b7 Nov 5, 2026`);
const HF=add(shot('hf','as/cop_hf.png',1280,1500,980,560,[['hl',86,100,147,32],['hlb',766,270,150,46],['hlb',722,141,155,30]]),'card');
const SRC2=src(`<b>huggingface.co</b> \u00b7 Qwen/Qwen3.8-27B`);
const B2=add(shot('b2','as/cop_blog2.png',1280,1500,980,560,[['hl',593,726,170,26],['hl',210,748,461,28],['hl',297,770,277,26]]),'card');
const B3=add(shot('b3','as/cop_blog3.png',1280,1500,980,560,[['hl',168,1039,372,26],['hl',548,1255,111,26]]),'card');
const B5=add(shot('b5','as/cop_blog5.png',1280,1500,980,560,[['hl',622,1013,120,28],['hl',167,1037,127,26],['hl',322,847,278,28],['hl',632,847,131,26],['hl',167,871,255,28]]),'card');
const B4=add(shot('b4','as/cop_blog4.png',1280,1500,980,600,[['hlb',210,94,557,120],['hlb',210,415,557,120],['hlb',208,754,424,32]]),'card');
const PR=add(shot('pr','as/cop_provider.png',2048,1409,980,620,[['hlb',1310,756,516,132]]),'card');
const SRC4=src(`<b>Microsoft Foundry Blog</b> \u00b7 Start coding locally`);
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const URL=add(`<div class="urlchip"><img src="as/ms_logo.png">devblogs.microsoft.com/foundry</div>`,'lab');
const CAPS=[
[-0.25,3.45,[['s','GitHub Copilot can now run'],['m','on your ~own ~graphics ~card.@2.2']]],
[3.58,5.3,[['m','No ~per-token ~bill.@3.9']]],
[5.56,6.45,[['m','No ~cloud.@5.6']]],
[6.57,9.4,[['s','Microsoft just wired'],['m','~Foundry ~Local into Copilot.@7.6']]],
[9.63,13.5,[['s','It runs'],['m','~Qwen ~3.8 27B@10.6 right on ~your ~machine.@12.2']]],
[13.76,16.75,[['s','Your code, your context, your prompts'],['m','~never ~leave the box,@15.62']]],
[16.85,18.95,[['s','and it keeps working'],['m','when the ~Wi-Fi ~dies.@18.0']]],
[19.49,21.55,[['s','The model scores'],['b','*73@20.3'],['s','on Terminal-Bench']]],
[21.62,24.3,[['s','and'],['b','*61.7@22.3'],['s','on SWE-bench Pro.']]],
[24.58,27.3,[['s','Squeezed to four bits,'],['m','it\u2019s about ~18 ~GB.@26.2']]],
[27.7,28.55,[['m','Now the ~catch.@27.9']]],
[28.68,32.0,[['s','You need an NVIDIA card with'],['m','~24 ~GB of memory, and ~Windows.@30.0']]],
[32.18,34.6,[['s','Mac and AMD are'],['m','only on the ~roadmap.@33.4']]],
[34.85,36.45,[['m','Setup is ~four ~steps:@35.6']]],
[36.59,38.75,[['m','~Install Foundry Local,@36.6 ~load the model,@37.98']]],
[38.91,42.4,[['s','copy the local address,'],['m','and add it in Copilot as ~your ~own ~model.@41.2']]],
[42.7,44.35,[['s','Keep the'],['m','~hard ~problems in the cloud.@43.2']]],
[44.42,46.3,[['m','Run the ~everyday work ~at ~home.@44.9']]],
[46.61,49.7,[['s','Send this to the friend with'],['m','a ~gaming ~PC and a ~Copilot ~bill.@48.2']]]];
let t_=0;const sv=(e,a,b,y)=>setT(e,cardV(t_,a,b,y));
const sl=(e,a,b,y,x=540)=>setT(e,{x,y,o:eo3(prog(t_,a,0.3))*(1-eo3(prog(t_,b,0.25)))});
function scenes(t){t_=t;
  document.getElementById('grid').style.opacity=0.2;
  setT(PK,{x:540,y:560,o:1-eo3(prog(t,3.4,0.28)),s:1,b:0});
  shotTo('pk',t,[[0,410,130,2.35],[1.7,420,138,2.22],[2.45,760,175,2.3],[3.5,770,178,2.4]]);marks('pk',t,[0.55,2.6]);sl(SRC0,0.3,3.4,830);
  if(t<13.65){sv(B1,3.5,9.5,540);shotTo('b1',t,[[3.5,440,470,1.75],[6.3,445,470,1.8],[6.9,420,260,1.45],[7.9,420,262,1.45],[8.4,400,560,1.8],[9.5,400,565,1.85]]);
    marks('b1',t,[3.85,4.95,6.95,8.45,99,99,99,99,99]);sl(SRC1,3.7,9.45,880)}
  sv(HF,9.55,13.6,540);shotTo('hf',t,[[9.55,260,140,2.0],[11.1,270,150,2.05],[11.7,830,230,2.0],[13.6,830,235,2.05]]);marks('hf',t,[10.0,11.85,12.55]);sl(SRC2,9.75,13.55,860);
  if(t>=13.65){sv(B1,13.7,24.4,540);shotTo('b1',t,[[13.7,440,500,1.7],[16.6,440,560,1.75],[19.3,440,565,1.75],[19.9,468,1365,2.0],[24.4,470,1370,2.08]]);
    marks('b1',t,[99,99,99,99,13.95,14.4,17.4,20.35,22.35]);sl(SRC1,13.9,24.35,880)}
  sv(B2,24.5,27.55,540);shotTo('b2',t,[[24.5,470,760,1.7],[27.55,470,765,1.8]]);marks('b2',t,[25.0,25.9,26.6]);
  sv(B3,27.6,32.05,540);shotTo('b3',t,[[27.6,420,1050,1.7],[29.9,420,1055,1.75],[30.6,420,1250,1.75],[32.05,425,1255,1.8]]);marks('b3',t,[29.1,31.25]);
  if(t<40){sv(B5,32.1,34.75,540);shotTo('b5',t,[[32.1,460,1030,1.75],[34.75,460,1035,1.8]]);marks('b5',t,[32.55,32.85,99,99,99])}
  else{sv(B5,42.6,46.5,540);shotTo('b5',t,[[42.6,460,860,1.75],[46.5,460,868,1.82]]);marks('b5',t,[99,99,43.25,44.5,44.85])}
  if(t>=24.5&&t<34.8)sl(SRC1,24.7,34.7,880);if(t>=42)sl(SRC1,42.8,46.45,880);
  sv(B4,34.8,40.0,540);shotTo('b4',t,[[34.8,488,320,1.4],[36.4,488,160,1.75],[37.6,488,165,1.75],[37.95,488,475,1.75],[38.7,488,478,1.75],[39.05,440,770,1.8],[40.0,440,772,1.85]]);
  marks('b4',t,[36.65,38.05,39.15]);
  sv(PR,40.05,42.55,540);shotTo('pr',t,[[40.05,1024,700,1.0],[40.9,1568,820,2.0],[42.55,1568,822,2.08]]);marks('pr',t,[41.15]);
  sl(SRC4,35.0,42.5,890);
  setT(END,{x:540,y:520+(1-eo5(prog(t,46.65,0.45)))*30,o:eo3(prog(t,46.65,0.3))});
  setT(URL,labV(t,47.1,DUR+1,540,720));
}
