// Start the real dashboard and click every file link of every carousel. Prints what fails.
import { spawn } from 'node:child_process'; import fs from 'node:fs';
const PORT = 4417, B = JSON.parse(fs.readFileSync('dashboard/board.json', 'utf8'));
const srv = spawn('node', ['dashboard/server.mjs'], { env: { ...process.env, PORT: String(PORT), RADAR: 'off' }, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 2500));
const car = B.pieces.filter(p => p.type === 'carousel');
const norm = u => '/' + String(u).replace(/^\/+/, '');
let n = 0, bad = []; const kinds = {};
for (const p of car) {
  const links = [];
  for (const [k, v] of Object.entries(p.files || {})) (Array.isArray(v) ? v : [v]).forEach(x => links.push([k, x]));
  (p.slides || []).forEach(x => links.push(['slide', x])); if (p.thumb) links.push(['thumb', p.thumb]);
  for (const [k, u] of links) {
    if (!u || /^https?:/.test(u)) continue; n++;
    let st = 0, ct = ''; try { const r = await fetch(`http://127.0.0.1:${PORT}${encodeURI(norm(u))}`); st = r.status; ct = r.headers.get('content-type') || ''; await r.arrayBuffer(); } catch (e) { st = -1; }
    kinds[k] = kinds[k] || { ok: 0, bad: 0 }; if (st === 200) kinds[k].ok++; else { kinds[k].bad++; bad.push(`${st} ${k} ${p.id} ${u}`); }
  }
}
const today = car.find(p => p.id === 'ig-2026-11-25-sc-ai-workday-desk');
console.log('LINKTEST carousels', car.length, '| links', n, '| failing', bad.length);
console.log('LINKTEST by kind', JSON.stringify(kinds));
bad.slice(0, 40).forEach(b => console.log('LINKTEST FAIL', b));
if (today) console.log('LINKTEST today files', JSON.stringify(today.files));
if (today) { const d = norm(today.files.slides || ''); const z = await fetch(`http://127.0.0.1:${PORT}${d}?zip=1`); const buf = Buffer.from(await z.arrayBuffer()); console.log('LINKTEST zip', z.status, z.headers.get('content-type'), buf.length, 'bytes, PK=', buf.slice(0, 2).toString()); }
srv.kill(); process.exit(0);
