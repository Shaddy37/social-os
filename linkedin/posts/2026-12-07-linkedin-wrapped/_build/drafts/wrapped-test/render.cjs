const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const q=await b.newPage({viewport:{width:1080,height:1350}});await q.goto('file://'+process.cwd()+'/wrapped.html');await q.waitForFunction(()=>document.body.dataset.ok==='1');
fs.rmSync('out',{recursive:true,force:true});fs.mkdirSync('out/frames',{recursive:true});
const N=8;let n=0;
for(let i=0;i<N;i++){await q.evaluate(i=>seek(i,9),i);await q.screenshot({path:`out/slide-${i+1}.png`});
 for(let f=0;f<30;f++){await q.evaluate(([i,t])=>seek(i,t),[i,f/12]);await q.screenshot({path:`out/frames/${String(n++).padStart(4,'0')}.png`});}}
await b.close();})();
