// Kinetic (default voiceover style): Claude Code de-ads a TV (Clean Your TV). Facts read Nov 9, 2026:
// github.com/Gathin23/cleanyourtv README + PROMPT.md (54,853 stars, 7,062 forks; 457 models, 122 brands, 31 languages, 572 KB launcher;
// ADB over Wi-Fi, pm disable-user, no root, tools/restore.sh; Android TV / Google TV only; port 5555 plaintext).
// Gathin T. on X, Oct 17, 2026 ("Looks like an Apple TV now lol"); 8.6M views per Decrypt, Oct 20, 2026. Trendshift #1 repo Oct 19 to 25.
// Real assets: before/after TV photos + featured-in strip (repo card.jpg), launcher, aurora theme, banner, trending badge, Gathin's GitHub avatar (id 94786511).
const DUR=58.4, STAR_SRC='as/claude.svg';
const SCN=[0,6.85,11.55,16.85,25.3,31.5,38.0,44.3,50.7,54.6];
const $id=i=>document.getElementById(i);
function typ(id,txt,t,a,d){const e=$id(id);const n=t<a?0:Math.round(txt.length*clamp((t-a)/d));e.textContent=txt.slice(0,n)+(t>=a&&t<a+d+0.3&&Math.floor(t*4)%2===0?'\u2588':'')}
// S0-S2 the TV (one set, before -> after)
const TV=add(`<div class="tv"><div class="sc"><img src="as/before.jpg"><img id="aft" src="as/after.jpg"><img id="hm" src="as/home.png"><img id="au" src="as/aurora.jpg">
<div class="hb" id="hb1" style="left:3%;top:16%;width:93.5%;height:41%"></div><div class="hb" id="hb2" style="left:72.6%;top:64.6%;width:11.8%;height:13.6%"></div>
<div class="hb g" id="hb3" style="left:5.6%;top:63%;width:24.6%;height:25%"></div><div class="hd" id="hd"><i></i></div></div></div>`,'card');
const TB=add(`<div class="tg">BEFORE</div>`,'lab'),TA=add(`<div class="tg" style="background:#16A34A">AFTER</div>`,'lab');
const C0a=add(`<div class="chip"><img src="as/claudecode.svg">Claude Code</div>`,'card');
const C0b=add(`<div class="chip v"><span id="vw">0</span>&nbsp;views</div>`,'card');
const SRC0=add(`<div class="src">Gathin T. on X, Oct 17, 2026 \u00b7 views: Decrypt, Oct 20</div>`);
const C1a=add(`<div class="chip r">Sponsored ad first</div>`,'card'),C1b=add(`<div class="chip">Netflix = app no. 7</div>`,'card');
const C2a=add(`<div class="chip g">Netflix = first tile</div>`,'card');
const QT=add(`<div class="card qt"><img src="as/gathin.png"><div><b>\u201cLooks like an Apple TV now lol\u201d</b><span>Gathin T. on X \u00b7 his parents\u2019 Xiaomi TV</span></div></div>`,'card');
// S3 how it worked
const LCC=add(`<div class="card lgc"><img src="as/claudecode.svg"></div>`,'card');
const MTV=add(`<div class="tvm"><div class="sc"><img src="as/before.jpg"><img id="mhm" src="as/home.png"></div></div>`,'card');
const LINE=add(`<svg width="230" height="20" viewBox="0 0 230 20"><line x1="4" y1="10" x2="226" y2="10" stroke="#C9C9D3" stroke-width="5" stroke-dasharray="12 12" stroke-linecap="round"/></svg>`);
const PKT=add(`<div class="dot"></div>`);
const ADB=add(`<div class="adb">ADB</div>`,'card');
const WF=add(`<svg class="wf" viewBox="0 0 24 24" fill="none" stroke="#6D28D9" stroke-width="2.4" stroke-linecap="round"><path d="M2 8.5a15 15 0 0 1 20 0"/><path d="M5 12a10 10 0 0 1 14 0"/><path d="M8.5 15.5a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1.3" fill="#6D28D9"/></svg>`,'prop');
const TL3=[['t31','$ adb connect <tv-ip>:5555',18.85,0.8,''],['t32','connected to <tv-ip>:5555',19.85,0.2,'d'],['t33','$ adb shell pm disable-user <app>',20.25,0.9,''],['t34','',21.2,0,'ok'],['t35','\u2713 new launcher installed (572 KB)',23.2,0.7,'ok']];
const TM3=add(`<div class="card term"><div class="th"><s></s><s></s><s></s>&nbsp;claude \u00b7 ~/cleanyourtv<em>how it works \u00b7 README</em></div><div class="tb">${TL3.map(([id,,,,c])=>`<div class="tl ${c}" id="${id}"></div>`).join('')}</div></div>`,'card');
const SRC3=add(`<div class="src">No root. Apps are switched off, not uninstalled.</div>`);
// S4 the repo
const REPO=add(`<div class="card repo"><img class="bn" src="as/banner.png"><div class="rw"><img src="as/gathin.png"><b>Gathin23/cleanyourtv</b><span>GitHub \u00b7 Nov 9</span></div>
<div class="ss"><div><em id="r1">0</em>stars</div><div><em id="r2">0</em>forks</div></div></div>`,'card');
const TRD=add(`<div class="card trd"><img src="as/trending.png"></div>`,'card');
// S5 the numbers
const ST=[['457','TV models',457,31.75],['122','brands',122,32.15],['31','languages',31,32.55]].map(([, l,v,a],i)=>[add(`<div class="card st"><b id="s${i}">0</b><span>${l}</span></div>`,'card'),v,a]);
const FI=add(`<div class="card fi"><img src="as/featured.jpg"></div>`,'card');
const CK=add(`<div class="card ck"><div class="r" id="k0"><i>\u2713</i>No root<small>stock TV OS</small></div><div class="r" id="k1"><i>\u2713</i>Nothing deleted<small>pm disable-user</small></div><div class="r" id="k2"><i>\u2713</i>One-command undo<small>tools/restore.sh</small></div></div>`,'card');
const SRC5=add(`<div class="src">github.com/Gathin23/cleanyourtv \u00b7 read Nov 9, 2026</div>`);
// S6 step 1 on the TV
const LB6=add(`<div class="lab"><span class="n">STEP 1 \u00b7 ON THE TV</span><span class="t">Unlock developer mode</span></div>`,'lab');
const SET=add(`<div class="card set"><div class="sh">Settings \u203a Device Preferences \u203a About</div><div class="sr">Model<span>your TV</span></div><div class="sr" id="bld">Build<div class="rp" id="rp"></div><div class="tap" id="tap">tap 0/7</div></div></div>`,'card');
const TST=add(`<div class="chip k">You are now a developer!</div>`,'card');
const USB=add(`<div class="card usb"><div>USB debugging<br><small>Developer options</small></div><div class="sw" id="sw1"><i></i></div></div>`,'card');
// S7 step 2 on the computer
const LB7=add(`<div class="lab"><span class="n">STEP 2 \u00b7 ON YOUR COMPUTER</span><span class="t">Let Claude Code do it</span></div>`,'lab');
const TL7=[['t71','$ git clone github.com/Gathin23/cleanyourtv',44.45,0.75,''],['t72','$ cd cleanyourtv && claude',45.45,0.7,''],['t73','> paste PROMPT.md + your TV model',46.5,1.4,'d']];
const TM7=add(`<div class="card term"><div class="th"><s></s><s></s><s></s>&nbsp;terminal</div><div class="tb">${TL7.map(([id,,,,c])=>`<div class="tl ${c}" id="${id}"></div>`).join('')}</div></div>`,'card');
const PM=add(`<div class="card pm"><em>PROMPT.md</em><span>in the repo. Also runs in Codex,<br>Gemini CLI and Antigravity CLI</span></div>`,'card');
const T15=add(`<div class="chip v">\u2248 15 minutes</div>`,'card');
// S8 limits + safety
const LB8=add(`<div class="lab"><span class="n">BEFORE YOU START</span><span class="t">Check your TV</span></div>`,'lab');
const OK8=[['Android TV',300],['Google TV',780]].map(([n,x])=>[add(`<div class="chip g">\u2713 ${n}</div>`,'card'),x]);
const NO8=[['Samsung Tizen',205],['LG webOS',540],['Roku',875]].map(([n,x])=>[add(`<div class="chip r">\u2715 ${n}</div>`,'card'),x]);
const USB2=add(`<div class="card usb"><div>USB debugging<br><small>switch it off after</small></div><div class="sw" id="sw2"><i></i></div></div>`,'card');
const SRC8=add(`<div class="src">The debug port (5555) is unencrypted \u00b7 cleanyourtv README</div>`);
// S9 end
const TVE=add(`<div class="tve"><div class="sc"><img src="as/home.png"><img id="eau" src="as/aurora.jpg"></div></div>`,'card');
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const CAPS=[
[0.05,3.35,[['s','A guy used *Claude *Code'],['m','to@1.75 kill the ads'],['m','on@2.55 his parents\u2019 TV.']]],
[4.12,6.05,[['b','*8.6 *million'],['s','people@5.1 watched it.']]],
[6.96,10.9,[['s','Before: a *sponsored *ad@7.45'],['s','on@8.4 the home screen,'],['m','before@9.46 you could even'],['p','reach@10.3 Netflix.']]],
[11.66,13.5,[['s','After:'],['b','a@12.38 *clean home screen.']]],
[14.03,16.1,[['s','His words:'],['m','\u201cLooks@14.81 like an'],['m','*Apple@15.4 *TV now.\u201d']]],
[16.96,20.1,[['s','Claude Code found the TV'],['m','on@18.0 *Wi-Fi,'],['s','connected@18.8 through its debug bridge,']]],
[20.2,22.6,[['s','and switched off'],['b','*25@21.3 built-in apps.']]],
[23.11,24.7,[['s','Then it wrote'],['m','a@23.7 brand new *launcher.']]],
[25.46,27.55,[['s','He open-sourced it as'],['m','*Clean@26.75 *Your *TV.']]],
[28.09,30.8,[['m','*54,000 stars,'],['p','number@29.3 one trending'],['s','that@30.3 week.']]],
[31.61,34.65,[['s','It now supports'],['b','*457@32.6 TV models.']]],
[34.93,37.58,[['m','No root.'],['m','Nothing@35.6 *deleted.'],['p','One@36.63 command undoes it.']]],
[38.14,38.67,[['b','Want *yours?']]],
[39.13,42.0,[['s','Tap Build *7 *times@40.0'],['m','to@40.6 unlock developer options,']]],
[42.19,43.76,[['s','and turn on'],['m','*USB@42.8 *debugging.']]],
[44.42,46.4,[['m','Clone the repo,'],['s','open@45.44 it in *Claude *Code,']]],
[46.5,48.53,[['s','and paste the prompt'],['m','with@47.6 your TV model.']]],
[49.05,50.23,[['s','About'],['b','*15@49.4 minutes.']]],
[50.85,52.28,[['m','Android and Google TV'],['p','only.@51.85']]],
[52.48,53.89,[['s','Switch debugging'],['m','*off@53.1 when you\u2019re done.']]],
[54.76,57.48,[['s','Send this to whoever'],['m','still@55.6 scrolls past an ad'],['m','to@56.7 open *Netflix.']]]];
function fadeIn(t,a,d=0.35){return eo3(prog(t,a,d))}
function sw(id,p){const e=$id(id);e.style.background=p>0.5?'#16A34A':'#D4D4DC';e.firstChild.style.left=(6+38*eo3(p))+'px'}
function scenes(t){
  document.getElementById('grid').style.opacity=0.35+0.65*eo3(prog(t,16.9,0.5))*(1-eo3(prog(t,25.2,0.5)));
  // TV S0-S2
  const tvv=cardV(t,-0.45,16.7,560);setT(TV,{...tvv,s:tvv.s*(1+0.012*clamp((t-1)/10))});
  const wp=eio(prog(t,11.75,1.25));$id('aft').style.clipPath=`inset(0 ${100-100*wp}% 0 0)`;$id('hd').style.left=(100*wp)+'%';$id('hd').style.opacity=(t>11.7&&t<13.2)?1:0;
  $id('hm').style.opacity=fadeIn(t,14.3,0.4);$id('au').style.opacity=fadeIn(t,15.4,0.4);
  $id('hb1').style.opacity=fadeIn(t,7.45,0.3)*(1-fadeIn(t,9.4,0.25));$id('hb2').style.opacity=fadeIn(t,9.9,0.3)*(1-fadeIn(t,11.55,0.2));$id('hb3').style.opacity=fadeIn(t,12.5,0.3)*(1-fadeIn(t,14.2,0.25));
  const sb=labV(t,0.1,11.95,540,262),sa=labV(t,12.1,16.7,540,262);setT(TB,sb);setT(TA,sa);
  setT(C0a,popV(t,0.9,6.7,300,910));setT(C0b,popV(t,4.0,6.7,780,910));$id('vw').textContent=(8.6*eo3(prog(t,4.1,1.1))).toFixed(1)+'M';
  setT(SRC0,{x:540,y:1010,o:fadeIn(t,4.3,0.4)*(1-eo3(prog(t,6.7,0.25)))});
  setT(C1a,popV(t,7.45,11.45,300,910));setT(C1b,popV(t,9.9,11.45,780,910));
  setT(C2a,popV(t,12.45,13.9,540,910));setT(QT,cardV(t,14.0,16.7,950));
  // S3
  setT(LCC,popV(t,17.0,25.15,230,400));setT(MTV,popV(t,17.9,25.15,800,400));$id('mhm').style.opacity=fadeIn(t,23.3,0.4);
  const lv=fadeIn(t,18.0,0.4)*(1-eo3(prog(t,25.15,0.25)));setT(LINE,{x:475,y:400,o:lv});
  const pp=((t-18.85)%1.1)/1.1;setT(PKT,{x:370+210*pp,y:400,o:t>18.85&&t<22.7?lv*Math.sin(Math.PI*pp):0});
  setT(WF,popV(t,18.0,18.75,475,400));setT(ADB,popV(t,18.8,25.15,475,400));
  setT(TM3,cardV(t,18.7,25.15,770));TL3.forEach(([id,s,a,d])=>{if(id==='t34'){$id(id).textContent=t<a?'':`switched off: ${Math.round(25*eo3(prog(t,a,1.3)))} / 25 apps`}else typ(id,s,t,a,d)});
  setT(SRC3,{x:540,y:1010,o:fadeIn(t,21.4,0.4)*(1-eo3(prog(t,25.15,0.25)))});
  // S4
  setT(REPO,cardV(t,25.45,31.35,560));[[54853,'r1',27.9],[7062,'r2',28.3]].forEach(([v,id,a])=>$id(id).textContent=fmt(v*eo3(prog(t,a,1.2))));
  setT(TRD,cardV(t,29.25,31.35,975));
  // S5
  ST.forEach(([e,v,a],i)=>{setT(e,popV(t,a,37.85,210+330*i,400));$id('s'+i).textContent=fmt(v*eo3(prog(t,a+0.1,1.0)))});
  setT(FI,cardV(t,33.0,34.75,690));setT(CK,cardV(t,34.85,37.85,700));[34.95,35.6,36.63].forEach((a,i)=>$id('k'+i).classList.toggle('on',t>=a));
  setT(SRC5,{x:540,y:910,o:fadeIn(t,32.0,0.4)*(1-eo3(prog(t,37.85,0.25)))});
  // S6
  setT(LB6,labV(t,38.15,44.15,540,290));setT(SET,cardV(t,38.3,44.15,590));
  const taps=[39.7,39.95,40.2,40.45,40.7,40.95,41.2];let n=0;taps.forEach(a=>{if(t>=a)n++});$id('tap').textContent=`tap ${n}/7`;$id('bld').classList.toggle('on',t>=39.5);
  const lt=taps.filter(a=>t>=a).pop();const rq=lt?clamp((t-lt)/0.3):1;const rp=$id('rp');rp.style.transform=`scale(${1+5*rq})`;rp.style.opacity=lt?(1-rq):0;
  setT(TST,popV(t,41.45,44.15,540,800));setT(USB,cardV(t,42.2,44.15,950));sw('sw1',prog(t,42.85,0.3));
  // S7
  setT(LB7,labV(t,44.4,50.55,540,290));setT(TM7,cardV(t,44.35,50.55,555));TL7.forEach(([id,s,a,d])=>typ(id,s,t,a,d));
  setT(PM,cardV(t,47.0,50.55,830));setT(T15,popV(t,49.1,50.55,540,990));
  // S8
  setT(LB8,labV(t,50.75,54.45,540,290));OK8.forEach(([e,x],i)=>setT(e,popV(t,50.9+i*0.35,54.45,x,450)));NO8.forEach(([e,x],i)=>setT(e,popV(t,51.4+i*0.2,54.45,x,580)));
  setT(USB2,cardV(t,52.4,54.45,800));sw('sw2',1-prog(t,53.1,0.3));setT(SRC8,{x:540,y:910,o:fadeIn(t,52.7,0.4)*(1-eo3(prog(t,54.45,0.25)))});
  // S9 (v2: no crossfade between the two launcher screenshots, their titles blended)
  setT(TVE,cardV(t,54.7,DUR+1,500));$id('eau').style.opacity=0;
  setT(END,{x:540,y:880+(1-eo5(prog(t,55.2,0.45)))*30,o:eo3(prog(t,55.2,0.3))});
}
