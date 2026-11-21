// Mission 106: FB USED + MEMES rows for 3 extra Nov 21 group memes.
const fs=require('fs');const rows=JSON.parse(fs.readFileSync('setup/missions/106/used.json','utf8'));
const U='facebook/USED.md';let u=fs.readFileSync(U,'utf8');let n=0;
for(const r of rows){if(!u.includes(r.split('|')[2])){u=u.replace(/\s*$/,'\n')+r+'\n';n++}}fs.writeFileSync(U,u);
const M='facebook/MEMES.md';let m=fs.readFileSync(M,'utf8');
const add='- 2026-11-21 · "9:00 AM: I\'ll write this one myself" vs "9:04 AM: just fix it" (format 2)\n- 2026-11-21 · "My prompts in hour 1" (polite) vs "hour 3" (PUT. IT. BACK.) (format 2, chat UI)\n- 2026-11-21 · "Resets at 2:00 AM" / "Me, setting an alarm for 1:59 AM" (format 1)\n';
if(!m.includes('1:59 AM')){m=m.includes('\n## Rules')?m.replace('\n## Rules','\n'+add+'\n## Rules'):m+'\n'+add}fs.writeFileSync(M,m);
console.log('FINAL fb USED rows',n,'| MEMES 1:59',m.includes('1:59 AM'));
