// Mission 96 (Thu Nov 19): 2 IG singles. Labelled photo "every AI builder's desk, explained" + logo-card list "what AI quietly replaced".
// Cloned from the Nov 18 single so the board shape matches exactly; copy goes under instagram, facebook, pinterest.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync('setup/missions/96/pieces96.json', 'utf8'));
const day = '2026-11-19';
const tpl = b.pieces.find(q => q.id === 'ig-2026-11-18-bot-manager') || b.pieces.find(q => q.type === 'single');
const pre = tpl.files && typeof tpl.files.main === 'string' && tpl.files.main.startsWith('/') ? '/' : '';
const blk = (label, text) => ({ label, text });
for (const x of P.pieces) {
  const p = JSON.parse(JSON.stringify(tpl));
  Object.assign(p, { id: x.id, type: 'single', title: x.title, made: day, due: day, note: x.note,
    files: { main: pre + 'files/' + day + '/' + x.file }, thumb: 'assets/thumbs/' + x.id + '.png', alt: x.alt,
    status: { instagram: 'ready', facebook: 'ready', pinterest: 'ready' }, posted: {},
    copy: { instagram: [blk('Caption', x.ig)], facebook: [blk('Profile caption', x.fb)],
            pinterest: [blk('Pin title', x.pin_title), blk('Pin description', x.pin_desc), blk('Link', 'https://shadabdoai.substack.com')] } });
  delete p.skipped;
  const i = b.pieces.findIndex(q => q.id === p.id);
  if (i >= 0) { p.status = b.pieces[i].status; p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p);
  console.log('FINAL', p.id, '| file', fs.existsSync('dashboard/' + p.files.main.replace(/^\//, '')), '| thumb', fs.existsSync('dashboard/' + p.thumb), '| tabs', Object.keys(p.status).join(','), '| empty', Object.keys(p.status).filter(k => !(p.copy[k] || []).length).join(',') || 'none');
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const U = 'instagram/USED.md'; let u = fs.readFileSync(U, 'utf8');
for (const r of P.used) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n';
fs.writeFileSync(U, u); console.log('FINAL USED rows', P.used.length);
const due = b.pieces.filter(q => (q.due || q.made) === day);
const by = {}; for (const q of due) by[q.type] = (by[q.type] || 0) + 1;
console.log('FINAL due today by type', JSON.stringify(by));
