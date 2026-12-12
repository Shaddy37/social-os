// Mission 218: Sun Dec 13 Charlie OS. LinkedIn = 3 Leaks Draining Your Claude Limit (leaky-bucket world GIF). FB, Substack Note, X, Pinterest = same piece.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/218/copy218.json','utf8'));const ID='li-2026-12-13-claude-limit-leaks';
const li=b.pieces.filter(p=>p.type==='linkedin'&&p.id!==ID);const has=(p,re)=>re.test(JSON.stringify(p));
const tpl=li.filter(p=>has(p,/\.gif"/)&&!has(p,/\.mp4"/)).pop()||li.pop();console.log('TEMPLATE',tpl.id);
let bad=0;const D='files/2026-12-13/';const GIF=D+'li-claude-limit-leaks.gif',PNG=D+'li-claude-limit-leaks-still.png',TH='assets/thumbs/li-2026-12-13-claude-limit-leaks.png';
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return null;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v)){const out=[];const seen=new Set();for(const x of v.map(fix)){if(x===null)continue;const k=JSON.stringify(x);if(!seen.has(k)){seen.add(k);out.push(x)}}return out}
 if(v&&typeof v==='object'){const o={};for(const k in v){const r=fix(v[k]);if(r!==null)o[k]=r}return o}return v};
const p0=JSON.parse(JSON.stringify(tpl));const p={};
for(const k of Object.keys(p0)){if(['copy','status','posted','skipped','title','note','id','alt','metrics','reposts','moved_from'].includes(k))continue;const r=fix(p0[k]);if(r!==null)p[k]=r}
const tabs=['linkedin','facebook','substack_note','x','pinterest'];
p.id=ID;p.type='linkedin';p.title='LinkedIn Charlie OS: 3 Leaks Draining Your Claude Limit (leaky-bucket world GIF)';p.made='2026-12-12';p.due='2026-12-13';
p.note='Sun Dec 13 · LinkedIn 12 to 1 PM PKT with the GIF. Charlie OS caption, hook 1, links inline. C1 right after posting. Do the 90 and log it. Task z8ygby0wka.';
p.status={};p.posted={};p.copy={};for(const k of tabs){p.status[k]='ready';p.copy[k]=C[k]}p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0){b.pieces[i]=p;console.log('UPDATED',ID)}else{b.pieces.push(p);console.log('ADDED',ID)}
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
console.log('FINAL',ID,'| tabs',tabs.join(','),'| blocks',tabs.map(k=>k+':'+(p.copy[k]||[]).length).join(' '));
if(tabs.some(k=>!(p.copy[k]||[]).length))bad++;
for(const f of media){const e=fs.existsSync('dashboard/'+f);if(!e)bad++;console.log('FILE',f,e?'ok':'MISSING')}if(!media.length){console.log('NO MEDIA FIELDS');bad++}
const L4=b.pieces.find(q=>q.id==='li-2026-12-13-claude-code-4-levels');if(L4){L4.status=L4.status||{};L4.posted=L4.posted||{};L4.status.linkedin='posted';L4.posted.linkedin='2026-12-12';console.log('4 LEVELS marked posted 2026-12-12')}else console.log('4 LEVELS piece not found');
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-12-13');console.log('DUE 2026-12-13',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
process.exit(bad?1:0);
