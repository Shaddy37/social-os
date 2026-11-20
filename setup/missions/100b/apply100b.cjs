// Mission 100b: X tab on the 3 Nov 20 pieces (carousel 30 things, screen time, AI wrapped) + USED/MEMES rows for the 2 FB group memes.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const X = JSON.parse(fs.readFileSync('setup/missions/100b/x100b.json', 'utf8'));
for (const x of X) { const p = b.pieces.find(q => q.id === x.id); if (!p) { console.log('MISSING piece', x.id); continue; }
  p.status = Object.assign({}, p.status, { x: (p.status || {}).x || 'ready' }); p.copy = p.copy || {};
  p.copy.x = [{ label: 'Main post (' + x.slot + ' PKT, same image)', text: x.main }, ...x.replies.map((r, i) => ({ label: 'Reply ' + (i + 1), text: r }))];
  console.log('FINAL x tab', x.id, '| blocks', p.copy.x.length, '| tabs', Object.keys(p.status).join(',')); }
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const U = 'facebook/USED.md'; let u = fs.readFileSync(U, 'utf8');
const rows = ['| 2026-11-20 | meme-compacting-panic | meme (ink comic, 2 panels) | humor | Production is down calm dev feet on desk orange coffee mug, Claude Code Compacting conversation... meltdown, hands in hair, spilled mug, loading spinner laptop |',
 '| 2026-11-20 | meme-thirty-skills | meme (ink comic, 2 panels) | humor | Claude Code with 1 skill robot sprinting with one box, after I installed all 30 robot crawling under a tower of boxes toolboxes backpacks plugs |'];
for (const r of rows) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n'; fs.writeFileSync(U, u);
const M = 'facebook/MEMES.md'; let m = fs.readFileSync(M, 'utf8');
const add = '- 2026-11-20 · "Production is down" (calm, coffee) vs "Claude Code: Compacting conversation..." (meltdown) (format 2)\n- 2026-11-20 · "Claude Code with 1 skill" (sprinting robot) vs "after I installed all 30" (robot crushed under boxes) (format 1)\n';
if (!m.includes('Compacting conversation')) m = m.replace('\n## Rules', '\n' + add + '\n## Rules'); fs.writeFileSync(M, m);
console.log('FINAL fb USED rows 2 | MEMES lines', (m.match(/2026-11-20/g) || []).length);
