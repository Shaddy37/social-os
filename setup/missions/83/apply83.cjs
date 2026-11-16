// Mission 83 (Nov 16 night): IG for Tue Nov 17: 2 white singles (AI toolbox, vibe coder starter pack) + carousel "5 tools I use to ship apps solo"; carousel "CLAUDE.md in 5 lines" for Wed Nov 18.
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/83/pieces83.json','utf8'));const day='2026-11-17';
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const blk=(label,text)=>({label,text});
const ST=Object.keys(R).find(k=>/single/.test(k))||'single', CT=Object.keys(R).find(k=>/carousel/.test(k))||'carousel';
for(const id of (P.retire||[])){const i=b.pieces.findIndex(q=>q.id===id);if(i>=0){b.pieces.splice(i,1);console.log('FINAL removed draft',id);}}
const put=p=>{const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);
 console.log('FINAL',p.id,'| type',p.type,'| due',p.due,'| tabs',Object.keys(p.status).join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| file',fs.existsSync('dashboard/'+p.files.main.replace(pre,'')),'| thumb',fs.existsSync('dashboard/'+p.thumb));};
for(const s of P.singles){const id='ig-'+day+'-'+s.slug;const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
 const tabs=R[ST]||['instagram','facebook','pinterest'];
 const p={id,type:ST,title:s.title,made:'2026-11-16',due:day,note:s.note,format:'image',style:'White single (SINGLES-STYLE)',files:{main:pre+'files/'+day+'/ig-'+s.slug+'.png'},status:Object.fromEntries(tabs.map(q=>[q,'ready'])),posted:{},copy:{},alt:s.alt,thumb:'assets/thumbs/'+id+'.png'};
 for(const k of tabs)p.copy[k]=/pinterest/.test(k)?pin:/facebook/.test(k)?[blk('Profile caption',s.facebook)]:[blk('Caption',s.instagram)];
 put(p);}
const tpl=b.pieces.find(q=>q.type===CT&&q.files);
console.log('TEMPLATE carousel',tpl?tpl.id:'none',tpl?JSON.stringify(Object.keys(tpl.files)):'');
for(const c of P.carousels){const d=c.day;const id='ig-'+d+'-'+c.slug;
const slides=Array.from({length:c.slides},(_,i)=>pre+'files/'+d+'/'+c.slug+'/'+String(i+1).padStart(2,'0')+'.png');
const pin=[blk('Title',c.pin_title),blk('Description',c.pin_desc),blk('Link','https://shadabdoai.substack.com')];
const tabs=R[CT]||['instagram','tiktok','pinterest'];
const p={id,type:CT,title:c.title,made:'2026-11-16',due:d,note:c.note,format:'carousel',slides:c.slides,style:'White carousel',files:{main:slides[0],slides},status:Object.fromEntries(tabs.map(q=>[q,'ready'])),posted:{},copy:{},alt:c.alt,thumb:'assets/thumbs/'+id+'.png'};
if(tpl)for(const k of Object.keys(tpl.files))if(!(k in p.files)&&Array.isArray(tpl.files[k]))p.files[k]=slides;
for(const k of tabs)p.copy[k]=/pinterest/.test(k)?pin:/tiktok/.test(k)?[blk('Caption',c.tiktok)]:[blk('Caption',c.instagram)];
put(p);console.log('FINAL',id,'slides on disk',slides.filter(s=>fs.existsSync('dashboard/'+s.replace(pre,''))).length,'/',c.slides);}
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
for(const d of ['2026-11-17','2026-11-18'])for(const q of b.pieces.filter(q=>q.due===d))console.log('DUE',d,'|',q.type,'|',q.id,'|',(q.title||'').slice(0,70),'|',JSON.stringify(q.status));

const SS='instagram/SINGLES-STYLE.md';if(fs.existsSync(SS)&&!fs.readFileSync(SS,'utf8').includes('Nov 16 evening override')){const n=fs.readFileSync('setup/missions/83/style-note.md','utf8');let t=fs.readFileSync(SS,'utf8');t=t.replace(/\n## Hard rules/,n+'\n## Hard rules');fs.writeFileSync(SS,t);console.log('FINAL SINGLES-STYLE override added');}
