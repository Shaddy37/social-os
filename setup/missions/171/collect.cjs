// Every meme image on the board: Facebook group pieces + any non-reel/non-carousel piece with "meme" in id/title/format + meme/fb files in dashboard/files.
const fs=require('fs');const b=JSON.parse(fs.readFileSync('dashboard/board.json','utf8'));const out=new Set();
const add=u=>{u=String(u||'');if(!/^https?:/.test(u)&&/[.]png$/i.test(u))out.add('dashboard/'+u.replace(/^[/]+/,''))};
for(const p of b.pieces){const meme=p.type==='facebook'||(!['reel','carousel'].includes(p.type)&&/meme/i.test(p.id+' '+(p.title||'')+' '+(p.format||'')));if(!meme)continue;
 for(const v of Object.values(p.files||{}))(Array.isArray(v)?v:[v]).forEach(add);(p.slides||[]).forEach(add)}
const walk=d=>{for(const n of fs.readdirSync(d)){const f=d+'/'+n;if(fs.statSync(f).isDirectory())walk(f);else if(/^(fbg-|fb-).*[.]png$/i.test(n)||/meme.*[.]png$/i.test(n))out.add(f)}};walk('dashboard/files');
const list=[...out].filter(f=>fs.existsSync(f));fs.writeFileSync('/tmp/wm-list.txt',list.join('\n')+'\n');
const late=b.pieces.filter(p=>p.type==='facebook'&&(p.due||'')>='2026-11-27').length;
console.log('WM files found',list.length,'| facebook pieces due from tomorrow on',late,'| last meme day',b.pieces.filter(p=>p.type==='facebook').map(p=>p.due||'').sort().pop());
