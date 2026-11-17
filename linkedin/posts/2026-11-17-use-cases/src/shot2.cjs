const {chromium}=require('/home/user/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/user/work/li17/u.html');await p.waitForFunction(()=>window.READY===1);
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const ts=process.argv.slice(3);
if(ts[0]==='all'){const fps=+ts[1],a=+ts[3],z=+ts[4];for(let f=a;f<z;f++){await p.evaluate(t=>R(t),f/fps);await p.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`})}}
else for(const t of ts){await p.evaluate(t=>R(t),+t);await p.waitForTimeout(50);await p.screenshot({path:`${out}/t${t}.png`})}
const ov=await p.evaluate(()=>[...document.querySelectorAll('.r')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.id));
const h=await p.evaluate(()=>['L','R'].map(i=>Math.round(document.getElementById(i).getBoundingClientRect().bottom)));console.log('OVER',JSON.stringify(ov),'colbottom',h);
const fam=await p.evaluate(()=>document.fonts.check('900 20px Inter'));console.log('inter',fam);
await b.close()})();
