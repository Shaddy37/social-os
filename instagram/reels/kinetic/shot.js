// shot.js (OS piece, Nov 9, 2026). Real-screenshot camera for Kinetic reels. Load AFTER core_a.js and BEFORE reel.js:
//   <script src="core_a.js"></script><script src="motion.js"></script><script src="shot.js"></script><script src="reel.js"></script>
// shot(id,src,iw,ih,W,H,marks): a real screenshot (iw x ih image pixels) inside a W x H card. marks = [[kind,x,y,w,h]] in IMAGE pixels:
//   'hl' yellow highlight (light pages only, it multiplies), 'hlb' purple outline box (use on dark pages), 'stk' red strike.
// shotTo(id,t,[[t,cx,cy,zoom],...]) pans/zooms; zoom 1 = image width fits the card. Keep body text 26px+ on the 1080 canvas.
// markAt / marks(id,t,[startTimes]) reveal the marks (99 = hidden). src(html) = the source label under a card.
// CSS (.shot must be position:absolute): see REAL-ASSETS.md and 07_mirofish extra_v5.css.
const SH={};
function shot(id,src,iw,ih,W,H,marks=[]){SH[id]={iw,ih,W,H};
  return `<div class="shot" style="width:${W}px;height:${H}px"><div class="wr" id="${id}" style="width:${iw}px;height:${ih}px"><img src="${src}" style="width:${iw}px;height:${ih}px">${marks.map(([k,x,y,w,h],i)=>`<i class="${k}" id="${id}_${i}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></i>`).join('')}</div></div>`}
const trk=(t,keys)=>{if(t<=keys[0][0])return keys[0].slice(1);for(let i=0;i<keys.length-1;i++){const a=keys[i],b=keys[i+1];if(t<b[0]){const p=eio(clamp((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,k)=>lerp(v,b[k+1],p))}}return keys[keys.length-1].slice(1)};
function shotTo(id,t,keys){const S=SH[id];const [cx,cy,z]=trk(t,keys);const s=S.W/S.iw*z;let tx=S.W/2-cx*s,ty=S.H/2-cy*s;
  tx=S.iw*s>=S.W?clamp(tx,S.W-S.iw*s,0):(S.W-S.iw*s)/2;ty=S.ih*s>=S.H?clamp(ty,S.H-S.ih*s,0):(S.H-S.ih*s)/2;
  document.getElementById(id).style.transform=`translate(${tx}px,${ty}px) scale(${s})`}
function markAt(id,i,t,a,d=0.35){const e=document.getElementById(id+'_'+i);const p=eo3(prog(t,a,d));
  if(e.classList.contains('hlb')){e.style.opacity=p;e.style.transform=`scale(${1.08-0.08*p})`}else{e.style.transform=`scaleX(${p})`;e.style.opacity=p>0.01?1:0}}
const marks=(id,t,ts)=>ts.forEach((a,i)=>markAt(id,i,t,a));
const src=(h)=>add(`<div class="srcl">${h}</div>`);
const GHI=`<svg viewBox="0 0 16 16" width="24" height="24" style="vertical-align:-5px;margin-right:8px"><path fill="#0B0B0F" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>`;
