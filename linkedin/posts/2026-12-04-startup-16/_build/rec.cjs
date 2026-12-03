const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();for(const n of ['startup16','ai12']){const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(500);
const d='fr-'+n;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);const fps=12,N=Math.round(7.4*fps);
for(let i=0;i<N;i++){await p.evaluate(t=>seek(t),i/fps);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`})}}await b.close()})();
