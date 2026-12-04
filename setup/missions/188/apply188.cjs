// Mission 188: Friday caption fix, "(links in comments)". Only copy.linkedin and the note change.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/188/copy188.json','utf8'));
const p=b.pieces.find(q=>q.id==='li-2026-12-04-startup-16');
if(!p){console.log('PIECE NOT FOUND');process.exit(1)}
const before=JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','note'].includes(k))));
p.copy=p.copy||{};p.copy.linkedin=C.linkedin;
if(!/links in comments/.test(p.note||''))p.note=(p.note||'')+' · Dec 4 09:00: line 2 now says (links in comments), C1 holds all 16 repo links.';
const after=JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','note'].includes(k))));
if(before!==after){console.log('SOMETHING ELSE CHANGED');process.exit(1)}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
console.log('UPDATED li-2026-12-04-startup-16 | blocks',p.copy.linkedin.length,'| first line:',p.copy.linkedin[0].text.split('\n')[0]);
