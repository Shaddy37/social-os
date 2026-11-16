// Mission 81 (Nov 16): the 2 approved FB group memes on the board; retire the old Nov 16 FB pair (kid-tools in cream + X-card).
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/81/pieces81.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const blk=(label,text)=>({label,text});
for(const id of P.retire){const p=b.pieces.find(q=>q.id===id);if(!p){console.log('RETIRE not found',id);continue;}
 for(const k in p.status)if(p.status[k]!=='posted')p.status[k]='skipped';p.note='REPLACED Nov 16 evening by the 2 memes (his meme refs). '+(p.note||'');console.log('FINAL RETIRED',id,JSON.stringify(p.status));}
for(const s of P.memes){const id='fb-2026-11-16-'+s.slug;
 const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
 const tabs=[...new Set([...(R.facebook||['facebook_group']),'pinterest'])];
 const p={id,type:'facebook',title:s.title,made:'2026-11-16',due:'2026-11-16',note:s.note,format:'image',style:'Meme (Nov 16 refs)',files:{main:pre+'files/2026-11-16/fb-'+s.slug+'.png'},
  status:Object.fromEntries(tabs.map(q=>[q,'ready'])),posted:{},copy:{},alt:s.alt,thumb:'assets/thumbs/'+id+'.png'};
 for(const k of tabs)p.copy[k]=/pinterest/.test(k)?pin:[blk('Group caption',s.group)];
 const i=b.pieces.findIndex(q=>q.id===id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=tabs.filter(k=>!(p.copy[k]||[]).length);
 console.log('FINAL',id,'| tabs',tabs.join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| file',fs.existsSync('dashboard/files/2026-11-16/fb-'+s.slug+'.png'),'| thumb',fs.existsSync('dashboard/'+p.thumb));}
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
