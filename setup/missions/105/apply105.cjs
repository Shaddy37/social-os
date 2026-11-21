// Mission 105 (Sat Nov 21): 2 IG singles (App Store reviews, pick your AI dev kit) with IG/FB/Pinterest + X tab, USED rows.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync('setup/missions/105/pieces105.json', 'utf8')); const day = '2026-11-21';
const tpl = b.pieces.find(q => q.id === 'ig-2026-11-20-screen-time') || b.pieces.find(q => q.type === 'single');
const pre = tpl.files && typeof tpl.files.main === 'string' && tpl.files.main.startsWith('/') ? '/' : '';
const blk = (label, text) => ({ label, text });
const put = p => { const i = b.pieces.findIndex(q => q.id === p.id); if (i >= 0) { p.status = Object.assign({}, p.status, b.pieces[i].status); p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p); };
const ex = s => fs.existsSync('dashboard/' + s.replace(/^\//, ''));
for (const x of P.pieces) {
  const p = JSON.parse(JSON.stringify(tpl));
  Object.assign(p, { id: x.id, type: 'single', title: x.title, made: day, due: day, note: x.note,
    files: { main: pre + 'files/' + day + '/' + x.file }, thumb: 'assets/thumbs/' + x.id + '.png', alt: x.alt,
    status: { instagram: 'ready', facebook: 'ready', pinterest: 'ready', x: 'ready' }, posted: {},
    copy: { instagram: [blk('Caption', x.ig)], facebook: [blk('Profile caption', x.fb)],
            pinterest: [blk('Pin title', x.pin_title), blk('Pin description', x.pin_desc), blk('Link', 'https://shadabdoai.substack.com')],
            x: [blk('Main post (' + x.x_slot + ' PKT, same image)', x.x), ...x.x_replies.map((r, i) => blk('Reply ' + (i + 1), r))] } });
  delete p.skipped; delete p.metrics; put(p);
  console.log('FINAL', p.id, '| file', ex(p.files.main), '| thumb', ex(p.thumb), '| tabs', Object.keys(p.status).join(','), '| empty', Object.keys(p.status).filter(k => !(p.copy[k] || []).length).join(',') || 'none');
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const U = 'instagram/USED.md'; let u = fs.readFileSync(U, 'utf8');
for (const r of P.used) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n';
fs.writeFileSync(U, u); console.log('FINAL USED rows', P.used.length);
const due = b.pieces.filter(q => (q.due || q.made) === day); const by = {}; for (const q of due) by[q.type] = (by[q.type] || 0) + 1;
console.log('FINAL due today by type', JSON.stringify(by));
