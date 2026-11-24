process.env.PLAYWRIGHT_BROWSERS_PATH=process.env.PLAYWRIGHT_BROWSERS_PATH||'/ms-playwright';
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const J=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const j of J){await p.goto('file://'+j.html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);await p.screenshot({path:j.still});process.stdout.write('.')}
await b.close();console.log(' done',J.length)})();
