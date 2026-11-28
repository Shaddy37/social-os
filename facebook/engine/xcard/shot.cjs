const { chromium } = require('/opt/sd-artifact/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome'});const p=await b.newPage({viewport:{width:1080,height:1350}});
const fs=require('fs');const out={};for(const f of fs.readdirSync('.').filter(f=>f.endsWith('.html'))){await p.goto('file://'+process.cwd()+'/'+f);await p.waitForTimeout(300);
const r=await p.$eval('#avatar',e=>{const b=e.getBoundingClientRect();return [b.x,b.y,b.width]});out[f.replace('.html','')]=r;await p.screenshot({path:f.replace('.html','.png')});}
fs.writeFileSync('avatar.json',JSON.stringify(out));await b.close();console.log(JSON.stringify(out))})();
