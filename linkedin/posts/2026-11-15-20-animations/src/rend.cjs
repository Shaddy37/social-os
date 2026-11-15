const {chromium}=require('/home/user/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file:///home/user/work/mo/m.html');await p.waitForFunction(()=>window.READY===1);
const mode=process.argv[2]||'still';
if(mode==='still'){for(const t of [0.5,2.2,3.6]){await p.evaluate(t=>R(t),t);await p.screenshot({path:`/home/user/work/mo/s_${t}.png`})}}
else{fs.mkdirSync('/home/user/work/mo/fr',{recursive:true});const fps=+process.argv[3]||15;const N=6*fps;for(let i=0;i<N;i++){await p.evaluate(t=>R(t),i/fps);await p.screenshot({path:`/home/user/work/mo/fr/f${String(i).padStart(3,'0')}.png`})}}
await b.close()})();
