// Render: RD=<reel dir> node rend.cjs  (writes silent.mp4, progress.txt = DONE when finished)
const D=process.env.RD;
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+D+'/reel.html');await p.waitForFunction(()=>window.READY===1);
 const DUR=await p.evaluate(()=>DUR);const N=Math.round(DUR*30);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',D+'/silent.mp4']);
 for(let i=0;i<N;i++){await p.evaluate(t=>R(t),i/30);const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%60===0)require('fs').writeFileSync(D+'/progress.txt',`${i}/${N}`)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));require('fs').writeFileSync(D+'/progress.txt','DONE');await b.close()})();
