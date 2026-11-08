// Stills and the layout judge for a kinetic (F11) reel.
// node instagram/reels/kinetic/shot.cjs <reel folder> audit
// node instagram/reels/kinetic/shot.cjs <reel folder> prev 2.9 7.9 18.9   (stills into <reel folder>/prev)
// Needs: npm i playwright && npx playwright install chromium   (or set CHROME_PATH to a Chrome/Chromium exe)
const path=require('path'),fs=require('fs');const {chromium}=require('playwright');
(async()=>{const dir=path.resolve(process.argv[2]);const mode=process.argv[3];
 const b=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('file://'+path.join(dir,'reel.html').replace(/\\/g,'/'));await p.waitForFunction(()=>window.READY===1,null,{timeout:30000});
 if(mode==='audit'){const r=await p.evaluate(()=>audit(0.2));console.log(r.length?r.join('\n'):'LAYOUT PASS');process.exitCode=r.length?1:0}
 else{fs.mkdirSync(path.join(dir,'prev'),{recursive:true});for(const t of process.argv.slice(4)){await p.evaluate(t=>R(+t),t);await p.screenshot({path:path.join(dir,'prev',`f_${t}.jpg`),type:'jpeg',quality:88})}}
 await b.close()})();
