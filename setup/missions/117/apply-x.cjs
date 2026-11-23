// Mission 117: add an X tab (main post + replies + time + media) to every month-batch IG single and carousel. node setup/missions/117/apply-x.cjs setup/missions/117/xposts.json
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const X=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const blk=(label,text)=>({label,text});let bad=0,n=0;const by={};
for(const [id,v] of Object.entries(X)){const p=b.pieces.find(q=>q.id===id);
 if(!p){bad++;console.log('FINAL MISSING',id);continue}
 p.status=p.status||{};if(!p.status.x)p.status.x='ready';p.copy=p.copy||{};
 p.copy.x=[blk('When + media',v.time+' PKT · '+v.media.map(m=>m.split('/').pop()).join(', ')),blk('Main post',v.main),...v.replies.map((r,i)=>blk('Reply '+(i+1),r))];
 if(!v.main||v.main.length<10){bad++;console.log('FINAL EMPTY',id)}
 n++;by[v.day]=(by[v.day]||0)+1;}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
console.log('FINAL x tabs',n,'| problems',bad,'| days',Object.keys(by).length,'| per day',[...new Set(Object.values(by))].join(','));
process.exit(bad?3:0);
