// Mission 77 (Nov 16): the 2 approved white singles on the board (replace the rejected Nov 16 pair).
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/77/pieces77.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ST=Object.keys(R).find(k=>/single/.test(k))||'single';
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const blk=(label,text)=>({label,text});
for(const id of P.retire){const p=b.pieces.find(q=>q.id===id);if(!p){console.log('RETIRE not found',id);continue;}
 for(const k in p.status)if(p.status[k]!=='posted')p.status[k]='skipped';p.note='REJECTED Nov 16 (cream bg + flat drawn look). Replaced by the white singles. '+(p.note||'');console.log('FINAL RETIRED',id,JSON.stringify(p.status));}
for(const s of P.singles){const id='ig-2026-11-16-'+s.slug;
 const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
 const p={id,type:ST,title:s.title,made:'2026-11-16',due:'2026-11-16',note:s.note,format:'image',style:'White collage / UI cards',files:{main:pre+'files/2026-11-16/ig-'+s.slug+'.png'},
  status:Object.fromEntries((R[ST]||['instagram','facebook','pinterest']).map(q=>[q,'ready'])),posted:{},
  copy:{instagram:[blk('Caption',s.instagram)],facebook:[blk('Profile caption',s.facebook)],pinterest:pin},alt:s.alt,thumb:'assets/thumbs/'+id+'.png'};
 for(const k of Object.keys(p.status))if(!(p.copy[k]||[]).length)p.copy[k]=/pinterest/.test(k)?pin:[blk('Caption',s.instagram)];
 const i=b.pieces.findIndex(q=>q.id===id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);
 console.log('FINAL',id,'| tabs',Object.keys(p.status).join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| file',fs.existsSync('dashboard/files/2026-11-16/ig-'+s.slug+'.png'),'| thumb',fs.existsSync('dashboard/'+p.thumb));}
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
