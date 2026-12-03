const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,name,mode]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:mode==='gif'?1:2});
await p.goto('file://'+process.cwd()+'/'+name+'.html');await p.waitForFunction(()=>document.body.dataset.fit==='1');
const info=await p.evaluate(()=>{const bad=[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.getAttribute('src'));
const over=[];document.querySelectorAll('.cd').forEach(c=>{if(c.scrollHeight>c.clientHeight+1)over.push(c.querySelector('b').textContent)});
const big=document.querySelector('.big');return {bad,over,big:getComputedStyle(big).fontSize}});console.log(name,JSON.stringify(info));
if(mode==='gif'){fs.mkdirSync('fr-'+name,{recursive:true});const N=76;for(let i=0;i<N;i++){await p.evaluate(t=>seek(t),i/10);await p.screenshot({path:`fr-${name}/${String(i).padStart(3,'0')}.png`})}}
else{await p.evaluate(()=>seek(99));await p.screenshot({path:name+'-still.png'})}
await b.close()})();
