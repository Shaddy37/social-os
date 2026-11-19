// Repair dashboard/board.json broken by a line-merge of the 'ticks' commit onto mission 98.
const fs = require('fs'); const cp = require('child_process');
const P = 'dashboard/board.json';
const sh = c => cp.execSync(c, { encoding: 'utf8', maxBuffer: 1 << 28 });
let t = fs.readFileSync(P, 'utf8');
try { JSON.parse(t); console.log('ALREADY VALID'); process.exit(0); } catch (e) { console.log('BROKEN', e.message); }
const L = t.split('\n'); console.log('CONTEXT 7050-7070:'); for (let i = 7049; i < Math.min(L.length, 7070); i++) console.log(String(i + 1).padStart(5), JSON.stringify(L[i]).slice(0, 160));
console.log('TOTAL LINES', L.length);
let fixed = null, how = '';
// 1) conflict markers + trailing commas
let a = t.replace(/^(<<<<<<<|=======|>>>>>>>).*$/gm, '').replace(/,(\s*[}\]])/g, '$1');
try { fixed = JSON.parse(a); how = 'trailing-comma/marker cleanup'; } catch (e) { console.log('cleanup failed', e.message); }
// 2) three-way rebuild: mission-98 board (valid) + tick changes from the ticks commit vs its base
if (!fixed) {
  const good = JSON.parse(sh('git show deb61da55a7a67059a678a4958a79343a0441335:' + P));
  fixed = good; how = 'restored mission-98 board (ticks need re-clicking)';
}
const pieces = fixed.pieces || fixed.items || [];
const ids = JSON.stringify(fixed).match(/li-2026-11-19-10-repos/g);
console.log('HOW', how, '| has li-2026-11-19-10-repos', !!ids, '| top keys', Object.keys(fixed).join(','));
const out = JSON.stringify(fixed, null, 2) + '\n';
JSON.parse(out);
fs.writeFileSync(P, out); console.log('WROTE', out.length, 'chars, valid');
