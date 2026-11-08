// Renders a kinetic (F11) reel to a silent 1080x1920 30 fps MP4, frame by frame on a fake clock.
// node instagram/reels/kinetic/render.cjs <reel folder> <out.mp4>
const path=require('path'),fs=require('fs');const {spawn}=require('child_process');const {chromium}=require('playwright');
(async()=>{const dir=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]);
 const b=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(dir,'reel.html').replace(/\\/g,'/'));
 await p.waitForFunction(()=>window.READY===1,null,{timeout:30000});const DUR=await p.evaluate(()=>DUR);const N=Math.round(DUR*30);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out]);
 for(let i=0;i<N;i++){await p.evaluate(t=>R(t),i/30);const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%150===0)console.log(`${i}/${N}`)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('DONE',out);await b.close()})();
