const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const n of ['startup16','ai12']){
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(600);
const r=await p.evaluate(()=>{seek(99);const trunc=[...document.querySelectorAll('.fx p,.fh b,.pr b')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent);
const over=[...document.querySelectorAll('.pr,.fr,.L,.R')].filter(e=>e.scrollHeight>e.clientHeight+1).length;
const bad=[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src.split('/').pop());
let minf=99;document.querySelectorAll('body *').forEach(e=>{if(e.childNodes.length&&[...e.childNodes].some(c=>c.nodeType==3&&c.textContent.trim())){minf=Math.min(minf,parseFloat(getComputedStyle(e).fontSize))}});
const rh=document.querySelector('.fr').getBoundingClientRect().height;const g=document.querySelector('.grid').getBoundingClientRect(),t=document.querySelector('.rt').getBoundingClientRect();
return {trunc,over,bad,minf,rowH:rh,gapGridToTotal:t.top-g.bottom}});
console.log(n,JSON.stringify(r));await p.screenshot({path:n+'-still.png'});}await b.close()})();
