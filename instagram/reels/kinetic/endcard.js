// endcard.js: paste after CAPS in reel.js. Needs URL (a urlchip) defined. endAt(t,start) inside scenes().
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
let t_=0;const sv=(e,a,b,y)=>setT(e,cardV(t_,a,b,y));
const sl=(e,a,b,y,x=540)=>setT(e,{x,y,o:eo3(prog(t_,a,0.3))*(1-eo3(prog(t_,b,0.25)))});
function endAt(t,a){setT(END,{x:540,y:520+(1-eo5(prog(t,a,0.45)))*30,o:eo3(prog(t,a,0.3))});setT(URL,labV(t,a+0.45,DUR+1,540,720))}
