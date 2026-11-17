// Mission 86: rewrite li-2026-11-17-use-cases copy (hook 9 words + number, no video mention, Maya rehook, copy-this tricks).
const fs=require('fs');const C=JSON.parse(fs.readFileSync('setup/missions/86/copy86.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const p=b.pieces.find(q=>q.id==='li-2026-11-17-use-cases');
if(!p){console.log('FINAL FAIL missing piece');process.exit(0)}
const set=(re,txt)=>{const k=Object.keys(p.copy).find(k=>re.test(k));if(k){p.copy[k][0].text=txt;return k}return 'MISSING '+re};
const done=[set(/linkedin/,C.linkedin),set(/facebook/,C.facebook),set(/substack/,C.substack_note),set(/^x$/,C.x)];
const D='linkedin/posts/2026-11-17-use-cases/';fs.writeFileSync(D+'linkedin.txt',C.linkedin+'\n');fs.writeFileSync(D+'facebook.txt',C.facebook+'\n');fs.writeFileSync(D+'substack-note.txt',C.substack_note+'\n');fs.writeFileSync(D+'x.txt',C.x+'\n');
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const l=C.linkedin.split('\n');console.log('FINAL updated',done.join(','),'| chars',C.linkedin.length,'| L1',l[0].split(' ').length,'words',l[0].length,'chars | L1+L2',l[0].length+l[2].length,'| mentions video',/video/i.test(C.linkedin));
