// Mission xt1: the 270 text-only X posts (3 a day, Jan 13 to Apr 12 2027) on the board. node setup/missions/xt1/apply.cjs <pieces.json>
// One piece per post, tab x only. 21:00 humor moved to 22:00 through Feb 22 (21:00 = Ruben visual slot).
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const P=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const type=(b.routing&&b.routing.x)?'x':'single';console.log('FINAL type',type);
const tpl=b.pieces.find(q=>q.files&&typeof q.files.main==='string'&&/files\//.test(q.files.main)&&!/^https?:/.test(q.files.main))||{};
const pre=tpl.files&&tpl.files.main.startsWith('/')?'/':'';
const ex=s=>fs.existsSync('dashboard/'+s.replace(/^\//,''));
const put=p=>{const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=Object.assign({},p.status,b.pieces[i].status);p.posted=b.pieces[i].posted||{};b.pieces[i]=p;return 'UPDATED'}b.pieces.push(p);return 'ADDED'};
let bad=0;
for(const x of P){
 const p={id:x.id,type,title:x.title,made:'2026-11-24',due:x.day,x_slot:x.slot,
  note:'Text-only X post ('+x.cat+'), '+x.slot+' PKT. No image. Replies right after the main post. Day file has all 3.',
  format:'text',style:'X text '+x.cat,files:{main:pre+x.file},thumb:x.thumb,alt:x.main.replace(/\u2800/g,'').slice(0,200),
  status:{x:'ready'},posted:{},copy:{x:x.blocks}};
 const r=put(p);const miss=[x.file,x.thumb].filter(s=>!ex(s));const empty=(p.copy.x||[]).length?'none':'x';
 if(miss.length||empty!=='none')bad++;
 console.log('FINAL',r,p.id,'| due',p.due,x.slot,'| blocks x:'+p.copy.x.length,'| empty',empty,'| missing',miss.length?miss.join(' '):'none');
}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const by={};for(const q of b.pieces.filter(q=>P.some(x=>x.id===q.id)))by[q.due.slice(0,7)]=(by[q.due.slice(0,7)]||0)+1;
console.log('FINAL pieces',P.length,'| problems',bad,'| by month',JSON.stringify(by),'| board pieces now',b.pieces.length);
process.exit(bad?3:0);
