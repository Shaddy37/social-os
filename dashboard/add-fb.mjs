// Adds Facebook group pieces from facebook/library/posts/<folder> to the board: card.png -> dashboard/files/<date>/ + thumb,
// v1/v2/v3 + comment.txt -> caption blocks under copy.facebook_group (the group tab key; mission 61 fix). node dashboard/add-fb.mjs <json spec>
// Fails closed if any referenced card.png is missing; writes board.json atomically.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url)); const root = path.join(dir, '..'); const BOARD = path.join(dir, 'board.json');
const b = JSON.parse(fs.readFileSync(BOARD, 'utf8'));
const keys = Object.keys(b.routing || {}); console.log('routing keys:', keys.join(', '));
const type = keys.find(k => /group/i.test(k)) || keys.find(k => /^fb|facebook/i.test(k)) || 'facebook';
const plats = b.routing[type] || ['facebook_group']; console.log('using type', type, '->', plats.join(', '));
const ex = b.pieces.map(p => (p.files || {}).main || '').find(m => /files\//.test(m) && !/^https?:/.test(m));
const pre = ex ? ex.slice(0, ex.indexOf('files/')) : '';
const rd = f => fs.existsSync(f) ? fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n').trim() : '';
const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));

// Validate every card exists before mutating files or board.json
const missing = spec.filter(s => !fs.existsSync(path.join(root, 'facebook/library/posts', s.folder, 'card.png')));
if (missing.length) {
  for (const s of missing) console.log('FAIL  MISSING card:', path.join(root, 'facebook/library/posts', s.folder, 'card.png'));
  process.exit(1);
}

for (const s of spec) {
  const src = path.join(root, 'facebook/library/posts', s.folder);
  const fdir = path.join(dir, 'files', s.made); fs.mkdirSync(fdir, { recursive: true });
  fs.copyFileSync(path.join(src, 'card.png'), path.join(fdir, s.file));
  const tdir = path.join(dir, 'assets/thumbs'); fs.mkdirSync(tdir, { recursive: true }); fs.copyFileSync(path.join(src, 'card.png'), path.join(tdir, s.id + '.png'));
  const blocks = ['v1', 'v2', 'v3'].map((v, i) => ({ label: 'Version ' + (i + 1) + ' (rotate across groups)', text: rd(path.join(src, v + '.txt')) })).filter(x => x.text);
  const c = rd(path.join(src, 'comment.txt')); if (c) blocks.push({ label: 'First comment (only where links are allowed)', text: c });
  const how = rd(path.join(src, 'HOW-TO-POST.txt')) || rd(path.join(src, '..', 'HOW-TO-POST.txt'));
  const copy = Object.fromEntries([...plats, 'facebook_group'].map(k => [k, blocks]));
  const piece = { id: s.id, type, title: s.title, made: s.made, note: s.note, format: 'image', style: s.style,
    files: { main: pre + 'files/' + s.made + '/' + s.file }, status: Object.fromEntries(plats.map(p => [p, 'ready'])), posted: {},
    copy, alt: s.alt, thumb: 'assets/thumbs/' + s.id + '.png', ...(how ? { how } : {}) };
  const i = b.pieces.findIndex(p => p.id === s.id);
  if (i >= 0) { piece.status = b.pieces[i].status; piece.posted = b.pieces[i].posted; b.pieces[i] = piece; console.log('UPDATED', s.id); }
  else { b.pieces.push(piece); console.log('ADDED', s.id, '(' + plats.join(', ') + ')', blocks.length, 'caption blocks'); }
}
try { fs.copyFileSync(BOARD, path.join(os.tmpdir(), 'social-os-board.json.bak')); } catch {}
const tmp = BOARD + '.tmp.' + process.pid;
fs.writeFileSync(tmp, JSON.stringify(b, null, 1) + '\n');
fs.renameSync(tmp, BOARD);
console.log('board pieces now', b.pieces.length);
