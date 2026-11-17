// Mission 85: slop-scan fixes for li-2026-11-17-use-cases (2 asks -> 1, lines 1+2 under 140) + add the X tab.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const p=b.pieces.find(q=>q.id==='li-2026-11-17-use-cases');if(!p){console.log('FINAL FAIL missing piece');process.exit(0)}
const fix=t=>t.replace('A video with 27 "illegal to know" Claude use cases is everywhere right now. Robot arms, a 1994 Jeep, a Maya city, a Steam game.','A video of 27 "illegal to know" Claude use cases is everywhere.').replace(/\n⠀\nFollow me for how I really use AI\./,'');
const lk=Object.keys(p.copy).find(k=>/linkedin/.test(k));const before=p.copy[lk][0].text;p.copy[lk][0].text=fix(before);
const L='linkedin/posts/2026-11-17-use-cases/linkedin.txt';fs.writeFileSync(L,fix(fs.readFileSync(L,'utf8')));
const x=fs.readFileSync('linkedin/posts/2026-11-17-use-cases/x.txt','utf8').trim();
if(!p.status.x)p.status.x='ready';p.copy.x=[{label:'X post (attach the MP4)',text:x}];p.files.mp4=p.files.mp4||p.files.main.replace('.gif','.mp4');
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const t=p.copy[lk][0].text,ls=t.split('\n');console.log('FINAL changed',before!==t,'| chars',t.length,'| lines1+2',(ls[0]+ls[2]).length,'| follow line gone',!/Follow me/.test(t),'| tabs',Object.keys(p.status).join(','),'| empty',Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length).join(',')||'none');
