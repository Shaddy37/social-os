// X Radar from the command line or GitHub Actions (phone alerts while the dashboard is closed).
//   node dashboard/radar-cli.mjs            scan once, push new hot stories to ntfy (NTFY_TOPIC), with a draft if OPENROUTER_API_KEY is set
//   node dashboard/radar-cli.mjs --print    scan once and print the top 15
import { loadEnv } from './comment-engine.mjs';
import path from 'node:path'; import { fileURLToPath } from 'node:url';
loadEnv(path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'));
process.env.RADAR = 'off';
const R = await import('./radar-engine.mjs');
const keepNtfy = process.env.NTFY_TOPIC; delete process.env.NTFY_TOPIC; // run() alone would push without a draft; we push below with one
const r = await R.run();
process.env.NTFY_TOPIC = keepNtfy || '';
console.log(`scanned ${r.total} items -> ${r.clusters} stories | sources: ${Object.entries(r.health).map(([k, v]) => `${k} ${v.ok ? v.n : 'ERR ' + v.err}`).join(', ')}`);
const st = R.load(), c = R.cfg();
if (process.argv.includes('--print')) for (const x of st.clusters.slice(0, 15)) console.log(`${String(x.score).padStart(3)} ${x.kind.padEnd(7)} ${x.bucket.padEnd(9)} ${x.sources}src  ${x.title.slice(0, 100)}`);
for (const h of r.newHot.filter(h => h.score >= c.ntfyScore)) {
  const x = st.clusters.find(c => c.id === h.id); let d = '';
  if (process.env.OPENROUTER_API_KEY || process.env.OPENROUTER_KEY) { try { const out = await R.draft({ id: h.id, kinds: ['first', 'take'] }); d = (out.posts.find(p => !p.check.flags.some(f => f.level === 'red')) || {}).text || ''; } catch (e) { console.log('draft failed:', e.message); } }
  const ok = await R.ntfy(x, d).catch(() => false); console.log(`${ok ? 'PUSHED' : 'no push (set NTFY_TOPIC)'} ${h.score} ${h.title}`);
}
console.log(`new hot: ${r.newHot.length}`);
