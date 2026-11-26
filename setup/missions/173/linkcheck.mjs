// npm run linkcheck: starts the dashboard on a spare port and clicks every file link on every piece.
// Folder links must download a real .zip. Exit 1 if anything fails. Missions run this before committing.
import { spawn } from 'node:child_process'; import fs from 'node:fs';
const PORT = 4417, base = `http://127.0.0.1:${PORT}/`;
const srv = spawn(process.execPath, ['dashboard/server.mjs'], { env: { ...process.env, PORT: String(PORT), RADAR: 'off' }, stdio: 'ignore' });
const wait = ms => new Promise(r => setTimeout(r, ms));
let up = false; for (let i = 0; i < 40 && !up; i++) { await wait(250); up = await fetch(base + 'api/rev').then(r => r.ok).catch(() => false); }
const B = JSON.parse(fs.readFileSync('dashboard/board.json', 'utf8'));
const links = [];
for (const p of B.pieces) {
  for (const [k, v] of Object.entries(p.files || {})) (Array.isArray(v) ? v : [v]).forEach(u => links.push([p.id, k, String(u || '')]));
  (Array.isArray(p.slides) ? p.slides : []).forEach(u => links.push([p.id, 'slide', String(u || '')]));
  if (p.thumb) links.push([p.id, 'thumb', String(p.thumb)]);
}
const local = links.filter(([, , u]) => u && !/^https?:/.test(u) && /^\/?(files|assets)\//.test(u));
const refs = links.filter(([, , u]) => u && !/^https?:/.test(u) && !/^\/?(files|assets)\//.test(u)).length;
const bad = [], kinds = {};
const q = [...local];
async function one([id, k, u]) {
  const path = u.replace(/^\/+/, ''), dir = /\/$/.test(path);
  const url = base + encodeURI(path) + (dir ? '?zip=1' : '');
  let good = false, code = 0;
  try { const r = await fetch(url); code = r.status;
    if (dir) { const b = Buffer.from(await r.arrayBuffer()); good = r.ok && b[0] === 0x50 && b[1] === 0x4b; } else { good = r.ok; await r.body?.cancel(); } } catch { }
  (kinds[k] = kinds[k] || { ok: 0, bad: 0 })[good ? 'ok' : 'bad']++;
  if (!good) bad.push(`${code} ${k} ${id} ${u}`);
}
await Promise.all([...Array(8)].map(async () => { while (q.length) await one(q.shift()); }));
srv.kill();
console.log(`LINKCHECK server up ${up} | pieces ${B.pieces.length} | local links ${local.length} | failing ${bad.length} | repo source refs (shown as text, not links) ${refs}`);
console.log('LINKCHECK by kind ' + JSON.stringify(kinds));
bad.slice(0, 40).forEach(b => console.log('LINKCHECK FAIL ' + b));
process.exit(up && !bad.length ? 0 : 1);
