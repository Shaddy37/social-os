// Mission 185: Post Day board gets the Charlie daily routine, a daily humor comment, and the "Never again" algorithm killers card.
const fs=require('fs');const P='dashboard/assets/postday.html';let s=fs.readFileSync(P,'utf8');const before=s.length;
const must=(a,msg)=>{if(!s.includes(a)){console.log('ANCHOR MISSING: '+msg);process.exit(1)}};
// 1. subtitle
const SUB='<div class="sub">The LinkedIn routine as a timer. Post 12:00 to 13:00 PKT, 20+ hours after the last one, one ask, 0 red on the checker.</div>';
must(SUB,'sub');
s=s.replace(SUB,'<div class="sub">Charlie system (locked Dec 4). Post every day 12:00 to 13:00 PKT, one ask, 0 hashtags, 0 red on li-caption-check. Comments: say "let\'s get ready for comments" in Brain.</div>');
// 2. never-again card above the tabs
const TABS='<div class="phases" id="tabs"></div>';must(TABS,'tabs');
const K=[['Copy-paste AI posts','-35% reach. Every post carries your own number and moment.'],['No real detail or story','-28%. One real number + one real moment = +14%.'],['Launch, webinar and promo posts','0.55x, 0.60x and 0.77x. Teach instead; teaching posts get the saves.'],['AI-written comments','75% fewer views, 1 reply in 17. Human comments: 1 reply in 3.'],['Carousels over 9 slides','Keep carousels at 9 slides or fewer.'],['Hashtags or exactly one link','Hashtags 0.36x, one link 0.49x (Charlie). Use 0 hashtags; full link list or none.'],['Dead hooks','"Most people", "Stop", "99% of", a question in line 1. 2 lines, 55 chars max each.'],['Repeats','The same hook twice, or 2 posts in one day. You post daily, so every post must earn its slot (6+ a week costs about 28% per post).']];
const card='<div class="card" style="border-color:#FECACA;background:#FFFBFB"><div class="head"><div><h2>Never again: the algorithm killers</h2><p>Saved Dec 4 from Richard van der Blom\'s Nov 2026 data (via Marina Panova) and Charlie\'s own numbers. scripts/li-caption-check.mjs blocks the ones it can read.</p></div></div><ul class="steps" style="margin-top:14px">'+K.map(k=>'<li class="step" style="cursor:default;border-color:#FEE2E2"><div class="box" style="border-color:#FCA5A5;background:#FEF2F2"></div><div class="tx"><b>'+k[0]+'</b><span>'+k[1]+'</span></div></li>').join('')+'</ul></div>\n';
s=s.replace(TABS,card+TABS);
// 3. phases
const rep=(from,to,body,msg)=>{const a=s.indexOf(from),b=s.indexOf(to,a+1);if(a<0||b<0){console.log('ANCHOR MISSING: '+msg);process.exit(1)}s=s.slice(0,a)+body+s.slice(b)};
rep("{id:'before'","{id:'post'",`{id:'before',name:'1 · 15 min before',mins:15,title:'Warm list: 5 human comments',desc:'Start at 11:45. Your warm list is about 50 people: 50% builders your size, 30% devs and founders on Claude Code, 20% bigger AI creators. Say "let\\'s get ready for comments" in Brain for drafts.',steps:[
 ['5 comments on warm-list posts (under 2 h old)','Rotate so each person gets about 3 comments a week. That puts you in their feed.',5],
 ['Every comment human: add your YOUR EDIT detail','AI comments get 75% fewer views and 1 reply in 17. Human ones get 1 in 3.'],
 ['Caption: li-caption-check shows 0 red','2-line hook, 55 chars max each. 0 hashtags. Never exactly 1 link. One ask.'],
 ['Every number checked against its source','A real number + a real moment in every post (+14%).']],
 why:'<b>Why:</b> "a post needs 1 viral action from an unconnected member" (LinkedIn Engineering, Nov 9). Human comments put your name in front of their audience minutes before your post goes live.'},
`,'before');
rep("{id:'after'","{id:'later'",`{id:'after',name:'3 · 60 min after',mins:60,title:'Stay in the room',desc:'Never post and disappear. Every reply you write adds a new line to the thread.',steps:[
 ['Reply to every real comment within minutes','Add something new: a detail, a number, a question back.',0],
 ['5 more human comments on other posts','Warm list first. 2+ sentences with a number or an example.',5],
 ['1 funny comment','A dry builder joke on one real detail of their post. Stop after the line.',1],
 ['10 connection requests to relevant builders','People commenting on Claude Code and agent posts.',10],
 ['No pods, no second account, no "engage pls" messages','LinkedIn detects and cuts these on purpose (Mar 2026).']],
 why:'<b>Why:</b> 1 in 3 human comments gets a reply (Richard van der Blom, Nov 2026). Threads with author replies travel further, and saves beat likes.'},
`,'after');
s=s.replace('<!-- Post Day: the LinkedIn routine as a timer (Nov 16, 2026). Rules: .agent/rules/02-linkedin-2026.md, linkedin/ALGORITHM-2026-11.md.','<!-- Post Day: the LinkedIn routine as a timer (Nov 16, 2026; Charlie routine + Never again card Dec 4, mission 185). Rules: linkedin/SYSTEM-CHARLIE.md, linkedin/ALGORITHM-2026-12.md, .agent/rules/02-linkedin-2026.md.');
fs.writeFileSync(P,s);console.log('postday.html patched',before,'->',s.length,'bytes');
for(const t of ['Never again: the algorithm killers',"name:'1 · 15 min before'",'1 funny comment','Charlie system (locked Dec 4)'])console.log((s.includes(t)?'OK ':'MISSING ')+t);
