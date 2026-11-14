// snap frames at given times into a contact sheet: RD=dir TS="0,1,2" OUT=file
const fs=require('fs');process.env.PLAYWRIGHT_BROWSERS_PATH='/ms-playwright';
const {chromium}=require('/home/user/node_modules/playwright');
(async()=>{const dir=process.env.RD;const ts=process.env.TS.split(',').map(Number);
const b=await chromium.launch({args:['--allow-file-access-from-files','--disable-web-security']});
const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('LOG',m.text()));
await p.goto('file://'+dir+'/index.html');await p.waitForFunction('window.READY===true',null,{timeout:60000});
for(const t of ts){await p.evaluate(t=>window.seek(t),t);await p.screenshot({path:`${dir}/snap_${t.toFixed(2)}.jpg`,type:'jpeg',quality:80});}
await b.close();})();
