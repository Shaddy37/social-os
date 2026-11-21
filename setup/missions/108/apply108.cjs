// Mission 108 (Sat Nov 21): LinkedIn GIF "Learn AI in 7 days, every stop is free" (metro world) + FB profile, Substack Note, X, Pinterest tabs.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const x=JSON.parse(fs.readFileSync('setup/missions/108/piece108.json','utf8'));const day='2026-11-21';
const tpl=b.pieces.find(q=>q.type==='linkedin')||b.pieces[0];
const pre=tpl.files&&typeof tpl.files.main==='string'&&tpl.files.main.startsWith('/')?'/':'';
const blk=(label,text)=>({label,text});const ex=s=>fs.existsSync('dashboard/'+s.replace(/^\//,''));
const p=JSON.parse(JSON.stringify(tpl));const f=n=>pre+'files/'+day+'/'+n;
Object.assign(p,{id:x.id,type:'linkedin',title:x.title,made:day,due:day,note:x.note,
 files:{main:f('li-ai-roadmap.gif'),mp4:f('li-ai-roadmap.mp4'),poster:f('li-ai-roadmap-poster.png'),facebook:f('li-ai-roadmap-poster.png'),repost:f('li-ai-roadmap-repost.jpg')},
 thumb:'assets/thumbs/'+x.id+'.png',alt:x.alt,
 status:{linkedin:'ready',facebook:'ready',substack:'ready',x:'ready',pinterest:'ready'},posted:{},
 copy:{linkedin:[blk('Post (12:00 to 13:00 PKT, attach the GIF)',x.li),blk('5 hook options (swap line 1)',x.hooks.map((h,i)=>(i+1)+'. '+h).join('\n')),blk('C1, right after posting (Substack CTA)',x.c1),blk('C2, about 45 min later (attach '+x.c2_image+', repost-3)',x.c2)],
  facebook:[blk('Profile caption (poster PNG)',x.fb)],substack:[blk('Note (poster PNG)',x.sub)],
  x:[blk('Main post (GIF or poster)',x.x),...x.xr.map((r,i)=>blk('Reply '+(i+1),r))],
  pinterest:[blk('Pin title',x.pin_title),blk('Pin description',x.pin_desc),blk('Link','https://shadabdoai.substack.com')]}});
delete p.skipped;delete p.metrics;
const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=Object.assign({},p.status,b.pieces[i].status);p.posted=b.pieces[i].posted||{};b.pieces[i]=p}else b.pieces.push(p);
console.log('FINAL',p.id,'| tpl',tpl.id,'| gif',ex(p.files.main),'| mp4',ex(p.files.mp4),'| poster',ex(p.files.poster),'| thumb',ex(p.thumb),'| repost',ex(p.files.repost),'| empty',Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length).join(',')||'none');
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
for(const U of ['linkedin/USED.md','instagram/USED.md']){if(!fs.existsSync(U))continue;let u=fs.readFileSync(U,'utf8');
 const row='| 2026-11-21 | ai-roadmap-7-days | LinkedIn GIF, metro world | teach | learn AI in 7 days every stop is free, metro map AI Line zero to builder, 3Blue1Brown, Bitter Lesson, Karpathy Intro to LLMs 1 hr, Deep Dive 3.5 hrs, AI stack chips cloud labs apps, model cards, Anthropic prompting guide, build one real thing, fare $0, MY TAKE dont skip day 2 |';
 if(!u.includes('ai-roadmap-7-days')){u=u.replace(/\s*$/,'\n')+row+'\n';fs.writeFileSync(U,u)}console.log('FINAL USED',U);break;}
const due=b.pieces.filter(q=>(q.due||q.made)===day);const by={};for(const q of due)by[q.type]=(by[q.type]||0)+1;console.log('FINAL due today by type',JSON.stringify(by));
