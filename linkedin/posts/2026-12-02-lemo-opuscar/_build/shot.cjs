const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/v1.html');await p.waitForFunction(()=>document.body.dataset.fit==='1');await p.waitForTimeout(300);
await p.screenshot({path:'still.png'});
console.log(JSON.stringify(await p.evaluate(()=>({fs:getComputedStyle(document.querySelector('h1')).fontSize,low:document.querySelector('.low').getBoundingClientRect().bottom,foot:document.querySelector('.sub-cta').getBoundingClientRect().top,pre:[...document.querySelectorAll('pre')].map(e=>e.scrollWidth-e.clientWidth),imgs:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)}))));
if(process.argv[2]){const q=await b.newPage({viewport:{width:1080,height:1350}});await q.goto('file://'+process.cwd()+'/v1.html');await q.waitForFunction(()=>document.body.dataset.fit==='1');
fs.mkdirSync('fr',{recursive:true});const N=36;for(let i=0;i<N;i++){await q.evaluate(t=>seek(t),i/N*2.6);await q.screenshot({path:`fr/${String(i).padStart(3,'0')}.png`})}}
await b.close()})();
