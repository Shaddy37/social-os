// Mission 90 (Nov 17 evening): today's 2 FB memes become X posts 2 and 3 (no reels on X). Plain image, caption under 280.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const X={
 'fb-2026-11-17-meme-debug-years':{slot:'20:00',main:"3 eras of debugging. I'm firmly in the third one.\n⠀\n2016: 47 Stack Overflow tabs\n2021: explaining my code to a rubber duck\n2026: watching 3 AI agents argue while I drink tea"},
 'fb-2026-11-17-meme-app-vs-code':{slot:'23:00',main:"14 prompts and duct tape hold up every 10x app.\n⠀\nLanding page: a shiny glass tower that says \"10x faster\"\nThe code: 3 ladders, a garden hose and a sticky note that says don't touch"}};
for(const [id,x] of Object.entries(X)){const p=b.pieces.find(q=>q.id===id);if(!p){console.log('FINAL FAIL missing',id);continue}
 p.status.x=p.status.x==='posted'?'posted':'ready';p.copy=p.copy||{};p.copy.x=[{label:'X post '+x.slot+' PKT (attach the PNG)',text:x.main}];
 console.log('FINAL',id,'| tabs',JSON.stringify(p.status),'| x chars',x.main.length,'| empty',Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length).join(',')||'none');}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const t='2026-11-17';const xs=b.pieces.filter(q=>(q.due||q.made)===t&&q.status&&q.status.x&&q.status.x!=='skipped');console.log('FINAL X posts today',xs.length,'|',xs.map(q=>q.id+' ('+((q.copy.x||[{}])[0].label||'').replace(/^X post /,'')+')').join(', '));
