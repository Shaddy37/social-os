// Mission xv1: put the X + FB profile visual posts on the board from pieces-xv1.json. node setup/missions/xv1/apply.cjs <pieces.json>
// Each piece: tabs x + facebook (PROFILE). Never facebook_group. Captions: X main post + Reply 1, FB caption + first comment.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const P=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const type=(b.routing&&b.routing.x)?'x':'single';console.log('FINAL type',type,'| routing keys',Object.keys(b.routing||{}).join(','));
const tpl=b.pieces.find(q=>q.files&&typeof q.files.main==='string'&&/files\//.test(q.files.main)&&!/^https?:/.test(q.files.main))||{};
const pre=tpl.files&&tpl.files.main.startsWith('/')?'/':'';
const blk=(label,text)=>({label,text});const ex=s=>fs.existsSync('dashboard/'+s.replace(/^\//,''));
const put=p=>{const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=Object.assign({},p.status,b.pieces[i].status);p.posted=b.pieces[i].posted||{};b.pieces[i]=p;return 'UPDATED'}b.pieces.push(p);return 'ADDED'};
let bad=0;
for(const x of P){
 const p={id:x.id,type,title:x.title,made:'2026-11-24',due:x.day,
  note:'Ruben-style visual post ('+x.layout+'). X 21:00 PKT + FB PROFILE 20:00 PKT, same image. Never FB groups. Link only in Reply 1 / first comment.',
  format:'image',style:'Ruben dense '+x.layout,files:{main:pre+x.file},thumb:x.thumb,alt:x.alt,
  status:{x:'ready',facebook:'ready'},posted:{},
  copy:{x:[blk('Main post',x.x),blk('Reply 1 (post right after)',x.x_reply)],facebook:[blk('Profile caption',x.fb),blk('First comment',x.fb_comment)]}};
 const r=put(p);const miss=[p.files.main,p.thumb].filter(s=>!ex(s));
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);if(miss.length||empty.length)bad++;
 console.log('FINAL',r,p.id,'| due',p.due,'| tabs',Object.keys(p.status).join(','),'| blocks',Object.keys(p.copy).map(k=>k+':'+p.copy[k].length).join(' '),'| empty',empty.join(',')||'none','| missing',miss.length?miss.join(' '):'none');
}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const by={};for(const q of b.pieces.filter(q=>P.some(x=>x.id===q.id)))by[q.due.slice(0,7)]=(by[q.due.slice(0,7)]||0)+1;
console.log('FINAL pieces',P.length,'| problems',bad,'| by month',JSON.stringify(by),'| board pieces now',b.pieces.length);
process.exit(bad?3:0);
