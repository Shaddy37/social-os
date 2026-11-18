// Mission 92: LinkedIn for Wed Nov 18 ("630 free Grok Bots on GitHub"), one static PNG (owner, Nov 18: no animation for this one).
// Clones the shape of the last LinkedIn piece so every field the board expects is there, then points every media path at the PNG.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const C=JSON.parse(fs.readFileSync('setup/missions/92/copy92.json','utf8'));
const ID='li-2026-11-18-grok-bots',PNG='files/2026-11-18/li-grok-bots.png',TH='assets/thumbs/li-2026-11-18-grok-bots.png';
const tpl=b.pieces.find(p=>p.id==='li-2026-11-17-use-cases')||b.pieces.filter(p=>p.type==='linkedin').pop();
const fix=v=>{if(typeof v==='string'){if(/thumbs\//.test(v))return TH;if(/\.(gif|mp4|png|jpg|webp)$/i.test(v))return PNG;return v}
 if(Array.isArray(v))return [...new Set(v.map(fix).map(x=>typeof x==='object'?JSON.stringify(x):x))].map(x=>{try{return x.startsWith('{')?JSON.parse(x):x}catch{return x}});
 if(v&&typeof v==='object'){const o={};for(const k in v)o[k]=fix(v[k]);return o}return v};
let p=JSON.parse(JSON.stringify(tpl));for(const k of Object.keys(p))if(!['copy','status','posted','skipped','title','note','id','alt'].includes(k))p[k]=fix(p[k]);
p.id=ID;p.title='LinkedIn: 630 free Grok Bots on GitHub (20 repos, Substack article CTA)';p.made='2026-11-18';p.due='2026-11-18';
p.note='Wed Nov 18 · topic from X (Grok Bot repos). One static PNG, no animation. Post 12:00 to 1:00 PM PKT. C1 = Substack article with all 20 links (paste the link when it is live). FB profile + Substack Note + X 19:00 get the same PNG.';
const tabs=['linkedin','facebook','substack_note','pinterest','x'];p.status={};for(const k of tabs)p.status[k]='ready';p.posted={};delete p.skipped;
p.copy={};for(const k of tabs)p.copy[k]=C[k];p.alt=C.alt;
const i=b.pieces.findIndex(q=>q.id===ID);if(i>=0)b.pieces[i]=p;else b.pieces.push(p);
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const media=[...new Set(JSON.stringify(Object.fromEntries(Object.entries(p).filter(([k])=>!['copy','alt','note','title'].includes(k)))).match(/(files|assets)\/[^"]+\.(gif|mp4|png|jpg|webp)/g)||[])];
console.log('FINAL',ID,'| tabs',Object.keys(p.status).join(','),'| empty',tabs.filter(k=>!(p.copy[k]||[]).length).join(',')||'none','| li chars',C.linkedin[0].text.length);
for(const f of media)console.log('FILE',f,fs.existsSync('dashboard/'+f)?'ok':'MISSING');
const due=b.pieces.filter(q=>(q.due||q.made)==='2026-11-18');console.log('DUE 2026-11-18',due.length,'|',due.map(q=>q.type+':'+q.id).join(', '));
