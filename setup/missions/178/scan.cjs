// Read only: list every FB meme that is a fake tweet card, with everything we know about it.
const fs = require('fs');
const b = JSON.parse(fs.readFileSync('dashboard/board.json', 'utf8'));
const rows = [];
for (const p of b.pieces) {
  const s = JSON.stringify(p);
  if (!(p.type === 'facebook' || /^fbg|fb-/.test(p.id))) continue;
  if (!/tweet|senior|@[a-z_]+_dev|xpost|x-post|fake-tweet/i.test(s)) continue;
  rows.push(p);
}
console.log('TWEET MEMES', rows.length);
const keys = new Set(); rows.forEach(p => Object.keys(p).forEach(k => keys.add(k)));
console.log('KEYS', [...keys].join(','));
for (const p of rows) {
  const o = { id: p.id, due: p.due || p.day, status: p.status, title: p.title, format: p.format, files: p.files, text: p.text || p.body || p.caption || p.fb || null, alt: p.alt, posted: p.posted || p.posted_at || null };
  console.log('ROW ' + JSON.stringify(o).slice(0, 900));
}
