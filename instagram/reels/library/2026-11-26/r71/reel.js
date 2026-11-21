const DUR=38.515, STAR_SRC='as/claude.svg';
const ST=[0.03, 4.161, 5.851, 6.676, 8.579, 9.351, 12.75, 13.962, 17.758, 18.642, 22.297, 22.983, 27.68, 31.161, 34.089];
const EN=[3.861, 5.551, 6.458, 8.279, 9.17, 12.45, 13.762, 17.458, 18.342, 21.997, 22.757, 27.461, 30.861, 33.789, 36.715];
const WT=[[0.03, 0.378, 0.627, 0.826, 1.075, 1.224, 1.473, 1.97, 2.368, 2.567, 2.816, 3.164, 3.463], [4.161, 4.439, 4.773, 5.162], [5.851], [6.676, 6.905, 7.306, 7.706, 7.878], [8.579], [9.351, 9.514, 9.894, 10.384, 10.601, 10.927, 11.308, 11.634, 12.069], [12.75], [13.962, 14.105, 14.345, 14.632, 15.015, 15.399, 15.925, 16.117, 16.261, 16.548, 16.74, 16.979, 17.219], [17.758, 17.925], [18.642, 18.778, 19.095, 19.186, 19.413, 19.685, 19.821, 20.002, 20.274, 20.456, 20.728, 20.909, 21.09, 21.226, 21.499, 21.725], [22.297, 22.451, 22.604], [22.983, 23.259, 23.37, 23.867, 24.144, 24.31, 24.531, 24.973, 25.305, 25.692, 26.134, 26.411, 26.687], [27.68, 27.935, 28.38, 28.507, 28.889, 29.08, 29.271, 30.098, 30.352, 30.48], [31.161, 31.354, 31.835, 32.075, 32.316, 32.653, 32.941, 33.212, 33.405, 33.501], [34.089, 34.285, 34.481, 34.599, 34.755, 35.03, 35.186, 35.422, 35.696, 35.813, 36.009, 36.166, 36.284, 36.44]];
const SCN=[0, 4.161, 5.851, 8.579, 12.75, 17.758, 22.297, 27.68, 34.089];
const CAPS=[[0.03, 4.14, [["s", "Claude Code can work"], ["s", "in@1.07 five different styles, and most"], ["m", "people@2.82 never switch."]]], [4.16, 5.83, [["m", "Type *slash *output"], ["s", "*style.@5.16"]]], [5.85, 6.66, [["b", "*Concise."]]], [6.68, 8.56, [["m", "The answer *first, no"], ["s", "recap.@7.88"]]], [8.58, 9.33, [["b", "*Proactive."]]], [9.35, 12.73, [["s", "It starts working, and"], ["s", "stops@10.60 asking about"], ["m", "*routine@11.63 stuff."]]], [12.75, 13.94, [["b", "*Explanatory."]]], [13.96, 17.74, [["m", "It adds short *Insight"], ["s", "blocks,@15.02 explaining why"], ["s", "it@16.12 wrote the code that way."]]], [17.76, 18.62, [["b", "And *Learning."]]], [18.64, 22.28, [["m", "It leaves a *TODO *human"], ["s", "in@19.68 the file, and waits"], ["s", "for@20.73 you to write that part."]]], [22.3, 22.96, [["b", "Want your *own?"]]], [22.98, 27.66, [["s", "Drop a markdown file"], ["s", "in@24.14 dot claude, slash"], ["m", "*output@25.30 *styles, with your instructions."]]], [27.68, 31.14, [["s", "One catch. A style is"], ["m", "an@29.08 *instruction, not a"], ["s", "rule.@30.48"]]], [31.16, 34.07, [["s", "For something that"], ["s", "must@32.08 happen every"], ["m", "time,@32.94 use a *hook."]]], [34.09, 36.89, [["s", "Send this to the"], ["s", "friend@34.76 who wants"], ["m", "Claude@35.42 to just get to the *point."]]]];
// Reel 71 KINETIC: Claude Code output styles. Facts: code.claude.com/docs/en/output-styles (read Nov 21, 2026).
const W=(i,j)=>WT[i][Math.min(j,WT[i].length-1)];
const HDS=[[0,'CLAUDE CODE','5 output styles'],[1,'SWITCH','/output-style'],[2,'STYLE 1/4','Concise',0,4],[4,'STYLE 2/4','Proactive',1,4],[6,'STYLE 3/4','Explanatory',2,4],[8,'STYLE 4/4','Learning',3,4],[10,'CUSTOM','Write your own'],[12,'ONE CATCH','A style is not a rule'],[14,'OUTPUT STYLES','Send this']];
const HE=HDS.map(h=>HDR(h[1],h[2],h[3],h[4]));
const NM=['Default','Proactive','Concise','Explanatory','Learning'];
const SG=add(`<div class="seg">${NM.map((n,k)=>`<span id="sg${k}">${n}</span>`).join('')}</div>`,'card');
const H0=add(`<div class="hero"><b>5 styles</b><span>most people never switch</span></div>`,'card');
const T1=add(`<div class="card win">${WH('claude \u00b7 ~/my-app')}<div class="ln2"><span class="pm">&gt;</span><span id="c1"></span></div>${NM.map((n,k)=>`<div class="mr" id="m${k}"><i></i>${n}</div>`).join('')}</div>`,'card');
const VA=add(`<div class="card vs"><b>Default</b>${[340,300,320,260,330].map((w,k)=>`<div class="gb" id="va${k}" style="width:${w}px;margin:6px 0"></div>`).join('')}<div class="chip r" id="vr" style="height:56px;font-size:26px">recap</div></div>`,'card');
const VB=add(`<div class="card vs" style="border-color:#C026D3"><b>Concise</b><div class="chip gn" style="height:60px">the answer</div></div>`,'card');
const QB=add(`<div class="bub">Want me to start, or should I ask a few questions first?</div>`,'card');
const T3=add(`<div class="card win">${WH('claude \u00b7 working')}${['Edit src/app.ts','Edit src/api.ts','Bash npm test'].map((s,k)=>`<div class="ln2" id="w${k}" style="font-size:38px;min-height:90px"><span class="pm">\u25CF</span>${s}</div>`).join('')}</div>`,'card');
const C4=CODE('routes/orders.ts',['<span class="k">export</span> <span class="k">const</span> GET = withAuth(','  listOrders)'],'c4');
const IN=add(`<div class="card ins"><div class="h">\u2605 Insight</div><p>Every route here goes through withAuth, so the new endpoint gets session checks without its own middleware.</p></div>`,'card');
const C5=CODE('upload.js',['<span class="k">function</span> validateFile(file) {','  <span class="k">switch</span> (file.type) {','    <span class="k">case</span> <span class="s">"document"</span>:','      <span class="x">// TODO(human)</span>','  }','}'],'c5');
const YT=add(`<div class="here">your turn</div>`,'card');
const PT=['.claude/','output-styles/','diagrams-first.md'].map((s,k)=>add(`<div class="fchip ${k==2?'gr':''}">${s}</div>`,'card'));const AR=[0,1].map(()=>add(`<div class="arw">\u2193</div>`));
const YI=add(`<div class="chip k">your instructions, every reply</div>`,'card');
const VS1=add(`<div class="card vs dash" style="border-color:#C9C9D4"><div class="tg" style="background:#9A9AA5">INSTRUCTION</div><b>Output style</b><span>Claude follows it, nothing enforces it</span></div>`,'card');
const VS2=add(`<div class="card vs" style="border-color:#EA580C;border-width:4px"><div class="tg" style="background:#EA580C">RULE</div><b>Hook</b><span>runs every time, no exceptions</span></div>`,'card');
const D7=DOC('os_not.png','code.claude.com/docs/en/output-styles \u00b7 real page');
const SG8=add(`<div class="seg">${NM.map((n,k)=>`<span class="${k==2?'on':''}">${n}</span>`).join('')}</div>`,'card');const SV=add(`<div class="here" style="height:110px;font-size:54px;padding:0 54px">Send this</div>`,'card');const CU=CURS();
function scenes(t){
  HE.forEach((e,i)=>{const a=i?ST[HDS[i][0]]:-0.4,b=i<HE.length-1?ST[HDS[i+1][0]]-0.05:DUR+1;setT(e,labV(t,a,b,540,290))});
  setT(SG,popV(t,-0.3,ST[1]-0.05,540,560));{const k=Math.floor(clamp(t/ST[1])*10)%5;NM.forEach((_,j)=>document.getElementById('sg'+j).classList.toggle('on',j===k))}
  pop2(H0,t,0.6,ST[1]-0.05,540,820);
  setT(T1,cardV(t,ST[1],ST[2]-0.05,750));typ('c1',' /output-style',t,ST[1]+0.1,0.6);{const k=t<W(1,3)?0:2;NM.forEach((_,j)=>{const e=document.getElementById('m'+j);e.classList.toggle('on',j===k);e.style.opacity=eo3(prog(t,ST[1]+0.6+j*0.08,0.2))})}
  setT(VA,popV(t,ST[2],ST[4]-0.05,290,640));pop2(VB,t,W(3,1),ST[4]-0.05,790,640);VA.style.opacity=t>=W(3,1)?0.45*(1-eo3(prog(t,ST[4]-0.05,0.25))):VA.style.opacity;
  {const e=document.getElementById('vr');e.style.textDecoration=t>=W(3,4)?'line-through':'none'}
  {const v=popV(t,ST[4],ST[6]-0.05,540,480);setT(QB,v);QB.style.textDecoration=t>=W(5,4)?'line-through':'none';QB.style.opacity=t>=W(5,4)?0.4*v.o:v.o}
  setT(T3,cardV(t,W(5,1),ST[6]-0.05,780));for(let k=0;k<3;k++)op('w'+k,eo3(prog(t,W(5,2)+k*0.45,0.25)));
  setT(C4,cardV(t,ST[6],ST[8]-0.05,470));lines('c4',2,t,[ST[6]+0.1,ST[6]+0.3]);setT(IN,cardV(t,W(7,3),ST[8]-0.05,790));
  setT(C5,cardV(t,ST[8],ST[10]-0.05,600));lines('c5',6,t,[ST[8]+0.1,ST[8]+0.25,ST[8]+0.4,W(9,3),ST[8]+0.55,ST[8]+0.6]);mark('c53',t,W(9,4));pop2(YT,t,W(9,11),ST[10]-0.05,540,1000);
  const pa=[W(11,5),W(11,8),W(11,10)];PT.forEach((e,k)=>pop2(e,t,pa[k],ST[12]-0.05,540,440+k*170));AR.forEach((e,k)=>setT(e,{x:540,y:525+k*170,o:eo3(prog(t,pa[k+1]-0.1,0.2))*(1-eo3(prog(t,ST[12]-0.05,0.2)))}));
  pop2(YI,t,W(11,11),ST[12]-0.05,540,960);
  pop2(VS1,t,W(12,5),ST[14]-0.05,290,530);pop2(VS2,t,W(13,7),ST[14]-0.05,790,530);showDoc(D7,t,ST[12]+0.2,ST[14]-0.05,880);
  setT(SG8,popV(t,ST[14],DUR+1,540,560));pop2(SV,t,ST[14]+0.3,DUR+1,540,860);
  {const p=eio(prog(t,ST[14]+0.5,0.5));setT(CU,{x:880-220*p,y:1060-140*p,o:hide(t,ST[14]+0.4,DUR+1)?0:1,s:(t>=ST[14]+1.05&&t<ST[14]+1.15)?0.85:1})}
}
