// Mission 92 part 2 (Nov 18, 9:45): (1) better LinkedIn hook + 5 hook options in the piece notes, (2) carousels would not open:
// files.slides was an array and p.slides a number, so the drawer crashed on u.startsWith. Fix the data AND make app.js tolerate both shapes.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const OLD1="630 free Grok Bots on GitHub. Marketplaces charge $39 each.", NEW1="Paid marketplaces charge $39 per bot. GitHub charges $0.";
const OLD2="That's $26,128 of bots. I'd install 2 of them.", NEW2="20 repos now ship 630 Grok Bots. I'd install only 2.";
const OLDP="Paid marketplaces sell a bot for $39 and a skill for $19. 20 open GitHub repos now ship 630 bots and 82 skills for $0. You copy a bot profile in instead of writing one from scratch.";
const NEWP="At marketplace prices ($39 a bot, $19 a skill) that's $26,128 of bots plus 82 skills. You copy a bot profile in instead of writing one from scratch.";
const HOOKS=`HOOK OPTIONS (swap lines 1 and 2 of the post if you like another one)
1. Paid marketplaces charge $39 per bot. GitHub charges $0.
   20 repos now ship 630 Grok Bots. I'd install only 2.   <- in the post now
2. 20 GitHub repos just made 630 Grok Bots free.
   That's $26,128 at marketplace prices. I'd install 2.
3. I'd skip 628 of these 630 free Grok Bots.
   Start with 2. The trick is picking which 2.
4. 630 Grok Bots, 82 skills, $0. Only 3 ask first.
   That's the one thing I check before I install any bot.
5. $26,128 worth of Grok Bots, free on GitHub today.
   Marketplaces still charge $39 a bot and $19 a skill.`;
const fixText=t=>t.replace(OLD1,NEW1).replace(OLD2,NEW2).replace(OLDP,NEWP);
const p=b.pieces.find(q=>q.id==='li-2026-11-18-grok-bots');
if(!p)console.log('FINAL FAIL li piece missing');else{
 let n=0;for(const k of Object.keys(p.copy||{}))for(const bl of p.copy[k]){const t=fixText(bl.text);if(t!==bl.text){bl.text=t;n++}}
 p.notes=HOOKS;const li=p.copy.linkedin[0].text;
 console.log('FINAL hook | blocks changed',n,'| line1',JSON.stringify(li.split('\n')[0]),'| words',li.split('\n')[0].split(/\s+/).length,'| chars',li.length,'| old hook left',Object.values(p.copy).flat().some(x=>x.text.includes(OLD1)));
 const fdir='linkedin/posts/2026-11-18-grok-bots';if(fs.existsSync(fdir))for(const f of fs.readdirSync(fdir).filter(f=>f.endsWith('.txt'))){const t=fs.readFileSync(fdir+'/'+f,'utf8'),u=fixText(t);if(u!==t)fs.writeFileSync(fdir+'/'+f,u)}
 fs.writeFileSync(fdir+'/hooks.txt',HOOKS+'\n');}
// carousels
const fixed=[];for(const q of b.pieces.filter(q=>q.type==='carousel')){const f=q.files||{};let ch=false;
 if(Array.isArray(f.slides)){if(!Array.isArray(q.slides))q.slides=f.slides;f.slides=f.slides[0].replace(/[^/]+$/,'');ch=true}
 if(!Array.isArray(q.slides)&&typeof q.slides==='number'){const dir=String(f.slides||'');if(dir){q.slide_count=q.slides;q.slides=Array.from({length:q.slides},(_,i)=>dir+String(i+1).padStart(2,'0')+'.png');ch=true}}
 if(ch)fixed.push(q.id+' ('+q.slides.length+' slides, on disk '+q.slides.filter(s=>fs.existsSync('dashboard/'+s.replace(/^\//,''))).length+')');}
console.log('FINAL carousels fixed',fixed.length,'|',fixed.join(', ')||'none');
const bad=b.pieces.filter(q=>Object.values(q.files||{}).some(v=>typeof v!=='string')||(q.slides&&!Array.isArray(q.slides)));console.log('FINAL pieces with odd file shapes left',bad.length,bad.map(q=>q.id).join(','));
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
// app.js: never crash on an array in files, or a number in slides
const A='dashboard/assets/app.js';let a=fs.readFileSync(A,'utf8');const a0=a;
a=a.replace("const files = Object.entries(p.files || {}).map(([k, u]) =>","const files = Object.entries(p.files || {}).flatMap(([k, u]) => Array.isArray(u) ? u.map((x, i) => [k === 'slides' ? 'Slide ' + (i + 1) : k, String(x)]) : [[k, String(u ?? '')]]).map(([k, u]) =>");
a=a.split('(p.slides || [])').join('(Array.isArray(p.slides) ? p.slides : [])').split('p.slides || []').join('(Array.isArray(p.slides) ? p.slides : [])');
fs.writeFileSync(A,a);console.log('FINAL app.js patched',a!==a0,'| files guard',a.includes("Array.isArray(u) ? u.map"),'| slides guard',(a.match(/Array\.isArray\(p\.slides\)/g)||[]).length);
// rule: 5 hooks every LinkedIn post
const R='.agent/rules/02-linkedin-2026.md';if(fs.existsSync(R)){let r=fs.readFileSync(R,'utf8');if(!r.includes('5 hook options')){r=r.trimEnd()+'\n\n## Hook menu (owner, Nov 18)\nEvery LinkedIn post ships with **5 hook options**: line 1 is 8 to 10 words with a number, never names the source (no "I found a tweet / a video"), and each comes with its own line 2 rehook. The strongest goes in the post; all 5 go in the piece notes on the board and in hooks.txt next to the caption.\n';fs.writeFileSync(R,r);console.log('FINAL rule added')}}
