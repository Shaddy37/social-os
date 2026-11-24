// Mission sb03: put Substack issue (10 laptop jobs) on the board (type substack, tab substack) with copy, thumb and files.
// node setup/missions/sb03/apply.cjs setup/missions/144/pieces.json   -> exit 0 only if every piece has its files and copy.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
if (!b.routing || !b.routing.substack) { b.routing = b.routing || {}; b.routing.substack = ['substack']; console.log('routing.substack added'); }
const ex = s => fs.existsSync('dashboard/' + s.replace(/^\//, ''));
let bad = 0;
for (const p of P) {
  const i = b.pieces.findIndex(q => q.id === p.id); let r = 'ADDED';
  if (i >= 0) { p.status = Object.assign({}, p.status, b.pieces[i].status); p.posted = b.pieces[i].posted || {}; if (b.pieces[i].due && b.pieces[i].moved) p.due = b.pieces[i].due; b.pieces[i] = p; r = 'UPDATED'; }
  else b.pieces.push(p);
  const miss = [...Object.values(p.files), p.thumb].filter(s => !ex(s));
  const empty = Object.keys(p.status).filter(k => !(p.copy[k] || []).length || (p.copy[k] || []).some(x => !String(x.text || '').trim()));
  const art = (p.copy.substack || []).find(x => /article/i.test(x.label)); const tt = (p.copy.substack || []).find(x => /title/i.test(x.label));
  const shape = !art ? 'no article block' : !tt || !/^TITLE:\s*\n/.test(tt.text) || !/SUBTITLE:\s*\n/.test(tt.text) ? 'title block not in TITLE:/SUBTITLE: shape' : '';
  if (miss.length || empty.length || shape) bad++;
  console.log('FINAL', r, p.id, '| due', p.due, '| words', p.words, '| copy blocks', (p.copy.substack || []).length, '| empty', empty.join(',') || 'none', '| missing', miss.join(' ') || 'none', shape ? '| ' + shape : '');
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const subs = b.pieces.filter(q => q.type === 'substack');
console.log('FINAL substack pieces on board', subs.length, '| this mission', P.length, '| problems', bad);
process.exit(bad ? 3 : 0);
