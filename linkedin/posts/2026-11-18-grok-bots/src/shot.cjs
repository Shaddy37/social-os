const {chromium}=require('/home/user/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/ms-playwright/chromium-1208/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/user/work/li18b/p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ov=await p.evaluate(()=>{const o=[];document.querySelectorAll('.cd').forEach((c,i)=>{if(c.scrollHeight>c.clientHeight+1)o.push('card'+(i+1))});const g=document.querySelector('.grid').getBoundingClientRect();o.push('gridbottom '+Math.round(g.bottom));o.push('h1w '+Math.round(document.querySelector('h1').scrollWidth));return o});console.log(JSON.stringify(ov));
await p.screenshot({path:'/home/user/work/li18b/li-grok-bots.png'});await b.close()})();
