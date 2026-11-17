// Mission 84 (Nov 17): LinkedIn for Tue Nov 17, "27 Claude Code use cases" GIF + captions on every tab (rule 0).
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/84/piece84.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const old=b.pieces.find(q=>/^li-/.test(q.id)&&q.files);const LT=old?old.type:(Object.keys(R).find(k=>/linkedin/.test(k))||'linkedin');
const tabs=(old&&Object.keys(old.status).length?Object.keys(old.status):null)||R[LT]||['linkedin','facebook','substack_note','x','pinterest'];
console.log('TEMPLATE',old?old.id:'none','| type',LT,'| tabs',tabs.join(','),'| files keys',old?JSON.stringify(Object.keys(old.files)):'');
const d='files/2026-11-17/';const p={id:P.id,type:LT,title:P.title,made:P.made,due:P.due,note:P.note,format:'gif',style:'White use-case sheet GIF',
 files:{main:pre+d+'li-use-cases.gif',mp4:pre+d+'li-use-cases.mp4',still:pre+d+'li-use-cases-still.png'},
 status:Object.fromEntries(tabs.map(q=>[q,'ready'])),posted:{},copy:{},alt:P.alt,thumb:'assets/thumbs/li-2026-11-17-use-cases.png'};
if(old)for(const k of Object.keys(old.files))if(!(k in p.files)){if(/mp4|video/.test(k))p.files[k]=p.files.mp4;else if(/still|png|cover|pin/.test(k))p.files[k]=p.files.still;}
const map=k=>/linkedin/.test(k)?'linkedin':/substack/.test(k)?'substack_note':/facebook/.test(k)?'facebook':/pinterest/.test(k)?'pinterest':/^x$|twitter/.test(k)?'x':null;
for(const k of tabs){const s=P.copy[map(k)];if(s)p.copy[k]=s.map(([label,text])=>({label,text}));}
const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
const empty=tabs.filter(k=>!(p.copy[k]||[]).length);
console.log('FINAL',p.id,'| type',p.type,'| due',p.due,'| tabs',tabs.join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| gif',fs.existsSync('dashboard/'+d+'li-use-cases.gif'),'| mp4',fs.existsSync('dashboard/'+d+'li-use-cases.mp4'),'| thumb',fs.existsSync('dashboard/'+p.thumb),'| post chars',(p.copy[tabs.find(k=>/linkedin/.test(k))]||[{text:''}])[0].text.length);
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
for(const q of b.pieces.filter(q=>q.due==='2026-11-17'))console.log('DUE 2026-11-17 |',q.type,'|',q.id,'|',(q.title||'').slice(0,70),'|',JSON.stringify(q.status));
