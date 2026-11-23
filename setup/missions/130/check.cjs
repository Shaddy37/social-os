// after add-fb: set due = made, verify every meme has caption blocks under every status key + files, append USED rows
const fs=require('fs');const b=JSON.parse(fs.readFileSync('dashboard/board.json','utf8'));const S=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));let bad=0;
for(const s of S){const p=b.pieces.find(q=>q.id===s.id);if(!p){bad++;console.log('FINAL MISSING',s.id);continue}
 p.due=s.made; if(s.xmain){p.status.x=p.status.x||'ready';p.copy.x=[{label:'When + media',text:'21:00 PKT · '+s.xmedia},{label:'Main post',text:s.xmain},{label:'Reply 1',text:'I send free notes on how I build with AI: https://shadabdoai.substack.com'}];}const keys=Object.keys(p.status||{});const empty=keys.filter(k=>!((p.copy||{})[k]||[]).length);
 const f=['dashboard/'+p.files.main.replace(/^\//,''),'dashboard/'+p.thumb].filter(x=>!fs.existsSync(x));if(empty.length||f.length)bad++;
 console.log('FINAL',p.id,'| due',p.due,'| tabs',keys.join(','),'| blocks',(p.copy[keys[0]]||[]).length,'| empty',empty.join(',')||'none','| missing',f.join(' ')||'none');}
fs.writeFileSync('dashboard/board.json',JSON.stringify(b,null,1)+'\n');
const U='facebook/USED.md';let u=fs.readFileSync(U,'utf8');let n=0;for(const r of fs.readFileSync(process.argv[3],'utf8').trim().split('\n')){if(!u.includes(r.split('|')[2]))u=u.replace(/\s*$/,'\n')+r+'\n',n++}
fs.writeFileSync(U,u);console.log('FINAL USED rows',n,'| memes',S.length,'| problems',bad);process.exit(bad?3:0);
