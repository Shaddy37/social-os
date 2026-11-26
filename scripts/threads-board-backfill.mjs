// Nov 26: fill captions, alt text and facts for every Threads piece, fix the Main file link and build the Captions zip.
import fs from 'node:fs'; import { threadsCopy, writePack } from './threads-board.mjs';
const F = 'dashboard/board.json', b = JSON.parse(fs.readFileSync(F, 'utf8'));
let n = 0, miss = [], badImg = [];
for (const p of b.pieces.filter(x => x.type === 'threads')) {
  const src = p.files?.src_texts || p.files?.texts;
  const t = threadsCopy(src, p.files?.main);
  if (!t || !t.copy.threads[0].text) { miss.push(p.id); continue; }
  p.copy = { ...(p.copy || {}), ...t.copy }; p.alt = p.alt || t.alt; p.notes = t.notes;
  const pk = writePack(p.id, t, p.files.main);
  p.files = { ...p.files, main: pk.main, texts: pk.texts, src_texts: src };
  if (!fs.existsSync('dashboard/' + pk.main)) badImg.push(p.id);
  n++;
}
if (b.plan && !b.plan.threads) b.plan.threads = { threads: 3 };
const tmp = F + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(b, null, 1) + '\n'); fs.renameSync(tmp, F);
console.log(`THREADS: ${n} fixed, ${miss.length} missing captions, ${badImg.length} broken image links${badImg.length ? ': ' + badImg.slice(0, 5).join(', ') : ''}`);
