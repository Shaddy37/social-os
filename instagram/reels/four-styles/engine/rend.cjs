const fs=require('fs');const {spawn}=require('child_process');
process.env.PLAYWRIGHT_BROWSERS_PATH='/ms-playwright';
const {chromium}=require('/home/user/node_modules/playwright');
(async()=>{const dir=process.env.RD,fps=30,dur=parseFloat(process.env.DUR||'15');
const T0=parseFloat(process.env.T0||'0'),T1=parseFloat(process.env.T1||dur);
const b=await chromium.launch({args:['--allow-file-access-from-files','--disable-web-security','--force-color-profile=srgb']});
const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>fs.appendFileSync(dir+'/console.txt',m.text()+'\n'));
p.on('pageerror',e=>fs.appendFileSync(dir+'/console.txt','ERR '+e.message+'\n'));
await p.goto('file://'+dir+'/index.html');await p.waitForFunction('window.READY===true',null,{timeout:60000});
const outf=process.env.OUT||(dir+'/v.mp4');
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-preset','medium',outf]);
const N0=Math.round(T0*fps),N1=Math.round(T1*fps);
for(let i=N0;i<N1;i++){await p.evaluate(t=>window.seek(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:94});
if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%15==0)fs.writeFileSync(dir+'/progress.txt',(i-N0)+'/'+(N1-N0));}
ff.stdin.end();ff.on('close',async()=>{fs.writeFileSync(dir+'/progress.txt','DONE');await b.close();process.exit(0);});})().catch(e=>{fs.writeFileSync(process.env.RD+'/progress.txt','FAIL '+e.stack);process.exit(1);});
