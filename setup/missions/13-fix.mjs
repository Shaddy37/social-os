// Mission 13: the x-card proportions, matched to the gold card (mission 12 rendered the replica 6px too tight).
import fs from 'node:fs';
const f = 'facebook/engine/card.html';
let s = fs.readFileSync(f, 'utf8');
const rep = [
  ['#card{width:1080px;height:1350px;padding:84px 78px 78px;', '#card{width:1080px;height:1350px;padding:72px 70px 70px;'],
  ['.head{display:flex;align-items:center;gap:30px;flex:none}', '.head{display:flex;align-items:center;gap:26px;flex:none}'],
  ['.ring{width:138px;height:138px;', '.ring{width:118px;height:118px;'],
  ['.name{display:flex;align-items:center;gap:16px;font-weight:800;font-size:46px;', '.name{display:flex;align-items:center;gap:14px;font-weight:800;font-size:40px;'],
  ['.x{width:46px;height:46px;', '.x{width:40px;height:40px;'],
  ['.x svg{width:26px;height:26px;', '.x svg{width:23px;height:23px;'],
  ['.handle{font-size:34px;', '.handle{font-size:30px;'],
  ['.body{margin-top:58px;display:flex;flex-direction:column;gap:40px;flex:none}', '.body{margin-top:50px;display:flex;flex-direction:column;gap:34px;flex:none}'],
  ['.body p{font-size:var(--fs,41px);line-height:1.36;', '.body p{font-size:var(--fs,37px);line-height:1.36;'],
  ['.media{margin-top:56px;flex:1;min-height:0;border:4px solid var(--line);border-radius:36px;', '.media{margin-top:48px;flex:1;min-height:0;border:4px solid var(--line);border-radius:30px;'],
  ["'--fs:52px'", "'--fs:48px'"],
  ['bottom > card.clientHeight - 78', 'bottom > card.clientHeight - 70'],
];
let bad = 0;
for (const [a, b] of rep) { const n = s.split(a).length - 1; if (n !== 1) { console.log(`ANCHOR ${n} times: ${a}`); bad++; continue; } s = s.replace(a, () => b); }
fs.writeFileSync(f, s);
console.log(bad ? `MISSION 13 FIX: ${bad} FAILED` : 'MISSION 13 FIX: ALL APPLIED');
process.exit(bad ? 1 : 0);
