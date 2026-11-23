// Shadab, Nov 24: the 22 fact/contrarian cards "look bad" but keep them somewhere he may or may not use. Park as OPTIONAL BACKUP: no due date (out of the daily queue), note says backup.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const re=/^fbg-2026-12-(0[4-9]|1[0-4])-(fact|vsfact|take)-/;let n=0;
for(const p of b.pieces){if(!re.test(p.id))continue;p.optional=true;p.backup_due=p.due||p.backup_due||null;delete p.due;
 if(!(p.note||'').startsWith('OPTIONAL BACKUP'))p.note='OPTIONAL BACKUP (use only if you want, not in the daily plan). '+(p.note||'');
 p.tags=[...new Set([...(p.tags||[]),'backup','optional'])];n++;}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL cards parked as optional backup',n);process.exit(n===22?0:3);
