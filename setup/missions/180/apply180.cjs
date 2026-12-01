// Mission 180: LinkedIn Wed Dec 2 "99 video styles for Claude Code" (Lemo-Opuscar). GIF + still PNG, sticker byline, Substack footer.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/180/copy180.json','utf8'));
const ID='li-2026-12-02-lemo-opuscar',D='files/2026-12-02/',GIF=D+'li-lemo-opuscar.gif',PNG=D+'li-lemo-opuscar-still.png',TH='assets/thumbs/li-2026-12-02-lemo-opuscar.png';
const li=b.pieces.filter(p=>p.type==='linkedin'&&p.id!==ID);const has=(p,re)=>re.test(JSON.stringify(p));
const tpl=li.filter(p=>has(p,/\.gif"/)&&!has(p,/\.mp4"/)).pop()||li.filter(p=>has(p,/\.gif"/)).pop()||li.pop();
console.log('TEMPLATE',tpl.id);
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return null;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v)){const out=[];const seen=new Set();for(const x of v.map(fix)){if(x===null)continue;const k=JSON.stringify(x);if(!seen.has(k)){seen.add(k);out.push(x)}}return out}
 if(v&&typeof v==='object'){const o={};for(const k in v){const r=fix(v[k]);if(r!==null)o[k]=r}return o}return v};
const p0=JSON.parse(JSON.stringify(tpl));const p={};
for(const k of Object.keys(p0)){if(['copy','status','posted','skipped','title','note','id','alt','metrics','reposts','moved_from'].includes(k))continue;const r=fix(p0[k]);if(r!==null)p[k]=r}
p.id=ID;p.type='linkedin';p.title='LinkedIn: 99 video styles for Claude Code, free on GitHub (Lemo-Opuscar GIF)';p.made='2026-12-01';p.due='2026-12-02';
p.note='Wed Dec 2 · GIF + still. Upload the GIF to LinkedIn 12:00 to 1:00 PM PKT, drop C1 within 60 s, C2 45 min later. Everyone who comments STYLES gets the DM block (repo + gallery). Hook #1 is in the post, 4 more in block 2. FB profile + Substack Note + Pinterest get the still PNG, X gets the GIF. Built to linkedin/VISUALS.md (sticker, no code block, Substack footer).';
const tabs=['linkedin','facebook','substack_note','pinterest','x'];p.status={};for(const k of tabs)p.status[k]='ready';p.posted={};
p.copy={};for(const k of tabs)p.copy[k]=C[k];p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0)b.pieces[i]=p;else b.pieces.push(p);
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
let bad=0;console.log('FINAL',ID,'| tabs',Object.keys(p.status).join(','),'| empty',tabs.filter(k=>!(p.copy[k]||[]).length).join(',')||'none','| li chars',C.linkedin[0].text.length);
for(const f of media){const e=fs.existsSync('dashboard/'+f);if(!e)bad++;console.log('FILE',f,e?'ok':'MISSING')}
if(!media.length){console.log('NO MEDIA FIELDS');bad++}
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-12-02');console.log('DUE 2026-12-02',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
process.exit(bad?1:0);
