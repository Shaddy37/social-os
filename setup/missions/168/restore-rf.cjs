// re-add Ramon carousels removed by mission 161 by mistake, from mission 143 pieces
const fs=require('fs');const glob=fs.readdirSync('setup/missions/143').filter(f=>/^pieces-.*\.json$/.test(f));
const ids=['ig-2026-11-26-px-rf-ex-vs-claude','ig-2026-11-29-px-rf-builder-ig-vs-real'];let out=[];
for(const g of glob){const P=JSON.parse(fs.readFileSync('setup/missions/143/'+g,'utf8'));out=out.concat(P.filter(x=>ids.includes(x.id)))}
fs.writeFileSync('/tmp/rf-restore.json',JSON.stringify(out));console.log('RESTORE found',out.length,out.map(x=>x.id).join(' '));
