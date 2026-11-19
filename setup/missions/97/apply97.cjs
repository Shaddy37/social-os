// Mission 97 (Thu Nov 19): IG carousel "5 questions before you pick an AI model" (9 slides, white, Inter, real logos).
// Shape follows the Nov 19 carousel fix: p.slides = array of slide paths, files.slides = folder string.
const fs = require('fs'); const F = 'dashboard/board.json'; const b = JSON.parse(fs.readFileSync(F, 'utf8'));
const C = JSON.parse(fs.readFileSync('setup/missions/97/copy97.json', 'utf8'));
const day = '2026-11-19', id = 'ig-2026-11-19-carousel-pick-a-model', dir = 'files/' + day + '/carousel-pick-a-model/';
const ex = b.pieces.find(q => q.files && typeof q.files.main === 'string');
const pre = ex && ex.files.main.startsWith('/') ? '/' : '';
const slides = Array.from({ length: 9 }, (_, i) => pre + dir + 's' + String(i + 1).padStart(2, '0') + '.png');
const blk = (label, text) => ({ label, text });
const p = { id, type: 'carousel', title: 'Carousel: 5 questions before you pick an AI model (9 slides)', made: day, due: day,
  note: 'Educational, evergreen-ish. Facts: Artificial Analysis index (Fable 65, Astra 62, Neon 61), OpenAI GPT-6.2 page (Astra $8/$40, cached $0.40, 5% claim, Sol $2/$10), Google Neon post ($3/$15, cached $0.15, 1M context).',
  files: { main: slides[0], slides: pre + dir }, slides, thumb: 'assets/thumbs/' + id + '.png',
  status: { instagram: 'ready', tiktok: 'ready', pinterest: 'ready' }, posted: {},
  copy: { instagram: [blk('Caption', C.ig)], tiktok: [blk('Caption', C.tt)], pinterest: [blk('Pin title', C.pin_title), blk('Pin description', C.pin_desc), blk('Link', 'https://shadabdoai.substack.com')] },
  alt: C.alt };
const i = b.pieces.findIndex(q => q.id === id);
if (i >= 0) { p.status = b.pieces[i].status; p.posted = b.pieces[i].posted || {}; b.pieces[i] = p } else b.pieces.push(p);
fs.writeFileSync(F, JSON.stringify(b, null, 1) + '\n');
const onDisk = slides.filter(s => fs.existsSync('dashboard/' + s.replace(/^\//, ''))).length;
console.log('FINAL', id, '| slides', slides.length, '| on disk', onDisk, '| thumb', fs.existsSync('dashboard/' + p.thumb), '| tabs', Object.keys(p.status).join(','), '| empty', Object.keys(p.status).filter(k => !(p.copy[k] || []).length).join(',') || 'none');
const U = 'instagram/USED.md'; let u = fs.readFileSync(U, 'utf8');
if (!u.includes('carousel-pick-a-model')) { u = u.replace(/\s*$/, '\n') + C.used + '\n'; fs.writeFileSync(U, u) }
const due = b.pieces.filter(q => (q.due || q.made) === day); const by = {}; for (const q of due) by[q.type] = (by[q.type] || 0) + 1;
console.log('FINAL due today by type', JSON.stringify(by));
