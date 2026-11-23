// Shuffle every FB group meme's due date across Nov 24 to Jan 12 so formats mix day to day.
// Keeps each day's count, keeps 1 X meme per day, never moves posted pieces, skips backup cards (no due).
const fs=require('fs');const b=JSON.parse(fs.readFileSync('dashboard/board.json','utf8'));
let seed=133;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648};
const sh=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const posted=p=>Object.values(p.status||{}).some(v=>/post|done|publish|live/i.test(String(v)));
const E=b.pieces.filter(p=>/^fbg-/.test(p.id)&&/-meme-/.test(p.id)&&p.due&&p.due>='2026-11-24'&&p.due<='2027-01-12');
const fixed=E.filter(posted),move=E.filter(p=>!posted(p));
const days=[...new Set(E.map(p=>p.due))].sort();const cap={};for(const d of days)cap[d]=E.filter(p=>p.due===d).length;
const used={},xd={};for(const d of days){used[d]=0;xd[d]=0}
for(const p of fixed){used[p.due]++;if(p.status&&p.status.x)xd[p.due]++}
const X=sh(move.filter(p=>p.status&&p.status.x)),O=sh(move.filter(p=>!(p.status&&p.status.x)));
const order=sh(days.slice());let k=0;const xa=[];
for(const p of X){let tries=0;let d=order[k%order.length];while((xd[d]>0||used[d]>=cap[d])&&tries<order.length*2){k++;d=order[k%order.length];tries++}
 if(used[d]>=cap[d]){d=days.find(z=>used[z]<cap[z])}p.due=d;used[d]++;xd[d]++;k++;xa.push(p)}
let di=0;for(const p of O){while(used[days[di]]>=cap[days[di]])di=(di+1)%days.length; // fill round-robin across days for mixing
 const free=days.filter(z=>used[z]<cap[z]);const d=free[Math.floor(rnd()*free.length)];p.due=d;used[d]++}
let bad=0;for(const d of days){const n=E.filter(p=>p.due===d).length;const nx=E.filter(p=>p.due===d&&p.status&&p.status.x).length;if(n!==cap[d])bad++;console.log('DAY',d,'| memes',n,'| on X',nx)}
for(const p of E){if(p.status&&p.status.x&&p.copy&&p.copy.x&&p.copy.x[0])p.copy.x[0].text=p.copy.x[0].text.replace(/^21:00 PKT/,'21:00 PKT')}
fs.writeFileSync('dashboard/board.json',JSON.stringify(b,null,1)+'\n');
console.log('SHUFFLE memes',E.length,'| moved',move.length,'| kept (posted)',fixed.length,'| days',days.length,'| problems',bad);process.exit(bad?3:0);
