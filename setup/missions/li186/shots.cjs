// Screenshot real example diagrams from cathrynlavery/diagram-design (MIT) for the next OSS card.
const {chromium}=require('playwright');const fs=require('fs');
const L=JSON.parse(fs.readFileSync('setup/missions/li186/list.json','utf8'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:900},deviceScaleFactor:2});
fs.mkdirSync('/tmp/dd',{recursive:true});
for(const n of L){const f='/tmp/src/'+n+'.html';if(!fs.existsSync(f)){console.log('MISSING',n);continue}
 try{await p.goto('file://'+f,{waitUntil:'load',timeout:20000});await p.waitForTimeout(900);
  await p.screenshot({path:'/tmp/dd/'+n+'-page.png',fullPage:false});
  const r=await p.evaluate(()=>{let best=null,ba=0;for(const s of document.querySelectorAll('svg')){const q=s.getBoundingClientRect();const a=q.width*q.height;if(a>ba){ba=a;best={x:q.x,y:q.y,w:q.width,h:q.height}}}return best});
  if(r&&r.w>200&&r.h>120){const pad=16;const c={x:Math.max(0,r.x-pad),y:Math.max(0,r.y-pad),width:Math.min(1400,r.w+2*pad),height:Math.min(900,r.h+2*pad)};await p.screenshot({path:'/tmp/dd/'+n+'.png',clip:c});console.log('SHOT',n,JSON.stringify(c))}
  else{fs.copyFileSync('/tmp/dd/'+n+'-page.png','/tmp/dd/'+n+'.png');console.log('PAGE',n)}}catch(e){console.log('ERR',n,String(e).slice(0,120))}}
await b.close()})();
