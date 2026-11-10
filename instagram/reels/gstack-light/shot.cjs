// Preview frames: RD=<dir> node shot.cjs x 0.0 2.5 ...   Layout audit: RD=<dir> node shot.cjs audit
const D=process.env.RD;const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('file://'+D+'/reel.html');await p.waitForFunction(()=>window.READY===1,null,{timeout:20000});
 const mode=process.argv[2];
 if(mode==='audit'){const r=await p.evaluate(()=>audit(0.25));console.log(r.length?r.join('\n'):'LAYOUT PASS');}
 else{for(const t of process.argv.slice(3)){await p.evaluate(t=>R(+t),t);await p.screenshot({path:`${D}/prev/f_${t}.jpg`,type:'jpeg',quality:88})}}
 await b.close()})();
