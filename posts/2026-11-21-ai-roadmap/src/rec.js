const {chromium}=require('/opt/sd-artifact/node_modules/playwright-core');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file:///home/user/work/li/metro.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const fps=+process.argv[2],D=10;require('fs').mkdirSync('/home/user/work/li/fr',{recursive:true});
for(let i=0;i<fps*D;i++){await p.evaluate(t=>window.at(t),i/fps);await p.locator('#b').screenshot({path:`/home/user/work/li/fr/f${String(i).padStart(4,'0')}.png`});}
await b.close();})();
