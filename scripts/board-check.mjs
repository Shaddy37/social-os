#!/usr/bin/env node
// npm run board:check [--strict-links]
// Validates dashboard/board.json integrity: valid JSON, routing map, unique piece IDs,
// reports dead https://attachment-* placeholder URLs and missing local dashboard/ files/thumbs.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = process.env.SOCIAL_OS_ROOT || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DASH = path.join(ROOT, 'dashboard');
const BOARD = path.join(DASH, 'board.json');
const strictLinks = process.argv.includes('--strict-links');

if (!fs.existsSync(BOARD)) { console.log('FAIL  dashboard/board.json missing'); process.exit(1); }
let b;
try { b = JSON.parse(fs.readFileSync(BOARD, 'utf8')); }
catch (e) { console.log(`FAIL  dashboard/board.json invalid JSON: ${e.message}`); process.exit(1); }

const fails = [], warns = [];
if (!b || typeof b !== 'object') fails.push('board root is not an object');
if (!b.routing || typeof b.routing !== 'object') fails.push('routing map missing');
if (!Array.isArray(b.pieces)) fails.push('pieces array missing');

const seen = new Set();
let placeholders = 0, missingThumbs = 0, missingFiles = 0;
const samplePlaceholders = [];
for (const p of (b.pieces || [])) {
  if (!p.id) { fails.push('piece missing id'); continue; }
  if (seen.has(p.id)) fails.push(`duplicate piece id: ${p.id}`);
  seen.add(p.id);
  for (const [k, v] of Object.entries(p.files || {})) {
    if (typeof v !== 'string' || !v.trim()) continue;
    if (/^https?:\/\/attachment-\d+/i.test(v)) {
      placeholders++;
      if (samplePlaceholders.length < 5) samplePlaceholders.push(`${p.id}.${k}=${v}`);
    } else if (!/^https?:\/\//i.test(v) && !v.includes('/vault/')) {
      const rel = v.replace(/^\/+/, '').split('?')[0]; // folder links like files/x/?zip=1 (Nov 26)
      if (!fs.existsSync(path.join(DASH, rel)) && !fs.existsSync(path.join(ROOT, rel))) {
        missingFiles++;
      }
    }
  }
  if (p.thumb && !/^https?:\/\//i.test(p.thumb)) {
    const rel = p.thumb.replace(/^\/+/, '');
    if (!fs.existsSync(path.join(DASH, rel))) missingThumbs++;
  }
}

if (placeholders) {
  const msg = `${placeholders} placeholder https://attachment-* link(s) still on board (sample: ${samplePlaceholders.join(', ')})`;
  if (strictLinks) fails.push(msg); else warns.push(msg);
}
if (missingThumbs) warns.push(`${missingThumbs} missing local thumbnail file(s)`);
if (missingFiles) warns.push(`${missingFiles} missing local asset file(s) (excluding untracked vault MP4s)`);

console.log(`BOARD CHECK: ${b.pieces?.length || 0} pieces, ${Object.keys(b.routing || {}).length} routing types`);
for (const w of warns) console.log(`  WARN  ${w}`);
for (const f of fails) console.log(`  FAIL  ${f}`);
console.log(fails.length ? `BOARD CHECK: FAIL (${fails.length} fail, ${warns.length} warn)` : `BOARD CHECK: PASS (${warns.length} warn)`);
process.exit(fails.length ? 1 : 0);
