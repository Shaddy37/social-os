// Mission 87 (Nov 17 evening): owner posts today's 2 IG singles on X too. Add an x tab + caption (and a reply) to each.
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const X={
 'ig-2026-11-17-ai-toolbox':{slot:'21:00',main:"7 tools in my AI coding toolbox, one job each.\n⠀\n→ Claude Code: heavy edits\n→ Codex: finds the loose screw\n→ Tests: measure, then merge\n→ CLAUDE.md: stops the wandering\n→ git diff: what really changed\n→ The plan: before any prompt\n→ The API bill: always at the bottom",reply:'Pick the tool first, then type the prompt.'},
 'ig-2026-11-17-vibe-starter':{slot:'23:00',main:"47 app ideas, 14 domains, 0 apps live. Sound familiar?\n⠀\nThe vibe coder starter pack:\n→ iced coffee for every meal\n→ blue-light glasses for the aesthetic\n→ a USB-C hub where 1 of 9 ports works\n→ an app that only lives on localhost:3000\n⠀\nLaunching next week. Again.",reply:'I write about actually shipping with AI agents, free: https://shadabdoai.substack.com'}};
for(const [id,x] of Object.entries(X)){const p=b.pieces.find(q=>q.id===id);if(!p){console.log('FINAL FAIL missing',id);continue}
 p.status.x=p.status.x||'ready';p.copy.x=[{label:'X post '+x.slot+' PKT (attach the PNG)',text:x.main},{label:'Reply 1 (right after)',text:x.reply}];
 console.log('FINAL',id,'| tabs',Object.keys(p.status).join(','),'| x chars',x.main.length,'| empty',Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length).join(',')||'none');}
const li=b.pieces.find(q=>q.id==='li-2026-11-17-use-cases');if(li&&li.copy.x&&!/19:00/.test(li.copy.x[0].label))li.copy.x[0].label='X post 19:00 PKT (attach the MP4)';
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
const xs=b.pieces.filter(q=>q.due==='2026-11-17'&&q.status&&q.status.x).map(q=>q.id);console.log('FINAL X posts due today',xs.length,xs.join(', '));
