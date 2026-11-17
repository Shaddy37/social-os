// Mission 88 (Nov 17 evening): owner is not happy with today's LinkedIn topic and will swap it tomorrow. Skip every unposted tab (it stays on the shelf), same shape the planner's Skip button writes.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const p=b.pieces.find(q=>q.id==='li-2026-11-17-use-cases');if(!p){console.log('FINAL FAIL missing piece');process.exit(0)}
const now=new Date(Date.now()+5*36e5).toISOString().slice(0,16).replace('T',' ');p.skipped=p.skipped||{};const sk=[],kept=[];
for(const k of Object.keys(p.status)){if(p.status[k]==='posted'){kept.push(k);continue}p.status[k]='skipped';p.skipped[k]=now;sk.push(k)}
if(!/Skipped Nov 17/.test(p.note||''))p.note=(p.note?p.note+' · ':'')+'Skipped Nov 17: owner not happy with the topic, swapping it for one of his own builds.';
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
console.log('FINAL',p.id,'| skipped',sk.join(',')||'none','| already posted',kept.join(',')||'none');
for(const q of b.pieces.filter(q=>(q.due||q.made)==='2026-11-17'))console.log('DUE 2026-11-17 |',q.type,'|',q.id,'|',JSON.stringify(q.status));
const tm=b.pieces.filter(q=>q.due==='2026-11-18');console.log('TOMORROW',tm.length,'pieces |',tm.map(q=>q.type+':'+q.id).join(', ')||'none','| linkedin for tomorrow:',tm.some(q=>q.type==='linkedin'));
