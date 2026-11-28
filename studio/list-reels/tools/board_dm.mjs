// Adds the DM reply (and an optional posting slot) to a reel on the board. Run from the social-os repo root.
//   node studio/list-reels/tools/board_dm.mjs <spec-name> ["Sun Nov 29, 1:00 PM PKT"]
// Safe to run twice: it replaces its own DM entry instead of adding another.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)); const root = path.resolve(here, '..');
const [name, slot] = process.argv.slice(2);
if (!name) { console.log('usage: node studio/list-reels/tools/board_dm.mjs <spec-name> [slot]'); process.exit(1); }
const s = JSON.parse(fs.readFileSync(path.join(root, 'specs', name + '.json'), 'utf8'));
const n = s.rows.reduce((a, g) => a + g.tools.length, 0);
const url = 'https://gopickstack.com/reels/' + s.name;
const dm = `Here you go, all ${n} links from the reel: ${s.captions.ig_head}.\n${url}\n\u2800\n${s.captions.why}`;
const BOARD = path.resolve(root, '..', '..', 'dashboard', 'board.json');
const b = JSON.parse(fs.readFileSync(BOARD, 'utf8'));
const p = b.pieces.find(x => x.id === s.board_id); if (!p) { console.log('no board piece ' + s.board_id); process.exit(1); }
export function setDM(p, kw, text, slot) {
  const label = `DM reply (when someone comments ${kw})`;
  p.copy = p.copy || {};
  for (const plat of ['instagram', 'tiktok']) {
    const arr = (p.copy[plat] = p.copy[plat] || []);
    const i = arr.findIndex(e => /^DM reply/.test(e.label)); const e = { label, text };
    if (i >= 0) arr[i] = e; else arr.push(e);
  }
  p.dm = { keyword: kw, text };
  if (slot) { p.slot = slot; p.note = `POST ${slot}. ` + String(p.note || '').replace(/^POST [^.]*\.\s*/, ''); }
}
setDM(p, s.keyword, dm, slot);
fs.writeFileSync(BOARD, JSON.stringify(b, null, 1) + '\n'); console.log('DM set on ' + p.id + (slot ? ' | slot ' + slot : ''));
