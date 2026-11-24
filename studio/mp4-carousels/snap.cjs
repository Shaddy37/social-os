process.env.PLAYWRIGHT_BROWSERS_PATH=process.env.PLAYWRIGHT_BROWSERS_PATH||'/ms-playwright';
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const J=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const ts=process.argv[3].split(',').map(Number);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [k,j] of J.entries()){await p.goto('file://'+j.html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(100);
 for(const t of ts){await p.evaluate(t=>window.__tick(t),t*1000);await p.screenshot({path:`/tmp/snap_${k}_${t}.png`})}}
await b.close()})();
