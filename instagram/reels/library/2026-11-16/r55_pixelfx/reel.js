// Reel 55 KINETIC: pixelfx (patch-gg/pixelfx). Facts: README + GitHub API, read Nov 16, 2026 (7,691 stars, 1,008 forks, created Oct 30, 2026, MIT).
// Every effect on screen is a real render made by the repo's own tools (node tools/render.mjs --sheet, tools/act.mjs) in mission rv55, or the README montage GIF.
const DUR=52, STAR_SRC='as/avatar.png';
const SCN=[0,7.0,11.7,17.5,22.9,27.2,34.6,43.8,49.3];
const WH=(t,ic='as/avatar.png')=>`<div class="ch"><span class="dt"><b style="background:#FF5F57"></b><b style="background:#FEBC2E"></b><b style="background:#28C840"></b></span><img src="${ic}" style="border-radius:8px">${t}</div>`;
const typ=(id,s,t,a,d)=>{document.getElementById(id).textContent=s.slice(0,Math.round(s.length*clamp((t-a)/d)))};
// sprite sheets: [src, sheetW, sheetH, fw, fh, cols, frames]
const SH={campfire:['as/campfire.png',1280,1152,128,128,10,90],explosion:['as/explosion.png',5040,4800,360,300,14,217],magic:['as/magic.png',2400,2200,200,220,12,118],
 lightning:['as/lightning.png',2640,2376,240,264,11,91],torch:['as/torch.png',720,720,72,120,10,60],frost:['as/frost.png',2592,2304,288,192,9,103],
 coin:['as/coin.png',392,392,56,56,7,48],act:['as/act.png',1050,812,150,116,7,49],montage:['as/montage.png',7920,2496,792,416,10,60]};
function sprite(host,n,k,left,top){const [src,W,H,fw,fh]=SH[n];const d=document.createElement('div');d.className='sp';d.style.cssText+=`left:${left}px;top:${top}px;width:${fw*k}px;height:${fh*k}px;background-image:url(${src});background-size:${W*k}px ${H*k}px`;d._s={n,k};host.appendChild(d);return d}
function frame(d,f){const [src,W,H,fw,fh,cols,N]=SH[d._s.n];const k=d._s.k;f=Math.max(0,Math.min(N-1,Math.floor(f)));d.style.backgroundPosition=`${-(f%cols)*fw*k}px ${-Math.floor(f/cols)*fh*k}px`}
const loopF=(n,t,t0,fps=30)=>((Math.floor((t-t0)*fps)%SH[n][6])+SH[n][6])%SH[n][6];
const tile=(w,h,lab)=>add(`<div class="gw" style="width:${w}px;height:${h}px">${lab?`<div class="lb">${lab}</div>`:''}</div>`,'card');
// headers
const HDS=[['FREE · OPEN SOURCE','No images. Just code.'],['THE LIBRARY','244 effects'],['PATCH-GG / PIXELFX','pixelfx'],['USE ONE','Play. Recolor. Drop in.'],['ANY ENGINE','Sprite sheets'],['EVERY HIT','Acted out'],['THE WILD PART','A Claude Code skill'],['LICENSE','MIT'],['BEFORE YOU SCROLL','Save this']];
const HD=HDS.map(([n,t])=>add(`<div class="lab hd"><span class="n">${n}</span><span class="t">${t}</span></div>`,'lab'));
// S0 montage + png vs js
const MG=tile(920,486);const MGS=sprite(MG,'montage',1.111,20,12);
const FPNG=add(`<div class="fchip">campfire.png<s id="fps"></s></div>`,'card');const FJS=add(`<div class="fchip g">campfire.js</div>`,'card');
// S1 244 + category marquee + file path
const H244=add(`<div class="card hero"><b id="n244">0</b><span>PIXEL ART EFFECTS · 21 CATEGORIES</span></div>`,'card');
const CA=[['moves',12],['fire',12],['explosions',12],['water',12],['ice',10],['lightning',11],['sci-fi',12],['melee',12],['impacts',11],['projectiles',13]];
const CB=[['spawn & death',10],['arcane',12],['holy',10],['shadow',12],['status',13],['nature',13],['weather',12],['ui',12],['pickups',11],['transitions',10],['critters',12]];
const mq=a=>`<div class="mq">${a.map(([n,c])=>`<span>${n}<em>${c}</em></span>`).join('')}</div>`;
const MQW=add(`<div class="mq" style="width:1000px;flex-wrap:wrap;justify-content:center;white-space:normal">${[...CA,...CB].map(([n,c],i)=>`<span id="mq${i}">${n}<em>${c}</em></span>`).join('')}</div>`);
const PATH=add(`<div class="card win" style="width:900px">${WH('pixelfx')}<div class="ln2" style="font-size:36px"><span class="pm">src/fx/</span>fire/campfire.js</div></div>`,'card');
// S2 repo card + 4 effect tiles
const REPO=add(`<div class="card fg2" style="width:940px"><img src="as/repo_top.png"></div>`,'card');
const T4=[['campfire','fire / campfire',2,92,40],['explosion','explosions / big explosion',1.05,31,-6],['magic','arcane / magic circle cast',1.25,95,10],['lightning','lightning / lightning strike',1.0,100,-10]].map(([n,l,k,x,y])=>{const e=tile(440,330,l);const s=sprite(e,n,k,x,y);return {e,s,n}});
// S3 gallery, recolor, code
const GAL=add(`<div class="card fg2" style="width:780px"><img src="as/gallery.png"></div>`,'card');
const TOR=tile(300,420,'fire / torch');const TORS=sprite(TOR,'torch',3,42,20);
const PAL=['#102','#215','#43a','#8cf','#cff','#fff'];
const SW=add(`<div class="card"><div class="dl" style="padding:22px 22px 0">palette</div><div class="sw">${PAL.map((c,i)=>`<div id="sw${i}"><i style="background:${c}"></i>${c}</div>`).join('')}</div></div>`,'card');
const CODE=add(`<div class="card win cd">${WH('game.js')}<div class="l" id="c1"></div><div class="l" id="c2"></div><div class="l" id="c3"></div></div>`,'card');
const GAME=tile(900,330,'your browser game');const GFR=sprite(GAME,'frost',1.55,226,-12);
// S4 engines + terminal + real sheet
const EG=[add(`<div class="chip">Godot</div>`,'card'),add(`<div class="chip">Unity</div>`,'card')];
const TRM=add(`<div class="card win cd">${WH('terminal')}<div class="l"><b>$</b> <span id="tr"></span></div></div>`,'card');
const SHEET=add(`<div class="gw" style="width:560px;height:520px;padding:14px"><img src="as/frost.png" style="width:532px;display:block;image-rendering:pixelated"></div>`,'card');
const SHL=add(`<div class="src">records/ice/frost-nova/frost-nova.png · 103 frames + JSON</div>`);
// S5 act
const ACT=tile(920,640,'melee / sword slash · tools/act.mjs');const ACS=sprite(ACT,'act',5.4,55,0);
const AL=['WIND-UP','LET GO','FREEZE 0.14 s','TARGET TAKES THE HIT'].map((l,i)=>add(`<div class="chip ${i==2?'v':i==3?'k':''}">${l}</div>`,'card'));
// S6 skill terminal + loop ring
const SK=add(`<div class="card win cd">${WH('claude','as/claude.png')}<div class="l" id="k1"></div><div class="l" id="k2"></div><div class="l" id="k3"></div></div>`,'card');
const RING=add(`<svg width="620" height="620" viewBox="0 0 620 620"><circle cx="310" cy="310" r="260" fill="none" stroke="#E4E4EA" stroke-width="6" stroke-dasharray="14 14"/></svg>`);
const CTL=tile(300,300,'');const CNS=sprite(CTL,'coin',4.2,32,10);
const ORB=add(`<div class="dot"></div>`);
const NODES=[['Draft',540,410,40.8],['Render',820,690,41.4],['Look',540,970,42.1],['Refine',260,690,42.5]].map(([l,x,y,a])=>({e:add(`<div class="node">${l}</div>`,'card'),x,y,a}));
// S7 MIT
const HMIT=add(`<div class="card hero"><b>MIT</b><span>CODE AND EFFECTS</span></div>`,'card');
const LIC=add(`<div class="card fg2" style="width:960px"><img src="as/d1c.png"><div class="bxx" id="bxL" style="left:27.4%;top:39%;width:41.2%;height:22%"></div></div>`,'card');
const COM=add(`<div class="chip v">Commercial games: allowed</div>`,'card');
// S8 save dialog
const DLG=add(`<div class="dlg"><div id="dt">SAVE GAME?</div><div class="bt"><span id="dy">YES</span><span id="dn">NO</span></div></div>`,'card');
const DCN=tile(240,240,'');const DCS=sprite(DCN,'coin',3.6,19,8);
const CUR=add(`<svg width="64" height="76" viewBox="0 0 42 50"><path d="M4 2 L4 40 L14 30 L21 46 L28 43 L21 28 L36 28 Z" fill="#111" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>`);
const CAPS=[
[0.9,3.2,[['s',"Every effect you're looking at"],['b','is *free.@2.5']]],
[3.2,6.9,[['s','and not one of them'],['m','is an *image.@5.2']]],
[6.9,11.6,[['b','*244@7.1'],['s','pixel art effects,@7.9'],['m','all made of *code.@9.6']]],
[11.6,13.4,[["s","It's called"],['b','*pixelfx.@12.2']]],
[13.4,17.4,[['m','*Fire, *explosions,@13.9'],['m','*magic, *weather,@14.7'],['s','even critters.@16.1']]],
[17.4,20.4,[['s','Play them live,'],['m','recolor with *one *palette,@18.5']]],
[20.4,22.9,[['s','and drop it straight into'],['m','a *browser *game.@21.4']]],
[22.9,27.2,[['s','Godot or Unity?@23.1'],['s','One command exports@24.9'],['m','a *sprite *sheet.@25.8']]],
[27.2,29.3,[['s','And every hit'],['b','is *acted *out.@28.2']]],
[29.3,31.1,[['m','He *winds *up,@29.38'],['m','lets go,@30.36']]],
[31.1,34.0,[['m','*freezes on contact,@31.18'],['s','and the target takes the hit.@32.3']]],
[34.6,36.0,[['b','Now the *wild *part.@34.78']]],
[36.0,40.6,[['s','It ships a *Claude *Code *skill@36.1'],['s','that makes new effects@37.8'],['m','like a picky *pixel *artist.@39.06']]],
[40.6,43.6,[['b','*Draft. *Render.@40.8'],['b','*Look. *Refine.@42.1']]],
[43.8,49.2,[['s',"And it's *MIT *licensed,@43.9"],['s','so use it in anything,@44.9'],['m','even *commercial *games.@47.42']]],
[49.3,51.6,[['b','*Save this'],['s',"for the game you keep saying you'll make.@49.9"]]]];
// act timing keyed to the voice: real speed twice, then slow-motion beats
function actF(t){if(t<29.3)return ((t-27.3)*30)%57;const K=[[29.3,0],[30.3,15],[30.6,17],[31.2,19],[32.1,19],[33.0,34],[34.0,48]];if(t>=34)return 48;for(let i=1;i<K.length;i++)if(t<K[i][0]){const [a,fa]=K[i-1],[b,fb]=K[i];return fa+(fb-fa)*(t-a)/(b-a)}return 48}
function scenes(t){
  HD.forEach((e,i)=>setT(e,labV(t,i?SCN[i]:-0.4,i<SCN.length-1?SCN[i+1]-0.05:DUR+1,540,290)));
  // S0
  {const v=cardV(t,-0.45,6.9,640);setT(MG,v);frame(MGS,Math.floor(t*10)%60)}
  setT(FPNG,popV(t,4.0,6.9,540,960));document.getElementById('fps').style.transform=`scaleX(${eio(prog(t,4.6,0.35))})`;
  {const v=popV(t,5.2,6.9,540,1065);if(t>=5.2){const p=eio(prog(t,5.2,0.4));const w=popV(t,4.0,6.9,540,960);w.o*=1-0.6*p;setT(FPNG,w)}setT(FJS,v)}
  // S1
  setT(H244,popV(t,7.0,11.6,540,475));document.getElementById('n244').textContent=fmt(244*eo3(clamp((t-7.1)/1.1)));
  {const o=cardV(t,7.3,11.6,0).o;setT(MQW,{x:540,y:790,o,s:0.86});for(let i=0;i<21;i++){const s=document.getElementById('mq'+i);const p=prog(t,7.3+i*0.07,0.3);s.style.opacity=eo3(p);s.style.transform=`translateY(${(1-eo5(p))*24}px) scale(${0.8+0.2*spring(p)})`}}
  setT(PATH,cardV(t,9.55,11.6,1050));
  // S2
  setT(REPO,cardV(t,11.75,13.35,560));
  T4.forEach(({e,s,n},i)=>{const a=[13.45,13.9,14.65,15.25][i];setT(e,popV(t,a-0.1,17.4,[295,785,295,785][i],[600,600,950,950][i]));
    if(n==='campfire')frame(s,loopF(n,t,a));else if(n==='explosion')frame(s,(t-a)*30+8);else if(n==='magic')frame(s,(t-a)*30+6);else frame(s,(t-a)*30+4)});
  // S3
  setT(GAL,cardV(t,17.5,18.35,640));
  setT(TOR,popV(t,18.4,20.35,230,650));frame(TORS,loopF('torch',t,18.4));
  setT(SW,popV(t,18.5,20.35,690,650));for(let i=0;i<6;i++)document.getElementById('sw'+i).style.opacity=eo3(prog(t,18.6+i*0.2,0.2));
  setT(CODE,cardV(t,20.4,22.85,560));typ('c1','const fx = createFx(frostNova,',t,20.5,0.5);typ('c2','  { x: 160, y: 140 });',t,21.0,0.35);typ('c3','fx.draw(frame, "back");',t,21.4,0.35);
  setT(GAME,cardV(t,21.3,22.85,935));frame(GFR,(t-21.5)*30);
  // S4
  EG.forEach((e,i)=>setT(e,popV(t,[23.5,23.95][i],27.15,[420,660][i],420)));
  setT(TRM,cardV(t,24.8,27.15,560));typ('tr','node tools/render.mjs ice/frost-nova --sheet',t,24.9,0.9);
  setT(SHEET,cardV(t,25.85,27.15,915));setT(SHL,{x:540,y:1195-50,o:0});
  // S5
  {const v=cardV(t,27.25,34.5,670);if(t>=32.1&&t<32.4){const p=(t-32.1)/0.3;v.x+=14*Math.sin(p*40)*(1-p)}setT(ACT,v);frame(ACS,actF(t))}
  AL.forEach((e,i)=>{const a=[29.38,30.36,31.18,32.3][i],b=[30.1,30.93,32.05,34.5][i];setT(e,popV(t,a,b,540,1040))});
  // S6
  setT(SK,cardV(t,34.75,40.5,640));typ('k1','/plugin marketplace add patch-gg/pixelfx',t,36.1,0.8);typ('k2','/plugin install pixelfx@pixelfx',t,37.0,0.6);typ('k3','> Make five takes on a coin pickup',t,37.9,1.0);
  {const o=cardV(t,40.55,43.7,0).o;setT(RING,{x:540,y:690,o,s:0.9+0.1*o});setT(CTL,popV(t,40.6,43.7,540,690));frame(CNS,loopF('coin',t,40.6));
   const ang=-Math.PI/2+eio(prog(t,40.8,2.0))*Math.PI*1.5+(t>42.8?(t-42.8)*2:0);setT(ORB,{x:540+260*Math.cos(ang),y:690+260*Math.sin(ang),o})}
  NODES.forEach(({e,x,y,a})=>{setT(e,popV(t,40.6,43.7,x,y));e.classList.toggle('on',t>=a)});
  // S7
  setT(HMIT,popV(t,43.85,49.2,540,520));setT(LIC,cardV(t,44.8,49.2,760));document.getElementById('bxL').style.transform=`scaleX(${eio(prog(t,45.0,0.5))})`;
  setT(COM,popV(t,47.42,49.2,540,960));
  // S8
  setT(DLG,popV(t,49.35,DUR+1,540,720));const sv=t>=50.35;document.getElementById('dt').textContent=sv?'GAME SAVED':'SAVE GAME?';document.getElementById('dy').classList.toggle('on',t>=50.0);document.getElementById('dn').style.opacity=sv?0:1;document.getElementById('dy').style.opacity=1;
  setT(DCN,popV(t,50.35,DUR+1,540,1030));frame(DCS,loopF('coin',t,50.35));
  {const p=eio(prog(t,49.6,0.4));setT(CUR,{x:lerp(900,500,p),y:lerp(1060,820,p),o:t>=49.6&&t<DUR?1:0,s:(t>=50.2&&t<50.32)?0.85:1})}
}
