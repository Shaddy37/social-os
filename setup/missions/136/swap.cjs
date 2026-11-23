// node swap.cjs pre|post <pieces.json> <from> <to>
// pre: remove OLD IG singles+carousels (not -px-, never posted) dated from..to. post: add X tabs to new singles (19:00 / 23:00 PKT).
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const [mode,pf,from,to]=process.argv.slice(2);
const P=JSON.parse(fs.readFileSync(pf,'utf8'));let bad=0;
if(mode==='pre'){const keep=[],gone=[];for(const q of b.pieces){const old=(q.type==='single'||q.type==='carousel')&&String(q.id).startsWith('ig-')&&!String(q.id).includes('-px-')&&q.due>=from&&q.due<=to;
 const posted=q.posted&&Object.values(q.posted).some(Boolean);if(old&&!posted)gone.push(q.id);else keep.push(q)}
 b.pieces=keep;console.log('SWAP removed old',gone.length,'|',gone.join(' '));}
else{const by={};for(const x of P.filter(x=>x.type==='single')){(by[x.day]=by[x.day]||[]).push(x)}
 for(const d in by)by[d].forEach((x,i)=>{const p=b.pieces.find(q=>q.id===x.id);if(!p){bad++;return}p.status.x=p.status.x||'ready';
  p.copy.x=[{label:'When + media',text:(i?'23:00':'19:00')+' PKT · attach the single image'},{label:'Main post',text:x.xtext},{label:'Reply 1',text:'I send free notes on how I build with AI: https://shadabdoai.substack.com'}]});
 const days={};for(const q of b.pieces.filter(q=>String(q.id).includes('-px-')&&q.due>=from&&q.due<=to)){days[q.due]=days[q.due]||{single:0,carousel:0};days[q.due][q.type]++}
 for(const d in days){const v=days[d];console.log('DAY',d,'| singles',v.single,'| carousels',v.carousel);if(v.single!==2||v.carousel!==1)bad++}
 console.log('SWAP post problems',bad);}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');process.exit(bad?3:0);
