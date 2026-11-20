// Mission 100 (Fri Nov 20): 2 IG singles (screen time v2, AI wrapped) + MP4/still carousel "Claude is one dev. Hire the other 25." (7 slides + end card).
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const P = JSON.parse(fs.readFileSync('setup/missions/100/pieces100.json', 'utf8'));
const day = '2026-11-20';
const tpl = b.pieces.find(q => q.id === 'ig-2026-11-19-ai-replaced') || b.pieces.find(q => q.type === 'single');
const pre = tpl.files && typeof tpl.files.main === 'string' && tpl.files.main.startsWith('/') ? '/' : '';
const blk = (label, text) => ({ label, text });
const put = p => { const i = b.pieces.findIndex(q => q.id === p.id); if (i >= 0) { p.status = Object.assign({}, p.status, b.pieces[i].status); p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p); };
const ex = s => fs.existsSync('dashboard/' + s.replace(/^\//, ''));
const fin = p => console.log('FINAL', p.id, '| file', ex(p.files.main), '| thumb', ex(p.thumb), '| tabs', Object.keys(p.status).join(','), '| empty', Object.keys(p.status).filter(k => !(p.copy[k] || []).length).join(',') || 'none');
for (const x of P.pieces) {
  const p = JSON.parse(JSON.stringify(tpl));
  Object.assign(p, { id: x.id, type: 'single', title: x.title, made: day, due: day, note: x.note,
    files: { main: pre + 'files/' + day + '/' + x.file }, thumb: 'assets/thumbs/' + x.id + '.png', alt: x.alt,
    status: { instagram: 'ready', facebook: 'ready', pinterest: 'ready' }, posted: {},
    copy: { instagram: [blk('Caption', x.ig)], facebook: [blk('Profile caption', x.fb)],
            pinterest: [blk('Pin title', x.pin_title), blk('Pin description', x.pin_desc), blk('Link', 'https://shadabdoai.substack.com')] } });
  delete p.skipped; delete p.metrics; put(p); fin(p);
}
const c = P.carousel, dir = 'files/' + day + '/' + c.dir + '/';
const slides = Array.from({ length: c.n }, (_, i) => pre + dir + 's' + String(i + 1).padStart(2, '0') + '.png');
const mp4 = Array.from({ length: c.n }, (_, i) => pre + dir + 'mp4/s' + String(i + 1).padStart(2, '0') + '.mp4');
const cp = { id: c.id, type: 'carousel', title: c.title, made: day, due: day, note: c.note,
  files: { main: slides[0], slides: pre + dir, mp4: pre + dir + 'mp4/', linkedin_pdf: pre + dir + '30-things-to-install-in-claude.pdf' }, slides, mp4, thumb: 'assets/thumbs/' + c.id + '.png',
  status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready', linkedin: 'ready' }, posted: {},
  copy: { instagram: [blk('Caption', c.ig)], tiktok: [blk('Caption', c.tt)],
          pinterest: [blk('Pin title', c.pin_title), blk('Pin description', c.pin_desc), blk('Link', 'https://shadabdoai.substack.com')],
          linkedin: [blk('Post (pick 1 hook for line 1)', c.li), blk('C1 links', c.li_c1), blk('C2 repost ask', c.li_c2)] },
  alt: c.alt, trigger: c.trigger };
put(cp); fin(cp);
console.log('FINAL', c.id, '| png on disk', slides.filter(ex).length, '/', slides.length, '| mp4 on disk', mp4.filter(ex).length, '/', c.n, '| pdf', ex(cp.files.linkedin_pdf));
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const U = 'instagram/USED.md'; let u = fs.readFileSync(U, 'utf8');
for (const r of [...P.used, c.used]) if (!u.includes(r.split('|')[2])) u = u.replace(/\s*$/, '\n') + r + '\n';
fs.writeFileSync(U, u); console.log('FINAL USED rows', P.used.length + 1);
const due = b.pieces.filter(q => (q.due || q.made) === day); const by = {}; for (const q of due) by[q.type] = (by[q.type] || 0) + 1;
console.log('FINAL due today by type', JSON.stringify(by));
