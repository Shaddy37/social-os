// Mission 82 (Nov 16 night): 2 FB group memes for Tue Nov 17 on the board + MEMES.md "made so far".
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/82/pieces82.json','utf8'));const day=P.date;
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const blk=(label,text)=>({label,text});
for(const s of P.memes){const id='fb-'+day+'-'+s.slug;
 const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
 const tabs=[...new Set([...(R.facebook||['facebook_group']),'pinterest'])];
 const p={id,type:'facebook',title:s.title,made:'2026-11-16',due:day,note:s.note,format:'image',style:'Meme (Nov 16 refs)',files:{main:pre+'files/'+day+'/fb-'+s.slug+'.png'},
  status:Object.fromEntries(tabs.map(q=>[q,'ready'])),posted:{},copy:{},alt:s.alt,thumb:'assets/thumbs/'+id+'.png'};
 for(const k of tabs)p.copy[k]=/pinterest/.test(k)?pin:[blk('Group caption',s.group)];
 const i=b.pieces.findIndex(q=>q.id===id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=tabs.filter(k=>!(p.copy[k]||[]).length);
 console.log('FINAL',id,'| due',day,'| tabs',tabs.join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| file',fs.existsSync('dashboard/files/'+day+'/fb-'+s.slug+'.png'),'| thumb',fs.existsSync('dashboard/'+p.thumb));}
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
const M='facebook/MEMES.md';let m=fs.readFileSync(M,'utf8');
const add=['- 2026-11-17 · "How I Debug Over the Years": 2016 Stack Overflow tabs, 2021 rubber duck, 2026 3 AI agents arguing + duck on a beach chair (format 4)','- 2026-11-17 · "My app on the landing page" vs "My app\'s actual code": glass tower vs duct tape, ladders, "built with 14 prompts" (format 5)'];
if(!m.includes('How I Debug Over the Years')){m=m.replace(/(## Made so far[^\n]*\n(?:- .*\n)*)/,s=>s+add.join('\n')+'\n');fs.writeFileSync(M,m);console.log('FINAL MEMES.md updated',m.includes('How I Debug'));}
