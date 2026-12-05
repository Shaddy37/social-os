// Mission 190: Sat Dec 5. LinkedIn = 8 free Hugging Face courses roadmap GIF (links inline). FB, Substack Note, X, Pinterest = the same piece.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/190/copy190.json','utf8'));const ID='li-2026-12-05-hf-courses';
const li=b.pieces.filter(p=>p.type==='linkedin'&&p.id!==ID);const has=(p,re)=>re.test(JSON.stringify(p));
const tpl=li.filter(p=>has(p,/\.gif"/)&&!has(p,/\.mp4"/)).pop()||li.pop();console.log('TEMPLATE',tpl.id);
let bad=0;const D='files/2026-12-05/';const GIF=D+'li-hf-courses.gif',PNG=D+'li-hf-courses-still.png',TH='assets/thumbs/li-2026-12-05-hf-courses.png';
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return null;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v)){const out=[];const seen=new Set();for(const x of v.map(fix)){if(x===null)continue;const k=JSON.stringify(x);if(!seen.has(k)){seen.add(k);out.push(x)}}return out}
 if(v&&typeof v==='object'){const o={};for(const k in v){const r=fix(v[k]);if(r!==null)o[k]=r}return o}return v};
const p0=JSON.parse(JSON.stringify(tpl));const p={};
for(const k of Object.keys(p0)){if(['copy','status','posted','skipped','title','note','id','alt','metrics','reposts','moved_from'].includes(k))continue;const r=fix(p0[k]);if(r!==null)p[k]=r}
const tabs=['linkedin','facebook','substack_note','x','pinterest'];
p.id=ID;p.type='linkedin';p.title='LinkedIn: 8 free Hugging Face AI courses, in the order I\'d take them (roadmap GIF, links inline)';p.made='2026-12-05';p.due='2026-12-05';
p.note='Sat Dec 5 · LinkedIn 12 to 1 PM PKT, GIF, all 8 course links inline (Dec 4 decision). C1 = Context Course tip + Substack. FB profile, Substack Note and Pinterest get the still PNG, X gets the GIF with links in 2 replies. Charlie-style roadmap (r18), framework charlie, every detail from the course pages Dec 4. Do the 90 after posting: npm run li:90 -- done --date 2026-12-05.';
p.status={};p.posted={};p.copy={};for(const k of tabs){p.status[k]='ready';p.copy[k]=C[k]}p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0){b.pieces[i]=p;console.log('UPDATED',ID)}else{b.pieces.push(p);console.log('ADDED',ID)}
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
console.log('FINAL',ID,'| tabs',tabs.join(','),'| blocks',tabs.map(k=>k+':'+(p.copy[k]||[]).length).join(' '));
if(tabs.some(k=>!(p.copy[k]||[]).length))bad++;
for(const f of media){const e=fs.existsSync('dashboard/'+f);if(!e)bad++;console.log('FILE',f,e?'ok':'MISSING')}if(!media.length){console.log('NO MEDIA FIELDS');bad++}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-12-05');console.log('DUE 2026-12-05',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
process.exit(bad?1:0);
