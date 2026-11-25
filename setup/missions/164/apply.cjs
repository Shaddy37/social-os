// Month batch (missions 110-113): put IG singles + carousels on the board from pieces-<week>.json. node setup/missions/110/apply.cjs <pieces.json>
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const P=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const tpl=b.pieces.find(q=>q.type==='single'&&q.files&&typeof q.files.main==='string')||{};
const pre=tpl.files&&tpl.files.main.startsWith('/')?'/':'';
const blk=(label,text)=>({label,text});const ex=s=>fs.existsSync('dashboard/'+s.replace(/^\//,''));
const put=p=>{const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=Object.assign({},p.status,b.pieces[i].status);p.posted=b.pieces[i].posted||{};b.pieces[i]=p;return 'UPDATED'}b.pieces.push(p);return 'ADDED'};
const LINK='https://shadabdoai.substack.com';let bad=0;const used=[];
for(const x of P){let p;
 if(x.type==='single'){
  p={id:x.id,type:'single',title:x.title,made:'2026-11-22',due:x.day,note:x.note,format:x.format,style:x.format,
   files:{main:pre+x.file},thumb:x.thumb,alt:x.alt,status:{instagram:'ready',facebook:'ready',pinterest:'ready'},posted:{},
   copy:{instagram:[blk('Caption',x.ig)],facebook:[blk('Profile caption',x.fb)],pinterest:[blk('Pin title',x.pin_title),blk('Pin description',x.pin_desc),blk('Link',LINK)]}};
 }else{
  p={id:x.id,type:'carousel',title:x.title,made:'2026-11-22',due:x.day,note:x.format+'. Month batch. Slides '+x.slides.length+(x.mp4.length?' (MP4 + still + LinkedIn PDF)':' (still PNG + LinkedIn PDF)'),format:x.format,style:x.format,
   files:Object.assign({main:pre+x.slides[0],slides:pre+x.dir,linkedin_pdf:pre+x.pdf},x.mp4.length?{mp4:pre+x.dir+'mp4/'}:{}),slides:x.slides.map(s=>pre+s),mp4:x.mp4.map(s=>pre+s),
   thumb:x.thumb,alt:x.alt,status:{instagram:'ready',tiktok:'ready',pinterest:'ready'},posted:{},
   copy:{instagram:[blk('Caption',x.ig)],tiktok:[blk('Caption',x.tt)],pinterest:[blk('Pin title',x.pin_title),blk('Pin description',x.pin_desc),blk('Link',LINK)]}};
  if(x.trigger){p.trigger=x.trigger;p.copy.instagram.push(blk('DM pack ('+x.trigger.word+')',fs.existsSync(x.trigger.file)?fs.readFileSync(x.trigger.file,'utf8'):'see '+x.trigger.file));}
 }
 const r=put(p);const miss=[p.files.main,p.thumb,...(p.slides||[]),...(p.mp4||[]),p.files.linkedin_pdf].filter(Boolean).filter(s=>!ex(s));
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);if(miss.length||empty.length)bad++;
 console.log('FINAL',r,p.id,'| due',p.due,'| tabs',Object.keys(p.status).join(','),'| empty',empty.join(',')||'none','| missing',miss.length?miss.join(' '):'none');
 used.push(x.used);}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const U='instagram/USED.md';let u=fs.readFileSync(U,'utf8');let n=0;for(const r of used){if(r&&!u.includes(r.split('|')[2]))u=u.replace(/\s*$/,'\n')+r+'\n',n++}
fs.writeFileSync(U,u);console.log('FINAL USED rows',n,'| pieces',P.length,'| problems',bad);
const by={};for(const q of b.pieces.filter(q=>P.some(x=>x.id===q.id)))by[q.due]=(by[q.due]||0)+1;console.log('FINAL by day',JSON.stringify(by));
process.exit(bad?3:0);
