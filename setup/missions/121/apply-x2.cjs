// Mission 121: X has no carousels. Remove the x tab from month-batch carousels (unless already posted), keep singles' x tabs.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const R=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));const X=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));let bad=0,rm=0,kept=0,n=0;const blk=(label,text)=>({label,text});
for(const id of R){const p=b.pieces.find(q=>q.id===id);if(!p){bad++;console.log('FINAL MISSING',id);continue}
 const st=(p.status||{}).x;if(st&&st!=='ready'){kept++;console.log('KEPT (already '+st+')',id);continue}
 if(p.status)delete p.status.x;if(p.copy)delete p.copy.x;rm++;}
for(const [id,v] of Object.entries(X)){const p=b.pieces.find(q=>q.id===id);if(!p){bad++;console.log('FINAL MISSING',id);continue}
 p.copy.x=[blk('When + media',v.time+' PKT · '+v.media.map(m=>m.split('/').pop()).join(', ')),blk('Main post',v.main),...v.replies.map((r,i)=>blk('Reply '+(i+1),r))];n++;}
const left=b.pieces.filter(p=>R.includes(p.id)&&p.copy&&p.copy.x).length;
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL carousel x tabs removed',rm,'| kept (posted)',kept,'| single x tabs',n,'| carousels still with x',left-kept,'| problems',bad);process.exit(bad?3:0);
