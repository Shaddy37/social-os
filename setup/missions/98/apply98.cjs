// Mission 98: LinkedIn Thu Nov 19 "10 GitHub repos that make Claude videos look expensive". Animated (owner asked, Nov 19): GIF + MP4 + still.
// Clones the 20-animations piece (last animated LinkedIn) so every media field exists, then maps gif->GIF, mp4->MP4, images->still.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/98/copy98.json','utf8'));
const ID='li-2026-11-19-10-repos',D='files/2026-11-19/',GIF=D+'li-10-repos.gif',MP4=D+'li-10-repos.mp4',PNG=D+'li-10-repos-still.png',TH='assets/thumbs/li-2026-11-19-10-repos.png';
const tpl=b.pieces.find(p=>p.id&&p.id.startsWith('li-2026-11-15'))||b.pieces.find(p=>p.id==='li-2026-11-18-grok-bots')||b.pieces.filter(p=>p.type==='linkedin').pop();
console.log('TEMPLATE',tpl.id);
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return MP4;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v))return [...new Set(v.map(fix).map(x=>typeof x==='object'?JSON.stringify(x):x))].map(x=>{try{return x.startsWith('{')?JSON.parse(x):x}catch{return x}});
 if(v&&typeof v==='object'){const o={};for(const k in v)o[k]=fix(v[k]);return o}return v};
let p=JSON.parse(JSON.stringify(tpl));for(const k of Object.keys(p))if(!['copy','status','posted','skipped','title','note','id','alt'].includes(k))p[k]=fix(p[k]);
p.id=ID;p.type='linkedin';p.title='LinkedIn: 10 GitHub repos that make Claude videos look expensive (animated)';p.made='2026-11-19';p.due='2026-11-19';
p.note='Thu Nov 19 · animated before/after (GIF + MP4 + still). Upload the MP4 to LinkedIn 12:00 to 1:00 PM PKT, drop C1 (all 10 links) within 60 s. Hook menu in the second block, pick #3. FB profile + Substack Note + Pinterest get the still PNG, X gets the MP4. Never name the source.';
const tabs=['linkedin','facebook','substack_note','pinterest','x'];p.status={};for(const k of tabs)p.status[k]='ready';p.posted={};delete p.skipped;
p.copy={};for(const k of tabs)p.copy[k]=C[k];p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0)b.pieces[i]=p;else b.pieces.push(p);
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
console.log('FINAL',ID,'| tabs',Object.keys(p.status).join(','),'| empty',tabs.filter(k=>!(p.copy[k]||[]).length).join(',')||'none','| li chars',C.linkedin[0].text.length);
for(const f of media)console.log('FILE',f,fs.existsSync('dashboard/'+f)?'ok':'MISSING');
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-11-19');console.log('DUE 2026-11-19',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
