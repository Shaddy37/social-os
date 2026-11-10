// HIGHLIGHT runtime (spec-driven, Nov 10, reels 40-44). Per reel: crops.js (CR, HB), cfg.js (DUR, SCN, HITS, SHAKE, FLASH, DARK, STARIMG, STARO, CAPS), spec.js (SPEC), then ../eng.js, then this file.
// SPEC = {dark, end, items:[...]}; item kinds: shot | lab | stamp | card | keys | loop | type. Times in seconds of the tightened voice.
const pb=document.createElement('div');pb.id='pb';document.getElementById('st').appendChild(pb);
const IT=[];
function hlBox(id,cls){const b=HB[id];const mk=cls==='mk';return `<i class="${mk?'mk':'hl '+(cls||'')}" id="${id}" style="left:${b[0]-(mk?2:8)}px;top:${b[1]-(mk?0:8)}px;width:${b[2]-b[0]+(mk?4:16)}px;height:${b[3]-b[1]+(mk?0:16)}px"></i>`}
function chipH(c){const b=HB[c.at];return `<div class="vchip" id="${c.id}" style="left:${b[0]+(c.dx||0)}px;top:${b[3]+(c.dy||14)}px">${c.html}</div>`}
SPEC.items.forEach((it,i)=>{let el;
 if(it.kind==='shot'){const c=CR[it.k];el=add(`<div class="card shot" style="width:1000px"><div class="tag">${it.tag}</div><div class="im" style="height:${c.h}px"><img class="c" src="as/c_${it.k}.png">${(it.hls||[]).map(h=>hlBox(h[0],h[2])).join('')}${(it.chips||[]).map(chipH).join('')}</div></div>`,'card')}
 else if(it.kind==='lab')el=add(`<div class="lab"><span class="n"${it.red?' style="background:linear-gradient(90deg,#DC2626,#EA580C);-webkit-background-clip:text"':''}>${it.n}</span><span class="t">${it.t}</span></div>`,'lab');
 else if(it.kind==='stamp')el=add(`<div class="stamp" style="font-size:${it.fs||92}px${it.red?';background:linear-gradient(135deg,#DC2626,#EA580C)':''}">${it.txt}</div>`,'prop');
 else if(it.kind==='card')el=add(`<div class="card ${it.cls||'mv'}">${it.html}</div>`,'card');
 else if(it.kind==='keys')el=add(`<div class="keys">${it.keys.map((k,j)=>`<b id="k${i}_${j}">${k}</b>`).join('')}</div>`,'prop');
 else if(it.kind==='loop')el=add(`<div class="loop"><i></i>${it.txt}</div>`);
 else if(it.kind==='type')el=add(`<div class="card term"><span class="pr">$</span> <span id="ty${i}"></span></div>`,'card');
 IT.push([it,el,i])});
mkEnd();
function hl(id,a){const e=document.getElementById(id);if(e.classList.contains('mk')){const p=eo3(prog(t_now,a,0.4));e.style.clipPath=`inset(0 ${100-100*p}% 0 0)`;e.style.opacity=t_now>=a?1:0;return}
  const p=prog(t_now,a,0.3);e.style.opacity=eo3(p);e.style.transform=`scale(${1.35-0.35*eo5(p)})`}
function R0(t){
  drawStars(t);pb.style.width=(1080*clamp(t/DUR))+'px';const D=SPEC.dark||0,E=SPEC.end;
  document.getElementById('grid').style.opacity=t<D?0:0.5+0.5*eo3(prog(t,D,0.4))*(1-eo3(prog(t,E-0.1,0.4)));
  document.getElementById('wm').style.color=t<D?'#3A3550':'#D4D4DA';
  IT.forEach(([it,el,i])=>{const x=it.x??540;
   if(it.kind==='shot'){let v=it.a<0.05?{x,y:it.y-(1-eo3(prog(t,0,0.6)))*50+Math.sin(t*1.8)*6,s:0.97+0.03*eo3(prog(t,0,3)),o:t<it.b?1-eo3(prog(t,it.b,0.2)):0}:cardV(t,it.a,it.b,it.y,x);
     if(it.zoom){const z=K(t,it.zoom.map(([tt,s,zx,zy])=>[tt,{s,x:zx,y:zy}]),eio);v={...v,x:z.x,y:v.y+(z.y-it.zoom[0][3]),s:v.s*z.s}}
     setT(el,v);(it.hls||[]).forEach(h=>hl(h[0],h[1]));(it.chips||[]).forEach(c=>{const e=document.getElementById(c.id);const p=prog(t,c.t,0.4);e.style.opacity=eo3(prog(t,c.t,0.12));e.style.transform=`scale(${0.6+0.4*spring(p)})`})}
   else if(it.kind==='lab')setT(el,labV(t,it.a,it.b,x,it.y));
   else if(it.kind==='stamp'){if(it.slam){const sp=prog(t,it.a,0.45);setT(el,{x,y:it.y,s:t<it.a?0:lerp(2.1,1,eo5(sp)),r:it.r??-6,o:eo3(prog(t,it.a,0.08))*(1-eo3(prog(t,it.b,0.2)))})}else setT(el,{...popV(t,it.a,it.b,x,it.y),r:it.r??0})}
   else if(it.kind==='card'||it.kind==='type'){setT(el,cardV(t,it.a,it.b,it.y,x));if(it.kind==='type')typeInto('ty'+i,it.txt,it.t0??it.a+0.2,it.cps??0.9)}
   else if(it.kind==='keys'){setT(el,it.a<0.05?{x,y:it.y,s:1,o:1-eo3(prog(t,it.b,0.2))}:popV(t,it.a,it.b,x,it.y));it.keys.forEach((k,j)=>{const e=document.getElementById(`k${i}_${j}`);const pt=(it.press||[])[j];let d=0;if(pt!=null&&t>=pt&&t<pt+0.35)d=Math.sin(Math.PI*(t-pt)/0.35);e.style.transform=`translateY(${d*14}px)`;e.style.boxShadow=`0 ${16-d*12}px 0 #3B2A6B, 0 ${26-d*16}px 40px rgba(0,0,0,.35)`;e.classList.toggle('on',pt!=null&&t>=pt)})}
   else if(it.kind==='loop')setT(el,{x,y:it.y,o:eo3(prog(t,it.a,0.3))*(1-eo3(prog(t,it.b,0.2)))});
  });
  endcard(t,E);drawCaps(t)}
boot();
