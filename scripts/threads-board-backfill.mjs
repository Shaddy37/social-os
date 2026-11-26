// One-off (Nov 26): fill captions, alt text and facts for every Threads piece already on the board.
import fs from 'node:fs'; import { threadsCopy } from './threads-board.mjs';
const F = 'dashboard/board.json', b = JSON.parse(fs.readFileSync(F, 'utf8'));
let n = 0, miss = [];
for (const p of b.pieces.filter(x => x.type === 'threads')) {
  const t = threadsCopy(p.files?.texts, p.files?.main);
  if (!t || !t.copy.threads[0].text) { miss.push(p.id); continue; }
  p.copy = { ...(p.copy || {}), ...t.copy }; p.alt = p.alt || t.alt; p.notes = t.notes; n++;
}
if (b.plan && !b.plan.threads) b.plan.threads = { threads: 3 };
const tmp = F + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(b, null, 1) + '\n'); fs.renameSync(tmp, F);
console.log(`THREADS CAPTIONS: ${n} filled, ${miss.length} missing${miss.length ? ': ' + miss.slice(0, 5).join(', ') : ''}`);
