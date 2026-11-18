// Mission 93 (Wed Nov 18): 2nd single "installed 20 AI agents, now they need a manager" + 3 real X pieces (type x) so the X tile counts them:
// agent-week image, GPT-6.2 Astra vs Fable price take (text), vibe starter pack image (its X tab moves off the single so it is not doubled).
// Also refreshes the LinkedIn PNG (OpenAI logo was drawn too small).
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/93/pieces93.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>typeof m==='string'&&/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const blk=(label,text)=>({label,text});const day='2026-11-18';
const put=p=>{const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=Object.assign({},p.status,b.pieces[i].status);p.posted=b.pieces[i].posted||{};b.pieces[i]=p}else b.pieces.push(p);
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);const fm=p.files&&p.files.main;
 console.log('FINAL',p.id,'| type',p.type,'| due',p.due,'| tabs',Object.keys(p.status).join(','),'| empty',empty.join(',')||'none','| file',fm?fs.existsSync('dashboard/'+fm.replace(pre,'')):'text only','| thumb',p.thumb?fs.existsSync('dashboard/'+p.thumb):'none');};
const s=P.single;const ST=Object.keys(R).find(k=>/single/.test(k))||'single';const tabs=R[ST]||['instagram','facebook','pinterest'];
const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
const sp={id:s.id,type:ST,title:s.title,made:day,due:day,note:s.note,format:'image',style:'White single (SINGLES-STYLE)',files:{main:pre+'files/'+day+'/ig-bot-manager.png'},status:Object.fromEntries(tabs.filter(k=>k!=='x').map(q=>[q,'ready'])),posted:{},copy:{},alt:s.alt,thumb:'assets/thumbs/'+s.id+'.png'};
for(const k of Object.keys(sp.status))sp.copy[k]=/pinterest/.test(k)?pin:/facebook/.test(k)?[blk('Profile caption',s.facebook)]:[blk('Caption',s.instagram)];
put(sp);
for(const x of P.x){const p={id:x.id,type:'x',title:x.title,made:day,due:day,note:'X post '+x.slot+' PKT. Plain image or text, no links in the main post, replies straight after.'+(x.from?' Same image as '+x.from+'.':''),
 format:x.img?'image':'text',files:x.img?{main:pre+x.img}:{},status:{x:'ready'},posted:{},copy:{x:[blk('Main post · '+x.slot,x.main),...x.replies.map((r,i)=>blk('Reply '+(i+1),r))]},alt:'',thumb:x.thumb||undefined};
 if(!p.thumb)delete p.thumb;
 if(x.from){const src=b.pieces.find(q=>q.id===x.from);if(src){p.alt=src.alt||'';if(src.status&&src.status.x&&src.status.x!=='posted'){delete src.status.x;if(src.copy)delete src.copy.x;console.log('FINAL moved X tab off',x.from)}}}
 put(p);}
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const due=b.pieces.filter(q=>(q.due||q.made)===day);const by={};due.forEach(q=>by[q.type]=(by[q.type]||0)+1);
console.log('FINAL due today by type',JSON.stringify(by),'| goal',JSON.stringify(b.goal||{}));
for(const q of due)console.log('DUE',q.type,'|',q.id,'|',JSON.stringify(q.status));
const U='instagram/USED.md';if(fs.existsSync(U)&&!fs.readFileSync(U,'utf8').includes('bot-manager')){fs.appendFileSync(U,'\n| 2026-11-18 | single bot-manager | calendar UI card (bot count per day), Grok + Claude + OpenAI tiles | honest-week joke: 20 bots Mon, 2 by Fri |\n');console.log('FINAL USED row added')}
// Substack article (the LinkedIn C1 points here): all 20 repo links
{const a=P.article;const b2=JSON.parse(fs.readFileSync(F,'utf8'));const T=Object.keys(b2.routing||{}).find(k=>/substack/.test(k)&&!/note/.test(k))||'substack';
 const p={id:a.id,type:'substack',title:a.title,made:day,due:day,note:'Publish BEFORE the LinkedIn post (12:00), then paste its link into LinkedIn C1 and the X reply. Image: the LinkedIn repo sheet works as the in-article map.',format:'article',words:a.words,files:{main:pre+'files/2026-11-18/li-grok-bots.png'},status:{substack:'ready'},posted:{},copy:{substack:[blk('Title + subtitle',a.head),blk('Article',a.body)]},alt:'',thumb:'assets/thumbs/li-2026-11-18-grok-bots.png'};
 const i=b2.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=b2.pieces[i].status;p.posted=b2.pieces[i].posted||{};b2.pieces[i]=p}else b2.pieces.push(p);
 fs.writeFileSync(F,JSON.stringify(b2,null,1)+'\n');console.log('FINAL',p.id,'| words',a.words,'| links',(a.body.match(/https:\/\/github\.com\//g)||[]).length,'| file',fs.existsSync('substack/articles/2026-11-18-grok-bots.md'));}
