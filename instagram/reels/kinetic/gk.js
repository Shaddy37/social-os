// gk.js (OS piece, Nov 9, 2026): the gstack-format kit. Cards that carry REAL data only: repo numbers from the GitHub API,
// commands and outputs copied from the README, numbers from the docs. Never invent an output line.
// Load order in reel.html: core_a.js, motion.js, shot.js, gk.js, reel.js. Paste gk.css into the page <style>.
// repoCard(id,{logo,owner,name,desc,stars,forks,lic,foot}) -> then M.flapTo(id+'f','277,115',t,start,dur) counts the stars.
// term(id,title,[[t,text,kind,typeDur]]) kind 'c' = typed command, 'o' = output line, 'h' = highlighted output. Drive with termAt(id,t).
// statCard(value,label,source) = one big real number with its source line.
const GK={};
function repoCard(id,o){return `<div class="card repo"><div class="rh"><img src="${o.logo}"><span><span class="o">${o.owner} /</span> ${o.name}</span><span class="pub">Public</span></div>
<div class="rd">${o.desc}</div><div class="rs"><div class="tile hi"><small>&#9733; Stars</small><b>${M.flap(id+'f',o.stars.length)}</b></div><div class="tile"><small>Forks</small><b>${o.forks}</b></div><div class="tile"><small>License</small><b>${o.lic}</b></div></div>
<div class="rf">${o.foot}</div></div>`}
function term(id,title,lines){GK[id]=lines;return `<div class="card term"><div class="tb"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i><span>${title}</span></div>${lines.map((l,i)=>`<div class="tln ${l[2]||'c'}" id="${id}_${i}"></div>`).join('')}</div>`}
function termAt(id,t){GK[id].forEach(([a,txt,k,d],i)=>{const e=document.getElementById(id+'_'+i);const kind=k||'c';
  if(kind==='c'){const n=Math.floor(txt.length*clamp((t-a)/(d||0.9)));e.innerHTML=t<a?'':`<em>$</em> ${txt.slice(0,n).replace(/</g,'&lt;')}${t<a+(d||0.9)+0.4&&t>=a?'<span style="opacity:.6">|</span>':''}`}
  else{e.textContent=txt;e.style.opacity=eo3(prog(t,a,0.3));e.style.transform=`translateY(${(1-eo3(prog(t,a,0.3)))*10}px)`}})}
const statCard=(v,l,s)=>`<div class="card stat"><div class="v">${v}</div><div class="l">${l}</div><div class="s">${s}</div></div>`;
