process.env.PLAYWRIGHT_BROWSERS_PATH=process.env.PLAYWRIGHT_BROWSERS_PATH||'/ms-playwright';
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const J=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const j of J){await p.goto('file://'+j.html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
 await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
 fs.mkdirSync(j.frames,{recursive:true});const N=Math.round(j.dur*j.fps);
 for(let f=0;f<N;f++){const t=f*1000/j.fps;await p.evaluate(t=>{document.getAnimations().forEach(a=>a.currentTime=t);if(window.__tick)window.__tick(t)},t);
  await p.screenshot({path:j.frames+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
 await p.screenshot({path:j.still});process.stdout.write('.')}
await b.close();console.log(' done',J.length)})();
