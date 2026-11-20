const { chromium } = require('/opt/sd-artifact/node_modules/playwright-core');
const fs=require('fs');
(async()=>{
  const [slide,fps,dur]=[process.argv[2],+process.argv[3]||30,+process.argv[4]||8];
  const b=await chromium.launch({executablePath:'/ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--allow-file-access-from-files']});
  const p=await b.newPage({viewport:{width:1080,height:1350}});
  await p.goto('file:///home/user/work/v2/'+slide+'.html?t=0'); await p.evaluate(()=>document.fonts.ready);
  const dir='/home/user/work/v2/fr_'+slide; fs.mkdirSync(dir,{recursive:true});
  const N=fps*dur;
  for(let i=0;i<N;i++){ await p.evaluate(t=>frame(t), i/fps); await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92}); }
  await b.close(); console.log(slide,N);
})();
