// Mission 101 (Fri Nov 20, for Sat Nov 21): MP4 + still carousel "20 MCPs that plug Claude into everything" (Plug & Switch, Comment MCP).
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const c = JSON.parse(fs.readFileSync('setup/missions/101/pieces101.json', 'utf8')); const day = c.day;
const tpl = b.pieces.find(q => q.id === 'ig-2026-11-20-carousel-30-things');
const pre = tpl && tpl.files && typeof tpl.files.main === 'string' && tpl.files.main.startsWith('/') ? '/' : '';
const blk = (label, text) => ({ label, text }); const ex = s => fs.existsSync('dashboard/' + s.replace(/^\//, ''));
const dir = 'files/' + day + '/' + c.dir + '/';
const slides = Array.from({ length: c.n }, (_, i) => pre + dir + 's' + String(i + 1).padStart(2, '0') + '.png');
const mp4 = Array.from({ length: c.n }, (_, i) => pre + dir + 'mp4/s' + String(i + 1).padStart(2, '0') + '.mp4');
const xt = 'MAIN POST\n' + c.x.main + '\n' + c.x.replies.map((r, j) => '\nREPLY ' + (j + 1) + '\n' + r).join('\n');
const p = { id: c.id, type: 'carousel', title: c.title, made: '2026-11-20', due: day, note: c.note,
  files: { main: slides[0], slides: pre + dir, mp4: pre + dir + 'mp4/', linkedin_pdf: pre + dir + '20-mcps-for-claude.pdf' }, slides, mp4,
  thumb: 'assets/thumbs/' + c.id + '.png', status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready', linkedin: 'ready', x: 'ready' }, posted: {},
  copy: { instagram: [blk('Caption', c.ig)], tiktok: [blk('Caption', c.tt)],
    pinterest: [blk('Pin title', c.pin_title), blk('Pin description', c.pin_desc), blk('Link', 'https://shadabdoai.substack.com')],
    linkedin: [blk('Post (pick 1 hook for line 1)', c.li), blk('C1 trigger, follow first', c.li_c1), blk('C2 repost ask', c.li_c2)],
    x: [blk('X post ' + c.x.time + ' PKT, media: cover still', xt)] },
  alt: c.alt, trigger: c.trigger };
const i = b.pieces.findIndex(q => q.id === p.id); if (i >= 0) b.pieces[i] = p; else b.pieces.push(p);
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
console.log('FINAL', p.id, '| due', day, '| png on disk', slides.filter(ex).length, '/', c.n, '| mp4 on disk', mp4.filter(ex).length, '/', c.n, '| pdf', ex(p.files.linkedin_pdf), '| thumb', ex(p.thumb), '| tabs', Object.keys(p.status).join(','));
console.log('FINAL trigger file', fs.existsSync(c.trigger.file));
const U = 'instagram/USED.md'; let u = fs.readFileSync(U, 'utf8'); if (!u.includes('carousel-20-mcps')) u = u.replace(/\s*$/, '\n') + c.used + '\n'; fs.writeFileSync(U, u); console.log('FINAL USED row added');
