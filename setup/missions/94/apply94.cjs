// Mission 94 (Wed Nov 18): Substack article as the one-shot copy/paste kit (SHIPPING.md): 01 reading copy, 02 paste body, 03 txt, 04 title, images, placement, start-here, zip.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>typeof m==='string'&&/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const C=JSON.parse(fs.readFileSync('setup/missions/94/copy94.json','utf8'));const K='files/2026-11-18/substack-grok-bots/';
const p=b.pieces.find(q=>q.id==='ss-2026-11-18-grok-bots');if(!p){console.log('FINAL FAIL no substack piece');process.exit(0)}
p.title='Substack: 630 free Grok Bots, the 20 GitHub repos worth opening first (copy-paste kit)';
p.note='Open "paste body" below in Chrome, Ctrl+A, Ctrl+C, paste into Substack. Title + subtitle go in their own fields. Publish BEFORE the LinkedIn post (12:00), then paste the live link into LinkedIn C1 and the X reply. Cover = riso robots with the Grok mark (also the social image).';
p.files={main:pre+K+'02-ARTICLE-TO-PASTE.html',reading:pre+K+'01-ARTICLE-READING-COPY.html',text:pre+K+'03-ARTICLE-COPY.txt',title:pre+K+'04-TITLE-AND-SUBTITLE.txt',cover:pre+K+'images/cover.jpg',map:pre+K+'images/repo-map.png',placement:pre+K+'IMAGE-PLACEMENT.txt',start:pre+K+'START-HERE.txt',zip:pre+K+'substack-grok-bots-kit.zip'};
p.thumb='assets/thumbs/ss-2026-11-18-grok-bots.jpg';p.words=C.body.split(/\s+/).length;
p.copy={substack:[{label:'Title + subtitle',text:C.head},{label:'Article (text backup; paste the HTML instead)',text:C.body}]};
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const miss=Object.entries(p.files).filter(([k,v])=>!fs.existsSync('dashboard/'+v.replace(pre,''))).map(([k])=>k);
const h=fs.readFileSync('dashboard/'+K+'02-ARTICLE-TO-PASTE.html','utf8');
console.log('FINAL',p.id,'| files',Object.keys(p.files).length,'| missing',miss.join(',')||'none','| tables',(h.match(/<table/g)||[]).length,'| github links',(h.match(/href="https:\/\/github\.com\//g)||[]).length,'| images embedded',(h.match(/data:image\//g)||[]).length,'| words',p.words);
const L='substack/LEARNING.json';try{const j=JSON.parse(fs.readFileSync(L,'utf8'));(j.examples=j.examples||[]).push({id:'2026-11-18-grok-bots',status:'provisional',date:'2026-11-18',note:'Requested by Shadab ("make article too", "html format copy paste ready", "proper substack os"). One-shot kit per SHIPPING.md, riso cover with real Grok mark composited. Not yet published.',path:'substack/issues/2026-11-18-grok-bots/'});fs.writeFileSync(L,JSON.stringify(j,null,2)+'\n');console.log('FINAL LEARNING.json example added')}catch(e){console.log('FINAL LEARNING.json skipped',e.message)}
