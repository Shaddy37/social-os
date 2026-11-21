const {chromium}=require('/opt/sd-artifact/node_modules/playwright-core');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file:///home/user/work/li/metro.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ts=(process.argv[2]||'99').split(',');
for(const t of ts){await p.evaluate(t=>window.at(+t),t);await p.locator('#b').screenshot({path:`/home/user/work/li/t${t}.png`});}
await b.close();})();
