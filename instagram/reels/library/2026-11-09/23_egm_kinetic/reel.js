// Reel 23 · Google EGM (Nov 9, 2026). Gemini 3.8 Puck voice (jobs/tts.json "egm", tightened to 49.7 s: cuts 0-0.98, 7.95-8.7, 14.45-14.95, 48.05-48.85).
// Needs shot.js loaded first. EVERY visual is a REAL screenshot (sources in SOURCES.md). Bed: Lofi Beat Loafy, Seth_Makes_Sounds, CC0, from 8 s.
const DUR=50.4, STAR_SRC='as/egm_logo.png';
const SCN=[0,5.4,7.1,9.5,12.85,22.7,27.7,29.0,32.0,36.5,43.1,46.8];
const HE=add(shot('he','as/egm_hero.png',1280,1500,980,520,[['hl',382,408,273,30],['hl',398,436,106,30],['hl',661,465,178,30]]),'card');
const SRC0=src(`<b>egm.dev</b> \u00b7 Google\u2019s open-source plugin`);
const FL=add(shot('fl','as/egm_flow.png',1280,1500,980,700,[['hlb',40,420,375,225],['hlb',427,420,375,225],['hlb',813,420,400,225]]),'card');
const SRC1=src(`<b>egm.dev</b> \u00b7 the whole workflow`);
const RD=add(shot('rd','as/egm_readme.png',1100,1500,980,600,[['hl',210,511,352,30]]),'card');
const SRC2=src(`${GHI}<b>README</b> \u00b7 google/elephant-goldfish-model`);
const RP=add(shot('rp','as/egm_repo.png',1280,720,980,580,[['hlb',16,86,56,28],['hlb',956,650,110,32],['hlb',1127,186,108,32]]),'card');
const SRC3=src(`${GHI}<b>github.com/google</b> \u00b7 Apache-2.0`);
const DV=add(shot('dv','as/egm_hero.png',1280,1500,980,640,[['hl',46,1167,131,30],['hl',218,1284,196,30],['hl',664,1167,143,30],['hl',664,1210,236,30],['hl',869,1235,176,26]]),'card');
const SRC4=src(`<b>egm.dev</b> \u00b7 Elephant vs Goldfish`);
const HW=add(shot('hw','as/egm_how.png',1100,1500,980,560,[['hlb',64,597,645,85],['hl',162,602,168,26],['hl',162,626,260,26],['hl',442,602,198,28]]),'card');
const SRC5=src(`${GHI}<b>README</b> \u00b7 How it works`);
const SK=add(shot('sk','as/egm_skill.png',1280,1500,980,560,[['hl',705,538,207,28]]),'card');
const SV=add(shot('sv','as/egm_sev.png',1280,1500,980,560,[['hl',846,749,222,28]]),'card');
const SRC6=src(`${GHI}<b>skills/egm-review/SKILL.md</b>`);
const MT=add(shot('mt','as/egm_mtp.png',1280,1500,980,560,[['hlb',538,768,128,32],['hlb',658,768,107,32],['hlb',117,794,79,32],['hlb',626,1157,109,32],['hlb',138,1246,146,32]]),'card');
const SRC7=src(`<b>MarkTechPost</b> \u00b7 Nov 8, 2026`);
const IN=add(shot('in','as/egm_install.png',1100,1500,980,680,[['hl',58,452,128,30],['hl',58,589,100,30],['hl',58,272,146,30],['hlb',62,491,650,78],['hl',310,958,157,26]]),'card');
const SRC8=src(`${GHI}<b>README</b> \u00b7 Install`);
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const URL=add(`<div class="urlchip"><img src="as/egm_logo.png">egm.dev</div>`,'lab');
const CAPS=[
[-0.25,2.9,[['s','Google\u2019s engineers make'],['m','their AI ~write ~the ~plan@1.6']]],
[2.95,5.3,[['s','before a single'],['m','line of ~code.@4.1']]],
[5.46,6.95,[['m','And now you can ~steal ~it.@6.2']]],
[7.17,9.35,[['s','It\u2019s called the'],['m','~Elephant-Goldfish Model.@7.9']]],
[9.56,12.75,[['s','Google open-sourced it,'],['m','~thousands of its ~engineers use it.@10.9']]],
[12.9,14.3,[['s','The'],['m','~Elephant is your main session.@13.2']]],
[14.43,16.95,[['s','It knows your whole project,'],['m','and it ~writes ~the ~spec.@15.8']]],
[17.09,18.15,[['m','~No ~code.@17.1']]],
[18.33,19.85,[['s','Then the'],['m','~Goldfish show up.@18.7']]],
[20.0,22.65,[['s','Fresh reviewers with'],['m','~zero ~memory of your chat.@20.9']]],
[23.1,24.2,[['s','They only see'],['m','the ~document,@23.6']]],
[24.27,27.6,[['s','so every assumption you never wrote down'],['m','gets ~caught.@26.4']]],
[27.81,28.95,[['m','~Five review stages.@27.9']]],
[29.0,30.05,[['s','Every problem gets ranked:']]],
[30.15,31.9,[['m','~Blocker, ~Major,@30.7 or ~Nit.@31.2']]],
[32.08,34.4,[['s','So the wrong idea dies'],['m','in a ~Markdown ~file,@33.3']]],
[34.51,36.4,[['m','not in your ~pull ~request.@35.0']]],
[36.59,39.6,[['s','It works in'],['m','~Claude ~Code, ~Codex@37.7 and ~Antigravity.@38.4']]],
[39.79,41.3,[['s','In Claude Code'],['m','it\u2019s ~two ~commands,@40.5']]],
[41.37,43.0,[['s','then you type'],['m','~egm ~brainstorm.@42.0']]],
[43.21,46.5,[['s','Fair warning:'],['m','all those reviewers ~burn ~tokens.@44.6']]],
[46.83,49.6,[['s','Send this to the dev'],['m','who ~codes before they ~plan.@48.3']]]];
let t_=0;const sv=(e,a,b,y)=>setT(e,cardV(t_,a,b,y));
const sl=(e,a,b,y,x=540)=>setT(e,{x,y,o:eo3(prog(t_,a,0.3))*(1-eo3(prog(t_,b,0.25)))});
function scenes(t){t_=t;
  document.getElementById('grid').style.opacity=0.2;
  setT(HE,{x:540,y:560,o:1-eo3(prog(t,5.3,0.28)),s:1,b:0});
  shotTo('he',t,[[0,632,330,1.5],[1.5,632,345,1.44],[2.1,632,520,2.05],[5.4,632,524,2.15]]);
  marks('he',t,[1.95,2.45,3.75]);sl(SRC0,0.3,5.3,860);
  sv(FL,5.4,7.05,560);shotTo('fl',t,[[5.4,632,520,1.12],[7.05,632,525,1.18]]);marks('fl',t,[5.85,6.15,6.45]);sl(SRC1,5.6,7.0,940);
  sv(RD,7.1,9.45,540);shotTo('rd',t,[[7.1,387,470,1.5],[9.45,387,480,1.65]]);marks('rd',t,[8.3]);sl(SRC2,7.3,9.45,880);
  sv(RP,9.5,12.8,540);shotTo('rp',t,[[9.5,640,360,1.0],[10.2,640,360,1.0],[10.9,1010,560,1.9],[11.5,1010,560,1.95],[12.0,1120,250,2.0],[12.8,1120,255,2.05]]);
  marks('rp',t,[9.85,10.95,12.05]);sl(SRC3,9.7,12.8,880);
  sv(DV,12.85,22.65,540);shotTo('dv',t,[[12.85,265,1205,1.9],[17.8,275,1215,2.05],[18.5,866,1215,1.95],[22.65,866,1225,2.08]]);
  marks('dv',t,[13.3,15.9,18.85,20.4,21.7]);sl(SRC4,13.1,22.6,900);
  sv(HW,22.7,27.65,540);shotTo('hw',t,[[22.7,386,620,1.3],[24.4,386,640,1.42],[27.65,400,645,1.5]]);
  marks('hw',t,[23.15,23.45,23.85,24.95]);sl(SRC5,22.9,27.6,860);
  sv(SK,27.7,28.95,540);shotTo('sk',t,[[27.7,800,555,1.7],[28.95,805,555,1.78]]);marks('sk',t,[27.95]);
  sv(SV,29.25,31.95,540);shotTo('sv',t,[[29.25,930,740,2.0],[31.95,950,762,2.2]]);marks('sv',t,[30.2]);
  sl(SRC6,27.9,31.9,860);
  if(t<40){sv(MT,32.0,36.45,540);shotTo('mt',t,[[32.0,444,700,1.7],[33.0,444,780,2.0],[36.45,450,785,2.08]]);marks('mt',t,[33.35,34.75,35.05,99,99]);sl(SRC7,32.2,36.4,890)}
  sv(IN,36.5,43.05,540);shotTo('in',t,[[36.5,330,440,1.75],[39.6,330,445,1.8],[40.1,330,530,2.0],[41.3,330,535,2.05],[41.9,390,965,2.05],[43.05,395,968,2.1]]);
  marks('in',t,[36.95,37.75,38.45,40.15,42.0]);sl(SRC8,36.7,43.0,900);
  if(t>=40){sv(MT,43.1,46.75,540);shotTo('mt',t,[[43.1,450,1180,1.85],[46.75,455,1195,2.0]]);marks('mt',t,[99,99,99,43.85,44.75]);sl(SRC7,43.3,46.7,890)}
  setT(END,{x:540,y:520+(1-eo5(prog(t,46.85,0.45)))*30,o:eo3(prog(t,46.85,0.3))});
  setT(URL,labV(t,47.3,DUR+1,540,720));
}
