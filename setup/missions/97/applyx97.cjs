// Mission 97 part 2 (Thu Nov 19): 3 X posts as their own type-x pieces (so the X tile counts them). Plain images, no X cards, no links in the main post.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const X = JSON.parse(fs.readFileSync('setup/missions/97/x97.json', 'utf8'));
const day = '2026-11-19';
const tpl = b.pieces.find(q => q.id === 'x-2026-11-18-bot-manager') || b.pieces.find(q => q.type === 'x');
const ex = b.pieces.find(q => q.files && typeof q.files.main === 'string');
const pre = ex && ex.files.main.startsWith('/') ? '/' : '';
const xlen = t => { let n = 0; for (const ch of String(t).replace(/https?:\/\/\S+/g, 'x'.repeat(23))) { const c = ch.codePointAt(0); n += (c > 0x2000) ? 2 : 1 } return n };
for (const x of X.posts) {
  const p = JSON.parse(JSON.stringify(tpl));
  Object.assign(p, { id: x.id, type: 'x', title: x.title, made: day, due: day, note: x.note,
    files: { main: pre + 'files/' + day + '/' + x.file }, thumb: x.thumb, alt: x.alt,
    status: { x: 'ready' }, posted: {},
    copy: { x: [{ label: 'Main post (' + x.slot + ' PKT, attach the image)', text: x.main }].concat(x.replies.map((r, k) => ({ label: 'Reply ' + (k + 1), text: r }))) } });
  delete p.skipped;
  const i = b.pieces.findIndex(q => q.id === p.id);
  if (i >= 0) { p.status = b.pieces[i].status; p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p);
  console.log('FINAL', p.id, '| x weighted', xlen(x.main), '| file', fs.existsSync('dashboard/' + p.files.main.replace(/^\//, '')), '| thumb', fs.existsSync('dashboard/' + p.thumb));
}
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const due = b.pieces.filter(q => (q.due || q.made) === day); const by = {}; for (const q of due) by[q.type] = (by[q.type] || 0) + 1;
console.log('FINAL due today by type', JSON.stringify(by));
