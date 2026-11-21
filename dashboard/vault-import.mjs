// The Vault: keep every video on this computer (Nov 21).
// 1. Download the MP4s from the Vault (each Download MP4 button opens the file), they land in your Downloads folder.
// 2. Run: node dashboard/vault-import.mjs ~/Downloads        (or any folder with the files, add --move to move instead of copy)
//    It matches each file to its piece by the file name in the piece's video link (e.g. r68_10_worlds_WORLDS.mp4 -> reel-68),
//    then by a reel number in the name (r68, reel-68, reel68), copies it to dashboard/files/vault/<id>.mp4 and writes index.json.
// 3. node dashboard/vault-import.mjs --missing   lists every reel that still has no local copy.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url)); const V = path.join(dir, 'files', 'vault'); fs.mkdirSync(V, { recursive: true });
const b = JSON.parse(fs.readFileSync(path.join(dir, 'board.json'), 'utf8'));
const IDX = path.join(V, 'index.json'); const idx = fs.existsSync(IDX) ? JSON.parse(fs.readFileSync(IDX, 'utf8')) : {};
const gi = path.join(dir, '..', '.gitignore'); const line = 'dashboard/files/vault/*.mp4';
try { const g = fs.existsSync(gi) ? fs.readFileSync(gi, 'utf8') : ''; if (!g.includes(line)) fs.appendFileSync(gi, (g.endsWith('\n') || !g ? '' : '\n') + line + '\n'); } catch {}
const vids = b.pieces.filter(p => (p.files || {}).main && /\.(mp4|mov)(\?|$)/i.test(p.files.main));
const args = process.argv.slice(2);
if (args[0] === '--missing') { const miss = vids.filter(p => !idx[p.id]); console.log(miss.length + ' of ' + vids.length + ' videos have no local copy:'); for (const p of miss) console.log('  ' + p.id + '  ' + p.title + '  ' + p.files.main); process.exit(0); }
const src = (args.find(a => !a.startsWith('--')) || '').replace(/^~/, process.env.HOME || process.env.USERPROFILE || '~');
if (!src || !fs.existsSync(src)) { console.log('usage: node dashboard/vault-import.mjs <folder with the downloaded mp4s> [--move]   |   --missing'); process.exit(1); }
const move = args.includes('--move');
const base = u => decodeURIComponent(String(u).split('?')[0].split('/').pop() || '').toLowerCase();
const byName = new Map(vids.map(p => [base(p.files.main), p]));
const numOf = f => { const m = f.match(/(?:^|[^a-z0-9])(?:reel[-_ ]?|r)(\d{1,3})(?=[^0-9]|$)/i); return m ? +m[1] : null; };
let n = 0, skip = [];
for (const f of fs.readdirSync(src)) {
  if (!/\.(mp4|mov)$/i.test(f)) continue;
  const clean = f.toLowerCase().replace(/ ?\(\d+\)(?=\.\w+$)/, '');   // "file (1).mp4" -> "file.mp4"
  let p = byName.get(clean);
  if (!p) { const k = numOf(f); if (k != null) p = vids.find(x => x.id === 'reel-' + k) || vids.find(x => new RegExp('(^|\\D)' + k + '(\\D|$)').test(String(x.id))); }
  if (!p) { skip.push(f); continue; }
  const out = path.join(V, p.id + path.extname(f).toLowerCase());
  (move ? fs.renameSync : fs.copyFileSync)(path.join(src, f), out);
  idx[p.id] = { mp4: path.relative(dir, out).split(path.sep).join('/'), bytes: fs.statSync(out).size, from: f, at: new Date().toISOString().slice(0, 10) };
  console.log('VAULT ' + p.id + ' <- ' + f); n++;
}
fs.writeFileSync(IDX, JSON.stringify(idx, null, 1) + '\n');
console.log(n + ' saved, ' + Object.keys(idx).length + ' of ' + vids.length + ' videos now local.' + (skip.length ? ' Not matched: ' + skip.join(', ') : ''));
