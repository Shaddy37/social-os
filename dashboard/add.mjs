// Agents add every finished piece here (DISTRIBUTION.md step 2). v2 also loads captions, alt text and a thumbnail.
// node dashboard/add.mjs --type reel --title "47 Some tool" --made 2026-11-13 --main <mp4 link> --cover <link> --pin <link> \
//   --captions <folder with the caption .txt files> --thumb <cover.jpg> --note "Kinetic r47, 41 s" [--duration 41] [--style "Kinetic"]
// Caption files it understands (any of these names): instagram(.txt|_caption.txt), youtube.txt (TITLE:/DESCRIPTION:), tiktok.txt,
//   facebook.txt|facebook-profile.txt, pinterest.txt, linkedin.txt, x.txt, substack-note.txt|note.txt, alt_text.txt|alt-text.txt
// Update an existing piece with --id <id> --update yes (keeps its statuses).
// Ship lock (Nov 21): a linkedin/posts/<folder> dated 2026-11-22 or later only goes on the board after
//   npm run gate -- <folder> passed on these exact files. Any edit after the pass blocks it. No skip flag.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { verify, isStrict } from '../scripts/li-gate.mjs'; import { scoreGate } from '../scripts/charlie-score-gate.mjs';
const dir = path.dirname(fileURLToPath(import.meta.url)); const BOARD = path.join(dir, 'board.json');
const a = {}; const v = process.argv.slice(2); for (let i = 0; i < v.length; i += 2) a[v[i].replace(/^--/, '')] = v[i + 1];

// Reject dead compressed placeholder URLs before writing to the board
for (const k of ['main', 'texts', 'cover', 'pin']) {
  if (a[k] && /^https?:\/\/attachment-\d+/i.test(a[k])) {
    console.log(`BLOCKED  --${k} uses a placeholder URL (${a[k]}). Use a real local path under dashboard/files/ or a real public URL.`);
    process.exit(1);
  }
}

if (a.captions && fs.existsSync(path.join(a.captions, 'linkedin.txt')) && /linkedin[\\/]posts[\\/]/.test(path.resolve(a.captions)) && isStrict(a.captions)) {
  const g = verify(a.captions);
  if (!g.ok) { console.log('BLOCKED  ' + a.captions + ': ' + g.why + '\n  FIX  npm run gate -- ' + a.captions + '   (fix every FAIL, then add again)'); process.exit(1); }
  const sg = scoreGate(a.captions); if (!sg.ok) { console.log('BLOCKED  ' + a.captions + ': ' + sg.why + '\n  FIX  ' + sg.fix); process.exit(1); }
  console.log('gate OK  ' + g.why + (sg.applies ? ' | ' + sg.why : ''));
}
// Carousel lock (Nov 22, Charlie's carousel-gate idea): a carousel dated 2026-11-23 or later goes on the board only after car_check passes.
{ const cdir = a.captions && path.resolve(a.captions).match(/instagram[\\/]carousels[\\/](\d{4}-\d{2}-\d{2})[^\\/]*/);
  if (cdir && cdir[1] >= '2026-11-23') { const { spawnSync } = await import('node:child_process');
    const root = path.resolve(a.captions).slice(0, path.resolve(a.captions).indexOf(cdir[0]) + cdir[0].length);
    const r = spawnSync('python3', [path.join(path.dirname(fileURLToPath(import.meta.url)), '../scripts/car_check.py'), root], { encoding: 'utf8' });
    if (r.status !== 0) { console.log((r.stdout || '') + (r.stderr || '') + '\nBLOCKED  ' + root + (r.status === 3 ? ': carousel NOT MEASURED (pip install pillow)' : ': fails the carousel gate') + '\n  FIX  npm run car -- ' + root); process.exit(1); } } }
const b = JSON.parse(fs.readFileSync(BOARD, 'utf8'));
const rd = f => fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n').trim();
function writeBoardAtomic(obj) {
  try { fs.copyFileSync(BOARD, path.join(os.tmpdir(), 'social-os-board.json.bak')); } catch {}
  const tmp = BOARD + '.tmp.' + process.pid;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 1) + '\n');
  fs.renameSync(tmp, BOARD);
}
function captions(d) {
  const has = (...n) => n.map(x => path.join(d, x)).find(f => fs.existsSync(f));
  const c = {}; let f;
  if ((f = has('instagram.txt', 'instagram_caption.txt', 'instagram-caption.txt'))) c.instagram = [{ label: 'Caption', text: rd(f) }];
  if ((f = has('youtube.txt'))) { const s = rd(f), m = s.match(/TITLE:\s*\n(.*?)\n[\s\S]*?DESCRIPTION:\s*\n([\s\S]*)/); c.youtube = m ? [{ label: 'Title', text: m[1].trim() }, { label: 'Description', text: m[2].trim() }] : [{ label: 'Title + description', text: s }]; }
  if ((f = has('tiktok.txt'))) c.tiktok = [{ label: 'Caption', text: rd(f) }];
  if ((f = has('facebook.txt', 'facebook-profile.txt'))) c.facebook = [{ label: 'Profile caption', text: rd(f) }];
  if ((f = has('linkedin.txt'))) c.linkedin = [{ label: 'Post', text: rd(f) }];
  if ((f = has('x.txt'))) c.x = [{ label: 'Main post', text: rd(f) }];
  if ((f = has('substack-note.txt', 'note.txt'))) c.substack_note = [{ label: 'Note', text: rd(f) }];
  if ((f = has('pinterest.txt'))) { const s = rd(f), t = s.match(/Title:\s*(.*)/), ds = s.match(/Description:\s*(.*)/), l = s.match(/Link:\s*(\S+)/);
    c.pinterest = t ? [{ label: 'Title', text: t[1].trim() }, { label: 'Description', text: ds ? ds[1].trim() : '' }, ...(l ? [{ label: 'Link', text: l[1] }] : [])] : [{ label: 'Pin', text: s }]; }
  const alt = has('alt_text.txt', 'alt-text.txt');
  return { copy: c, alt: alt ? rd(alt) : '' };
}
function thumb(src, id) {
  if (!src) return undefined;
  if (!fs.existsSync(src)) { console.log('FAIL  --thumb file not found: ' + src); process.exit(1); }
  const out = path.join(dir, 'assets/thumbs', id.replace(/[^a-z0-9-]/gi, '-') + path.extname(src));
  fs.mkdirSync(path.dirname(out), { recursive: true }); fs.copyFileSync(src, out); return path.relative(dir, out).split(path.sep).join('/');
}
if (a.update && a.id) {
  const p = b.pieces.find(x => x.id === a.id); if (!p) { console.log('no piece ' + a.id); process.exit(1); }
  if (a.captions) Object.assign(p, captions(a.captions)); if (a.thumb) p.thumb = thumb(a.thumb, p.id);
  for (const k of ['main', 'texts', 'cover', 'pin']) if (a[k]) (p.files = p.files || {})[k] = a[k];
  for (const k of ['note', 'style', 'format']) if (a[k]) p[k] = a[k]; if (a.duration) p.duration = Number(a.duration);
  writeBoardAtomic(b); console.log('UPDATED ' + p.id); process.exit(0);
}
if (!a.type || !a.title) { console.log('need --type and --title. types: ' + Object.keys(b.routing).join(', ')); process.exit(1); }
const plats = (a.platforms ? a.platforms.split(',') : b.routing[a.type]); if (!plats) { console.log('unknown type ' + a.type); process.exit(1); }
const id = (a.id || (a.made || new Date().toISOString().slice(0, 10)) + '-' + a.title.toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 40));
if (b.pieces.some(p => p.id === id)) { console.log('already on the board: ' + id + ' (use --id ' + id + ' --update yes)'); process.exit(0); }
let cap = a.captions ? captions(a.captions) : { copy: {}, alt: '' };
if (a.type === 'threads' && a.texts && !cap.copy.threads) { const { threadsCopy, writePack } = await import('../scripts/threads-board.mjs'); const t = threadsCopy(a.texts, a.main); if (t) { cap = { copy: { ...cap.copy, ...t.copy }, alt: cap.alt || t.alt }; a.notes_ = t.notes; const pk = writePack(id, t, a.main); a.src_texts = a.texts; a.main = pk.main; a.texts = pk.texts; } }
b.pieces.push({ id, type: a.type, title: a.title, made: a.made || new Date().toISOString().slice(0, 10), note: a.note || '',
  files: Object.fromEntries(['main', 'texts', 'cover', 'pin', 'src_texts'].filter(k => a[k]).map(k => [k, a[k]])),
  status: Object.fromEntries(plats.map(p => [p, 'ready'])), posted: {}, ...cap,
  ...(a.thumb ? { thumb: thumb(a.thumb, id) } : {}), ...(a.duration ? { duration: Number(a.duration) } : {}), ...(a.style ? { style: a.style } : {}), ...(a.format ? { format: a.format } : {}), ...(a.notes_ ? { notes: a.notes_ } : {}) });
writeBoardAtomic(b); console.log('ADDED ' + id + ' (' + plats.join(', ') + ')' + (a.captions ? ' with captions for ' + Object.keys(cap.copy).join(', ') : ''));
