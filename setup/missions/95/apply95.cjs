// Mission 95 (Thu Nov 19 morning): 3 FB group posts. Comment-"AI" lead magnet (Grok Bot repo list, the Substack article is the DM),
// Gemini 4 Neon opinion x-card, and the "Chemistry class in 2026" ink comic. Each gets facebook_group + pinterest tabs.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync('setup/missions/95/pieces95.json', 'utf8'));
const day = '2026-11-19';
const ex = b.pieces.find(q => q.files && typeof q.files.main === 'string');
const pre = ex && ex.files.main.startsWith('/') ? '/' : '';
const blk = (label, text) => ({ label, text });
for (const x of P.pieces) {
  const p = { id: x.id, type: 'facebook', title: x.title, made: day, due: day, note: x.note,
    files: { main: pre + 'files/' + day + '/' + x.file }, thumb: 'assets/thumbs/' + x.id + '.png',
    status: { facebook_group: 'ready', pinterest: 'ready' }, posted: {},
    copy: { facebook_group: x.group.map(g => blk(g[0], g[1])), pinterest: [blk('Pin title', x.pin_title), blk('Pin description', x.pin_desc), blk('Link', 'https://shadabdoai.substack.com')] },
    alt: x.alt };
  const i = b.pieces.findIndex(q => q.id === p.id);
  if (i >= 0) { p.status = b.pieces[i].status; p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p);
  console.log('FINAL', p.id, '| file', fs.existsSync('dashboard/' + p.files.main.replace(/^\//, '')), '| thumb', fs.existsSync('dashboard/' + p.thumb), '| tabs', Object.keys(p.status).join(','), '| empty', Object.keys(p.status).filter(k => !(p.copy[k] || []).length).join(',') || 'none');
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
// USED rows
const U = 'facebook/USED.md'; let u = fs.readFileSync(U, 'utf8');
for (const r of P.used) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n';
fs.writeFileSync(U, u); console.log('FINAL USED rows', P.used.length);
// what is still not posted from yesterday, and what is due today
const closed = s => s === 'posted' || s === 'skipped';
for (const d of ['2026-11-18', day]) {
  const due = b.pieces.filter(q => (q.due || q.made) === d);
  const open = due.filter(q => Object.values(q.status || {}).some(s => !closed(s)));
  console.log('DAY', d, '| pieces', due.length, '| still open', open.length);
  for (const q of open) console.log('  OPEN', q.type, q.id, JSON.stringify(q.status));
}
