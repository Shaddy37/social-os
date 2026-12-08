// Mission 204: Wed Dec 9 Drop. LinkedIn = pixel Claude pet (Charlie OS world GIF + Charlie OS caption, prompt only on Substack). FB, Substack Note, X, Pinterest = same piece. Plus the Substack issue card (ready, publish first).
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/204/copy204.json','utf8'));const ID='li-2026-12-09-pixel-claude-pet';
const li=b.pieces.filter(p=>p.type==='linkedin'&&p.id!==ID);const has=(p,re)=>re.test(JSON.stringify(p));
const tpl=li.filter(p=>has(p,/\.gif"/)&&!has(p,/\.mp4"/)).pop()||li.pop();console.log('TEMPLATE',tpl.id);
let bad=0;const D='files/2026-12-09/';const GIF=D+'li-pixel-claude-pet.gif',PNG=D+'li-pixel-claude-pet-still.png',TH='assets/thumbs/li-2026-12-09-pixel-claude-pet.png';
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.gif$/i.test(v))return GIF;if(/\.mp4$/i.test(v))return null;if(/\.(png|jpg|jpeg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v)){const out=[];const seen=new Set();for(const x of v.map(fix)){if(x===null)continue;const k=JSON.stringify(x);if(!seen.has(k)){seen.add(k);out.push(x)}}return out}
 if(v&&typeof v==='object'){const o={};for(const k in v){const r=fix(v[k]);if(r!==null)o[k]=r}return o}return v};
const p0=JSON.parse(JSON.stringify(tpl));const p={};
for(const k of Object.keys(p0)){if(['copy','status','posted','skipped','title','note','id','alt','metrics','reposts','moved_from'].includes(k))continue;const r=fix(p0[k]);if(r!==null)p[k]=r}
const tabs=['linkedin','facebook','substack_note','x','pinterest'];
p.id=ID;p.type='linkedin';p.title='LinkedIn Drop: Make a Pixel Claude Pet in Claude Code (Charlie OS world GIF)';p.made='2026-12-08';p.due='2026-12-09';
p.note='Wed Dec 9 · FIRST publish the Substack issue (slug pixel-claude-pet, card substack-2026-12-09-pixel-claude-pet), THEN LinkedIn 12 to 1 PM PKT with the GIF. Caption from Charlie OS post-writer, prompt NOT in the post (Shadab, Dec 8). C1 = link + needs + fix line. Run the prompt once in real Claude Code first. Do the 90 and log it.';
p.status={};p.posted={};p.copy={};for(const k of tabs){p.status[k]='ready';p.copy[k]=C[k]}p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0){b.pieces[i]=p;console.log('UPDATED',ID)}else{b.pieces.push(p);console.log('ADDED',ID)}
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
console.log('FINAL',ID,'| tabs',tabs.join(','),'| blocks',tabs.map(k=>k+':'+(p.copy[k]||[]).length).join(' '));
if(tabs.some(k=>!(p.copy[k]||[]).length))bad++;
for(const f of media){const e=fs.existsSync('dashboard/'+f);if(!e)bad++;console.log('FILE',f,e?'ok':'MISSING')}if(!media.length){console.log('NO MEDIA FIELDS');bad++}
// Substack issue card
if(!b.routing||!b.routing.substack){b.routing=b.routing||{};b.routing.substack=['substack']}
const ex=s=>fs.existsSync('dashboard/'+s.replace(/^\//,''));
for(const s of JSON.parse(fs.readFileSync('setup/missions/204/pieces.json','utf8'))){const j=b.pieces.findIndex(q=>q.id===s.id);if(j>=0){s.status=Object.assign({},s.status,b.pieces[j].status);s.posted=b.pieces[j].posted||{};b.pieces[j]=s}else b.pieces.push(s);
 const miss=[...Object.values(s.files),s.thumb].filter(x=>!ex(x));const empty=(s.copy.substack||[]).some(x=>!String(x.text||'').trim());if(miss.length||empty)bad++;
 console.log('FINAL',j>=0?'UPDATED':'ADDED',s.id,'| due',s.due,'| words',s.words,'| missing',miss.join(' ')||'none')}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const ai='substack/ALL-ISSUES.md';if(fs.existsSync(ai)){let t=fs.readFileSync(ai,'utf8');if(!t.includes('substack-2026-12-09-pixel-claude-pet')){t=t.trimEnd()+'\n\n## 2026-12-09 · Make a Pixel Claude Pet That Waves When Claude Code Needs You [READY]\n1,639 words · reader kit (prompt, fix lines, 4 tested files) · target https://shadabdoai.substack.com/p/pixel-claude-pet · `dashboard/files/substack/2026-12-09-pixel-claude-pet/` · board card `substack-2026-12-09-pixel-claude-pet`\n';fs.writeFileSync(ai,t);console.log('UPDATED',ai)}}
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-12-09');console.log('DUE 2026-12-09',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
process.exit(bad?1:0);
