// Mission 183: Fri Dec 4 paid vs free day. LinkedIn = startup 16 (GIF). FB profile, Substack Note, X, Pinterest = AI 12.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/183/copy183.json','utf8'));
const li=b.pieces.filter(p=>p.type==='linkedin'&&!/^(li-2026-12-04-startup-16|oss-2026-12-04-ai-12)$/.test(p.id));const has=(p,re)=>re.test(JSON.stringify(p));
const tpl=li.filter(p=>has(p,/\.gif"/)&&!has(p,/\.mp4"/)).pop()||li.pop();console.log('TEMPLATE',tpl.id);
let bad=0;
function add(ID,GIF,PNG,TH,title,note,tabs,copy,alt){
 const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return null;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
  if(Array.isArray(v)){const out=[];const seen=new Set();for(const x of v.map(fix)){if(x===null)continue;const k=JSON.stringify(x);if(!seen.has(k)){seen.add(k);out.push(x)}}return out}
  if(v&&typeof v==='object'){const o={};for(const k in v){const r=fix(v[k]);if(r!==null)o[k]=r}return o}return v};
 const p0=JSON.parse(JSON.stringify(tpl));const p={};
 for(const k of Object.keys(p0)){if(['copy','status','posted','skipped','title','note','id','alt','metrics','reposts','moved_from'].includes(k))continue;const r=fix(p0[k]);if(r!==null)p[k]=r}
 p.id=ID;p.type='linkedin';p.title=title;p.made='2026-12-03';p.due='2026-12-04';p.note=note;
 p.status={};p.posted={};p.copy={};for(const k of tabs){p.status[k]='ready';p.copy[k]=copy[k]}p.alt=alt;
 const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0){b.pieces[i]=p;console.log('UPDATED',ID)}else{b.pieces.push(p);console.log('ADDED',ID)}
 const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
 console.log('FINAL',ID,'| tabs',tabs.join(','),'| blocks',tabs.map(k=>k+':'+(p.copy[k]||[]).length).join(' '),'| empty',tabs.filter(k=>!(p.copy[k]||[]).length).join(',')||'none');
 if(tabs.some(k=>!(p.copy[k]||[]).length))bad++;
 for(const f of media){const e=fs.existsSync('dashboard/'+f);if(!e)bad++;console.log('FILE',f,e?'ok':'MISSING')}if(!media.length){console.log('NO MEDIA FIELDS');bad++}
}
const D='files/2026-12-04/';
add('li-2026-12-04-startup-16',D+'li-startup-16.gif',D+'li-startup-16-still.png','assets/thumbs/li-2026-12-04-startup-16.png',
 'LinkedIn: 16 paid startup apps and their free open source twins (paid vs free GIF)',
 'Fri Dec 4 · LinkedIn only, 12 to 1 PM PKT, GIF. Umami tip as first comment. 16 pairs, real logos (simple-icons or the project repo), stars and licences read from GitHub Dec 3. The AI 12 version goes to the other platforms (piece oss-2026-12-04-ai-12).',
 ['linkedin'],C.li,C.li.alt);
add('oss-2026-12-04-ai-12',D+'oss-ai-12.gif',D+'oss-ai-12-still.png','assets/thumbs/oss-2026-12-04-ai-12.png',
 'FB, Substack Note, X, Pinterest: 12 paid AI apps and their free open source twins',
 'Fri Dec 4 · NOT for LinkedIn (LinkedIn gets the startup 16). FB profile, Substack Note and Pinterest get the still PNG, X gets the GIF with the repos in 2 replies. Threads text: linkedin/posts/2026-12-04-startup-16/ai12/threads.txt. 12 pairs: Midjourney, ElevenLabs, Otter and Topaz dropped (no verifiable logo).',
 ['facebook','substack_note','x','pinterest'],C.ai,C.ai.alt);
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-12-04');console.log('DUE 2026-12-04',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
process.exit(bad?1:0);
