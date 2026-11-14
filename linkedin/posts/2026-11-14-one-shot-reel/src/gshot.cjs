const {chromium}=require('/home/user/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/user/work/ch/gif.html');await p.waitForFunction(()=>window.READY===1);
const mode=process.argv[2];const fs=require('fs');fs.mkdirSync('/home/user/work/ch/fr',{recursive:true});
const list=mode==='all'?[...Array(120).keys()]:process.argv.slice(3).map(Number);
for(const f of list){const img='ph/f'+String(f+1).padStart(3,'0')+'.jpg';await p.evaluate(([f,img])=>R(f,img),[f,img]);await p.waitForTimeout(mode==='all'?15:150);
 await p.screenshot({path:`/home/user/work/ch/fr/${String(f).padStart(3,'0')}.png`})}
const bb=await p.evaluate(()=>[...document.querySelectorAll('.card')].map(c=>{const r=c.getBoundingClientRect();return [c.id,Math.round(r.bottom),c.scrollHeight>c.clientHeight+1]}));console.log(JSON.stringify(bb));
await b.close()})();
