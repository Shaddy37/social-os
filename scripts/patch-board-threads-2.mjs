// Nov 26 (2): new Threads pieces get a working Main file link and a Captions zip straight from add.mjs.
import fs from 'node:fs';
const f = 'dashboard/add.mjs'; let s = fs.readFileSync(f, 'utf8');
if (s.includes('writePack(')) { console.log('PATCH2 OK (already)'); process.exit(0); }
const from = "const { threadsCopy } = await import('../scripts/threads-board.mjs'); const t = threadsCopy(a.texts, a.main); if (t) { cap = { copy: { ...cap.copy, ...t.copy }, alt: cap.alt || t.alt }; a.notes_ = t.notes; }";
const to = "const { threadsCopy, writePack } = await import('../scripts/threads-board.mjs'); const t = threadsCopy(a.texts, a.main); if (t) { cap = { copy: { ...cap.copy, ...t.copy }, alt: cap.alt || t.alt }; a.notes_ = t.notes; const pk = writePack(id, t, a.main); a.src_texts = a.texts; a.main = pk.main; a.texts = pk.texts; }";
const n = s.split(from).length - 1; if (n !== 1) { console.log('PATCH2 FAILED: anchor ' + n + 'x'); process.exit(1); }
s = s.replace(from, to);
const f2 = "files: Object.fromEntries(['main', 'texts', 'cover', 'pin'].filter(k => a[k]).map(k => [k, a[k]])),";
if (s.split(f2).length - 1 !== 1) { console.log('PATCH2 FAILED: files anchor'); process.exit(1); }
s = s.replace(f2, "files: Object.fromEntries(['main', 'texts', 'cover', 'pin', 'src_texts'].filter(k => a[k]).map(k => [k, a[k]])),");
fs.writeFileSync(f, s); console.log('PATCH2 OK');
